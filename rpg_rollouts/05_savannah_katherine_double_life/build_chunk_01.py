#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 1 (Beats 1-8) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Runs deterministically through RPGStateEngine + validate_beat() with 0 errors and 0 warnings,
saving world_state.json, beats.jsonl, CHUNK_01_SCREENPLAY.fountain, benchmark_qa.jsonl,
and chunk_02_handoff.md.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

OUT_DIR = Path(__file__).resolve().parent
STORYTREE_ROOT = OUT_DIR.parents[1]
SEED_PATH = STORYTREE_ROOT / "rpg_rollouts" / "seeds" / "05_savannah_katherine_double_life.json"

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


def build_beats(seed: dict[str, Any]) -> list[tuple[str, dict[str, Any]]]:
    """Return 8 sequential (player_move, beat_json) tuples for Chunk 1."""
    opening_move = seed["opening_player_move"]

    # =========================================================================
    # BEAT 1: Forsyth Square Balcony - The Sapphire Brooch & Marcel's Text
    # =========================================================================
    beat_1_script = (
        "EXT. FORSYTH SQUARE TOWNHOUSE BALCONY - NIGHT\n\n"
        "Spanish moss hangs still above wet flagstones. Gabriel closes his silver pocket watch with one thumb, "
        "ignores the glass of rye offered to him, and stares at the blue stone pinned to the dark wool lapel.\n\n"
        "GABRIEL\n"
        "You have not lost your timing, Katarina. Forty years in a Charleston ledger marked deceased, "
        "and you still walk onto a porch like you own the deed. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {"emotional": "suspicious_drawn -> wary_provoked"},
            "Recognized Katarina wearing Helena's stolen sapphire brooch",
        )
        + "\nTake the glass back. My hands are fine where they are.\n"
        "Cute trick with the pin, by the way. Did you lift it off the velvet tray while she was rinsing brushes, "
        "or wait until she locked the Bull Street alley door?\n\n"
        "He sets his pocket watch on the damp iron rail, brass clicking softly against paint.\n\n"
        "GABRIEL\n"
        "Do not tilt your head at me like that. Helena lifts her chin when she is working out a varnish stain; "
        "you drop yours a quarter inch when you want a man to forget which pocket holds his keys. "
        + sc(
            "W",
            "object",
            "obj_sapphire_brooch",
            25,
            {"provenance_exposure": "recognized_by_gabriel_as_helenas_missing_pin"},
            "Gabriel matched the brooch on Katarina's lapel to the empty notch on Helena's bench",
        )
        + "\nYou want to know which of you I came to Savannah to find? Spare yourself the theater. "
        "I saw the empty square on her workbench Tuesday afternoon. I thought an apprentice had sticky fingers. "
        "Turns out the thief is five centuries old and still shopping out of other women's jewelry boxes.\n\n"
        "His coat phone buzzes twice against his ribs. Gabriel pulls it out, thumbing the screen into view.\n\n"
        "GABRIEL\n"
        "You are here for the 1790 brass seal. Everybody north of Tybee knows the auction house opened the estate crate "
        "on Monday, and you never cross a state line unless there is a lock worth breaking or a debt worth dodging. "
        "So why wear your cousin's heirloom in plain sight unless you are setting a decoy before midnight?\n\n"
        "He pauses, reading the text preview aloud in a flatter key.\n\n"
        "GABRIEL\n"
        "Marcel just messaged from the Bay Street cellar. Listen to this: 'Lady from River Street came in asking for "
        "your cousin by the old name. I gave her the Bull Street studio card just like we talked about. "
        "Why did my hands turn cold after she left?' "
        + sc(
            "N",
            "rule_or_effect",
            "trg_marcel_proxy_switch",
            50,
            {"activation_status": "active -> firing", "intensity_level": "triggered_by_celeste_visit_to_cellar"},
            "Celeste inquired at Marcel's cellar; Marcel smoothly redirected her to Helena's studio",
            trigger_id="trg_marcel_proxy_switch",
            targets=["npc_marcel"],
        )
        + "\nHe turns the glowing phone face out toward the candle flame.\n\n"
        "GABRIEL\n"
        "'Like we talked about.' Marcel has never met me with you in the room, Katarina. "
        "Who from River Street is hunting your old name tonight, and what did you put inside that bartender's head "
        "that just sent a predator straight to Helena's front door? "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "emotional": "wary_provoked -> alarmed_accusatory",
                "knowledge_gained": "river_street_hunter_sent_to_helenas_studio_via_marcel",
            },
            "Read Marcel's panicked text exposing a River Street inquiry redirected to Helena",
        )
    )

    beat_1 = {
        "turn_metadata": {
            "beat_id": 1,
            "scene_title": "The Borrowed Sapphire",
            "location_id": "forsyth_balcony",
            "in_world_timestamp": "2026-11-06T23:12:00Z",
            "in_world_day_label": "Friday, Nov 6, 2026 - 11:12 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 minutes",
            "calendar_check": "Advances monotonically +2 minutes from seed clock 2026-11-06T23:10:00Z (Friday night, 48 minutes before Celeste's first 12h harbor checkpoint).",
            "why_cut_here": "Cuts the instant Marcel's text detonates Katarina's playful balcony control and exposes the live collision aimed at Helena's Bull Street studio.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel wants the truth about who is hunting Katarina from River Street and refuses to let her play him with stolen jewelry.",
                    "what_if_they_fail": "Whoever visited Marcel's cellar reaches Helena's studio thinking she is Katarina.",
                    "why_now": "Marcel sent the text minutes after redirecting a River Street visitor to Bull Street.",
                },
                "value_charge_flip": "control: + (velvet ambush) -> - (proxy trail exposed)",
                "active_opposition_and_clock": "Celeste's 48-hour harbor audit (11.2h elapsed, tightening at midnight) has already reached Marcel's Bay Street cellar.",
                "someone_behaves_badly": "Gabriel refuses the offered rye outright and mocks Katarina's theft of Helena's brooch instead of playing polite Southern host.",
            },
            "core_problem": "IS: Katarina's compelled decoy just pointed an unknown River Street predator at Helena; SHOULD: Katarina wants Gabriel charmed and compliant while keeping Celeste off-board.",
            "pressure_and_dilemma": "Gabriel cannot walk away because Helena is now in the crosshairs, yet confronting Katarina risks giving her the leverage he came to guard.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_marcel_proxy_switch",
                    "status": "firing",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Fired off-screen minutes ago when Celeste entered the Bay Street cellar asking for Katarina; Marcel smoothly gave her Helena's Bull Street studio card, then felt residual unease and texted Gabriel.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "active_latent",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "11.2h of 48h elapsed; Celeste has moved from the River Street Hotel to Bay Street tracing Katarina's footprint ahead of the midnight tightening.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina faked her death in Charleston forty years ago",
                        "Helena looks eerily identical to Katarina",
                        "Katarina is wearing Helena's missing sapphire brooch",
                        "Marcel just gave Helena's studio card to a woman from River Street asking for Katarina's old name",
                    ],
                    "falsely_believes": ["Katarina only returned to Savannah to steal the 1790 brass seal"],
                    "hides": ["He still carries an unburned letter Katarina wrote him in 1919"],
                    "must_not_know": ["The River Street visitor is specifically Celeste", "Celeste arrived six hours ago"],
                    "nested_tom": ["Gabriel believes Katarina assumes he does not recognize Helena's brooch"],
                },
                "npc_helena": {
                    "knows": [
                        "Her grandmother's sapphire brooch disappeared from her workbench",
                        "Gabriel has been visiting her studio asking strangely personal questions",
                    ],
                    "falsely_believes": ["Gabriel is simply an eccentric art collector"],
                    "hides": ["She drinks herbal vervain tisane every evening from an old family recipe without knowing its supernatural effect"],
                    "must_not_know": ["Vampires exist", "Katarina is impersonating her tonight", "Marcel gave her studio card to Celeste"],
                    "nested_tom": ["Helena believes Marcel is simply a helpful neighbor dealer"],
                },
                "npc_marcel": {
                    "knows": ["A silver-haired woman from River Street asked for Katarina and accepted Helena's studio card"],
                    "falsely_believes": ["Redirecting the visitor to Helena was a harmless social favor he agreed to last week"],
                    "hides": ["An uneasy physical chill he cannot rationally explain"],
                    "must_not_know": ["He is under vampiric compulsion", "Celeste is a 420-year-old hunter envoy"],
                    "nested_tom": ["Marcel assumes Gabriel knows the cousin and can reassure him nothing is wrong"],
                },
                "npc_celeste": {
                    "knows": ["Katarina is in Savannah", "Marcel handed over Helena's Bull Street studio card when asked for Katarina"],
                    "falsely_believes": ["The Bull Street restorer may be Katarina's current alias"],
                    "hides": ["Her harbor closure orders are already drafted for midnight"],
                    "must_not_know": ["Gabriel is standing on Katarina's Forsyth Square balcony right now"],
                    "nested_tom": ["Celeste suspects Marcel was coached rather than merely confused"],
                },
            },
            "cause_and_effect": "Katarina ambushes Gabriel wearing Helena's stolen brooch -> Because Gabriel inspected Helena's bench Tuesday and receives Marcel's alarmed text, Katarina's decoy gambit is immediately exposed -> Gabriel demands to know who from River Street was just pointed at Helena's studio.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Take the rye, swoon over Katarina's return, and trade nostalgic romantic confessions.",
                    "original_chosen_reaction": "Refuse the glass, dissect the micro-difference between Helena's posture and Katarina's, and weaponize Marcel's incoming text to corner her.",
                    "new_light_reframe": "Turns Katarina's seductive ambush into an immediate accountability trap before she can dictate the room's temperature.",
                    "voice_fingerprint_check": "Dry tailored comparisons, clipped rhetorical questions, and historical ledger metaphors unique to Gabriel.",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old survivalist reflex to keep every lover slightly off-balance before admitting need.",
                    "whole_life_pressure": "The Forsyth townhouse short-term lease requires a morning wire transfer under an alias.",
                    "sensory_perceptions": {
                        "sight": "Candlelight catching the silver hinge of Gabriel's pocket watch and the blue glare of his phone screen.",
                        "hearing": "Distant fountain water from Forsyth Park and the click of brass against damp iron.",
                        "touch_and_kinesthetics": "Cool November mist on wrists and the heavy rye glass still warm from her fingers.",
                        "smell": "Peated rye, damp magnolia leaves, and cedar wool from Gabriel's overcoat.",
                        "taste": "Faint copper dryness beneath the sweetness of evening air.",
                    },
                    "triggered_memories": ["A rain-slicked Charleston veranda in 1986 right before she vanished behind a staged harbor fire."],
                    "emotions": {
                        "surface_emotion": "velvet_amused_poise",
                        "hidden_underlying_emotion": "sharp_vigilance_and_unspoken_ache",
                    },
                    "needs": ["Keep Gabriel aligned without surrendering the initiative", "Contain Celeste's trail before midnight"],
                    "intentions": "Await player move to decide how much truth about Celeste to trade.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Still guards the folded 1919 paper in his breast pocket like a bruise he refuses to press.",
                    "whole_life_pressure": "Owes a Savannah rare-books appraiser an invoice confirmation before Saturday morning or loses his private auction seat.",
                    "sensory_perceptions": {
                        "sight": "The octagonal cut of Helena's grandmother's sapphire shining against Katarina's dark lapel.",
                        "hearing": "The double buzz of his phone and the faint rustle of live oaks over the square.",
                        "touch_and_kinesthetics": "Damp iron chill under his knuckles and the stiff paper edge inside his inner coat pocket.",
                        "smell": "Neat rye whiskey, beeswax candle smoke, and Katarina's faint jasmine oil.",
                        "taste": "Dry bitterness at the back of his palate from refusing the drink.",
                    },
                    "triggered_memories": ["Seeing the pale velvet impression left behind on Helena's restoration table Tuesday afternoon."],
                    "emotions": {
                        "surface_emotion": "dry_contemptuous_control",
                        "hidden_underlying_emotion": "terrified_fury_for_helena_and_old_wound_reopening",
                    },
                    "needs": ["Identify the River Street hunter immediately", "Stop Helena from taking a bullet meant for Katarina"],
                    "intentions": "Force Katarina to name the River Street threat before leaving the balcony.",
                    "internal_monologue": "Same velvet laugh, same stolen halo. Forty years gone and the first thing she does back in Georgia is hang a target around a twenty-six-year-old restorer's neck. If Marcel sent a killer to Bull Street, I am not letting her talk her way past midnight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Habitual evening calm reinforced by her family vervain infusion, unaware it shields her mind.",
                    "whole_life_pressure": "Needs to deliver a re-gilded 1890 mirror frame to Marcel's cellar tonight so he releases her monthly consignment check.",
                    "sensory_perceptions": {
                        "sight": "Warm task lamp over cracked gold leaf and a steaming ceramic mug.",
                        "hearing": "Small jazz radio humming behind the paint fumes.",
                        "touch_and_kinesthetics": "Chalky bole dust on fingertips and hot stoneware.",
                        "smell": "Steeped vervain leaves, lemon peel, and turpentine.",
                        "taste": "Bitter, clean herbal tisane.",
                    },
                    "triggered_memories": ["Her grandmother pinning the sapphire brooch to a church coat when Helena was a college sophomore."],
                    "emotions": {
                        "surface_emotion": "focused_independent",
                        "hidden_underlying_emotion": "quiet_irritation_over_her_missing_heirloom",
                    },
                    "needs": ["Finish wrapping the gilt frame", "Ask Marcel if she left her brooch on his counter"],
                    "intentions": "Pack her thermos of vervain tisane and walk six blocks to Marcel's Bay Street cellar.",
                    "internal_monologue": "If I wrap this frame now, Marcel will still be tallying the register and I can check his tray for my pin before midnight.",
                    "offscreen_activity": "Helena pours her remaining vervain tisane into a steel thermos, wraps the restored gilt frame in brown butcher paper, and prepares to step onto Bull Street.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Compulsion trg_marcel_proxy_switch keeps his conscious rationale smooth even as his nervous system flags Celeste's chill.",
                    "whole_life_pressure": "Bay Street water-heater leak soaked two boxes of jazz sleeves earlier tonight.",
                    "sensory_perceptions": {
                        "sight": "A crisp crimson wax seal disc Celeste deliberately left on his mahogany counter.",
                        "hearing": "Crackling Bill Evans LP spinning softly in the back room.",
                        "touch_and_kinesthetics": "Cold glass sweating under his palms as he wipes the bar.",
                        "smell": "Old cedar, damp brick, and lingering expensive French iris perfume.",
                        "taste": "Stale espresso from an hour ago.",
                    },
                    "triggered_memories": ["His late sister Claire warning him never to let smooth strangers handle shop keys."],
                    "emotions": {
                        "surface_emotion": "courteous_shopkeeper_calm",
                        "hidden_underlying_emotion": "creeping_unexplained_dread",
                    },
                    "needs": ["Reassurance from Gabriel that the cousin inquiry was harmless"],
                    "intentions": "Wait for Gabriel's reply while locking the side display cabinet.",
                    "internal_monologue": "Nothing wrong with giving a well-dressed collector Helena's business card. So why does that red wax disc feel like a funeral notice sitting by my cash drawer?",
                    "offscreen_activity": "Marcel stares at the 1790 wax impression Celeste left on his mahogany counter after he smoothly gave her Helena's Bull Street card, texting Gabriel for reassurance.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Centuries of procedural patience make her suspect every easy lead is staged.",
                    "whole_life_pressure": "Must confirm customs signatures with her port-authority liaison before midnight.",
                    "sensory_perceptions": {
                        "sight": "Helena's cream-stock restoration card held between gloved fingers beneath a Bay Street gaslamp.",
                        "hearing": "Distant foghorn rolling up the Savannah River.",
                        "touch_and_kinesthetics": "Crisp night humidity on cashmere cuffs.",
                        "smell": "Salt river mud and crushed bay leaf.",
                        "taste": "Clean chill of coastal air.",
                    },
                    "triggered_memories": ["Tracing Katarina through Prague alleyways in 1848 where a tailor's daughter nearly paid for her resemblance."],
                    "emotions": {
                        "surface_emotion": "glacial_poise",
                        "hidden_underlying_emotion": "clinical_amusement_at_katarinas_recycled_gambits",
                    },
                    "needs": ["Verify whether the Bull Street restorer is Katarina or a living double"],
                    "intentions": "Walk up to Bull Street to observe the restoration studio from across the square without breaking cover.",
                    "internal_monologue": "The antique dealer recited that address far too cleanly. Either Katarina is painting miniatures in Savannah, or she has found herself another disposable mirror.",
                    "offscreen_activity": "Celeste pockets Helena's studio card and strolls calmly toward Bull Street to surveil the studio window before her midnight harbor checkpoint.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_1_script},
        "player_handoff": {
            "active_dilemma": "Gabriel has recognized Helena's stolen brooch and read Marcel's text aloud, exposing that a River Street visitor was just redirected to Helena's studio.",
            "prompt": "What does Katarina tell Gabriel about Celeste, and how does she redirect his anger before he bolts for Bull Street?",
        },
    }

    # =========================================================================
    # BEAT 2: Forsyth Square Balcony - Naming Celeste & The Collateral Demand
    # =========================================================================
    move_2 = (
        "I set the untouched glass of rye down beside his pocket watch without losing my smile, "
        "tell him calmly that the woman from River Street is Celeste with a forty-eight-hour harbor lockdown "
        "tightening at midnight, and make him a clean intellectual wager: if he walks down to Marcel's cellar "
        "with me right now instead of tipping off Helena and dragging Celeste's bloodhounds straight to Bull Street, "
        "I will tell him where the real 1790 brass seal is hidden."
    )

    beat_2_script = (
        "EXT. FORSYTH SQUARE TOWNHOUSE BALCONY - NIGHT\n\n"
        "Gabriel goes completely still beside the iron rail. The distant river foghorn sounds once, low and iron-cold, "
        "before he drops his phone back into his wool coat.\n\n"
        "GABRIEL\n"
        "Celeste. Four hundred years of royal ledgers, port seizures, and zero sense of humor, sitting six blocks "
        "from our boots on River Street. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "emotional": "alarmed_accusatory -> furious_calculating",
                "knowledge_gained": "celeste_is_in_savannah_running_48h_harbor_lockdown",
            },
            "Katarina revealed Celeste's arrival and the 48-hour harbor lockdown",
        )
        + "\nAnd you stood out here playing salon riddles while midnight is forty-six minutes away.\n\n"
        "He picks up the untouched rye glass and slams it flat onto the stone ledge, amber liquor splashing across the rail.\n\n"
        "GABRIEL\n"
        "Do not sell me strategy as charity, Katarina. You never share a location unless the room is already burning. "
        "If I call Helena right now and tell a sane twenty-six-year-old art restorer to pack a bag because a medieval envoy "
        "thinks they share a bloodstream, she either hangs up on me or bolts into the street straight into Celeste's lap. "
        "You counted on that math before you walked through the curtains.\n\n"
        "He steps close enough to smell the jasmine oil on her collar, holding his bare palm open between them.\n\n"
        "GABRIEL\n"
        "I will walk down to Marcel's cellar with you. Not for your brass seal, and certainly not because I miss your wagers. "
        "I am going because Marcel is a decent man who lent Helena a space heater last winter, and whatever velvet leash "
        "you tied behind his eyes just put both of them on Celeste's dock list. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {"social_relational": "hostile_guarded -> reluctant_tactical_truce_with_katarina"},
            "Agreed to go to Marcel's cellar to contain the fallout for Helena and Marcel",
        )
        + "\nOne condition before my boot hits those stairs. Unpin the sapphire brooch and drop it in my hand.\n\n"
        "He flicks a glance toward the candlelit parlor behind the French doors.\n\n"
        "GABRIEL\n"
        "You know Celeste's rules better than I do. Inside a consecrated Savannah parlor like this one, she cannot spill "
        "a drop of blood without breaking her own Old-World charter. Out on Bay Street, she owns the night, the docks, "
        "and half the county clerks who stamp harbor clearances. "
        "So you are not walking into Marcel's shop wearing Helena's heirloom like a spare skin while Celeste's couriers "
        "are already counting windows on Bull Street. "
        "Hand over the pin, Katarina, or I walk to Bull Street alone and tell Helena every ugly word about who wears her face "
        "and why a dead woman's name just landed on her doorstep. "
        + sc(
            "W",
            "location",
            "forsyth_balcony",
            25,
            {"atmosphere": "seductive_sparring -> razor_ultimatum"},
            "Gabriel established the consecrated parlor rule and demanded the brooch as collateral",
        )
    )

    beat_2 = {
        "turn_metadata": {
            "beat_id": 2,
            "scene_title": "Collateral on the Rail",
            "location_id": "forsyth_balcony",
            "in_world_timestamp": "2026-11-06T23:14:00Z",
            "in_world_day_label": "Friday, Nov 6, 2026 - 11:14 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 minutes",
            "calendar_check": "Advances +2 minutes from Beat 1 (23:12 -> 23:14 UTC, Friday Nov 6, 2026); 46 minutes to midnight harbor checkpoint.",
            "why_cut_here": "Cuts on Gabriel's outstretched palm demanding the sapphire brooch, forcing Katarina to decide whether to yield a symbol of control or escalate into the cellar.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel wants the sapphire brooch surrendered as collateral before escorting Katarina to Marcel's cellar.",
                    "what_if_they_fail": "Katarina retains her disguise asset and Gabriel threatens to break cover and warn Helena directly.",
                    "why_now": "46 minutes remain before Celeste's first 12-hour harbor tightening.",
                },
                "value_charge_flip": "alliance: - -> conditional_truce_with_teeth",
                "active_opposition_and_clock": "Celeste's 48h harbor clock at 11.23h/48h; Celeste is walking toward Bull Street right now.",
                "someone_behaves_badly": "Gabriel slams the rye glass onto the stone balustrade, splashing whiskey deliberately to shatter Katarina's composed atmosphere.",
            },
            "core_problem": "IS: Gabriel now knows Celeste is in Savannah and sees through Katarina's math; SHOULD: Katarina wants him dancing to her wager without sacrificing her own tools.",
            "pressure_and_dilemma": "Neither can ignore Bull Street; Gabriel must choose between trusting Katarina's containment plan or risking Helena's panic, while Katarina faces giving up the brooch or daring Gabriel's bluff.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_marcel_proxy_switch",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Already fired once on Celeste; remains primed if another River Street courier visits, while Marcel's post-firing chill lingers.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "active_latent",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "11.23h/48h elapsed. Gabriel explicitly invokes its scope exception: Celeste obeys strict Old-World hospitality inside consecrated townhouse parlors.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Celeste is at the River Street Hotel running a 48-hour harbor lockdown",
                        "Katarina claims to know where the real 1790 brass seal is hidden",
                        "Marcel redirected Celeste to Helena's studio under Katarina's coaching",
                    ],
                    "falsely_believes": ["Katarina views Helena strictly as disposable cover with zero emotional hesitation"],
                    "hides": ["The unburned 1919 letter in his inner coat pocket"],
                    "must_not_know": ["Helena is already walking toward Marcel's cellar with her vervain thermos"],
                    "nested_tom": ["Gabriel believes Katarina thinks he still wants the 1790 seal more than Helena's safety"],
                },
                "npc_helena": {
                    "knows": ["Her brooch is missing", "She needs to deliver the gilt frame to Marcel tonight"],
                    "falsely_believes": ["Tonight is an ordinary late errand on Bull Street"],
                    "hides": ["Her evening vervain tisane habit"],
                    "must_not_know": ["Celeste is watching her doorway from across Bull Street", "Katarina and Gabriel are arguing over her brooch"],
                    "nested_tom": ["Helena assumes Marcel is alone in the cellar closing up"],
                },
                "npc_marcel": {
                    "knows": ["Gabriel has not texted back yet"],
                    "falsely_believes": ["He did nothing out of the ordinary except hand over a studio card"],
                    "hides": ["He checked the cellar back bolt twice since Celeste left"],
                    "must_not_know": ["Celeste is an immortal envoy", "Katarina is coming down the street right now"],
                },
                "npc_celeste": {
                    "knows": ["A young woman matching Katarina's exact silhouette just exited the Bull Street studio carrying a wrapped frame"],
                    "falsely_believes": ["The woman may either be Katarina playing artisan or a bloodline decoy"],
                    "hides": ["She smelled crushed vervain through the studio mail slot"],
                    "must_not_know": ["Gabriel and Katarina are heading to Marcel's cellar"],
                },
            },
            "cause_and_effect": "Katarina names Celeste and offers the 1790 seal wager -> Because Gabriel knows Celeste's ruthlessness and recognizes Katarina's strategic trap, he agrees to go to Marcel's cellar -> He demands the sapphire brooch in his palm first as collateral against impersonation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Panic and run blindly down the stairs toward Helena's studio alone.",
                    "original_chosen_reaction": "Calculate why a panicked warning would kill Helena faster, accept the cellar trip, and demand the brooch as concrete leverage.",
                    "new_light_reframe": "Proves Gabriel can play Katarina's own game of chess while anchoring the Forsyth parlor hospitality exception for later.",
                    "voice_fingerprint_check": "Tactical, unromantic, grounded in concrete objects (space heater, dock list, Old-World charter).",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Bristles instinctively at any demand to disarm, even from someone whose loyalty she secretly misses.",
                    "whole_life_pressure": "Must move her getaway valise from the carriage house before dawn if port exits seal.",
                    "sensory_perceptions": {
                        "sight": "Spilled amber rye darkening the limestone balustrade and Gabriel's steady outstretched palm.",
                        "hearing": "Distant foghorn and muffled laughter two streets over.",
                        "touch_and_kinesthetics": "Cold pin clasp resting beneath wool at her collarbone.",
                        "smell": "Sharp spilled whiskey over cool night moss.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Gabriel offering his hand across a flooded New Orleans courtyard in 1919 before she chose flight over trust."],
                    "emotions": {
                        "surface_emotion": "cool_unblinking_amusement",
                        "hidden_underlying_emotion": "stung_respect_that_he_matched_her_move",
                    },
                    "needs": ["Keep her leverage intact", "Control Marcel's cellar before Celeste circles back"],
                    "intentions": "Await player move on the brooch demand and descent to Bay Street.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Tests whether Katarina is still incapable of yielding even a tiny token to protect someone innocent.",
                    "whole_life_pressure": "His tailored cuff just took a splash of rye and he has an estate viewing at noon.",
                    "sensory_perceptions": {
                        "sight": "Candle flame reflecting twice in Katarina's dark eyes.",
                        "hearing": "Rye dripping slowly off the stone sill onto ivy below.",
                        "touch_and_kinesthetics": "Warmth radiating from her coat inches from his open palm.",
                        "smell": "Jasmine oil, rye mash, wet limestone.",
                        "taste": "Acrid bite of whiskey vapor.",
                    },
                    "triggered_memories": ["Pulling charred ledger pages out of the Charleston harbor office forty years ago while believing she was ash."],
                    "emotions": {
                        "surface_emotion": "cold_unyielding_command",
                        "hidden_underlying_emotion": "exhausted_grief_that_she_still_treats_trust_as_a_loser_move",
                    },
                    "needs": ["Strip away Katarina's disguise prop", "Get to Marcel's cellar fast"],
                    "intentions": "Hold his palm out until she answers, then march straight for Bay Street.",
                    "internal_monologue": "Give me the pin and prove there is still one inch of you that is not pure survival math. If you pocket it instead, I will know exactly how ugly tonight is going to get.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Restorer's habit of scanning shadows and streetlamp reflections makes her unusually observant.",
                    "whole_life_pressure": "Carrying a six-pound wrapped gilt frame plus a steel thermos hurts her shoulder strap.",
                    "sensory_perceptions": {
                        "sight": "A tall silver-haired woman standing motionless beneath a live oak across Bull Street.",
                        "hearing": "Her own leather boots tapping brick pavement.",
                        "touch_and_kinesthetics": "Butcher paper creasing against her wool sleeve.",
                        "smell": "Damp brick and river salt.",
                        "taste": "Trace of bitter vervain on her tongue.",
                    },
                    "triggered_memories": ["An eighteenth-century mourning portrait she cleaned last spring whose subject wore that exact severe chignon."],
                    "emotions": {
                        "surface_emotion": "brisk_focused",
                        "hidden_underlying_emotion": "prickle_of_unease_at_being_watched",
                    },
                    "needs": ["Reach the bright lights of Bay Street quickly"],
                    "intentions": "Cut down Drayton Street at a brisk pace toward Marcel's jazz cellar and text Marcel she is on her way.",
                    "internal_monologue": "That woman across the square has not moved for three minutes. Walk faster, get to Marcel's lights, and ask him about the brooch.",
                    "offscreen_activity": "Helena spots Celeste watching her Bull Street doorway, quickens her pace toward Bay Street, and texts Marcel that she is walking over with the gilt frame and wants to ask about her sapphire brooch.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Pre-existing compulsion smooths over his worry about the River Street woman until Helena's text mentions the brooch.",
                    "whole_life_pressure": "Still has three brass candlesticks to polish before tomorrow's noon estate crowd.",
                    "sensory_perceptions": {
                        "sight": "Helena's name lighting up his cracked screen beside the brass cash register.",
                        "hearing": "The upright bass line fading on the turntable.",
                        "touch_and_kinesthetics": "Warm linen polishing cloth bunched in his palm.",
                        "smell": "Brasso polish and old vinyl cardboard.",
                        "taste": "Dry mint lozenge.",
                    },
                    "triggered_memories": ["Helena dropping off lemon-herb tea last February when he had the flu."],
                    "emotions": {
                        "surface_emotion": "fond_hurried",
                        "hidden_underlying_emotion": "sudden_tight_guilt_at_the_word_brooch",
                    },
                    "needs": ["Straighten the velvet counter tray before Helena gets here"],
                    "intentions": "Brew fresh coffee and check under the velvet display pad in case Helena's brooch simply slid beneath it.",
                    "internal_monologue": "Helena is walking over now asking about her grandmother's brooch. Wait, why did my stomach drop the second I read that line?",
                    "offscreen_activity": "Marcel receives Helena's text saying she is walking over with the gilt frame to ask about her sapphire brooch, triggering a faint tremor beneath his rehearsed calm.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Disciplined restraint keeps her from confronting a mortal on an open street before verifying identity.",
                    "whole_life_pressure": "Harbor clerk expects her midnight clearance call in forty-five minutes.",
                    "sensory_perceptions": {
                        "sight": "Helena locking the Bull Street door and hurrying north with a wrapped mirror frame.",
                        "hearing": "Brisk mortal heartbeat steady and warm from thirty yards away.",
                        "touch_and_kinesthetics": "Cool ivory handle of her parasol.",
                        "smell": "Sharp vervain steam drifting from the studio mail slot.",
                        "taste": "Dry river mist.",
                    },
                    "triggered_memories": ["Vervain apothecaries in Marseille who bottled protection without knowing its price."],
                    "emotions": {
                        "surface_emotion": "serene_curiosity",
                        "hidden_underlying_emotion": "pleased_certainty_that_she_found_the_decoy",
                    },
                    "needs": ["Note the studio details and return to River Street for the midnight port lock"],
                    "intentions": "Slip a crimson calling card under the studio door and head back to River Street Hotel.",
                    "internal_monologue": "A living heartbeat, turpentine on her cuffs, and vervain steeped behind the glass. Not Katarina at all, which means Katarina is using her own bloodline as a paper shield again.",
                    "offscreen_activity": "Celeste confirms Helena is mortal and smells vervain inside the studio, leaves a crimson wax calling card under the Bull Street door, and turns back toward River Street Hotel for her midnight harbor lockdown.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_2_script},
        "player_handoff": {
            "active_dilemma": "Gabriel holds out his bare palm demanding Helena's sapphire brooch before descending to Marcel's Bay Street cellar.",
            "prompt": "Does Katarina surrender the brooch, pocket it, or twist the terms on the way into Marcel's cellar?",
        },
    }

    # =========================================================================
    # BEAT 3: Bay Street Jazz Cellar - Stacking Trigger #1 & The Bell Chimes
    # =========================================================================
    move_3 = (
        "I unpin the sapphire brooch smoothly, drop it straight into my own velvet coat pocket instead of Gabriel's palm "
        "with a dry smile, and lead him briskly down into Marcel's Bay Street jazz cellar. Inside, before Gabriel can cut "
        "me off, I lock eyes with Marcel across the mahogany counter and plant a second conditional compulsion layered right "
        "on top of his old one: whenever anyone mentions the 1790 brass seal or River Street customs manifests in his "
        "presence, he will keep his sharp antique-dealer wit intact, lock his real brass ledger in the back safe, and hand "
        "them a forged Charleston shipping receipt instead, EXCEPT if Gabriel speaks Marcel's late sister's name 'Claire' "
        "or if Helena asks about her missing sapphire brooch, the forged script freezes in his throat. Then I ask Marcel "
        "sweetly who visited his counter twenty minutes ago."
    )

    beat_3_script = (
        "INT. MARCEL'S BAY STREET JAZZ & ANTIQUE CELLAR - NIGHT\n\n"
        "A Bill Evans record crackles low behind shelves of gilt frames and brass scales. Marcel's gaze holds dead level "
        "across the mahogany counter for two silent seconds, pupils dilating once before snapping back into crisp dealer charm. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_marcel_silver_bell_alibi",
            75,
            {
                "name": "Marcel's Silver-Bell Charleston Forgery",
                "activation_status": "active",
                "condition": "Whenever anyone mentions the 1790 brass seal or River Street customs manifests in Marcel's presence, his sharp dealer intellect stays intact while he locks his brass ledger in the back safe and hands them a forged Charleston shipping receipt.",
                "exceptions": [
                    "Freezes immediately if Gabriel speaks Marcel's late sister's name 'Claire'",
                    "Freezes immediately if Helena asks about her missing sapphire brooch",
                ],
                "hard_invariants": [
                    "Marcel keeps full antique-dealer wit and consciously believes he is protecting consignment privacy",
                    "Collides with trg_marcel_proxy_switch if both River Street inquiries and Helena's brooch hit simultaneously",
                ],
                "intensity_driver": "Sharpens whenever customs manifests or the 1790 brass seal are named",
                "cooldown_or_timer_hours": 12.0,
            },
            "Katarina layered a second conditional compulsion on Marcel across the cellar counter",
            trigger_id="trg_marcel_silver_bell_alibi",
            targets=["npc_marcel"],
        )
        + "\n\nMARCEL\n"
        "Twenty minutes back? Silver hair pinned tight, cream cashmere coat worth more than my van, "
        "gloves she never took off. She asked for Katarina Petrova like she was checking a guest list at the DeSoto. "
        "I handed her Helena's Bull Street studio card, polite as Sunday, and she left that red wax button by my register. "
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            50,
            {
                "emotional": "loyal_unsettled -> smoothly_compartmentalized_unease",
                "psychological_defense": "dual_compulsion_layered_intact_wit",
            },
            "Absorbed trg_marcel_silver_bell_alibi while recounting Celeste's visit",
        )
        + "\nFunny thing, though. Soon as she turned up the stairs, my fingers went numb on the brass tray. "
        "Tell me you two are not dragging auction-house drama into my basement.\n\n"
        "Gabriel steps sharply between the counter lamp and Katarina, voice dropped to a cold rasp.\n\n"
        "GABRIEL\n"
        "You just stacked a second leash on top of the first one right in front of me, Katarina. "
        "Not even five minutes after pocketing Helena's brooch. You really cannot breathe in a room unless everybody "
        "in it is reciting lines you penciled in the margin. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "emotional": "furious_calculating -> disgusted_taut",
                "knowledge_gained": "katarina_planted_second_compulsion_with_claire_and_brooch_exceptions",
            },
            "Witnessed Katarina layer trg_marcel_silver_bell_alibi onto Marcel",
        )
        + "\n\nMARCEL\n"
        "Hold on now, Gabriel. Nobody is reciting anything. If somebody from River Street starts sniffing around "
        "my consignment books or those Charleston customs papers, I know how to keep my real ledger locked in the back safe. "
        "That is just good business. Never spread estate receipts in front of strangers with clean gloves and no auction paddle.\n\n"
        "Marcel lifts his cracked phone off the register, squinting at a fresh banner.\n\n"
        "MARCEL\n"
        "Speaking of which, you picked a loud minute to drop by. Helena texted five minutes ago. "
        "She is walking over right now with that 1890 mirror frame she spent two weeks re-gilding, and she wants to ask "
        "if her grandmother's sapphire brooch slid under my velvet pad last Tuesday.\n\n"
        "GABRIEL\n"
        "Marcel, lock the street door right now. Flip the alley sign off and tell her you closed early for the pipe leak.\n\n"
        "Above the brick stairwell, the brass shop-bell chimes twice. Boots descend fast.\n\n"
        "HELENA (O.S.)\n"
        "Marcel? Please tell me the coffee is still warm and nobody followed me down Bay Street. "
        + sc(
            "W",
            "location",
            "jazz_cellar",
            50,
            {"atmosphere": "smoky_conspiracy -> imminent_collision"},
            "Helena entered Marcel's cellar carrying her gilt frame and vervain thermos",
        )
    )

    beat_3 = {
        "turn_metadata": {
            "beat_id": 3,
            "scene_title": "Two Leashes and a Brass Bell",
            "location_id": "jazz_cellar",
            "in_world_timestamp": "2026-11-06T23:35:00Z",
            "in_world_day_label": "Friday, Nov 6, 2026 - 11:35 PM",
        },
        "author_simulation": {
            "time_step_duration": "21 minutes",
            "calendar_check": "Advances +21 minutes from Beat 2 (23:14 -> 23:35 UTC, Friday Nov 6, 2026); walk from Forsyth Square to Bay Street cellar complete; 25 minutes until midnight.",
            "why_cut_here": "Cuts the exact second Helena's voice echoes down the cellar stairwell while Katarina is still standing in open lamp light with the stolen brooch in her pocket.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel wants Marcel sealed off from Helena's arrival before Katarina's stacked compulsions collide in real time.",
                    "what_if_they_fail": "Helena walks straight into her identical doppelganger AND asks Marcel the exact sapphire brooch question that shatters both compulsions.",
                    "why_now": "Helena just tripped the cellar shop-bell on the stairwell.",
                },
                "value_charge_flip": "secrecy: + -> collapsing",
                "active_opposition_and_clock": "Celeste's 48h harbor clock hits 11.58h/48h; Celeste's surveillance on Bull Street just drove Helena straight into Marcel's cellar.",
                "someone_behaves_badly": "Gabriel openly needles Katarina's compulsion habit in front of Marcel, risking rattling Marcel's delicate composure.",
            },
            "core_problem": "IS: Katarina just stacked a second conditional trigger onto Marcel moments before Helena walks through the door to ask the exact exception question; SHOULD: Katarina wants a clean proxy wall.",
            "pressure_and_dilemma": "Katarina has five seconds to either vanish behind the cellar partition and watch the collision unfold, or confront her mortal double head-on.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_marcel_proxy_switch",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Primed on Marcel and now colliding directly with newly planted trg_marcel_silver_bell_alibi; Helena is stepping downstairs about to ask the sapphire brooch exception.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "active_latent",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "11.58h/48h elapsed; Celeste's visit to Marcel and Bull Street surveillance directly precipitated Helena's arrival here.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Newly planted by Katarina in this beat; Marcel immediately rationalizes the ledger-locking rule as sound business while keeping his wit intact.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina pocketed the brooch instead of yielding it",
                        "Katarina just planted trg_marcel_silver_bell_alibi with 'Claire' and Helena's brooch as kill-switches",
                        "Celeste visited Marcel twenty minutes ago and took Helena's Bull Street studio card",
                        "Helena is descending the cellar stairs right now",
                    ],
                    "falsely_believes": ["Katarina included the 'Claire' exception merely as theatrical sportsmanship"],
                    "hides": ["The 1919 letter in his coat pocket"],
                    "must_not_know": ["Helena is carrying a thermos of vervain tisane that renders her immune to compulsion"],
                    "nested_tom": ["Gabriel believes Katarina expects him to help hide her from Helena"],
                },
                "npc_marcel": {
                    "knows": [
                        "A silver-haired woman from River Street left a red wax disc on his counter",
                        "Helena is walking down the stairs with the 1890 mirror frame",
                    ],
                    "falsely_believes": [
                        "Locking his real ledger and using Charleston papers is purely his own business instinct",
                        "Katarina is just Gabriel's sharp out-of-town colleague",
                    ],
                    "hides": ["A brief pang of unease whenever he looks at the red wax disc"],
                    "must_not_know": ["He has two stacked vampiric compulsions active in his mind", "Katarina is an immortal doppelganger rather than a distant cousin"],
                },
                "npc_helena": {
                    "knows": ["A silver-haired woman watched her Bull Street door", "She is walking into Marcel's cellar"],
                    "falsely_believes": ["Only Marcel is inside the cellar"],
                    "hides": ["Her evening vervain tisane thermos"],
                    "must_not_know": ["Katarina is ten feet away behind the mahogany counter", "Gabriel is already inside"],
                },
                "npc_celeste": {
                    "knows": ["Helena is mortal and smells of vervain", "Marcel redirected her cleanly"],
                    "falsely_believes": ["Katarina is likely still near Forsyth Square"],
                    "hides": ["Midnight harbor closure orders about to be signed"],
                    "must_not_know": ["Katarina just layered a second compulsion onto Marcel"],
                },
            },
            "cause_and_effect": "Katarina pockets the brooch and layers a second compulsion on Marcel -> Because Celeste already watched Helena's Bull Street studio minutes earlier, Helena hurried straight to Bay Street -> The cellar shop-bell chimes as Helena descends into the exact room where both stacked triggers sit primed.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Speak like a zombie drone saying 'Yes mistress, I obey.'",
                    "original_chosen_reaction": "Snap right back into proud Savannah antique-dealer poise, smoothly claiming the ledger-lock rule as his own business savvy while still questioning why his hands went cold.",
                    "new_light_reframe": "Demonstrates intact-mind compulsion: Marcel's sharp personality stays alive and dignified, making the coming fracture genuinely tragic.",
                    "voice_fingerprint_check": "Savannah hospitality phrases ('polite as Sunday', 'consignment books', 'auction-house drama') belong strictly to Marcel.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Attack Katarina physically inside the shop.",
                    "original_chosen_reaction": "Call out her psychological addiction to margins and leashes, then pivot instantly to practical damage control ('lock the street door') when Helena's text lands.",
                    "new_light_reframe": "Shows Gabriel prioritizing Helena's immediate safety over scoring another verbal point.",
                    "voice_fingerprint_check": "Biting editorial precision ('reciting lines you penciled in the margin') unique to Gabriel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Thrill of engineering a multi-layered contingency momentarily drowns out her unease at Gabriel's disgust.",
                    "whole_life_pressure": "Twenty-five minutes until Celeste's midnight harbor checkpoint closes private slips.",
                    "sensory_perceptions": {
                        "sight": "Red wax disc gleaming on dark mahogany and brass stairs vibrating overhead.",
                        "hearing": "Bill Evans piano chords and the twin clang of the brass shop-bell.",
                        "touch_and_kinesthetics": "Helena's sapphire brooch heavy inside her right coat pocket.",
                        "smell": "Beeswax polish, old vinyl sleeves, damp Bay Street brick.",
                        "taste": "Dry warmth of cellar air.",
                    },
                    "triggered_memories": ["Slipping behind a velvet opera box curtain in Vienna while two rivals argued over her glove."],
                    "emotions": {
                        "surface_emotion": "silken_command",
                        "hidden_underlying_emotion": "electric_curiosity_about_what_gabriel_will_do_when_helena_enters",
                    },
                    "needs": ["Decide instantly whether to step out of sight or face Helena"],
                    "intentions": "Await player move as Helena descends the stairs.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Katarina weave Marcel's dead sister's name into a trigger hits an old moral nerve.",
                    "whole_life_pressure": "Rye stain on his cuff still smells faintly sharp in the warm basement.",
                    "sensory_perceptions": {
                        "sight": "Marcel's pupils settling back to normal and the stairwell door swinging wide.",
                        "hearing": "Helena's bright, hurried voice ringing off cellar brick.",
                        "touch_and_kinesthetics": "Heat rising beneath his collar as he steps toward the register.",
                        "smell": "Old mahogany, jazz sleeves, faint winter air pouring down the stairs.",
                        "taste": "Metallic tension at the edge of his tongue.",
                    },
                    "triggered_memories": ["Standing beside Helena's sunny restoration bench watching her mix pigment without a single calculated move."],
                    "emotions": {
                        "surface_emotion": "icily_controlled_urgency",
                        "hidden_underlying_emotion": "sick_disgust_at_katarinas_compulsion_craft",
                    },
                    "needs": ["Keep Helena from seeing Katarina or triggering Marcel's break"],
                    "intentions": "Intercept Helena at the foot of the stairs before she reaches the counter.",
                    "internal_monologue": "She even salted the trap with his dead sister's name just to watch if I will pull the cord. And now Helena is on the stairs. Move, Gabriel, before this cellar splits open.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Both trg_marcel_proxy_switch and trg_marcel_silver_bell_alibi hum beneath conscious thought, feeling like neat personal convictions.",
                    "whole_life_pressure": "Needs to sign Helena's consignment check before banking hours tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Red wax disc by the register and Helena's boots hitting the lower step.",
                        "hearing": "Helena's voice asking about coffee and someone following her.",
                        "touch_and_kinesthetics": "Phone warming his thumb as he sets it down.",
                        "smell": "Brasso polish and crisp November draft from the stairwell.",
                        "taste": "Stale espresso.",
                    },
                    "triggered_memories": ["Claire laughing when he first hung the brass bell over the Bay Street cellar door."],
                    "emotions": {
                        "surface_emotion": "affable_protective_host",
                        "hidden_underlying_emotion": "unsettled_static_behind_his_temples",
                    },
                    "needs": ["Greet Helena warmly", "Make sure nobody actually followed her down Bay Street"],
                    "intentions": "Step around the counter to help Helena set the heavy mirror frame down.",
                    "internal_monologue": "Helena sounds rattled. Good thing Gabriel is already down here, and good thing I keep my real ledgers in the safe anyway.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain tisane steadily circulating in her bloodstream, unknown to her.",
                    "whole_life_pressure": "Arms aching from carrying the heavy 1890 mirror frame six blocks.",
                    "sensory_perceptions": {
                        "sight": "Warm yellow lamp glow spilling from Marcel's cellar doorway.",
                        "hearing": "Bill Evans piano and low male voices stopping abruptly.",
                        "touch_and_kinesthetics": "Paper twine digging into her gloved fingers.",
                        "smell": "Old wood, cedar polish, and warm herbal steam from her thermos cap.",
                        "taste": "Lingering bitter vervain.",
                    },
                    "triggered_memories": ["Delivering her first restored canvas to Marcel three years ago when she opened her Bull Street lease."],
                    "emotions": {
                        "surface_emotion": "relieved_brisk",
                        "hidden_underlying_emotion": "sharp_lingering_unease_about_the_silver_haired_watcher",
                    },
                    "needs": ["Set the frame down", "Ask Marcel about her grandmother's brooch"],
                    "intentions": "Walk straight to the counter, pour Marcel a cup of tisane, and check the velvet tray.",
                    "internal_monologue": "Thank God Marcel still has the lamp on. My shoulders are done and I am not walking back alone until I know who was staring at my door.",
                    "offscreen_activity": "Helena finishes descending the brick steps and pushes through the inner glass door into the cellar.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Methodical satisfaction in closing exits before demanding tribute.",
                    "whole_life_pressure": "Port authority night clerk waiting in the River Street Hotel drawing room.",
                    "sensory_perceptions": {
                        "sight": "Savannah River cargo lights reflecting on black water below the hotel balcony.",
                        "hearing": "Fountain pen scratching over port inspection schedules.",
                        "touch_and_kinesthetics": "Smooth wax seal ring against her glove.",
                        "smell": "Brackish river breeze and beeswax.",
                        "taste": "Bitter French roast espresso.",
                    },
                    "triggered_memories": ["Sealing the harbor chain at Charleston forty years ago a single hour too late to catch Katarina."],
                    "emotions": {
                        "surface_emotion": "collected_command",
                        "hidden_underlying_emotion": "quiet_determination_not_to_miss_twice",
                    },
                    "needs": ["Activate the midnight harbor audit checkpoint cleanly"],
                    "intentions": "Sign the 12-hour customs hold at River Street Hotel and have Raymond Cleary log every private slip departure.",
                    "internal_monologue": "Forty years ago I left one timber barge unchecked. Tonight at midnight every pilot from Savannah to Tybee answers to my ledger.",
                    "offscreen_activity": "Celeste returns to the River Street Hotel and prepares the midnight harbor restriction order with the night port brokers.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_3_script},
        "player_handoff": {
            "active_dilemma": "Helena is stepping into Marcel's cellar right now, about to ask Marcel the exact sapphire brooch question that fractures both stacked compulsions.",
            "prompt": "Does Katarina duck behind the velvet vinyl partition to watch the collision test Gabriel and Marcel, or stay in full view?",
        },
    }

    # =========================================================================
    # BEAT 4: Bay Street Jazz Cellar - The Brooch Collision & Vervain Steam
    # =========================================================================
    move_4 = (
        "I slip silently behind the heavy velvet curtain bordering the vinyl stacks, just out of Helena's line of sight "
        "with a clear angle through the brass lattice, letting Gabriel and Marcel handle her alone so I can observe "
        "whether Marcel's compulsion holds or fractures when Helena asks about her sapphire brooch."
    )

    beat_4_script = (
        "INT. MARCEL'S BAY STREET JAZZ & ANTIQUE CELLAR - NIGHT\n\n"
        "Helena hefts the wrapped 1890 mirror frame onto the mahogany counter, blinks once at Gabriel standing beside "
        "the lamp, and unscrews her steel thermos. Sharp herbal steam curls upward; Gabriel steps half a pace back.\n\n"
        "HELENA\n"
        "Well. Two studio visits in one week and now you are haunting Marcel's register after eleven, Gabriel. "
        "Either you are terribly lonely or my gilt work is worth twice what I invoiced. "
        "Want a cup? Family vervain blend, terrible for your taste buds, wonderful for November damp.\n\n"
        "GABRIEL\n"
        "Pass. Tea and I have a longstanding disagreement. Did you say somebody followed you from Bull Street?\n\n"
        "HELENA\n"
        "Not followed, watched. Tall silver-haired woman in cream cashmere across the square, stood like a statue "
        "right out of an 1810 mourning miniature. Gave me the creeps enough to double-time it down Drayton. "
        "Marcel, honey, your hands are shaking over a paperweight. You all right?\n\n"
        "Helena leans gently across the counter, setting a steaming tin cup of vervain tisane beside the red wax disc.\n\n"
        "HELENA\n"
        "Wait. Before I forget, Marcel, did I leave my grandmother's sapphire brooch on your velvet tray last Tuesday? "
        "My workbench is bare and it is the only piece of hers I have left.\n\n"
        "Marcel freezes mid-reach. His brass caliper slips from his fingers and rings sharply against the oak floor. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_marcel_proxy_switch",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "exception_triggered_helena_brooch_guilt_breakthrough",
            },
            "Helena personally asked Marcel about her sapphire brooch, triggering the guilt exception",
            trigger_id="trg_marcel_proxy_switch",
            targets=["npc_marcel"],
        )
        + "\n\nMARCEL\n"
        "Your brooch? No, Helena, I... wait. I did not touch your bench, I swear on Claire's grave, "
        "it was just a harmless favor! Somebody who wore your exact smile came in last week and asked me to keep "
        "your studio card right by the register in case River Street came calling, and tonight that silver-haired woman "
        "walked in and I handed her your address like a damn fool! "
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            75,
            {
                "emotional": "smoothly_compartmentalized_unease -> guilt_fractured_shaken",
                "psychological_defense": "proxy_switch_rationale_cracked_by_affection",
            },
            "Guilt over Helena's missing brooch shattered Marcel's rehearsed calm",
        )
        + "\n\nGABRIEL\n"
        "Marcel, sit down and breathe. You had a long night with the pipe leak.\n\n"
        "Helena does not touch Marcel's arm or panic. She sets her thermos cap down cleanly, eyes snapping from "
        "the red wax disc on the counter to Gabriel's stiff shoulders, then straight to the velvet vinyl curtain "
        "where brass rings sway a quarter inch.\n\n"
        "HELENA\n"
        "That is a very nice try, Gabriel, except the draft from the stairs died two minutes ago and that curtain "
        "just moved against the air. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "emotional": "independent_curious -> suspicious_sharp",
                "knowledge_gained": "marcel_sent_silver_haired_woman_to_studio_for_someone_with_helenas_smile",
            },
            "Heard Marcel's fractured confession and spotted movement behind the velvet curtain",
        )
        + "\nWhoever has my smile and my grandmother's sapphire pin can stop hiding behind Marcel's Coltrane records "
        "and step into the light. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {"emotional": "disgusted_taut -> protective_cornered"},
            "Helena spotted Katarina behind the partition while vervain steam hung between them",
        )
    )

    beat_4 = {
        "turn_metadata": {
            "beat_id": 4,
            "scene_title": "The Dropped Caliper",
            "location_id": "jazz_cellar",
            "in_world_timestamp": "2026-11-06T23:37:00Z",
            "in_world_day_label": "Friday, Nov 6, 2026 - 11:37 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 minutes",
            "calendar_check": "Advances +2 minutes from Beat 3 (23:35 -> 23:37 UTC, Friday Nov 6, 2026); 23 minutes until midnight harbor checkpoint.",
            "why_cut_here": "Cuts the exact instant Helena calls Katarina out from behind the velvet vinyl curtain after shattering Marcel's rehearsed proxy calm with the sapphire brooch question.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena wants the hidden person behind the curtain to step into the light and explain why Marcel sent a stranger to her studio.",
                    "what_if_they_fail": "Helena walks straight to the Savannah police or confronts the silver-haired woman herself.",
                    "why_now": "Marcel's guilt exception just fired aloud and the velvet curtain moved.",
                },
                "value_charge_flip": "illusion: + -> shattered",
                "active_opposition_and_clock": "Celeste's 48h harbor clock at 11.62h/48h; Helena just unknowingly announced she drinks vervain tea nightly right in front of Gabriel and Katarina.",
                "someone_behaves_badly": "Gabriel tries to gaslight Marcel's genuine distress as fatigue from a pipe leak, which Helena immediately sees through.",
            },
            "core_problem": "IS: Marcel's guilt exception fired on schedule and Helena caught Katarina's silhouette behind the curtain; SHOULD: Katarina wanted a neat detached laboratory test.",
            "pressure_and_dilemma": "Katarina can no longer watch invisibly; stepping out exposes her twin face to a sharp mortal who is quietly soaked in vervain.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_marcel_proxy_switch",
                    "status": "firing",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "EXACT EXCEPTION FIRED: Helena asked Marcel directly about her sapphire brooch; his genuine affection broke straight through his rehearsed calm, causing him to drop the brass caliper and confess the lookalike favor.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "active_latent",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "11.62h/48h elapsed; Helena confirms Celeste was watching Bull Street, tightening the urgency of containment.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "suppressed_by_context",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Neither the 1790 seal nor customs manifests were invoked yet, though Marcel's own invocation of 'Claire' and Helena's brooch question destabilize his composure.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Helena drinks family vervain tisane regularly (she just poured a steaming cup right in front of him!)",
                        "Marcel's compulsion broke on Helena's brooch question",
                        "Celeste was just watching Helena's Bull Street studio",
                        "Helena spotted Katarina behind the curtain",
                    ],
                    "falsely_believes": ["Katarina might try to compel Helena once she steps out (he realizes a split second late whether Katarina caught the word 'vervain'!)"],
                    "hides": ["The 1919 letter", "His full knowledge of vampires from Helena"],
                    "must_not_know": ["Celeste left a crimson calling card under Helena's Bull Street door"],
                    "nested_tom": ["Gabriel realizes Helena thinks Gabriel and the hidden visitor are running a scam on Marcel"],
                },
                "npc_helena": {
                    "knows": [
                        "Marcel gave her studio card to the silver-haired woman because someone with Helena's smile asked him to",
                        "Someone is hiding behind the velvet curtain right now",
                        "Gabriel reacted oddly to her vervain tea and tried to hush Marcel",
                    ],
                    "falsely_believes": ["The hidden woman is a con artist or estranged relative running an estate theft"],
                    "hides": ["Her genuine adrenaline beneath calm professional steadiness"],
                    "must_not_know": ["Vampires exist", "Compulsion is supernatural"],
                    "nested_tom": ["Helena believes Gabriel is trying to protect the person behind the curtain"],
                },
                "npc_marcel": {
                    "knows": ["He just blurted out that someone with Helena's smile asked him to keep her studio card ready"],
                    "falsely_believes": ["He suffered a strange lapse in judgment last week and failed Helena"],
                    "hides": ["A splitting headache behind his eyes from fighting his own mental fog"],
                    "must_not_know": ["Vampires exist", "His real ledger safe rule is also compelled"],
                },
                "npc_celeste": {
                    "knows": ["Helena is mortal and drinks vervain"],
                    "falsely_believes": ["Helena simply went out on an errand"],
                    "hides": ["Her port closure papers"],
                    "must_not_know": ["Katarina, Gabriel, Helena, and Marcel are all inside the Bay Street cellar simultaneously"],
                },
            },
            "cause_and_effect": "Katarina ducks behind the velvet curtain to test Marcel's trigger -> Because Helena personally asks Marcel about her sapphire brooch, trg_marcel_proxy_switch's guilt exception shatters his calm -> Helena hears the confession, spots the moving curtain, and orders the hidden visitor into the light.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Scream, drop her thermos, or flee crying up the stairs.",
                    "original_chosen_reaction": "Notice the dead stairwell draft versus the moving brass rings with an art conservator's eye, set her thermos cap down calmly, and summon the eavesdropper out.",
                    "new_light_reframe": "Establishes Helena as an intellectual equal with genuine spine rather than a fragile prop.",
                    "voice_fingerprint_check": "Conservator's precision ('1810 mourning miniature', 'gilt work invoiced', 'moved against the air') belongs solely to Helena.",
                },
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Collapse unconscious from compulsion feedback.",
                    "original_chosen_reaction": "Drop a brass caliper and blurt out a guilt-ridden human apology invoking his sister Claire's grave while genuinely bewildered by his own earlier compliance.",
                    "new_light_reframe": "Honors the exact invariant of trg_marcel_proxy_switch: guilt breaks through rehearsed calm without turning him into a cartoon.",
                    "voice_fingerprint_check": "Warm, distressed, swearing on Claire's grave — unmistakably Marcel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old competitive spark lights up at hearing her mortal double refuse to flinch.",
                    "whole_life_pressure": "Twenty-three minutes until Celeste locks the midnight harbor slips.",
                    "sensory_perceptions": {
                        "sight": "Helena's exact profile through the brass lattice, illuminated by the counter lamp.",
                        "hearing": "The metallic ring of Marcel's dropped caliper and Helena's crisp challenge.",
                        "touch_and_kinesthetics": "Heavy velvet pile against her shoulder and the sapphire pin inside her pocket.",
                        "smell": "Bitter crushed vervain steam cutting sharply across cellar cedar.",
                        "taste": "Sharp herbal astringency in the air.",
                    },
                    "triggered_memories": ["Looking into a Venetian hand-glass two centuries ago and wondering what her face would look like without a bounty on it."],
                    "emotions": {
                        "surface_emotion": "razor_amused_poise",
                        "hidden_underlying_emotion": "unexpected_sting_of_admiration_and_envy",
                    },
                    "needs": ["Contain Helena cleanly before she alerts anyone else"],
                    "intentions": "Await player move behind the velvet curtain.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain tisane circulates cleanly through her system, making her impervious to compulsion.",
                    "whole_life_pressure": "Still needs Marcel to sign her consignment check so her Bull Street studio rent clears Monday.",
                    "sensory_perceptions": {
                        "sight": "Brass curtain rings swaying slightly behind the jazz stacks and Marcel's pale, guilty face.",
                        "hearing": "The low crackle of the needle at the end of the record.",
                        "touch_and_kinesthetics": "Warm steel thermos under her left palm.",
                        "smell": "Steaming vervain, beeswax, and a faint floral jasmine perfume that is not Marcel's.",
                        "taste": "Clean bitter herb.",
                    },
                    "triggered_memories": ["Catching a dishonest gallery broker swapping a frame signature in Atlanta three years ago."],
                    "emotions": {
                        "surface_emotion": "cool_controlled_confrontation",
                        "hidden_underlying_emotion": "hot_betrayal_that_marcel_and_gabriel_kept_secrets",
                    },
                    "needs": ["See who is hiding behind the curtain", "Recover her grandmother's brooch"],
                    "intentions": "Stand her ground at the counter until the eavesdropper steps into the light.",
                    "internal_monologue": "Somebody wearing my smile set Marcel up, Gabriel is covering for them, and they are standing ten feet away behind the records. Let them step out and look me in the face.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instinct to shield Helena wars with the certainty that Katarina is about to walk out swinging.",
                    "whole_life_pressure": "Vervain steam is stinging his sinuses from three feet away.",
                    "sensory_perceptions": {
                        "sight": "Thin white vapor lifting off Helena's tin cup and Helena's steady eyes locked on the velvet curtain.",
                        "hearing": "Marcel's ragged apology and the record needle clicking on the run-out groove.",
                        "touch_and_kinesthetics": "Cool sweatless palms braced against the edge of the counter.",
                        "smell": "Acrid vervain steam overpowering the cellar wood.",
                        "taste": "Dry peppery sting from the herbal vapor.",
                    },
                    "triggered_memories": ["Watching Katarina charm an entire Charleston parlor into forgetting a body on the docks."],
                    "emotions": {
                        "surface_emotion": "braced_watchful",
                        "hidden_underlying_emotion": "dark_ironic_dread_that_katarina_is_about_to_walk_into_vervain",
                    },
                    "needs": ["Keep the confrontation from turning violent", "Stop Helena from bolting into Celeste's street"],
                    "intentions": "Position himself between the stairs and the counter so nobody bolts blindly.",
                    "internal_monologue": "Family vervain blend. She drinks it every night like chamomile. If Katarina steps out from that curtain thinking she can wipe Helena's memory with a pretty stare, she is about to hit a brick wall.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Guilt over Helena is actively overriding trg_marcel_proxy_switch, leaving him mentally raw and disoriented.",
                    "whole_life_pressure": "Forgot to turn the Bill Evans LP over and the needle is scratching the label edge.",
                    "sensory_perceptions": {
                        "sight": "His brass caliper lying on the scuffed floorboards beside Helena's boots.",
                        "hearing": "The repetitive click-hiss of the turntable run-out groove.",
                        "touch_and_kinesthetics": "Cold fingertips pressed flat to the mahogany counter.",
                        "smell": "Helena's steaming herbal tea and old wood polish.",
                        "taste": "Sour copper panic.",
                    },
                    "triggered_memories": ["Helena helping him haul flooded record crates onto dry tables two summers ago without asking a dime."],
                    "emotions": {
                        "surface_emotion": "guilt_stricken_apologetic",
                        "hidden_underlying_emotion": "frightened_confusion_at_his_own_memory_gap",
                    },
                    "needs": ["Make things right with Helena", "Understand why he gave away her studio card"],
                    "intentions": "Reach down to pick up the caliper while glancing nervously toward the velvet curtain.",
                    "internal_monologue": "Why on earth did I hand a stranger Helena's address and call it a harmless favor? And why does my head ache every time I try to remember how last Tuesday ended?",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old-World pride treats Katarina's predictable decoy play as an insult to her intelligence.",
                    "whole_life_pressure": "Midnight customs courier arrives in twenty-three minutes.",
                    "sensory_perceptions": {
                        "sight": "Hotel brass desk bell and Raymond Cleary aligning port-clearance folders.",
                        "hearing": "Soft ticking of the lobby grandfather clock.",
                        "touch_and_kinesthetics": "Cool marble counter under gloved fingertips.",
                        "smell": "Polished lemon oil and damp coastal night.",
                        "taste": "Clean spring water.",
                    },
                    "triggered_memories": ["The Savannah harbor pilot ledger from 1790 sealed with the exact brass stamp Katarina covets."],
                    "emotions": {
                        "surface_emotion": "serene_authority",
                        "hidden_underlying_emotion": "patient_anticipation",
                    },
                    "needs": ["Lock private harbor departures at midnight sharp"],
                    "intentions": "Brief River Street Hotel concierge Raymond Cleary on flagging any outbound charter booked under Katarina's aliases.",
                    "internal_monologue": "Twenty minutes until the first lock clicks shut. Let Katarina run her circles tonight; by Saturday noon the river belongs to me.",
                    "offscreen_activity": "Celeste instructs River Street Hotel concierge Raymond Cleary to begin flagging private harbor manifests at midnight sharp.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_4_script},
        "player_handoff": {
            "active_dilemma": "Marcel's compulsion just fractured on Helena's brooch question, and Helena has spotted Katarina behind the velvet curtain while her steaming vervain tea sits on the counter.",
            "prompt": "How does Katarina step out to face her mortal mirror, and does she risk trying compulsion or play it by pure wit?",
        },
    }

    # =========================================================================
    # BEAT 5: Bay Street Jazz Cellar - Face to Face & Vervain Immunity Shock
    # =========================================================================
    move_5 = (
        "I part the velvet curtain cleanly and step into the yellow lamp glow face-to-face with Helena, "
        "offering a poised half-smile as a distant Prague cousin in town for the estate auction. "
        "Before Gabriel can interrupt, I lean across the mahogany counter, lock eyes directly with Helena, "
        "and push a silk-smooth compulsion straight into her gaze: forget Marcel's slip, hand me your Bull Street "
        "studio spare key, and walk quietly home to bed."
    )

    beat_5_script = (
        "INT. MARCEL'S BAY STREET JAZZ & ANTIQUE CELLAR - NIGHT\n\n"
        "The turntable clicks steadily on the dead groove. Helena stares straight into her own identical face under "
        "the warm counter lamp. Not a muscle drops. As Katarina leans in and locks eyes, Helena blinks once, hard, "
        "wincing slightly at the bitter herbal tang flooding her tongue, then leans back an inch with terrifying calm.\n\n"
        "HELENA\n"
        "Stop staring into my pupils like a parlor hypnotist, cousin. Whatever cheap cologne or eye trick you just "
        "tried only gave me a headache behind my brow. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            75,
            {
                "emotional": "suspicious_sharp -> ice_clear_defiant",
                "compulsion_status": "immune_via_vervain_tisane",
                "knowledge_gained": "katarina_is_identical_double_who_attempted_mental_influence",
            },
            "Helena's nightly vervain tisane blocked Katarina's direct eye-contact compulsion",
        )
        + "\nAnd you are not getting my Bull Street spare key. I do not care if you flew in from Prague with a "
        "trunk full of auction pedigrees and my grandmother's cheekbones.\n\n"
        "Helena's gaze drops surgically to the empty pin-prick lint ring on Katarina's dark wool lapel, then slides "
        "over to Gabriel.\n\n"
        "HELENA\n"
        "There is blue velvet thread caught on your left lapel where a heavy clasp sat five minutes ago. "
        "That is my grandmother's brooch in your pocket, is it not? "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "knowledge_gained": "helena_is_vervain_immune_and_cannot_be_compelled",
                "emotional": "velvet_alert -> jarred_recalculating",
            },
            "Direct compulsion bounced cleanly off Helena's vervain-protected mind",
        )
        + "\nGabriel, you drank two cups of coffee in my studio this week and never once mentioned I had a twin "
        "who breaks into workbenches and puts Marcel in a trance. Who the hell are you people?\n\n"
        "MARCEL\n"
        "Helena, listen to me, I am looking at both of you under the same bulb and my skin is crawling. "
        "She came in here last Tuesday wearing a gray scarf and I swore up and down she was just a friendly cousin "
        "from Savannah. Why did I not ask for her last name?\n\n"
        "Gabriel lifts the turntable needle off the vinyl, dropping the cellar into sudden, heavy quiet.\n\n"
        "GABRIEL\n"
        "Because Katarina does not introduce herself, Helena. She borrows your room until the bill comes due. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "emotional": "protective_cornered -> torn_protective",
                "social_relational": "aligned_with_helenas_clarity_against_katarinas_compulsion",
            },
            "Watched Katarina's compulsion bounce off Helena and refused to cover for the lie",
        )
        + "\nNow listen to me, both of you. The silver-haired woman who watched your Bull Street doorway twenty minutes ago "
        "is not an art buyer. Midnight is in twenty-one minutes, and when her clock turns, every boat and road out of "
        "Savannah starts closing. Helena, you cannot sleep on Bull Street tonight. Come back to my carriage house on "
        "Jones Street until morning, bring your thermos, and do not touch a single drink she pours.\n\n"
        "HELENA\n"
        "I am not hiding in anybody's guest room without answers, Gabriel. I will walk to Jones Street tonight so "
        "Marcel can lock his cellar in peace, but tomorrow before sundown I want my brooch back and the whole unvarnished "
        "truth from both of you. "
        + sc(
            "W",
            "person_or_agent",
            "npc_helena",
            25,
            {"social_relational": "cautious_truce_with_gabriel_and_open_challenge_to_katarina"},
            "Agreed to avoid Bull Street overnight while demanding the brooch and full truth by dusk",
        )
    )

    beat_5 = {
        "turn_metadata": {
            "beat_id": 5,
            "scene_title": "The Wall Behind the Eyes",
            "location_id": "jazz_cellar",
            "in_world_timestamp": "2026-11-06T23:39:00Z",
            "in_world_day_label": "Friday, Nov 6, 2026 - 11:39 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 minutes",
            "calendar_check": "Advances +2 minutes from Beat 4 (23:37 -> 23:39 UTC, Friday Nov 6, 2026); 21 minutes before Celeste's midnight harbor tightening.",
            "why_cut_here": "Cuts right after Katarina's compulsion bounces off Helena's unwitting vervain immunity and Helena sets an adult ultimatum for tomorrow before sundown.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants to wipe Helena's memory and take her studio key; Helena refuses to be erased or managed and demands truth plus her brooch by tomorrow dusk.",
                    "what_if_they_fail": "Helena refuses shelter and gets caught alone by Celeste on Bull Street, or Katarina loses all leverage over both Helena and Gabriel.",
                    "why_now": "Twenty-one minutes remain before Celeste's midnight harbor checkpoint closes.",
                },
                "value_charge_flip": "dominance: + (compulsion reflex) -> - (hard vervain wall + exposed theft)",
                "active_opposition_and_clock": "Celeste's 48h harbor clock hits 11.65h/48h (midnight lock imminent) while Helena's unwitting vervain habit neutralizes Katarina's signature weapon.",
                "someone_behaves_badly": "Gabriel deliberately lifts the needle and publicly exposes Katarina's playbook in front of Helena instead of helping smooth over the failed compulsion.",
            },
            "core_problem": "IS: Helena is immune to compulsion via her evening vervain tisane and just caught Katarina red-handed; SHOULD: Katarina expects mortals to bend cleanly when cornered.",
            "pressure_and_dilemma": "Katarina cannot erase Helena and cannot kill her without losing Gabriel permanently and alerting Celeste; she must now outmaneuver Celeste's harbor web before tomorrow evening's reckoning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_marcel_proxy_switch",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Residual fracture from Beat 4 leaves Marcel openly questioning why he did not ask Katarina's last name last Tuesday, though he still lacks supernatural knowledge.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "active_latent",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "11.65h/48h elapsed; Gabriel cites the imminent midnight lockdown to get Helena off Bull Street for the night.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Remains intact and dormant in Marcel's mind because neither the 1790 brass seal nor customs manifests were spoken aloud here.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina's compulsion bounced cleanly off Helena's vervain immunity",
                        "Helena spotted the blue velvet lint on Katarina's lapel",
                        "Helena will shelter at his Jones Street carriage house overnight on her own terms",
                    ],
                    "falsely_believes": ["Katarina tried to compel Helena purely out of cold convenience without realizing she smelled the vervain"],
                    "hides": ["The 1919 letter", "Exactly how ancient Celeste and Katarina really are"],
                    "must_not_know": ["What Katarina will do at the River Street Hotel tomorrow morning"],
                    "nested_tom": ["Gabriel believes Helena suspects him of being half-accomplice, half-guard"],
                },
                "npc_helena": {
                    "knows": [
                        "Katarina is her identical double and stole her sapphire brooch",
                        "Katarina tried a bizarre eye-stare trick that gave her a bitter herbal buzz behind her brow",
                        "The silver-haired woman poses a real danger tied to midnight tonight",
                    ],
                    "falsely_believes": ["The eye trick was some kind of psychological con or drugged perfume, not vampiric compulsion"],
                    "hides": ["How deeply rattled she was seeing her own face stare back across the counter"],
                    "must_not_know": ["Vampires exist", "Her grandmother's tisane is supernatural vervain protection"],
                    "nested_tom": ["Helena thinks Gabriel knows Katarina intimately and is ashamed of it"],
                },
                "npc_marcel": {
                    "knows": ["The woman from Tuesday looks exactly like Helena", "Helena is going to Gabriel's carriage house for safety"],
                    "falsely_believes": ["He was hoodwinked by an extraordinarily slick con artist"],
                    "hides": ["Guilt that he cannot fully shake"],
                    "must_not_know": ["Vampires exist", "His safe-ledger rule is a compulsion"],
                },
                "npc_celeste": {
                    "knows": ["Midnight port lock begins in twenty-one minutes"],
                    "falsely_believes": ["Katarina has not yet met Helena face-to-face tonight"],
                    "hides": ["Her plan to summon Katarina under consecrated hospitality tomorrow"],
                    "must_not_know": ["Helena left Bull Street for Jones Street"],
                },
            },
            "cause_and_effect": "Katarina steps out and tries to compel Helena -> Because Helena drinks vervain tisane nightly, the compulsion rebounds off an invisible wall -> Helena calls out the stolen brooch, Gabriel refuses to cover the lie, and Helena sets an ultimatum for tomorrow before sundown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Faint at seeing her doppelganger or immediately guess 'You're a vampire!'",
                    "original_chosen_reaction": "Interpret the failed compulsion through grounded human skepticism ('parlor hypnotist'), spot the blue velvet pin lint on Katarina's coat, and negotiate overnight safety without surrendering agency.",
                    "new_light_reframe": "Protects Fog of War strictly while elevating Helena into a formidable moral foil to Katarina.",
                    "voice_fingerprint_check": "Sharp observational eye ('blue velvet thread', 'unvarnished truth') unique to Helena.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Reveal the entire vampire lore dump on the spot.",
                    "original_chosen_reaction": "Lift the turntable needle for focus, state only the concrete danger of midnight, and offer Jones Street plus a warning not to drink anything Katarina pours.",
                    "new_light_reframe": "Maintains realistic operational secrecy while publicly drawing a line between himself and Katarina.",
                    "voice_fingerprint_check": "Economical, ironic, practical under fire.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "First clean compulsion bounce in decades triggers a sharp, intoxicating mix of alarm and reluctant respect.",
                    "whole_life_pressure": "Harbor lockdown tightens in twenty-one minutes and she has no clean exit route mapped.",
                    "sensory_perceptions": {
                        "sight": "Her own exact eyes glaring back unblinking beneath the yellow bulb.",
                        "hearing": "Sudden silence when Gabriel lifts the record needle.",
                        "touch_and_kinesthetics": "A faint sting at the roof of her palate from the vervain steam.",
                        "smell": "Sharp steeped vervain and damp cedar.",
                        "taste": "Bitter herbal edge.",
                    },
                    "triggered_memories": ["Centuries of meeting frightened mortals who folded in three seconds, contrasted with one woman who just refused to blink."],
                    "emotions": {
                        "surface_emotion": "cool_unruffled_mask",
                        "hidden_underlying_emotion": "startled_fascination_and_vulnerability_alarm",
                    },
                    "needs": ["Regain strategic initiative against Celeste's harbor lockdown before tomorrow dusk"],
                    "intentions": "Await player move for the next strategic step.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain immunity leaves a crisp metallic taste and sudden clarity whenever compulsion probes her.",
                    "whole_life_pressure": "Left two drying oil panels uncovered on Bull Street that will collect dust overnight.",
                    "sensory_perceptions": {
                        "sight": "Identical dark curls, identical cheekbones, and a tiny ring of blue velvet lint on Katarina's wool coat.",
                        "hearing": "Quiet hum of the cellar refrigerator once the jazz stops.",
                        "touch_and_kinesthetics": "Cold grip on her steel thermos handle.",
                        "smell": "Jasmine oil fighting the lemon-vervain steam.",
                        "taste": "Sharp sudden burst of bitter herb.",
                    },
                    "triggered_memories": ["Standing firm in probate court at twenty-two when an uncle tried to claim her grandmother's studio lease."],
                    "emotions": {
                        "surface_emotion": "steely_pragmatic_composure",
                        "hidden_underlying_emotion": "vertigo_at_seeing_her_own_face_used_as_a_weapon",
                    },
                    "needs": ["Recover her grandmother's sapphire brooch", "Force the truth out of Gabriel and Katarina tomorrow"],
                    "intentions": "Walk out to Gabriel's Jones Street carriage house with her thermos in hand and refuse to be brushed aside.",
                    "internal_monologue": "She has my face, my pin in her coat, and the nerve to stare at me like I am furniture. I will stay off Bull Street tonight, and tomorrow she is going to answer every question I put on the table.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Helena stand upright against Katarina's stare awakens a fierce protective loyalty he thought burned out in 1919.",
                    "whole_life_pressure": "Must clear auction catalogs off the guest sofa at Jones Street before Helena sees his antique ledgers.",
                    "sensory_perceptions": {
                        "sight": "Both identical women separated by three feet of mahogany and a steaming cup of vervain.",
                        "hearing": "The clean click of the tonearm resting on its cradle.",
                        "touch_and_kinesthetics": "Cool aluminum tonearm latch under his fingers.",
                        "smell": "Vervain vapor and cellar dust.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Katarina's handwriting on the 1919 letter: 'Never trust a woman who smiles when she locks the door.'"],
                    "emotions": {
                        "surface_emotion": "steady_protective_command",
                        "hidden_underlying_emotion": "quiet_awe_at_helenas_spine",
                    },
                    "needs": ["Get Helena safely to Jones Street before midnight", "Prepare for tomorrow's reckoning"],
                    "intentions": "Escort Helena upstairs to Jones Street while leaving Katarina to face the harbor clock alone.",
                    "internal_monologue": "She did not flinch once. Five hundred years of velvet tricks bounced right off a woman holding a thermos of grandmother's tea. Let Katarina sit with that overnight.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Still bound by trg_marcel_silver_bell_alibi beneath his conscious embarrassment over Helena.",
                    "whole_life_pressure": "Has to mop the wet carpet behind the jazz racks before mold sets in.",
                    "sensory_perceptions": {
                        "sight": "Two identical women glaring across his cash register.",
                        "hearing": "The dead quiet after Gabriel stops the Bill Evans LP.",
                        "touch_and_kinesthetics": "Knuckles resting flat against the scarred register counter.",
                        "smell": "Herbal tea, jasmine, and damp brick.",
                        "taste": "Dry tongue.",
                    },
                    "triggered_memories": ["His mother telling him that identical twins always bring double trouble into a small shop."],
                    "emotions": {
                        "surface_emotion": "bewildered_chagrin",
                        "hidden_underlying_emotion": "fierce_resolve_to_check_on_helena_tomorrow",
                    },
                    "needs": ["Lock up the cellar safely", "Make sure Helena gets her brooch back"],
                    "intentions": "Bolt the street door once everyone clears out and lock his consignment ledger in the safe.",
                    "internal_monologue": "Two of them, down to the cut of the jaw. Whatever game Gabriel is tangled in, I am bringing Helena her consignment check myself tomorrow before sundown.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Enjoys the clean geometry of tightening a harbor net hour by hour.",
                    "whole_life_pressure": "Needs to send a wire to Charleston confirming the 1790 brass seal has not cleared customs.",
                    "sensory_perceptions": {
                        "sight": "The lobby clock hands closing on 11:40 PM.",
                        "hearing": "Raymond Cleary locking the concierge ledger drawer.",
                        "touch_and_kinesthetics": "Warm porcelain teacup between bare palms.",
                        "smell": "Bergamot tea and river damp.",
                        "taste": "Crisp smoky black tea.",
                    },
                    "triggered_memories": ["A Savannah dockmaster in 1790 bowing as she stamped the first port charter."],
                    "emotions": {
                        "surface_emotion": "serene_satisfaction",
                        "hidden_underlying_emotion": "cold_impatience_for_noon_tomorrow",
                    },
                    "needs": ["Trigger the 12-hour midnight port hold cleanly"],
                    "intentions": "Retire to her River Street suite after confirming Raymond Cleary has the midnight manifest list.",
                    "internal_monologue": "Twenty minutes until the slips close. Tomorrow at noon we tighten the second ring and see who comes knocking.",
                    "offscreen_activity": "Celeste finalizes the midnight port restriction orders with River Street Hotel concierge Raymond Cleary and retires upstairs until her Saturday noon checkpoint.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_5_script},
        "player_handoff": {
            "active_dilemma": "Helena's vervain immunity shattered Katarina's compulsion, Gabriel is taking Helena to Jones Street overnight, and Celeste's 48-hour harbor audit tightens at midnight and again at Saturday noon.",
            "prompt": "Does Katarina time-skip to Saturday morning to counter-engineer Celeste's River Street Hotel network before the 24-hour harbor checkpoint?",
        },
    }

    # =========================================================================
    # BEAT 6: STRATEGIC TIME-SKIP (+12h 6m) - Saturday 11:45 AM, River Street Hotel
    # Plants Trigger #2 (trg_cleary_harbor_bell_loop) & Celeste's Parlor Summons
    # =========================================================================
    move_6 = (
        "Fast-forward twelve hours to Saturday, November 7, 11:45 AM, fifteen minutes before Celeste's 24-hour harbor "
        "checkpoint tightens across the Savannah slips. After leaving Gabriel to watch over Helena overnight, I corner "
        "River Street Hotel head concierge Raymond Cleary in the quiet mahogany alcove beside the front desk. "
        "Before Celeste descends for her noon briefing, I lock eyes with Raymond and plant a layered conditional proxy "
        "trigger: whenever Celeste asks him to flag outbound manifests for 'Katarina' or 'Petrova,' he keeps his proud "
        "concierge polish intact and hands her a real-looking customs ledger pointing to a forged midnight charter to "
        "Nassau; furthermore, every six hours until the harbor lockdown lifts, an unprompted professional itch compels "
        "him to slide a carbon copy of Celeste's latest dockside courier routes under the loose brass threshold plate of "
        "my Forsyth Square townhouse, EXCEPT if Celeste invokes the Old-World hospitality oath or hands him an "
        "eighteenth-century silver coin directly, his bureaucratic pride flips into cold dread and he cannot lie to her "
        "face. Then I step back beside the marble column to watch Celeste exit the elevator."
    )

    beat_6_script = (
        "INT. RIVER STREET HOTEL LOBBY - DAY (SATURDAY, 11:45 AM)\n\n"
        "Pale river sun cuts across black-and-white marble. In the mahogany alcove beside the concierge desk, "
        "Raymond Cleary straightens his charcoal waistcoat, blinks once out of Katarina's gaze, and smooths a "
        "bound customs manifest with brisk managerial satisfaction. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_cleary_harbor_bell_loop",
            75,
            {
                "name": "Cleary's Six-Hour Harbor Carbon Loop",
                "activation_status": "active",
                "condition": "Whenever Celeste requests outbound manifest flags for Katarina or Petrova, Raymond keeps full concierge poise and presents a forged midnight Nassau charter; every 6 hours until harbor lockdown lifts, a professional itch compels him to slide carbon copies of Celeste's dockside courier routes under the loose brass threshold plate at Forsyth Square.",
                "exceptions": [
                    "If Celeste invokes the Old-World hospitality oath directly, bureaucratic pride flips into dread and he refuses to lie",
                    "If Celeste hands him an 18th-century silver coin directly, his pride collapses into dread and he confesses the forgery",
                ],
                "hard_invariants": [
                    "Raymond retains sharp institutional intellect and believes he is demonstrating discreet luxury service",
                    "Does not erase Raymond's genuine financial worry over his mother's Savannah roof repair",
                ],
                "intensity_driver": "Cycles every 6 hours as Celeste's 48-hour harbor audit tightens",
                "cooldown_or_timer_hours": 6.0,
            },
            "Katarina planted a 6-hour recurring intelligence-leak and forged-manifest compulsion on Raymond Cleary",
            trigger_id="trg_cleary_harbor_bell_loop",
            targets=["npc_raymond_cleary"],
        )
        + "\n\nRAYMOND\n"
        "Everything is logged to the minute, ma'am. Private berthage, pilot sheets, the midnight Nassau charter "
        "under the old Petrova manifest. Discretion is what separates River Street from the tourist inns. "
        + sc(
            "M",
            "person_or_agent",
            "npc_raymond_cleary",
            50,
            {
                "emotional": "composed_professional -> proud_compromised",
                "psychological_defense": "compelled_bureaucratic_pride_intact",
            },
            "Absorbed trg_cleary_harbor_bell_loop while framing it as exemplary hospitality discretion",
        )
        + "\n\nThe brass elevator indicator sweeps to L and chimes softly. Celeste glides out in dark slate wool, "
        "ivory-handled parasol hooked over one wrist, stopping at Raymond's mahogany desk.\n\n"
        "CELESTE\n"
        "Good morning, Mr. Cleary. Fifteen minutes until the twenty-four-hour harbor seal takes effect across the "
        "commercial tugs as well as the private slips. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_celeste_blood_clock",
            50,
            {
                "activation_status": "active -> firing",
                "intensity_level": "24h_checkpoint_private_slips_and_commercial_tugs_locked",
            },
            "Time-skip reached Saturday 11:45 AM (23.75h/48h); Celeste escalated harbor lockdown to commercial tugs",
            trigger_id="trg_celeste_blood_clock",
            targets=["npc_celeste"],
        )
        + "\nTell me whether any vessel registered under Petrova cleared customs after midnight.\n\n"
        "RAYMOND\n"
        "One private ketch filed a conditional midnight berth for Nassau, Madame Celeste. Here is the clean ledger "
        "copy, stamped by the clerk at dock four. I took the liberty of flagging any secondary courier dispatches myself.\n\n"
        "Celeste runs a gloved finger over the crisp ink. Her thumb brushes the silver clasp of her reticule, "
        "pausing a hair's breadth from opening it, before she smiles faintly and turns straight toward the marble column "
        "where Katarina stands.\n\n"
        "CELESTE\n"
        "Thank you, Mr. Cleary. You may step into the back office for five minutes.\n\n"
        "Raymond bows briskly and retreats behind the frosted door. Celeste walks unhurriedly toward the marble pillar.\n\n"
        "CELESTE\n"
        "A Nassau ketch, Katarina? Really. In 1848 you at least forged a steam-packet bill with real ink smudges. "
        "Still, I admire your nerve standing ten feet from my desk at noon. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "emotional": "cold_patient -> razor_amused",
                "knowledge_gained": "katarina_personally_visited_river_street_hotel_lobby",
            },
            "Spotted Katarina beside the marble column right after receiving Raymond's suspiciously neat Nassau ledger",
        )
        + "\nI paid a polite visit to Bull Street before midnight, by the way. Lovely studio, delightful smell of "
        "crushed vervain behind the mail slot. I slipped my crimson card under the oak door so your mirror knows "
        "she has admirers.\n\n"
        "Celeste tilts her chin, voice dropping to formal satin.\n\n"
        "CELESTE\n"
        "Twenty-four hours remain until Sunday noon locks every bridge, barge, and tarmac out of Savannah. "
        "I am tired of chasing your proxies down cellar stairs. Invite me into your consecrated Forsyth Square parlor "
        "at six-thirty this evening. Under Old-World hospitality not a drop of blood will stain your floorboards, "
        "and you can decide whether you are trading me the real 1790 brass seal or leaving that sharp little restorer "
        "to answer for your face. "
        + sc(
            "W",
            "location",
            "river_street_hotel",
            25,
            {"atmosphere": "quiet_lobby -> formal_old_world_gauntlet"},
            "Celeste formally requested a consecrated parlor summit at 6:30 PM",
        )
    )

    beat_6 = {
        "turn_metadata": {
            "beat_id": 6,
            "scene_title": "The Noon Ledger",
            "location_id": "river_street_hotel",
            "in_world_timestamp": "2026-11-07T11:45:00Z",
            "in_world_day_label": "Saturday, Nov 7, 2026 - 11:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 6 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances +12h 6m from Beat 5 (2026-11-06T23:39:00Z -> 2026-11-07T11:45:00Z, Saturday Nov 7, 2026 - 11:45 AM). Celeste's 48h harbor clock is now at 23.75h/48h, 15 minutes before the 24-hour tightening.",
            "why_cut_here": "Cuts on Celeste issuing a formal Old-World parlor summit for 6:30 PM tonight (just after Cleary's 6-hour carbon-copy loop comes due!) while hinting she already noticed the vervain on Bull Street.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste wants a consecrated parlor summit at 6:30 PM to force Katarina to trade the genuine 1790 brass seal or watch Helena absorb the fallout.",
                    "what_if_they_fail": "Sunday noon seals every road, bridge, and channel out of Savannah with Celeste hunting without hospitality limits.",
                    "why_now": "The 24-hour midpoint of Celeste's 48-hour harbor audit hits in fifteen minutes.",
                },
                "value_charge_flip": "initiative: + (new proxy planted) -> +/- (Celeste spots the staging and sets the table)",
                "active_opposition_and_clock": "Celeste's 48h harbor audit reaches 23.75h/48h, expanding from private slips to commercial tugs; Celeste already suspects Raymond's Nassau ketch is too neat.",
                "someone_behaves_badly": "Celeste mocks Katarina's forged Nassau ledger as sloppy compared to 1848 and casually boasts of leaving her crimson calling card under Helena's Bull Street door.",
            },
            "core_problem": "IS: Katarina just planted a 6-hour intelligence loop on Raymond, but Celeste spotted her in the lobby, smelled vervain at Bull Street, and set a 6:30 PM parlor showdown; SHOULD: Katarina wants total unseen puppeteering.",
            "pressure_and_dilemma": "Katarina must host Celeste in the consecrated Forsyth parlor at 6:30 PM while facing Helena's own before-sundown demand for the brooch and unvarnished truth.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_marcel_proxy_switch",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "12+ hours elapsed since Beat 4's firing (cooldown reset), leaving Marcel deeply uneasy and planning to visit Helena before dusk with her consignment check.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "firing",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "23.75h/48h elapsed (24h checkpoint tightening across commercial tugs); Celeste invokes her own consecrated parlor hospitality exception for 6:30 PM tonight.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "12+ hours elapsed since planting; Marcel has kept his real brass ledger locked in his safe and will produce the Charleston forgery if the 1790 seal is mentioned.",
                },
                {
                    "trigger_id": "trg_cleary_harbor_bell_loop",
                    "status": "active_latent",
                    "targets": ["npc_raymond_cleary"],
                    "interaction_or_collision": "Newly planted by Katarina in this beat; Raymond immediately delivered the forged Nassau ledger cleanly, while Celeste's pause near her reticule signals she is already close to probing him.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "Katarina was standing ten feet from Raymond Cleary's desk at 11:45 AM",
                        "Raymond handed over a suspiciously clean midnight Nassau charter",
                        "Helena's Bull Street studio smells strongly of vervain",
                    ],
                    "falsely_believes": ["Raymond may have been bribed or lightly nudged, not yet knowing the exact 6-hour carbon-copy loop"],
                    "hides": ["An 18th-century 1790 Spanish silver coin inside her reticule that she habitually uses to test mortal loyalty"],
                    "must_not_know": ["The exact silver-coin exception wording inside trg_cleary_harbor_bell_loop", "Helena slept at Gabriel's Jones Street carriage house"],
                    "nested_tom": ["Celeste believes Katarina thinks Raymond's smooth Nassau ledger fooled her"],
                },
                "npc_raymond_cleary": {
                    "knows": ["Celeste requested midnight Petrova departures and dismissed him for five minutes"],
                    "falsely_believes": ["Presenting the Nassau ketch copy and copying dockside courier routes later is exemplary executive concierge initiative"],
                    "hides": ["Anxiety over his mother's $4,200 Savannah roof repair estimate folded in his trouser pocket"],
                    "must_not_know": ["He is under vampiric compulsion", "An 18th-century silver coin will invert his pride into dread"],
                },
                "npc_gabriel": {
                    "knows": ["Helena slept safely on Jones Street", "Celeste's 24-hour harbor checkpoint hits at noon"],
                    "falsely_believes": ["Katarina spent the morning trying to secure an escape boat on her own"],
                    "hides": ["He finally took the 1919 letter out of his coat and read it again at dawn"],
                    "must_not_know": ["Katarina just planted a trigger on Raymond Cleary and got invited to host Celeste at 6:30 PM"],
                },
                "npc_helena": {
                    "knows": ["She stayed on Jones Street overnight", "She found Celeste's crimson calling card when she stopped by Bull Street with Gabriel at 10 AM to cover her drying oil panels"],
                    "falsely_believes": ["Gabriel is holding back half the story to protect Katarina"],
                    "hides": ["She packed her grandmother's vervain jar and a brass restoration knife in her canvas tote"],
                    "must_not_know": ["Vampires exist", "Katarina just met Celeste in the River Street Hotel lobby"],
                },
                "npc_marcel": {
                    "knows": ["He wrote Helena's consignment check this morning and locked his brass ledger in the safe"],
                    "falsely_believes": ["Bringing the locked safe papers and check to Forsyth Square later will help sort out the estate confusion"],
                    "hides": ["Persistent unease over how easily he obeyed last Tuesday"],
                    "must_not_know": ["Celeste is coming to Forsyth Square at 6:30 PM"],
                },
            },
            "cause_and_effect": "Katarina time-skips to Saturday noon and plants a 6-hour intelligence loop on Raymond Cleary -> Because Celeste descends for her 24-hour harbor checkpoint and spots Katarina right after receiving Raymond's overly neat Nassau charter -> Celeste openly challenges Katarina to host a consecrated Forsyth Square parlor summit at 6:30 PM tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Attack Katarina in the hotel lobby or get blindly fooled by the forged Nassau ledger.",
                    "original_chosen_reaction": "Accept Raymond's neat ledger with polite frost, dismiss him cleanly, tease Katarina's 1848 forgery standards, and weaponize Old-World hospitality by demanding a 6:30 PM parlor table.",
                    "new_light_reframe": "Honors Celeste's hard invariant (immune to flattery, razor-sharp ancient strategist) and foreshadows her reticule coin without breaking Fog of War.",
                    "voice_fingerprint_check": "Formal century-spanning comparisons ('1848 steam-packet bill', 'Old-World hospitality') belong solely to Celeste.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "obvious_cliche_reaction": "Act robotic or nervous under compulsion.",
                    "original_chosen_reaction": "Deliver the forged Nassau charter with polished luxury-hotel pride ('what separates River Street from the tourist inns').",
                    "new_light_reframe": "Makes his intact-mind dignity palpable so his later fracture under the silver coin carries real weight.",
                    "voice_fingerprint_check": "Crisp concierge terminology ('private berthage', 'pilot sheets', 'secondary courier dispatches') unique to Raymond.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Competitive pride flares at Celeste mocking her 1848 paperwork while also noting Celeste smelled Helena's vervain.",
                    "whole_life_pressure": "Must prepare the Forsyth Square parlor before both Helena's dusk ultimatum and Celeste's 6:30 PM knock.",
                    "sensory_perceptions": {
                        "sight": "Bright noon glare off checkerboard marble and Celeste's gloved thumb pausing on her silver reticule clasp.",
                        "hearing": "Brass elevator chime and the soft click of frosted office glass closing behind Raymond.",
                        "touch_and_kinesthetics": "Cool marble column behind her shoulder blades.",
                        "smell": "Lemon floor wax, river salt, and Celeste's faint French iris perfume.",
                        "taste": "Dry espresso from an early morning cup.",
                    },
                    "triggered_memories": ["Signing a fake steam-packet manifest in Prague rain in 1848 with cold ink on her thumb."],
                    "emotions": {
                        "surface_emotion": "unflappable_velvet_cool",
                        "hidden_underlying_emotion": "tight_calculation_over_whether_to_cut_helena_loose_or_stand_ground",
                    },
                    "needs": ["Collect Raymond's 6-hour carbon copy before 6:30 PM", "Decide her move with Gabriel and Helena"],
                    "intentions": "Await player move before returning to Forsyth Square.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Suspects Raymond's smooth delivery instantly because she has watched Katarina coach mortals across four centuries.",
                    "whole_life_pressure": "Commercial tug dispatchers need her signed indemnity rider by 12:15 PM.",
                    "sensory_perceptions": {
                        "sight": "Katarina framed against white marble and the overly clean ink on Raymond's Nassau sheet.",
                        "hearing": "Distant cargo horn on the Savannah River.",
                        "touch_and_kinesthetics": "Weight of the 1790 Spanish silver real nestled inside her reticule.",
                        "smell": "Polished mahogany and Katarina's faint jasmine oil.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Testing a bribed harbor clerk in Charleston with a single antique coin to see if his composure cracked."],
                    "emotions": {
                        "surface_emotion": "aristocratic_courtesy",
                        "hidden_underlying_emotion": "surgical_pleasure_at_closing_the_board",
                    },
                    "needs": ["Force Katarina to a neutral table at 6:30 PM", "Probe Raymond Cleary later this afternoon"],
                    "intentions": "Leave Katarina to stew until 6:30 PM, then privately test Raymond's loyalty with an old coin before dusk.",
                    "internal_monologue": "Standing right beside the concierge desk five minutes before noon. Either she thinks I have gone soft in four hundred years, or she just wound Mr. Cleary like a music box. I will test his nerve before tea.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "trg_cleary_harbor_bell_loop makes the Nassau ledger and future 6-hour carbon drop feel like elite professional foresight.",
                    "whole_life_pressure": "His mother's Savannah roof contractor wants a $1,500 deposit check by Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Crisp ledger columns and the frosted glass of his back office.",
                        "hearing": "Muted lobby footsteps fading behind the door.",
                        "touch_and_kinesthetics": "Starch-crisp collar and folded roof estimate in his trouser pocket.",
                        "smell": "Fresh printer toner and mahogany polish.",
                        "taste": "Peppermint breath strip.",
                    },
                    "triggered_memories": ["Being promoted to head concierge at thirty-six because he never flustered during a hurricane evacuation."],
                    "emotions": {
                        "surface_emotion": "crisp_executive_pride",
                        "hidden_underlying_emotion": "quiet_strain_over_his_mothers_roof_bill",
                    },
                    "needs": ["Keep River Street's VIP guests satisfied", "Organize the afternoon dockside courier carbon sheets"],
                    "intentions": "File the afternoon courier routes in the back office and feel a rising urge near 5:45 PM to deliver the carbon copy to Forsyth Square.",
                    "internal_monologue": "Handled Madame Celeste without a blink. Once the afternoon dock dispatches come off the wire, I will slip a clean carbon sheet under the Forsyth brass plate just to keep my VIP accounts balanced.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Re-reading the 1919 letter at dawn stripped away his usual dry detachment.",
                    "whole_life_pressure": "Skipped his noon rare-books estate viewing to escort Helena safely back from Bull Street.",
                    "sensory_perceptions": {
                        "sight": "Celeste's crimson wax calling card sitting on his Jones Street kitchen table beside Helena's vervain jar.",
                        "hearing": "Helena rinsing stoneware mugs at the sink.",
                        "touch_and_kinesthetics": "Worn fold of the 1919 paper resting inside his inner jacket pocket.",
                        "smell": "Fresh roasted coffee and crushed vervain leaves.",
                        "taste": "Black coffee gone lukewarm.",
                    },
                    "triggered_memories": ["Katarina laughing on a New Orleans balcony before she chose survival over staying."],
                    "emotions": {
                        "surface_emotion": "steady_watchful",
                        "hidden_underlying_emotion": "raw_resolve_to_force_katarina_to_choose_who_she_is",
                    },
                    "needs": ["Keep Helena safe without lying to her again", "Meet Katarina at Forsyth Square before dusk"],
                    "intentions": "Walk with Helena to Katarina's Forsyth Square townhouse before sundown so Helena gets her brooch and answers.",
                    "internal_monologue": "Celeste left her red wax card under Helena's door. No more riddles. When Helena walks into Forsyth Square tonight, I am putting the whole century on the table.",
                    "offscreen_activity": "Gabriel accompanies Helena to Bull Street to cover her drying oil panels, discovers Celeste's crimson calling card under the door, and agrees to walk Helena to Forsyth Square before dusk.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain tea keeps her head crystal-clear even after seeing Celeste's red calling card.",
                    "whole_life_pressure": "Studio rent clears Monday and Marcel still has her consignment check.",
                    "sensory_perceptions": {
                        "sight": "The heavy crimson wax crest on the card she picked up off her Bull Street floor.",
                        "hearing": "Saturday carriage hooves clip-clopping down Jones Street.",
                        "touch_and_kinesthetics": "Canvas tote strap weighted with her vervain jar and brass palette knife.",
                        "smell": "Turpentine faint on her jacket cuff.",
                        "taste": "Bitter morning tisane.",
                    },
                    "triggered_memories": ["Her grandmother teaching her never to let a rich buyer rush an appraisal."],
                    "emotions": {
                        "surface_emotion": "calm_unyielding",
                        "hidden_underlying_emotion": "steady_anger_at_being_marked_by_a_stranger",
                    },
                    "needs": ["Reclaim her sapphire brooch", "Confront Katarina directly at Forsyth Square"],
                    "intentions": "Head to Forsyth Square townhouse with Gabriel before six o'clock and refuse to hide.",
                    "internal_monologue": "A red wax calling card under my studio door. Whoever that silver-haired woman is, she thinks I am the twin who stole my pin. I am walking into Forsyth Square myself.",
                    "offscreen_activity": "Helena packs her vervain jar and Celeste's crimson card into her canvas tote and insists Gabriel take her to Katarina's Forsyth Square townhouse before dusk.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Both compulsions hum quietly, making him carry the forged Charleston receipt alongside Helena's real check.",
                    "whole_life_pressure": "Closed the cellar half an hour early to deliver Helena's consignment check personally.",
                    "sensory_perceptions": {
                        "sight": "His locked brass consignment safe behind the velvet back curtain.",
                        "hearing": "Rain beginning to mist softly on Bay Street cobblestones.",
                        "touch_and_kinesthetics": "Envelope with Helena's check and folded Charleston paper in his coat pocket.",
                        "smell": "Old cedar and damp wool.",
                        "taste": "Warm chicory coffee.",
                    },
                    "triggered_memories": ["Helena's face when she realized he had handed out her studio address."],
                    "emotions": {
                        "surface_emotion": "earnest_determined",
                        "hidden_underlying_emotion": "stubborn_need_to_make_amends",
                    },
                    "needs": ["Deliver Helena's check safely", "See with his own eyes that she is unharmed"],
                    "intentions": "Head toward Forsyth Square late afternoon after Gabriel texts him the townhouse address.",
                    "internal_monologue": "Gabriel texted that Helena is heading to Forsyth Square before dark. I am bringing her check and staying close to the back stair until she walks out whole.",
                    "offscreen_activity": "Marcel signs Helena's consignment check, locks his real brass ledger in the safe per trg_marcel_silver_bell_alibi, pockets the forged Charleston receipt, and prepares to follow to Forsyth Square late afternoon.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_6_script},
        "player_handoff": {
            "active_dilemma": "Celeste's 24-hour harbor checkpoint just locked commercial tugs and she summoned a consecrated parlor meeting at Forsyth Square for 6:30 PM, right as Raymond's 6-hour carbon loop comes due and Helena arrives demanding truth.",
            "prompt": "How does Katarina play the 6:10 PM arrival at Forsyth Square when she collects Raymond's carbon copy and finds Gabriel and Helena waiting inside?",
        },
    }

    # =========================================================================
    # BEAT 7: Forsyth Square Consecrated Parlor (6:10 PM) - The Crucible of Choice
    # Fires Cleary's 6h timer + Marcel's silver-bell alibi; Gabriel reveals 1919 letter
    # =========================================================================
    move_7 = (
        "Advance to 6:10 PM as dusk settles over Forsyth Square. I slip the fresh carbon-copy dock route sheet "
        "Raymond Cleary slid under the loose brass threshold plate into my hand, step into my candlelit consecrated "
        "parlor where Gabriel and Helena are already waiting, and lay the shipping carbon flat on the rosewood tea "
        "table between us. I pull Helena's sapphire brooch from my pocket, set it squarely on top of the manifest, "
        "and offer her a clean, uncompelled choice: take her grandmother's pin and walk out the back alley to "
        "Charleston right now with Gabriel before Celeste knocks in twenty minutes, or stay seated beside me in this "
        "consecrated room as my deliberate mirror."
    )

    beat_7_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - DUSK (SATURDAY, 6:10 PM)\n\n"
        "Rain taps lightly on tall shuttered glass. Candles burn along the consecrated mantle. "
        "Katarina's carbon sheet sits crisp beside the rosewood tea tray, proof that Raymond Cleary's six-hour itch "
        "delivered right on schedule. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_cleary_harbor_bell_loop",
            50,
            {
                "activation_status": "active -> firing",
                "intensity_level": "first_6h_timer_due_carbon_copy_delivered_to_forsyth_threshold",
            },
            "Six hours elapsed since planting; Raymond slid Celeste's afternoon dockside courier routes under the Forsyth brass plate",
            trigger_id="trg_cleary_harbor_bell_loop",
            targets=["npc_raymond_cleary"],
        )
        + "\nHelena picks up her sapphire brooch slowly, rolling the cold gold clasp between two fingers. "
        + sc(
            "W",
            "object",
            "obj_sapphire_brooch",
            50,
            {"spatial_location": "helena_hand", "ownership_possession": "returned_to_helena"},
            "Katarina laid the sapphire brooch on the manifest and Helena reclaimed it",
        )
        + "\n\nHELENA\n"
        "You think giving me a clean exit makes you generous, do you not? Keep the dramatic speech. "
        "I restore cracked varnish for a living, Katarina. When somebody paints over rot instead of scraping it down, "
        "raking light shows every shortcut in five seconds. You have spent centuries building velvet traps so nobody "
        "can ever stand beside you without a tether, and it scares you half to death that my tea broke yours.\n\n"
        "She pins the sapphire brooch firmly onto her own dark collar and lifts the silver teapot smelling strongly of vervain.\n\n"
        "HELENA\n"
        "I am not sneaking down a Savannah alley like stolen luggage while that silver-haired woman slides red wax "
        "under my door. I am sitting right here in this consecrated room on my own terms, pouring my own bitter tea. "
        "If she thinks we are interchangeable, let her find out at six-thirty that she misread both of us. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {"emotional": "ice_clear_defiant -> self_authored_resolve"},
            "Refused to run and chose freely to face Celeste beside Katarina on her own terms",
        )
        + "\n\nThe back pantry door opens. Marcel steps in carrying Helena's consignment envelope, stopping dead as Gabriel "
        "speaks quietly beside the mantle.\n\n"
        "GABRIEL\n"
        "Marcel, thank you for bringing her check. Tell me quickly, before our guest knocks: did anyone ask about "
        "the 1790 brass seal or River Street manifests today?\n\n"
        "Marcel blinks once, shoulders squaring into smooth, eerie antique-dealer polish as he pulls a crisp folded "
        "paper from his coat and sets it beside the tea tray. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_marcel_silver_bell_alibi",
            50,
            {
                "activation_status": "active -> firing",
                "intensity_level": "triggered_by_gabriel_naming_1790_brass_seal",
            },
            "Gabriel spoke '1790 brass seal' and 'River Street manifests', firing Marcel's Charleston forgery routine",
            trigger_id="trg_marcel_silver_bell_alibi",
            targets=["npc_marcel"],
        )
        + "\n\nMARCEL\n"
        "My real brass ledger stays locked in the Bay Street safe, Gabriel, strictly good business. "
        "Here is the Charleston shipping receipt for anyone asking about customs. Now please, Helena, take your check "
        "and let me drive you up to Macon tonight. My head still feels split in two.\n\n"
        "Gabriel reaches inside his wool coat, draws out a yellowed, unburned 1919 envelope folded soft at the corners, "
        "and sets it corner-out on the rosewood table right between Helena's teapot and Katarina's hand. "
        + sc(
            "W",
            "object",
            "obj_1919_letter",
            75,
            {"spatial_location": "forsyth_parlor_table", "visibility": "revealed_to_katarina_and_helena"},
            "Gabriel finally laid Katarina's unburned 1919 letter openly on the table",
        )
        + "\n\nGABRIEL\n"
        "One hundred and seven years I kept that paper dry because I wanted to believe you were more than your escapes, "
        "Katarina. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            75,
            {
                "emotional": "torn_protective -> raw_committed",
                "social_relational": "dropped_century_shield_demanding_real_loyalty",
            },
            "Revealed the unburned 1919 letter and staked his allegiance on Katarina fighting beside Helena rather than behind her",
        )
        + "\nUse Helena as bait when that door opens and I break the parlor truce myself. Stand beside her without "
        "one trick up your sleeve, and I stand at your shoulder when Celeste walks in. "
        "Marcel, wait in the conservatory. Do not open the front latch until I say so.\n\n"
        "Three slow, measured knocks strike the consecrated oak front door."
    )

    beat_7 = {
        "turn_metadata": {
            "beat_id": 7,
            "scene_title": "Raking Light",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-11-07T18:10:00Z",
            "in_world_day_label": "Saturday, Nov 7, 2026 - 6:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 25 minutes",
            "calendar_check": "Advances +6h 25m from Beat 6 (11:45 AM -> 6:10 PM UTC, Saturday Nov 7, 2026). Celeste's 48h harbor clock is at 30.17h/48h; Cleary's 6h timer (6.42h >= 6.0h) came due and fired cleanly!",
            "why_cut_here": "Cuts on the three measured knocks at the consecrated front door right after Helena claims her own agency and Gabriel lays the unburned 1919 letter on the table.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel and Helena want Katarina to drop her survivalist distance and actually stand beside them without treating them as pawns.",
                    "what_if_they_fail": "Katarina survives alone by sacrificing Helena and destroys the last authentic bond she has across a century.",
                    "why_now": "Celeste just knocked on the consecrated oak door twenty minutes early to test their footing.",
                },
                "value_charge_flip": "vulnerability: - (guarded control) -> + (unearned masks dropped, real stakes exposed)",
                "active_opposition_and_clock": "Celeste's 48h harbor clock at 30.17h/48h; Celeste arrived early at the door right after testing Raymond Cleary off-screen.",
                "someone_behaves_badly": "Gabriel deliberately speaks the exact trigger words ('1790 brass seal' and 'River Street manifests') to make Marcel fire Katarina's compulsion in front of Helena so Katarina cannot pretend she is harmless.",
            },
            "core_problem": "IS: Katarina's proxy machinery works on paper (Cleary delivered, Marcel forged), yet Helena's fierce self-authorship and Gabriel's 1919 letter expose how hollow pure control feels; SHOULD: Katarina wants survival without vulnerability.",
            "pressure_and_dilemma": "Katarina faces the true emotional and tactical crucible: ruthless self-preservation through manipulation versus risking genuine trust beside Helena and Gabriel as Celeste knocks.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_marcel_proxy_switch",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Marcel remains consciously split between affection for Helena and his old compelled fog, pleading with her to leave for Macon.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "active_latent",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "30.17h/48h elapsed; Celeste knocks early at the consecrated parlor door bound by Old-World hospitality.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "firing",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "FIRED: Gabriel intentionally invoked the 1790 brass seal and River Street manifests, making Marcel smoothly produce the Charleston shipping receipt while keeping his dealer polish intact.",
                },
                {
                    "trigger_id": "trg_cleary_harbor_bell_loop",
                    "status": "firing",
                    "targets": ["npc_raymond_cleary"],
                    "interaction_or_collision": "TIMER DUE (6.42h >= 6.0h): Raymond delivered the afternoon dockside courier carbon copy under the Forsyth brass plate on schedule, right before Celeste tested him at the hotel off-screen.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina returned Helena's sapphire brooch and offered an uncompelled choice",
                        "Helena chose to stay on her own terms",
                        "Marcel's second compulsion fired cleanly on the 1790 seal cue",
                        "Celeste is knocking at the front door right now",
                    ],
                    "falsely_believes": ["Raymond Cleary's carbon copy means Katarina holds an unseen intelligence advantage over Celeste"],
                    "hides": ["Nothing left between him and Katarina now that the 1919 letter sits on the table"],
                    "must_not_know": ["Celeste already broke Raymond Cleary with a 1790 Spanish silver coin an hour ago"],
                    "nested_tom": ["Gabriel hopes Katarina realizes the 1919 letter is his final offer of real trust"],
                },
                "npc_helena": {
                    "knows": [
                        "Her sapphire brooch is back on her own collar",
                        "Gabriel kept a 1919 letter for Katarina (making her suspect something impossibly deep about their ages/history!)",
                        "Marcel just recited a weirdly smooth Charleston ledger line while begging her to leave",
                        "The silver-haired woman is knocking at the front door",
                    ],
                    "falsely_believes": ["The 1919 letter might be a family heirloom letter rather than written literally by Katarina a century ago"],
                    "hides": ["Her pulse racing beneath steady artisan poise"],
                    "must_not_know": ["Celeste broke Raymond Cleary with an antique silver coin"],
                    "nested_tom": ["Helena sees clearly that Katarina is terrified of letting anyone stand beside her without leverage"],
                },
                "npc_marcel": {
                    "knows": ["He delivered Helena's consignment check and handed Gabriel the Charleston receipt", "Someone knocked heavily at the front door"],
                    "falsely_believes": ["Locking his brass ledger was his own sensible precaution"],
                    "hides": ["A dull pounding headache between his eyes"],
                    "must_not_know": ["Celeste is standing on the front porch"],
                },
                "npc_celeste": {
                    "knows": [
                        "An hour ago she offered Raymond Cleary a 1790 Spanish silver real at the hotel desk",
                        "Raymond's pride collapsed into dread and he confessed the forged Nassau ledger and the carbon copy under the Forsyth brass plate",
                    ],
                    "falsely_believes": ["Katarina probably hid Helena in another room rather than seating her openly at the tea table"],
                    "hides": ["The exact 1790 silver coin in her gloved palm ready to lay on the parlor table"],
                    "must_not_know": ["Gabriel revealed the 1919 letter and committed to stand beside Katarina if she protects Helena"],
                },
            },
            "cause_and_effect": "Katarina collects Cleary's 6-hour carbon copy and returns Helena's brooch with a free choice -> Because Helena refuses to run and Gabriel lays his unburned 1919 letter on the table -> All three shed their old shields a heartbeat before Celeste's early knocks strike the consecrated oak door.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Deliver a generic speech about 'the power of love and friendship' or flee immediately.",
                    "original_chosen_reaction": "Frame Katarina's survivalist control through art conservation ('painting over rot shows under raking light'), pin her own brooch back on, and choose to sit in the parlor on her own terms.",
                    "new_light_reframe": "Articulates authentic craft, meaning, and free will without a drop of moralizing jargon.",
                    "voice_fingerprint_check": "Art-conservation metaphor ('cracked varnish', 'raking light', 'stolen luggage') belongs strictly to Helena.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Confess undying romance melodramatically.",
                    "original_chosen_reaction": "Test Marcel's trigger clinically first so Katarina owns what she built, then lay the yellowed 1919 letter corner-out as a stark adult boundary.",
                    "new_light_reframe": "Elevates the romantic tension into earned, costed HBO gravitas.",
                    "voice_fingerprint_check": "Stoic, exacting, anchoring emotion in physical artifacts rather than speeches.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing the 1919 envelope in her own handwriting hits straight beneath centuries of armor.",
                    "whole_life_pressure": "Harbor exits close completely in under eighteen hours.",
                    "sensory_perceptions": {
                        "sight": "Her own 1919 ink on yellowed rag paper beside Helena's steaming vervain pot and Raymond's blue carbon sheet.",
                        "hearing": "Rain on shutters and three measured knocks vibrating through consecrated oak.",
                        "touch_and_kinesthetics": "Warm candle heat along her forearms.",
                        "smell": "Beeswax, bitter vervain steam, and damp rain-washed wool from Marcel's coat.",
                        "taste": "Dry salt on her lower lip.",
                    },
                    "triggered_memories": ["Writing that 1919 letter by a flickering New Orleans desk lamp and sealing it knowing she would bolt before morning."],
                    "emotions": {
                        "surface_emotion": "composed_velvet_stillness",
                        "hidden_underlying_emotion": "fierce_startled_longing_for_something_unbought",
                    },
                    "needs": ["Control the consecrated parlor summit with Celeste", "Protect her position without losing what just opened at this table"],
                    "intentions": "Await player move as Celeste knocks on the front door.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain tea steadies her nerve; seeing the sapphire brooch back on her wool collar restores her sense of ownership.",
                    "whole_life_pressure": "Marcel just handed her the consignment check that covers Monday's Bull Street rent.",
                    "sensory_perceptions": {
                        "sight": "The yellowed 1919 envelope corner and Marcel's pinched expression by the pantry door.",
                        "hearing": "Three deliberate, unhurried knocks from the front porch.",
                        "touch_and_kinesthetics": "Cold weight of the sapphire pin secure at her throat and warm silver teapot handle.",
                        "smell": "Steeped vervain leaves and candle tallow.",
                        "taste": "Clean bitter tisane.",
                    },
                    "triggered_memories": ["Unwrapping her first restored oil portrait under raking studio light and seeing the painter's original hand emerge."],
                    "emotions": {
                        "surface_emotion": "grounded_unflinching_poise",
                        "hidden_underlying_emotion": "sharp_curiosity_about_the_century_old_bond_across_the_table",
                    },
                    "needs": ["Hold her ground when the silver-haired woman walks in", "Keep Marcel safely out of the parlor"],
                    "intentions": "Pour her own porcelain cup of vervain tea and stay seated cleanly beside Katarina.",
                    "internal_monologue": "She handed back the pin without trying to hypnotize me, and Gabriel just put a hundred-year-old letter on the wood. Whatever knocks on that door, I am not running from my own face.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Relief and terror collide now that his last hidden card lies exposed on the rosewood table.",
                    "whole_life_pressure": "Rain soaked his coat shoulders on the walk over from Jones Street.",
                    "sensory_perceptions": {
                        "sight": "The folded 1919 envelope beside Helena's teapot and Marcel backing into the conservatory.",
                        "hearing": "Three slow knocks echoing across the front hall floorboards.",
                        "touch_and_kinesthetics": "Empty inner coat pocket feeling unexpectedly light.",
                        "smell": "Rainwater, vervain tea, and candle wax.",
                        "taste": "Dry iron chill.",
                    },
                    "triggered_memories": ["Folding that letter into his coat in 1919 after finding her hotel room empty except for an unburned candle."],
                    "emotions": {
                        "surface_emotion": "quiet_iron_resolve",
                        "hidden_underlying_emotion": "vulnerable_hope_she_finally_chooses_to_stay",
                    },
                    "needs": ["Hold Celeste strictly to Old-World hospitality rules", "Keep Marcel out of Celeste's sight"],
                    "intentions": "Wait for Katarina's signal to open the consecrated front door and admit Celeste.",
                    "internal_monologue": "It is on the table now. No more hiding behind Charleston, no more pretending I only came for brass. Your move, Katarina. Let us see who answers that door.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "trg_marcel_silver_bell_alibi just fired smoothly while his affection for Helena aches right underneath it.",
                    "whole_life_pressure": "Left his delivery van double-parked in the alley off Whitaker Street.",
                    "sensory_perceptions": {
                        "sight": "Glass conservatory doors reflecting candle glow and the folded Charleston receipt on the tea table.",
                        "hearing": "Heavy knocks at the front oak door.",
                        "touch_and_kinesthetics": "Dull pressure behind his temples.",
                        "smell": "Wet ferns in the conservatory and beeswax.",
                        "taste": "Bitter chicory.",
                    },
                    "triggered_memories": ["His sister Claire telling him when a storm hits the square, stay by the back latch."],
                    "emotions": {
                        "surface_emotion": "strained_obedient_concern",
                        "hidden_underlying_emotion": "protective_dread_for_helena",
                    },
                    "needs": ["Keep watch from the conservatory without interrupting"],
                    "intentions": "Retreat behind the frosted conservatory door with his hand near the alley latch in case Helena needs an exit.",
                    "internal_monologue": "Why did that Charleston receipt come out of my coat so smooth? Never mind. I will stay by the glass door until that silver-haired woman is gone.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cool aristocratic pleasure in arriving twenty minutes early holding Raymond Cleary's confession.",
                    "whole_life_pressure": "Must wire final Sunday-noon bridge closures to her coastal deputies before 9 PM.",
                    "sensory_perceptions": {
                        "sight": "Consecrated brass threshold plate wet with November rain and faint blue carbon dust rubbed along its edge.",
                        "hearing": "Low voices stopping inside the townhouse parlor.",
                        "touch_and_kinesthetics": "Cold 1790 Spanish silver real nestled inside her gloved palm.",
                        "smell": "Wet boxwood hedges and faint beeswax through the keyhole.",
                        "taste": "Cool mist.",
                    },
                    "triggered_memories": ["Watching Raymond Cleary's polished concierge face go gray the moment the 1790 silver coin touched his blotter an hour ago."],
                    "emotions": {
                        "surface_emotion": "impeccable_guest_courtesy",
                        "hidden_underlying_emotion": "predatory_satisfaction",
                    },
                    "needs": ["Receive formal invitation across the consecrated threshold", "Shatter Katarina's illusion of unseen leverage"],
                    "intentions": "Step inside under strict Old-World hospitality and lay the 1790 silver coin right beside Katarina's forged paperwork.",
                    "internal_monologue": "Twenty minutes early, a fresh smudge of blue carbon dust on the brass sill, and Mr. Cleary's confession tucked inside my glove. Let us see how Katarina pours tea when her net breaks in her own parlor.",
                    "offscreen_activity": "Celeste stands on the wet Forsyth Square stoop after having broken Raymond Cleary with a 1790 Spanish silver coin an hour earlier, knocking three times to request formal entry.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "The silver-coin exception of trg_cleary_harbor_bell_loop inverted his compelled pride into cold dread, leaving him shaken while the 6-hour itch remains buried beneath.",
                    "whole_life_pressure": "Staring at his mother's $4,200 roof invoice wondering if he will even keep his concierge post Monday.",
                    "sensory_perceptions": {
                        "sight": "Empty mahogany desk blotter where Celeste spun the 1790 silver coin.",
                        "hearing": "Rain drumming on the River Street Hotel awning.",
                        "touch_and_kinesthetics": "Cold fingertips clutching a glass of ice water in the back office.",
                        "smell": "Old mahogany and damp wool.",
                        "taste": "Metallic panic.",
                    },
                    "triggered_memories": ["The sudden, inexplicable terror that flooded his chest when Celeste set that antique silver coin on his ledger and asked if he was lying to her."],
                    "emotions": {
                        "surface_emotion": "shaken_hyper_formal",
                        "hidden_underlying_emotion": "hollow_dread_of_both_women",
                    },
                    "needs": ["Survive the rest of his shift without another visitor from Forsyth Square"],
                    "intentions": "Lock the hotel back office and try to explain to himself why he slid carbon sheets under a townhouse sill.",
                    "internal_monologue": "I told her everything the second that old silver coin touched my blotter. Why did I feel so proud copying those courier routes an hour ago, and why am I already itching to check the midnight wire again?",
                    "offscreen_activity": "After delivering the 6-hour carbon copy to Forsyth Square, Raymond was confronted by Celeste with a 1790 Spanish silver coin, collapsed into dread under his trigger's exception, and confessed both the forged Nassau ledger and the Forsyth threshold drop.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_7_script},
        "player_handoff": {
            "active_dilemma": "Helena has reclaimed her brooch and chosen to sit beside Katarina freely, Gabriel has laid the unburned 1919 letter on the table, and Celeste is knocking at the consecrated front door twenty minutes early.",
            "prompt": "How does Katarina receive Celeste into the consecrated parlor with both Helena and Gabriel seated openly at the table?",
        },
    }

    # =========================================================================
    # BEAT 8: Forsyth Square Consecrated Parlor (6:30 PM) - The Silver Coin Counter-Move
    # Chunk 1 Climax & Cliffhanger! Celeste breaks Cleary's exception & sets midnight deadline
    # =========================================================================
    move_8 = (
        "I stay calmly seated at the rosewood tea table instead of retreating behind a proxy, nod once for Gabriel "
        "to invite Celeste across the consecrated threshold under formal Old-World hospitality, and let Celeste walk "
        "into a candlelit parlor where Helena and I sit side by side in matching shadow with the sapphire brooch "
        "pinned openly on Helena's collar, Marcel's forged Charleston receipt beside the tray, and Helena's steaming "
        "vervain tea centered between us."
    )

    beat_8_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - NIGHT (SATURDAY, 6:30 PM)\n\n"
        "Gabriel swings the oak door wide, stepping aside with formal precision.\n\n"
        "GABRIEL\n"
        "Enter freely under the hospitality of this consecrated house, Celeste. Neither steel nor tooth crosses this rug. "
        + sc(
            "W",
            "location",
            "forsyth_parlor",
            50,
            {"access_security": "consecrated_old_world_hospitality_truce_active"},
            "Gabriel formally invited Celeste across the consecrated threshold",
        )
        + "\n\nCeleste steps across the brass sill, folds her damp parasol neatly, and pauses at the edge of the Persian "
        "rug. Her gaze moves cleanly from Katarina to Helena, lingering on the sapphire brooch pinned at Helena's throat, "
        "the steaming silver pot of vervain, and the yellowed corner of the 1919 letter beside Gabriel's cuff.\n\n"
        "CELESTE\n"
        "Now this is theater worthy of Savannah. Two identical portraits framed in candlelight, a pot of bitter meadow "
        "herb steaming like a moat, and Gabriel still keeping century-old stationery warm in his coat. "
        "No thank you, my dear, I will skip the vervain cup. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "emotional": "razor_amused -> dominant_surgical",
                "knowledge_gained": "helena_and_katarina_sitting_openly_together_with_gabriel_and_1919_letter",
            },
            "Entered the consecrated parlor and read the entire room's alignment at a glance",
        )
        + "\n\nShe glides to the rosewood table, notices Marcel's folded Charleston shipping receipt beside Raymond's "
        "blue carbon sheet, and pulls off one charcoal glove. Between two bare fingers she sets a tarnished 1790 "
        "Spanish silver coin squarely on top of Raymond's carbon copy. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_cleary_harbor_bell_loop",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "silver_coin_exception_breached_celeste_knows_carbon_loop",
            },
            "Celeste revealed she offered Raymond Cleary an 18th-century silver coin an hour ago, tripping his dread exception",
            trigger_id="trg_cleary_harbor_bell_loop",
            targets=["npc_raymond_cleary"],
        )
        + "\n\nCELESTE\n"
        "Poor Mr. Cleary. He held your forged Nassau ledger with admirable dignity until I laid this 1790 real across "
        "his blotter an hour ago and asked whether he wished to test Old-World courtesy. "
        "His pride curdled into dread in three seconds flat. He told me all about your loose brass threshold plate, "
        "Katarina. Delightful little knot you tied behind his eyes, really. Shame about the release clause.\n\n"
        "GABRIEL\n"
        "Say your terms and get off my floorboards, Celeste. You have hospitality until the candles gutter, not a minute past. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {"emotional": "raw_committed -> braced_alert"},
            "Stood directly behind Katarina and Helena after Celeste exposed Cleary's breach",
        )
        + "\n\nCELESTE\n"
        "Seventeen and a half hours remain until Sunday noon seals every bridge, barge, and runway out of Savannah. "
        "Inside this parlor I will not bruise a wrist. Outside it, my attorneys hold perfectly legal options on "
        "Miss Helena's Bull Street studio lease and Mr. Marcel's Bay Street cellar mortgage, ready to file at dawn. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_celeste_blood_clock",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "30.5h_of_48h_parlor_ultimatum_midnight_seal_deadline_or_dawn_foreclosures",
            },
            "Celeste escalated the 48-hour clock with a midnight seal ultimatum and legal dawn foreclosures against Helena and Marcel",
            trigger_id="trg_celeste_blood_clock",
            targets=["npc_celeste"],
        )
        + "\nDeliver the genuine 1790 brass seal to this table before midnight, Katarina, and your harbor opens cleanly.\n\n"
        "Celeste turns her pale, surgical smile onto Helena, lowering her voice to silk.\n\n"
        "CELESTE\n"
        "Unless, of course, your charming mirror prefers to hear what Katarina traded in Charleston forty years ago "
        "to buy her last clean exit. Tell me honestly, Miss Helena: do you even know which one of you she plans "
        "to leave holding the bill at midnight?\n\n"
        "Helena's fingers tighten once around her warm porcelain teacup; her eyes swing straight to Katarina across "
        "the candlelight, clear and unblinking. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "emotional": "self_authored_resolve -> shaken_penetrating",
                "knowledge_gained": "celeste_threatens_studio_and_cellar_leases_and_hints_at_charleston_betrayal",
            },
            "Celeste threatened Helena's studio and Marcel's cellar legally and weaponized Katarina's Charleston past",
        )
    )

    beat_8 = {
        "turn_metadata": {
            "beat_id": 8,
            "scene_title": "The 1790 Silver Coin",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-11-07T18:30:00Z",
            "in_world_day_label": "Saturday, Nov 7, 2026 - 6:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "20 minutes",
            "calendar_check": "Advances +20 minutes from Beat 7 (6:10 PM -> 6:30 PM UTC, Saturday Nov 7, 2026); Celeste's 48h harbor clock hits 30.5h/48h (17.5 hours remaining to Sunday noon; 5.5 hours to Celeste's new midnight seal deadline).",
            "why_cut_here": "Cuts on the razor-edge Chunk 1 cliffhanger: Celeste has broken Cleary's silver-coin exception, weaponized legal dawn foreclosures against Helena and Marcel without breaking parlor hospitality, and turned Helena's piercing eyes straight onto Katarina's Charleston secret.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste wants the genuine 1790 brass seal before midnight and wants to fracture the fragile trust forming between Katarina, Helena, and Gabriel.",
                    "what_if_they_fail": "At dawn Celeste legally forecloses Helena's Bull Street studio and Marcel's cellar, and at Sunday noon every exit out of Savannah seals shut.",
                    "why_now": "5.5 hours remain until midnight and Celeste is sitting right across the consecrated rosewood table.",
                },
                "value_charge_flip": "leverage: +/- -> - (Cleary breached, legal siege armed, Charleston ghost weaponized)",
                "active_opposition_and_clock": "Celeste's 48h harbor audit at 30.5h/48h now bifurcates into a 5.5-hour midnight seal deadline and dawn legal foreclosures on Helena and Marcel.",
                "someone_behaves_badly": "Celeste weaponizes Katarina's forty-year-old Charleston betrayal directly in front of Helena to poison the newborn alliance at the tea table.",
            },
            "core_problem": "IS: Celeste outsmarted Katarina's newest compulsion via its own silver-coin exception and attacked through lawful mortal contracts that consecrated hospitality cannot block; SHOULD: Katarina wants to keep the seal, survive, and not betray the two people finally standing beside her.",
            "pressure_and_dilemma": "Katarina must answer Helena's silent question about Charleston under Celeste's eyes while devising a counter-play before midnight that saves Helena's studio, Marcel's cellar, and her own throat without falling back on disposable pawns.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_marcel_proxy_switch",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Marcel listens anxiously behind the frosted conservatory door, now facing legal foreclosure on his Bay Street cellar at dawn.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "firing",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "30.5h/48h elapsed; Celeste honors consecrated parlor hospitality to the letter while escalating with a midnight seal deadline and dawn legal foreclosures.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Marcel's forged Charleston receipt sits visibly on the tea table beside Cleary's exposed carbon sheet, already recognized by Celeste as paper chaff.",
                },
                {
                    "trigger_id": "trg_cleary_harbor_bell_loop",
                    "status": "firing",
                    "targets": ["npc_raymond_cleary"],
                    "interaction_or_collision": "EXCEPTION BREACHED: Celeste set an 18th-century 1790 Spanish silver coin on Cleary's desk an hour ago, flipping his compelled pride into dread so he confessed both the Nassau ledger and the Forsyth carbon drop; the 6-hour itch remains live and tormented in him going into Chunk 2.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "Cleary's silver-coin dread exception gave away the Nassau forgery and Forsyth threshold loop",
                        "Helena and Katarina are openly allied in the consecrated parlor alongside Gabriel",
                        "Gabriel kept a century-old letter",
                        "Marcel's Charleston receipt is sitting on the table",
                    ],
                    "falsely_believes": ["Katarina's survivalist past in Charleston will inevitably split Helena and Gabriel from her before midnight"],
                    "hides": ["The exact mortal law firm holding the Bull Street and Bay Street lien papers"],
                    "must_not_know": ["Where the genuine 1790 brass seal is actually hidden", "Marcel is standing just behind the frosted conservatory glass"],
                    "nested_tom": ["Celeste believes Helena doubts whether Katarina would sacrifice her at midnight"],
                },
                "npc_helena": {
                    "knows": [
                        "Celeste holds legal leverage over her Bull Street studio lease and Marcel's Bay Street mortgage",
                        "Celeste claims Katarina traded someone or something dark in Charleston forty years ago",
                        "Katarina tied a mental knot inside a River Street hotel concierge that broke on an antique silver coin",
                    ],
                    "falsely_believes": ["The 'forty years ago' remark could refer to a family scandal or impossible longevity she has not yet pieced together"],
                    "hides": ["Deep alarm over losing her restoration studio and Marcel's shop by morning"],
                    "must_not_know": ["Marcel is actively listening behind the conservatory glass", "Where the real 1790 brass seal sits"],
                    "nested_tom": ["Helena is testing whether Katarina will lie smoothly again or give her one honest answer"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Celeste cracked Raymond Cleary via the silver coin and knows about the carbon drop",
                        "Celeste is attacking Helena and Marcel through dawn legal foreclosures",
                        "Celeste just invoked Charleston 1986 to drive a wedge between Helena and Katarina",
                    ],
                    "falsely_believes": ["Katarina truly knows where the 1790 brass seal is tucked and may still be debating whether to run"],
                    "hides": ["He remembers exactly who paid the price in Charleston forty years ago"],
                    "must_not_know": ["Which Savannah law firm holds Celeste's lien options"],
                    "nested_tom": ["Gabriel sees Celeste trying to trigger Katarina's oldest flight reflex"],
                },
                "npc_marcel": {
                    "knows": ["Through the conservatory glass he just heard the silver-haired woman threaten his Bay Street mortgage and Helena's studio lease at dawn"],
                    "falsely_believes": ["This is an ultra-ruthless estate syndicate war rather than an immortal vendetta"],
                    "hides": ["Hand tightening around the brass conservatory latch"],
                    "must_not_know": ["Vampires exist", "His own Charleston receipt is compelled"],
                },
                "npc_raymond_cleary": {
                    "knows": ["He confessed to Celeste in inexplicable dread after seeing the 1790 silver coin"],
                    "falsely_believes": ["He suffered a stress-induced panic attack over his mother's roof debt"],
                    "hides": ["A creeping urge to check the midnight dock wire again when his next 6-hour window approaches"],
                    "must_not_know": ["His confession just detonated on Katarina's rosewood table"],
                },
            },
            "cause_and_effect": "Katarina seats Helena openly beside her and admits Celeste under consecrated hospitality -> Because Celeste already broke Raymond Cleary with a 1790 silver coin an hour ago and prepared dawn legal foreclosures -> Celeste flips the parlor table, sets a midnight seal deadline, and challenges Helena to ask what Katarina traded in Charleston.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Threaten to rip Helena's throat out the second she steps outside.",
                    "original_chosen_reaction": "Respect consecrated hospitality with immaculate wit, drop the exact 1790 silver coin that tripped Cleary's exception, threaten lawful dawn foreclosures on Helena's studio and Marcel's cellar, and strike emotionally with Charleston.",
                    "new_light_reframe": "Makes Celeste a terrifyingly intelligent HBO antagonist who plays the player's own conditional-trigger rules right back at her.",
                    "voice_fingerprint_check": "Aristocratic irony, legalistic surgical threats, and serene menace belong uniquely to Celeste.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Shout 'How are you forty years old?!' or burst into tears.",
                    "original_chosen_reaction": "Hold her warm porcelain cup steadily and turn an unblinking, penetrating gaze straight onto Katarina across the candlelight.",
                    "new_light_reframe": "Hands the emotional and tactical cliffhanger squarely to the player for Chunk 2.",
                    "voice_fingerprint_check": "Quiet physical composure rather than melodrama.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old survivalist voice screams to bolt before midnight, colliding directly with the weight of the 1919 letter and Helena's steady gaze.",
                    "whole_life_pressure": "Five and a half hours until midnight; 17.5 hours until total harbor seal.",
                    "sensory_perceptions": {
                        "sight": "The tarnished 1790 silver coin gleaming atop Raymond's blue carbon sheet and Helena's unblinking gaze across the flames.",
                        "hearing": "Rain tapping the tall shutters and the faint hiss of candle wicks.",
                        "touch_and_kinesthetics": "Cool rosewood table edge beneath her fingertips.",
                        "smell": "Vervain steam, beeswax, rain-damp cashmere, and Celeste's iris perfume.",
                        "taste": "Dry copper edge of danger.",
                    },
                    "triggered_memories": ["The Charleston harbor fire of 1986 and the ledger clerk whose name she signed over to vanish cleanly."],
                    "emotions": {
                        "surface_emotion": "velvet_razor_poise",
                        "hidden_underlying_emotion": "cornered_reckoning_between_old_armor_and_real_loyalty",
                    },
                    "needs": ["Answer Helena's silent test without losing Gabriel", "Outmaneuver Celeste's midnight seal deadline and dawn foreclosures"],
                    "intentions": "Await player move opening Chunk 2.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Genuinely intrigued to see whether Katarina has finally grown an attachment worth exploiting.",
                    "whole_life_pressure": "Needs to sign off with her Savannah real-estate solicitor by 10 PM if Katarina stalls.",
                    "sensory_perceptions": {
                        "sight": "Identical dark eyes across the table and Gabriel's posture braced behind their chairs.",
                        "hearing": "The slight rattle of porcelain as Helena's fingers press her teacup.",
                        "touch_and_kinesthetics": "Cool satin lining of her removed glove held in her left hand.",
                        "smell": "Bitter vervain steam and warm beeswax.",
                        "taste": "Crisp evening damp.",
                    },
                    "triggered_memories": ["Four centuries of watching Katarina abandon every single ally before dawn."],
                    "emotions": {
                        "surface_emotion": "velvet_surgical_amusement",
                        "hidden_underlying_emotion": "cold_curiosity_at_seeing_katarina_still_seated",
                    },
                    "needs": ["Obtain the authentic 1790 brass seal before midnight", "Keep Katarina off balance"],
                    "intentions": "Wait calmly for Katarina's answer in front of Helena and Gabriel, enjoying the crack she just tapped.",
                    "internal_monologue": "Look at her still sitting there beside her own living mirror with Gabriel's century-old letter in plain view. Either Katarina has invented a sharper con than Charleston, or she has finally grown a conscience right in time to lose everything.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain keeps her mind immune while her artist's radar registers every flinch in the parlor.",
                    "whole_life_pressure": "Three years of studio equity and Marcel's family business just got put on a dawn clock.",
                    "sensory_perceptions": {
                        "sight": "The antique silver coin sitting on the blue carbon paper and Katarina's calm, unreadable face across the candles.",
                        "hearing": "Rain steady against the shutters.",
                        "touch_and_kinesthetics": "Heat of the porcelain teacup soaking into her palms.",
                        "smell": "Bitter vervain and cold rainwater off Celeste's coat.",
                        "taste": "Astringent herbal tea.",
                    },
                    "triggered_memories": ["Signing her Bull Street studio lease at twenty-three with every dollar she had saved."],
                    "emotions": {
                        "surface_emotion": "steady_penetrating_scrutiny",
                        "hidden_underlying_emotion": "cold_fear_for_marcel_and_fierce_demand_for_honesty",
                    },
                    "needs": ["Hear the real answer from Katarina about Charleston and the seal", "Protect her studio and Marcel's shop"],
                    "intentions": "Hold Katarina's gaze without blinking until Katarina chooses honesty or another mask.",
                    "internal_monologue": "Forty years ago in Charleston, a silver coin that broke a hotel manager, and my studio lease due at dawn. Look at me, Katarina, and do not spin me another velvet story.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Brace-ready loyalty to both women collides with his vivid memory of the 1986 Charleston fallout.",
                    "whole_life_pressure": "His own Savannah banking contacts could counter-bid the mortgages only if Katarina acts before 9 PM.",
                    "sensory_perceptions": {
                        "sight": "Celeste's tarnished silver coin gleaming beside his own 1919 envelope.",
                        "hearing": "Faint creak of Marcel shifting behind the frosted conservatory glass.",
                        "touch_and_kinesthetics": "Hands resting lightly on the back of Helena's carved mahogany chair.",
                        "smell": "Beeswax, vervain, and cold river rain.",
                        "taste": "Dry grit of tension.",
                    },
                    "triggered_memories": ["Standing over the wet Charleston dock ledger in 1986 realizing Katarina had framed a mortal broker to clear her exit."],
                    "emotions": {
                        "surface_emotion": "taut_protective_control",
                        "hidden_underlying_emotion": "aching_fear_that_charleston_will_shatter_helenas_trust",
                    },
                    "needs": ["Prevent Celeste from splitting the table", "See whether Katarina owns her past or hides behind it"],
                    "intentions": "Hold the hospitality line cleanly and watch Katarina's next move before intervening.",
                    "internal_monologue": "Celeste went straight for the Charleston scar and the mortgages. If Katarina lies now, Helena walks and the parlor falls apart. Tell her the truth, Katarina, just once.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing his Bay Street mortgage threatened awakens fierce stubborn pride beneath his compelled fog.",
                    "whole_life_pressure": "His late sister Claire's name is still on the original cellar deed.",
                    "sensory_perceptions": {
                        "sight": "Candlelit silhouettes blurred behind frosted conservatory glass.",
                        "hearing": "Celeste's crisp voice naming his Bay Street mortgage and dawn.",
                        "touch_and_kinesthetics": "Cold brass latch under his palm.",
                        "smell": "Damp conservatory ferns and old rain.",
                        "taste": "Dry salt.",
                    },
                    "triggered_memories": ["Paying off the first five years of his cellar note with Claire before she passed."],
                    "emotions": {
                        "surface_emotion": "rigid_listening_anger",
                        "hidden_underlying_emotion": "protective_fury_over_his_shop_and_helena",
                    },
                    "needs": ["Keep his cellar deed safe", "Be ready to pull Helena out the alley latch if things break"],
                    "intentions": "Stay silent behind the conservatory door while memorizing every word Celeste speaks about the mortgage.",
                    "internal_monologue": "My Bay Street mortgage at dawn? Nobody takes Claire's cellar while I am standing ten feet away.",
                    "offscreen_activity": "Marcel listens through the frosted conservatory glass, overhearing Celeste's dawn foreclosure threat against his cellar and Helena's studio.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Torn between fresh silver-coin dread of Celeste and the still-active 6-hour itch of trg_cleary_harbor_bell_loop ticking toward midnight.",
                    "whole_life_pressure": "Night auditor comes on shift at 11 PM and will notice if the Nassau manifest copy is missing.",
                    "sensory_perceptions": {
                        "sight": "Rain streaking the River Street Hotel lobby glass.",
                        "hearing": "Wall clock ticking loudly in the quiet back office.",
                        "touch_and_kinesthetics": "Cold sweatless hands gripping his desk blotter.",
                        "smell": "Cold coffee and mahogany polish.",
                        "taste": "Bitter mint.",
                    },
                    "triggered_memories": ["Celeste's gloved fingers lifting the 1790 silver coin back off his desk with a faint smile."],
                    "emotions": {
                        "surface_emotion": "brittle_politeness",
                        "hidden_underlying_emotion": "trapped_cognitive_dissonance",
                    },
                    "needs": ["Figure out why his mind keeps pulling him back toward the midnight dock schedules"],
                    "intentions": "Check the evening port dispatch fax while fighting the urge to copy it for Forsyth Square.",
                    "internal_monologue": "I already confessed to Madame Celeste and my stomach is still knots, yet my fingers keep hovering over the carbon paper for the midnight wire. What is happening to my head?",
                    "offscreen_activity": "Back at River Street Hotel, Raymond wrestles with acute cognitive dissonance as his dread of Celeste's silver coin collides with the next 6-hour cycle of trg_cleary_harbor_bell_loop.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_8_script},
        "player_handoff": {
            "active_dilemma": "Celeste has shattered Raymond Cleary's silver-coin exception, armed dawn legal foreclosures against Helena's studio and Marcel's cellar, set a midnight deadline for the real 1790 brass seal, and forced Helena's unblinking eyes onto Katarina's Charleston past.",
            "prompt": "With Celeste smiling across the consecrated tea table and both Gabriel and Helena watching whether she hides or stands honest, what is Katarina's opening move for Chunk 2?",
        },
    }

    return [
        (opening_move, beat_1),
        (move_2, beat_2),
        (move_3, beat_3),
        (move_4, beat_4),
        (move_5, beat_5),
        (move_6, beat_6),
        (move_7, beat_7),
        (move_8, beat_8),
    ]


def main() -> None:
    seed = json.loads(SEED_PATH.read_text(encoding="utf-8"))
    for ent in seed.get("initial_entities", {}).values():
        ent.setdefault("history", [])
    engine = RPGStateEngine(seed)
    beats = build_beats(seed)

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []

    for idx, (player_move, beat_json) in enumerate(beats, start=1):
        v = validate_beat(beat_json, engine, player_input=player_move)
        if v.errors or v.warnings:
            print(f"[BEAT {idx}] VALIDATION ISSUES:")
            for e in v.errors:
                print(f"  ERROR: {e}")
            for w in v.warnings:
                print(f"  WARN:  {w}")
        total_errors += len(v.errors)
        total_warnings += len(v.warnings)
        assert v.ok, f"Beat {idx} failed validation with errors: {v.errors}"
        assert not v.warnings, f"Beat {idx} produced validation warnings: {v.warnings}"

        rec = engine.apply_beat(player_move, beat_json)
        beat_summaries.append({
            "beat_id": rec["beat_id"],
            "timestamp": rec["in_world_timestamp"],
            "scene_title": rec["scene_title"],
            "visible_words": rec["visible_words"],
            "total_words_with_notes": rec["total_words_with_notes"],
            "dialogue_ratio": v.metrics["dialogue_ratio"],
            "inline_state_changes": v.metrics["inline_state_changes"],
            "active_triggers_tracked": len([t for t in engine.triggers.values() if t.status in ("planted", "active")]),
        })

    # Add a concise Chunk 1 arc summary for long-horizon handoff
    engine.arc_summaries.append({
        "chunk": 1,
        "beat_range": "1-8",
        "in_world_span": "2026-11-06T23:10:00Z -> 2026-11-07T18:30:00Z",
        "summary": (
            "Katarina ambushed Gabriel on the Forsyth balcony wearing Helena's stolen brooch; Marcel's proxy compulsion "
            "fired when Celeste visited the Bay Street cellar, then fractured when Helena asked about her brooch. "
            "Katarina's direct compulsion bounced off Helena's unwitting vervain-tisane immunity. After a 12-hour "
            "time-skip tightening Celeste's 48-hour harbor audit, Katarina planted a 6-hour intelligence loop on "
            "River Street Hotel concierge Raymond Cleary, which delivered on schedule before Celeste tripped its "
            "1790 silver-coin exception. At dusk in the consecrated Forsyth parlor, Helena chose freely to stay, "
            "Gabriel revealed the unburned 1919 letter, and Celeste countered with a midnight seal ultimatum, "
            "dawn legal foreclosures on Helena and Marcel, and Katarina's Charleston secret."
        ),
    })

    # Save deterministic checkpoints & exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "CHUNK_01_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=2,
        beats_per_chunk=8,
        out_path=OUT_DIR / "chunk_02_handoff.md",
    )

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]

    summary = {
        "status": "SUCCESS",
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "visible_words_total": total_visible_words,
        "total_words_with_notes": total_words_with_notes,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": active_triggers,
        "benchmark_qa_items": qa_info["total_qa_items"],
        "outputs": {
            "script": str(Path(__file__).resolve()),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_02_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
