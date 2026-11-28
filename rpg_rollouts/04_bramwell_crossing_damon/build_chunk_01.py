"""Build Chunk 1 (Beats 1-8) for Bramwell Crossing: The Red Vervain.

Loads the scenario seed into RPGStateEngine, validates every beat with zero
errors and zero warnings, folds world/mind/narrative state deterministically,
and exports:
  - world_state.json
  - beats.jsonl
  - CHUNK_01_SCREENPLAY.fountain
  - benchmark_qa.jsonl
  - chunk_02_handoff.md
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

SEED_PATH = REPO_ROOT / "rpg_rollouts/seeds/04_bramwell_crossing_damon.json"
OUT_DIR = REPO_ROOT / "rpg_rollouts/04_bramwell_crossing_damon"


def sc(
    layer: str,
    entity_type: str,
    entity_id: str,
    magnitude: int,
    changes: dict[str, Any],
    cause: str,
    **extra: Any,
) -> str:
    """Format a guaranteed-valid inline state_change JSON object."""
    payload: dict[str, Any] = {
        "layer": layer,
        "entity_type": entity_type,
        "entity_id": entity_id,
        "magnitude": magnitude,
        "changes": changes,
        "cause": cause,
    }
    payload.update(extra)
    return json.dumps({"state_change": payload}, ensure_ascii=False)


def build_beats(seed: dict[str, Any]) -> list[tuple[str, dict[str, Any]]]:
    """Return the 8 sequential (player_move, beat_json) pairs for Chunk 1."""

    # =========================================================================
    # BEAT 1: Rain, Bourbon, and Crushed Vervain
    # =========================================================================
    move_1 = seed["opening_player_move"]
    beat_1 = {
        "turn_metadata": {
            "beat_id": 1,
            "scene_title": "Rain, Bourbon, and Crushed Vervain",
            "location_id": "loc_founders_archive_steps",
            "in_world_timestamp": "2026-10-29T22:45:00Z",
            "in_world_day_label": "Thursday, Oct 29, 2026 | 10:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "60 seconds",
            "calendar_check": "Starts at seed timestamp 2026-10-29T22:45:00Z (Thursday night, 48h before Saturday's Founders' Heritage Gala); spatial placement matches founders_archive_steps.",
            "why_cut_here": "Enters mid-lock on the iron gate with vervain already in the air; cuts the instant Clara accepts a bourbon glass without drinking, keeping the locket concealed and daring Damian to test his charm.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants Clara to betray whether she knows what he is and why she carries vervain; Clara wants to gauge Damian's threat level without revealing the 1864 ledger copy in her coat pocket.",
                    "what_if_they_fail": "If Clara panics, Damian realizes she knows his 1864 identity; if Damian overplays his hand, she runs straight to Sheriff Martha.",
                    "why_now": "She has just pocketed the 1864 parish copy ten minutes ago and Saturday's Gala is 48 hours away.",
                },
                "value_charge_flip": "predator_advantage: + -> contested",
                "active_opposition_and_clock": "Founders' Heritage Gala in 48 hours; Sheriff Martha preparing vervain countermeasures in the council cellar; Henrik tracking Damian from across the square.",
                "someone_behaves_badly": "Clara dryly corrects Damian's day of the week and mocks his bourbon theater instead of swooning or recoiling.",
            },
            "core_problem": "Damian assumes an archivist caught alone in the rain will either flirt or flinch; Clara insists on treating an impossible nineteenth-century stranger like a late library patron.",
            "pressure_and_dilemma": "Clara cannot bolt without confirming she is hiding something in her coat; Damian cannot force her hand in an open town square where church lamps illuminate the whole block.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's grandmother's vervain locket is fastened beneath her wool collar; no compulsion is attempted yet, so the shield sits armed and untested.",
                },
                {
                    "trigger_id": "trg_isabel_selective_amnesia",
                    "status": "active_latent",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Isabel is off-screen at Creek Tavern; no 1864 cellar fire cue has been spoken, so her selective amnesia holds steady.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "1864 parish logs bear a Damian Halvorsen signature identical to the man on her steps",
                        "Her grandmother's locket holds dried vervain against her collarbone",
                        "Today is Thursday, October 29, not Tuesday",
                    ],
                    "falsely_believes": [
                        "Henrik is the genuinely lethal brother while Damian is mostly reckless vanity"
                    ],
                    "hides": [
                        "She copied the 1864 ledger page into her right coat pocket ten minutes ago",
                        "She wears fresh crushed vervain inside the brass locket beneath her scarf",
                    ],
                    "must_not_know": [
                        "Sheriff Martha plans to spike the Heritage Gala punch with vervain tincture",
                        "Damian compelled Isabel three nights ago",
                    ],
                    "nested_tom": [
                        "Clara believes Damian thinks she is merely an eccentric archivist using herb sachets",
                        "Clara suspects Damian is testing whether she will admit knowing the word vervain",
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Damian is back in Bramwell Crossing and lingering near the Founders' Archive",
                        "Two unexplained attacks near Mill Creek already alerted Sheriff Martha",
                    ],
                    "falsely_believes": [
                        "Damian came to the Archive purely to stir chaos rather than out of fascination with Clara"
                    ],
                    "hides": [
                        "He followed Damian across the square and is watching from the sycamore shadows"
                    ],
                    "must_not_know": [
                        "Clara has the 1864 parish copy in her pocket right now"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Two unexplained animal attacks occurred near Mill Creek this week"
                    ],
                    "falsely_believes": [
                        "Only one rogue vampire has returned to Bramwell Crossing"
                    ],
                    "hides": [
                        "She is decanting vervain tincture from the sealed courthouse lockbox for the Gala punch"
                    ],
                    "must_not_know": [
                        "Damian already compelled Isabel to monitor Council meetings"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Founders' Council minutes have glaring gaps around nineteenth-century land trusts",
                        "Damian Halvorsen is magnetic, well-connected, and oddly generous with late-night tips",
                    ],
                    "falsely_believes": [
                        "Her three-night-old headache at Creek Tavern was just bad cabernet"
                    ],
                    "hides": [
                        "She is trading drinks with a junior council clerk for Saturday's catering invoice"
                    ],
                    "must_not_know": [
                        "Damian compelled her memory of his fangs behind the tavern"
                    ],
                },
            },
            "cause_and_effect": "Seed setup (Clara copies the 1864 parish page and locks up late wearing her vervain locket) -> Because Damian ambushes her on the steps with bourbon and calls out the vervain scent, Clara deflects with dry archival composure and accepts the glass as a shield -> Both now know the other is playing a deliberate game.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Gasp, clutch her locket visibly, accuse him of being a vampire, or swoon instantly over his charm.",
                    "original_chosen_reaction": "Deadpan correct his day of the week, explain the herbal scent away as archival pest control for damp parish vellum, and accept the second glass solely to keep both his hands and attention occupied.",
                    "new_light_reframe": "Flips the gothic seduction script: Damian expected prey or a flustered admirer and gets an opponent who treats mystery like an overdue catalog request.",
                    "voice_fingerprint_check": "Archival vocabulary (vellum, silverfish, brass padlock, county clerks), clipped poise, and dry Virginia understatement belong solely to Clara.",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Restless pride from a century of easy victories; keen predatory focus sharpened by the bitter tang of vervain beneath rain and paper dust.",
                    "whole_life_pressure": "Henrik's cold disapproval back at the manor and the ticking 48-hour clock toward the Founders' Heritage Gala.",
                    "sensory_perceptions": {
                        "sight": "Rain beading on black wrought iron, brass carriage-lamp glow across wet limestone, Clara's wool collar buttoned high to her chin.",
                        "hearing": "The heavy brass padlock clicking home, rain ticking off umbrella ribs, a steady human heartbeat at seventy-two beats a minute.",
                        "touch_and_kinesthetics": "Cold limestone through his leather jacket shoulder, smooth crystal tumblers balanced against his fingers.",
                        "smell": "Peaty bourbon, wet sycamore bark, old iron-gall paper, and the unmistakable green bite of freshly crushed vervain.",
                        "taste": "Charred oak bourbon lingering on his tongue.",
                    },
                    "triggered_memories": [
                        "Another rain-wet October night in 1864 when a Halvorsen parlor door shut with the same metallic finality."
                    ],
                    "emotions": {
                        "surface_emotion": "Amused, rakish ease",
                        "hidden_underlying_emotion": "Sharp curiosity edged with an old, unwelcome hunger to be met by an equal",
                    },
                    "needs": [
                        "Determine whether Clara knows what he is",
                        "Gauge whether the vervain scent is deliberate armor or family superstition",
                    ],
                    "intentions": "Press Clara gently until her composure slips or she gives away what she took from the vault.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Hyper-vigilant composure drilled into her by her grandmother's old warnings about founding families; subtle thrill of matching wits with someone dangerous.",
                    "whole_life_pressure": "Her town council budget audit is due Monday morning and her cramped apartment radiator still leaks rust onto her baseboards.",
                    "sensory_perceptions": {
                        "sight": "Two heavy bourbon tumblers catching amber porch light, rain darkening the shoulders of his coat, the unnerving stillness in his posture.",
                        "hearing": "Rain draining through copper downspouts and the faint rustle of folded ledger paper inside her right pocket.",
                        "touch_and_kinesthetics": "Cold brass key ring biting her gloved palm, the warm disk of her grandmother's locket tucked securely under silk and wool.",
                        "smell": "Expensive single-barrel bourbon cutting straight through wet autumn leaves and the dry herbal tang beneath her own scarf.",
                        "taste": "Faint bitterness of dried clove tea she drank at her desk an hour ago.",
                    },
                    "triggered_memories": [
                        "Her grandmother pressing a green sprig into the brass locket at Clara's graduate-school farewell, saying Bramwell men smile widest right before they rewrite a deed.",
                        "Ten minutes ago, sliding the 1864 Halvorsen marriage-and-burial register under the scanner lamp and seeing the exact flourish of Damian's signature.",
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, amused civility",
                        "hidden_underlying_emotion": "Razor-alert wariness mixed with reluctant fascination",
                    },
                    "needs": [
                        "Protect the copied 1864 page in her coat pocket",
                        "Keep him talking long enough to read his temperament without showing fear",
                    ],
                    "intentions": "Deflect the vervain remark with archival logic, test his vanity, and refuse to drink until she sees what he actually wants.",
                    "internal_monologue": "Thursday night, two crystal glasses in a downpour, and he smelled the herb through wet wool from six feet away. Grandmother was not losing her mind after all. Keep your hand out of the right pocket, smile like a librarian with a mortgage, and let him tell on himself first.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 1864 guilt tightening every instinct into overcorrection whenever Damian gets close to town locals.",
                    "whole_life_pressure": "Repairing the rotting west portico at Halvorsen Manor before the Gala committee inspects the grounds.",
                    "sensory_perceptions": {
                        "sight": "Two figures framed beneath the Archive awning across the wet brick square.",
                        "hearing": "Distant traffic on Route 29 and rain drumming on his umbrella.",
                        "touch_and_kinesthetics": "Cold rain soaking the cuffs of his dark overcoat.",
                        "smell": "Wet asphalt and oak mulch.",
                        "taste": "Coppery restraint from a week on animal blood.",
                    },
                    "triggered_memories": [
                        "Pulling Damian out of a smoking tavern cellar in 1864 while church bells rang alarm."
                    ],
                    "emotions": {
                        "surface_emotion": "Grim watchfulness",
                        "hidden_underlying_emotion": "Weary dread that his brother will never stop testing the edge of a blade",
                    },
                    "needs": ["Keep Damian from triggering a Council witch hunt before Saturday"],
                    "intentions": "Close the distance across the square if Damian pushes Clara past polite conversation.",
                    "internal_monologue": "Bourbon on the courthouse steps like it is a parlor game. Two minutes, Damian, and if you reach for her throat I am stepping into the light.",
                    "offscreen_activity": "Henrik stands under the wet sycamores across the Archive square, watching the porch light and tracking the pace of Clara's conversation with Damian.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Generational Founders' Council paranoia sharpening into methodical satisfaction as her traps take shape.",
                    "whole_life_pressure": "County commissioners are hounding her over overtime pay for the Mill Creek search patrols.",
                    "sensory_perceptions": {
                        "sight": "Amber glass bottles lined neatly beside a galvanized lockbox under a bare cellar bulb.",
                        "hearing": "The courthouse boiler rattling overhead.",
                        "touch_and_kinesthetics": "Rubber stoppers squeaking under her thumb.",
                        "smell": "Sharp green vervain oil and cellar limestone.",
                        "taste": "Stale breakroom coffee.",
                    },
                    "triggered_memories": [
                        "Her father unlocking the same cedar chest in 1998 and making her memorize every Halvorsen portrait."
                    ],
                    "emotions": {
                        "surface_emotion": "Calm bureaucratic efficiency",
                        "hidden_underlying_emotion": "Cold anticipation of catching a predator in daylight",
                    },
                    "needs": ["Finalize the vervain tincture batch for Saturday's Gala catering without alarming the councilors"],
                    "intentions": "Pack the cellar lockbox and run a late patrol sweep down Main Street past the Archive.",
                    "internal_monologue": "Three crates of spiced cider, six ounces of bitter green insurance, and nobody on the guest list will notice past the cinnamon. Time to drive the square and see who still keeps late hours.",
                    "offscreen_activity": "Sheriff Martha seals six amber vials of vervain tincture inside the courthouse cellar lockbox and pockets her cruiser keys for a Main Street patrol.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Residual euphoria and curiosity from Damian's compulsion steering her attention relentlessly toward Council secrets while smoothing away her Tuesday gap.",
                    "whole_life_pressure": "Her editor at the Blue Ridge Chronicle wants a clean Heritage Gala feature by Sunday evening or her investigative column gets trimmed.",
                    "sensory_perceptions": {
                        "sight": "Yellow highlighter streaks across photocopied Council zoning minutes.",
                        "hearing": "Clinking pint glasses and old Patsy Cline humming from Creek Tavern's jukebox.",
                        "touch_and_kinesthetics": "Warm tavern booth vinyl against her sleeves.",
                        "smell": "Spilled draft beer, cedar polish, and garlic fries.",
                        "taste": "Dry Virginia pinot noir.",
                    },
                    "triggered_memories": [
                        "Waking up Wednesday morning with mud on her ankle boots and no memory of walking home."
                    ],
                    "emotions": {
                        "surface_emotion": "Breezy investigative relish",
                        "hidden_underlying_emotion": "A tiny, unplaced itch that three hours of Tuesday night vanished cleanly",
                    },
                    "needs": ["Pin down why Councilman Penn signed off on an unlisted Gala beverage vendor"],
                    "intentions": "Stay at the Creek Tavern bar until last call and see if Damian shows up with another lead.",
                    "internal_monologue": "Funny how every paper trail in Bramwell loops back to three family names and a hundred-year-old cellar ledger. One more glass of pinot and I am calling it a night unless trouble walks through the door first.",
                    "offscreen_activity": "Isabel works through photocopied Town Council zoning minutes at the Creek Tavern bar while waiting to see if her mysterious informant drops by before last call.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. FOUNDERS' ARCHIVE STEPS - NIGHT\n\n"
                "Rain slicks the limestone stairs. CLARA tests the brass padlock once, slips the key ring into her left glove, and turns toward the stone pillar.\n\n"
                "CLARA\n"
                "It is Thursday, Mr. Halvorsen. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {"emotional": "composed_guarded -> poised_testing", "social_relational": "corrected_damian_deadpan"},
                    "Refuses intimidation and immediately punctures Damian's calendar slip",
                )
                + "\n"
                "If a man is going to haunt a municipal building at a quarter to eleven, he ought to bring the right calendar along with the crystal.\n\n"
                "She steps beneath the narrow copper awning, just outside arm's reach, shaking rain off her umbrella with unhurried care.\n\n"
                "CLARA\n"
                "And you have either a remarkable nose or an alarming habit of standing too close to county employees. Dried sweet grass, cedar shavings, and crushed bitter herbs. Half the parish bindings in that vault are older than Virginia's rail lines. Silverfish have terrible manners and worse appetites.\n\n"
                "Her gloved fingers brush the wet stone balustrade rather than her wool collar. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {"psychological_defense": "archival_cover_story_deployed"},
                    "Reframes the vervain scent as routine manuscript preservation to conceal obj_vervain_locket",
                )
                + "\n\n"
                "CLARA\n"
                "Though I admit, nobody on Main Street usually identifies the exact botany from six feet away in a thunderstorm. Most men guess lavender and move on to asking if I like old houses.\n\n"
                "Rain drums harder along the gutter. A blue sedan crawls past the courthouse square two blocks away, its headlights washing across the iron fence.\n\n"
                "CLARA\n"
                "Wait. Don't tell me. You brought two glasses because drinking alone on wet granite looks tragic, and you picked the Archive because your family paid for the masonry in eighteen sixty-something and you wanted to check whether the mortar held.\n\n"
                "She studies the amber whiskey, then lifts her gaze straight to his face, completely steady. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    25,
                    {"emotional": "amused_wary -> intrigued_sharpened"},
                    "Clara matches his wit without flinching and casually drops the 1860s era into conversation",
                )
                + "\n\n"
                "CLARA\n"
                "Funny thing about those old Halvorsen ledgers. People donate money to lock history behind iron gates, and then they get awfully nervous the minute someone actually reads the margins. Go on, hand me the smaller pour before the rain ruins decent bourbon.\n\n"
                "She takes the offered tumbler by its dry base, holds it gently between both hands for warmth, and does not raise it to her lips. "
                + sc(
                    "W",
                    "object",
                    "obj_bourbon_glass_clara",
                    25,
                    {"ownership_possession": "npc_clara", "spatial_location": "founders_archive_steps", "physical_condition": "full_untouched"},
                    "Clara accepts the drink as a social prop without drinking",
                )
                + "\n\n"
                "CLARA\n"
                "There. Now we look like two civilized adults waiting out a squall instead of an ambush. Tell me, Damian. Did you walk over here to talk about botany, or are you curious what I stayed late to file?"
            )
        },
        "player_handoff": {
            "active_dilemma": "Clara just accepted your bourbon without drinking, dropped a pointed 1860s breadcrumb, and keeps her right coat pocket angled subtly away from you while smelling unmistakably of vervain.",
            "prompt": "Do you test her eyes directly to see if the herb is merely a sachet or a live compulsion shield, press her with charm, or confront her about the ledger?",
        },
    }

    # =========================================================================
    # BEAT 2: The Velvet Bluff (Tests trg_vervain_immunity_gate -> Fake Compliance!)
    # =========================================================================
    move_2 = (
        "I step cleanly into the warm glow of the brass carriage lamp until the rain-bright scent of vervain "
        "wraps between us, tilt my head with lazy amusement, and lock straight onto Clara's eyes. In a low, "
        "unhurried velvet murmur, I push compulsion into every syllable: hand me whatever folded paper is "
        "weighting your right coat pocket, forget I ever mentioned herbs, and smile like a woman accepting a "
        "midnight drink from an old friend."
    )
    beat_2 = {
        "turn_metadata": {
            "beat_id": 2,
            "scene_title": "The Velvet Bluff",
            "location_id": "loc_founders_archive_steps",
            "in_world_timestamp": "2026-10-29T22:48:00Z",
            "in_world_day_label": "Thursday, Oct 29, 2026 | 10:48 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 minutes",
            "calendar_check": "Advances monotonically +3m to 2026-10-29T22:48:00Z; remains under the Founders' Archive awning.",
            "why_cut_here": "Executes the exact silent failure of Damian's compulsion and Clara's brilliant fake-compliance counter-bluff; cuts as Henrik's umbrella appears at the foot of the steps.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants effortless supernatural disclosure of what Clara copied from the vault; Clara wants to hide her immunity, protect the 1864 ledger page, and test how far Damian will push a woman he believes is helpless.",
                    "what_if_they_fail": "If Clara breaks character, Damian learns she is vervain-protected and dangerous; if Damian swallows the bluff whole, she walks away with proof of his century-old identity.",
                    "why_now": "Damian just deployed direct eye-contact compulsion at point-blank range.",
                },
                "value_charge_flip": "epistemic_control: damian -> inverted_uncertain",
                "active_opposition_and_clock": "Henrik closing in from across the square; Sheriff Martha rolling out of the courthouse lot on patrol.",
                "someone_behaves_badly": "Clara deliberately mimics dreamy compliance while slipping a subtle poison-pill tell ('Tuesday's rain') and feeding him a decoy Gala seating chart instead of the 1864 copy.",
            },
            "core_problem": "Damian expects his eyes to turn an obstacle into velvet; Clara refuses to surrender either her mind or her evidence, turning his own supernatural shortcut into a mirror.",
            "pressure_and_dilemma": "Clara must act convincingly pliant without surrendering the real paper in her right pocket, risking physical escalation if he notices the switch.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "firing",
                    "targets": ["npc_clara"],
                    "interaction_or_collision": "Damian attempts direct eye-contact compulsion on Clara; obj_vervain_locket blocks it silently. Per rule invariants, Clara remains 100% lucid and executes a deliberate fake-compliance bluff.",
                },
                {
                    "trigger_id": "trg_isabel_selective_amnesia",
                    "status": "active_latent",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Unfired; Isabel remains at Creek Tavern without exposure to the 1864 cellar fire cue.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian just attempted supernatural eye-contact hypnosis on her and failed because of her vervain locket",
                        "Damian is dangerous enough to try erasing a stranger's memory on public steps",
                        "Henrik just arrived at the bottom of the wet limestone stairs",
                    ],
                    "falsely_believes": [
                        "Henrik came running purely to cover up Damian's mess rather than to protect her"
                    ],
                    "hides": [
                        "Her mind is completely untouched",
                        "The 1864 parish ledger copy is still safely tucked in her right coat pocket",
                    ],
                    "must_not_know": [
                        "Sheriff Martha plans to spike the Gala punch with vervain tincture",
                        "Damian compelled Isabel three nights ago",
                    ],
                    "nested_tom": [
                        "Clara knows Damian expects her to be compelled, and deliberately plants one tiny mismatch so he will either underestimate her or betray his suspicion"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Damian leaned directly into Clara's face in compulsion posture under the Archive lamp",
                        "Clara handed Damian a folded white sheet and smiled oddly",
                    ],
                    "falsely_believes": [
                        "Damian actually succeeded in compelling Clara on the public steps"
                    ],
                    "hides": [
                        "He is furious enough to break his usual restraint tonight"
                    ],
                    "must_not_know": [
                        "Clara wears vervain and faked the entire compliance act"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Main Street is mostly deserted at 10:48 PM except near the Archive"
                    ],
                    "falsely_believes": [
                        "Only one rogue vampire is active near Mill Creek"
                    ],
                    "hides": [
                        "Her cruiser trunk holds two spare vervain-laced flares and handcuffs"
                    ],
                    "must_not_know": [
                        "Clara just survived a direct compulsion attempt on the Archive steps"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "A junior council clerk hinted Sheriff Martha signed a private catering addendum for Saturday"
                    ],
                    "falsely_believes": [
                        "Her sudden excitement over 1864 land deeds is purely editorial instinct"
                    ],
                    "hides": [
                        "She tucked a photographed catering receipt into her press notebook"
                    ],
                    "must_not_know": [
                        "Damian is currently trying the same compulsion trick on Clara"
                    ],
                },
            },
            "cause_and_effect": "Beat 1 (Clara keeps her locket hidden and holds the bourbon) -> Because Damian attempts direct eye-contact compulsion, trg_vervain_immunity_gate silently blocks him and Clara counters with a velvet fake-compliance swap using a decoy Gala seating proof -> Damian is left holding a decoy while Henrik steps up believing Damian just violated another innocent resident.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Shove Damian back, yank out her vervain locket dramatically, and yell that his mind tricks do not work on her.",
                    "original_chosen_reaction": "Soften her cadence into eerie, practiced pliancy, pull a decoy Gala seating proof from her LEFT pocket instead of the real 1864 page in her right, mirror his earlier 'Tuesday' slip as a quiet test, and take one poised sip before stepping past him.",
                    "new_light_reframe": "Turns Damian's favorite party trick into an epistemic trap: now HE cannot be sure whether his compulsion misfired, partially took, or walked straight into an archivist's counter-ambush.",
                    "voice_fingerprint_check": "Even while faking compliance, Clara's diction stays precise, slightly formal, and wryly theatrical rather than robotic.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Storm up shouting 'Leave her alone, monster!' like a cardboard melodrama hero.",
                    "original_chosen_reaction": "Arrive quietly at the bottom step folding his black umbrella, address Clara with formal neighborly politeness to test whether her eyes are glazed, and freeze Damian with three flat words.",
                    "new_light_reframe": "Shows Henrik's disciplined menace and instantly complicates Clara's exit.",
                    "voice_fingerprint_check": "Spare, polite, clipped gravity with zero wasted adjectives.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant instinctive expectation of the familiar pupil-softening yield he has triggered a thousand times, colliding with a faint dissonance when the paper comes from her left pocket instead of her right.",
                    "whole_life_pressure": "Henrik stepping into view at the exact worst second.",
                    "sensory_perceptions": {
                        "sight": "Clara's steady dark eyes under the brass lamp, her left hand withdrawing folded cream cardstock, Henrik's black umbrella folding shut at the bottom of the wet stairs.",
                        "hearing": "A quiet sip of bourbon, the crisp rustle of heavy seating-chart stationery, Henrik's leather boots on wet granite.",
                        "touch_and_kinesthetics": "Dry paper pressed politely into his fingers, cool damp wind sweeping under the awning.",
                        "smell": "Crushed vervain sharp at close range, wet wool, and Henrik's cedar-and-rain coat.",
                        "taste": "Dry bourbon and the bitter edge of rainwater on his lip.",
                    },
                    "triggered_memories": [
                        "A councilwoman in Richmond in 1923 who smiled with the exact same polite obedience five seconds before sliding a silver letter opener toward his ribs."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, watchful amusement",
                        "hidden_underlying_emotion": "Startled suspicion mixed with a jolt of genuine admiration if she really just played him",
                    },
                    "needs": [
                        "Verify whether Clara is faking compliance",
                        "Keep Henrik from blowing up the street scene",
                    ],
                    "intentions": "Inspect the decoy paper and read Henrik's sudden arrival.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "trg_vervain_immunity_gate holds her mind completely clear; adrenaline sharpens her acting into calm precision.",
                    "whole_life_pressure": "She still has to walk four dark blocks to her printshop flat alone once she leaves these steps.",
                    "sensory_perceptions": {
                        "sight": "The sudden predatory focus behind Damian's pupils, the cream corner of Saturday's seating proof in her left glove, Henrik's austere silhouette on the lower step.",
                        "hearing": "Damian's velvet cadence, the gentle tap of rain on stone, the snap of Henrik's umbrella clasp.",
                        "touch_and_kinesthetics": "The brass locket resting cool and reassuring under her scarf, warm bourbon coating her tongue as she takes a deliberate sip.",
                        "smell": "Bourbon, damp leather, and the clean peppery bite of her grandmother's vervain.",
                        "taste": "Smoky rye and charred oak.",
                    },
                    "triggered_memories": [
                        "Community theater rehearsals in Charlottesville where her director told her the secret to lying onstage is slowing your breathing by two counts."
                    ],
                    "emotions": {
                        "surface_emotion": "Soft, faintly dreamy compliance",
                        "hidden_underlying_emotion": "Cold fury at his arrogance balanced by sharp, triumphant clarity",
                    },
                    "needs": [
                        "Get off these steps with the real 1864 copy untouched",
                        "See how the two Halvorsen brothers react to each other when they think she is foggy",
                    ],
                    "intentions": "Hand over the decoy Gala seating chart, play the obedient smile cleanly, and use Henrik's arrival as her exit ramp.",
                    "internal_monologue": "He really tried it. Right under a town streetlight, like I am a parlor trick. Give him the seating proof from the left pocket, match his silly Tuesday joke so he wonders later if he slipped, and walk away before both brothers compare notes.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep protective guilt reacting instantly to the posture of Damian leaning over an archivist.",
                    "whole_life_pressure": "Knowing Sheriff Martha's cruiser makes its Main Street circuit right around eleven.",
                    "sensory_perceptions": {
                        "sight": "Damian standing inches from Clara's collar, Clara's smooth half-smile, a folded paper passing between them.",
                        "hearing": "Clara's oddly soft murmur about Tuesday rain.",
                        "touch_and_kinesthetics": "Cold wet umbrella handle clenched in his left hand.",
                        "smell": "Bourbon fumes, wet granite, and a faint herbal trace he mistakes for wet boxwood.",
                        "taste": "Bitter restraint.",
                    },
                    "triggered_memories": [
                        "Every woman in Virginia who walked away from Damian with blurred eyes and a ruined week."
                    ],
                    "emotions": {
                        "surface_emotion": "Ice-cold formality",
                        "hidden_underlying_emotion": "Furious disgust at Damian's recklessness",
                    },
                    "needs": [
                        "Ensure Clara gets home unharmed",
                        "Confront Damian the second she is out of earshot",
                    ],
                    "intentions": "Interrupt politely so Clara leaves immediately, then hold Damian accountable on these steps.",
                    "internal_monologue": "Not twenty-four hours back in town and he is already rewriting the municipal archivist under a streetlamp. Let her walk home safely first, then we settle this.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Long-trained hunter instincts making her slow down near old founding-family landmarks.",
                    "whole_life_pressure": "Three missed calls from the Gala floral chairwoman about generator noise.",
                    "sensory_perceptions": {
                        "sight": "Rain streaking her cruiser windshield as she turns onto Main Street.",
                        "hearing": "Windshield wipers ticking steadily and dispatch static low on the dash.",
                        "touch_and_kinesthetics": "Heated steering wheel warming her palms.",
                        "smell": "Wet wool and gun oil.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": [
                        "Patrolling the same brick block the night a stray dog came out of Mill Creek drained dry."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady patrol focus",
                        "hidden_underlying_emotion": "Tight, watchful suspicion",
                    },
                    "needs": ["Check the Archive and courthouse perimeter before midnight"],
                    "intentions": "Cruise past the Founders' Archive at ten miles an hour and log anyone still loitering outside.",
                    "internal_monologue": "Archive lights went off fifteen minutes ago. Let us see if Clara actually went home or stayed up past midnight arguing with parish binders again.",
                    "offscreen_activity": "Sheriff Martha steers her unmarked patrol cruiser onto Main Street, three blocks south of the Founders' Archive and approaching slowly.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Compelled drive toward Council corruption humming beneath her casual bar banter.",
                    "whole_life_pressure": "Rent on her downtown studio clears on the first of the month.",
                    "sensory_perceptions": {
                        "sight": "The bartender polishing lowball glasses beneath amber mirror lights.",
                        "hearing": "Rain tapping the tavern skylight.",
                        "touch_and_kinesthetics": "Cool stem of her pinot glass between two fingers.",
                        "smell": "Roasted peanuts and oak bar wax.",
                        "taste": "Tart cherry wine.",
                    },
                    "triggered_memories": [
                        "Damian laughing softly over her shoulder three nights ago while ordering two bourbons without looking at the menu."
                    ],
                    "emotions": {
                        "surface_emotion": "Playful, sharp impatience",
                        "hidden_underlying_emotion": "A restless pull toward seeing Damian walk in before closing",
                    },
                    "needs": ["Verify the extra Gala catering vendor before Friday afternoon"],
                    "intentions": "Order one last glass and text her editor that she has a real angle on the Heritage Gala.",
                    "internal_monologue": "Why would Sheriff Martha personally authorize a private beverage delivery for a charity cider table? That smells like a front-page sidebar if I ever saw one.",
                    "offscreen_activity": "Isabel photographs the clerk's Gala catering memo at Creek Tavern and orders one final glass of pinot noir before last call.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. FOUNDERS' ARCHIVE STEPS - CONTINUOUS\n\n"
                "Rain beads along the brass carriage lamp. Clara stands completely still under Damian's gaze, not blinking, her shoulders easing by a fraction of an inch. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_vervain_immunity_gate",
                    75,
                    {"activation_status": "firing", "intensity_level": "silent_block_counter_bluff"},
                    "Damian attempts direct eye-contact compulsion on Clara; obj_vervain_locket silently blocks it and Clara initiates fake compliance",
                    trigger_id="trg_vervain_immunity_gate",
                )
                + "\n\n"
                "CLARA\n"
                "(soft, unhurried)\n"
                "Of course. Silly of me to keep holding onto paperwork after hours.\n\n"
                "She shifts the bourbon tumbler cleanly to her right hand, keeping her right coat pocket tucked beside her hip, and slips her left gloved hand inside her left lapel. She pulls out a crisp, trifold sheet of cream cardstock and presses it neatly into Damian's palm. "
                + sc(
                    "W",
                    "object",
                    "obj_gala_seating_proof",
                    50,
                    {"ownership_possession": "pc_damian", "spatial_location": "founders_archive_steps", "physical_condition": "dry_decoy_seating_chart"},
                    "Clara hands Damian a decoy Heritage Gala seating proof from her left pocket while concealing the 1864 ledger copy in her right",
                )
                + "\n\n"
                "CLARA\n"
                "The table proof for Saturday's Founders' Heritage Gala. The printers misspelled Councilman Penn's middle initial twice, and I promised the committee I would mark it before morning. Funny how people in Bramwell fuss over middle initials when half the nineteenth-century marriage rolls have ink blots wide enough to hide a farm.\n\n"
                "She lifts the crystal glass and takes one unhurried sip, curving her mouth into a faint, luminous smile. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {"psychological_defense": "fake_compliance_bluff_active", "knowledge_gained": "damian_attempted_compulsion_and_failed"},
                    "Clara performs flawless compliance while noting Damian's willingness to override a stranger's will",
                )
                + "\n\n"
                "CLARA\n"
                "Good bourbon, Damian. Really. Smooth oak, bitter finish, nothing better on a quiet Tuesday rain with an old friend. Though you ought to watch your coat shoulders, standing out here like a marble statue waiting for someone to read the plaque.\n\n"
                "At the foot of the limestone stairs, a black umbrella snaps shut. HENRIK (appears late 20s, austere dark overcoat) climbs two steps into the lamp light, his gaze moving straight from Damian's hand on the paper to Clara's calm face. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {"location": "founders_archive_steps", "emotional": "brooding_suspicious -> cold_furious"},
                    "Henrik intervenes on the Archive steps, believing Damian just compelled Clara",
                )
                + "\n\n"
                "HENRIK\n"
                "Mrs. Holloway would hate if you caught a chill out here, Clara. Wait, forgive me, Miss Bell. Are you all right to walk home?\n\n"
                "CLARA\n"
                "(bright, airy)\n"
                "Never better, Henrik. Your brother has terrible manners about the weather, though. Do make sure he returns my seating proof by Friday, or Councilman Penn will spend all of Saturday lecturing me about alphabetical precedent.\n\n"
                "She sets the nearly full bourbon glass squarely on the flat stone rail, snaps her umbrella open with a crisp pop, and glides past Henrik down the wet steps without looking back once.\n\n"
                "HENRIK\n"
                "(low, flat, staring at Damian)\n"
                "That took you less than twenty-four hours. You really cannot leave a single quiet thing alone, can you? Look at her walk away like she just stepped out of a fog, and tell me again you only came home for the autumn leaves."
            )
        },
        "player_handoff": {
            "active_dilemma": "You are holding a decoy Gala seating proof from Clara's LEFT pocket while she deliberately echoed your 'Tuesday rain' joke and walked away untouched; meanwhile Henrik stands two steps below you convinced you just compelled her.",
            "prompt": "How do you play Henrik right now, and do you let him keep believing your compulsion worked?",
        },
    }

    # =========================================================================
    # BEAT 3: Two Brothers, One Archivist
    # =========================================================================
    move_3 = (
        "I fold the cream Gala seating proof neatly into my breast pocket without looking away from Clara's "
        "disappearing umbrella, let a crooked smile surface at the 'Tuesday rain' tell she planted on me, "
        "and saunter two steps down toward Henrik. I ask him smoothly whether he has taken up night-watchman "
        "duty out of saintly concern for Bramwell's municipal staff, or because he is terrified Clara will read "
        "past my 1864 signature to the Halvorsen brother who actually signed the Mill Creek cellar deeds."
    )
    beat_3 = {
        "turn_metadata": {
            "beat_id": 3,
            "scene_title": "Two Brothers, One Archivist",
            "location_id": "loc_founders_archive_steps",
            "in_world_timestamp": "2026-10-29T22:53:00Z",
            "in_world_day_label": "Thursday, Oct 29, 2026 | 10:53 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 minutes",
            "calendar_check": "Advances monotonically +5m to 2026-10-29T22:53:00Z; remains on Founders' Archive steps as Clara departs and Martha's patrol passes.",
            "why_cut_here": "Escalates the brothers' 1864 fault line with physical friction (shattered glass) and cuts the instant Sheriff Martha's cruiser slows outside the iron fence, forcing Damian's next strategic move.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Henrik wants Damian to leave Clara and the town alone before Sheriff Martha connects the Mill Creek attacks to Halvorsen Manor; Damian wants to expose Henrik's hypocrisy and keep the board open.",
                    "what_if_they_fail": "If they keep brawling on Main Street, Sheriff Martha confirms TWO Halvorsen men are back in town and tightens the Council noose before Saturday's Gala.",
                    "why_now": "Clara just left with unknown leverage and Sheriff Martha's cruiser headlights are sweeping the Archive steps.",
                },
                "value_charge_flip": "covert_return: concealed -> exposed_to_sheriff",
                "active_opposition_and_clock": "Sheriff Martha literally rolling past the steps in her cruiser; 48 hours until the Founders' Heritage Gala.",
                "someone_behaves_badly": "Henrik deliberately sweeps Clara's untouched bourbon tumbler off the stone balustrade so it shatters across the wet granite, dropping his saintly composure out of raw anger.",
            },
            "core_problem": "Henrik insists restraint will keep 1864 buried; Damian insists Henrik's moral sermon is just guilt wearing a cleaner coat.",
            "pressure_and_dilemma": "Both brothers share a mortal exposure to Sheriff Martha's Council vault, yet neither trusts the other to handle Clara or the 1864 records.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara is safely inside her apartment four blocks away with her locket intact; Martha wears a vervain-lined silver pin on her uniform lapel.",
                },
                {
                    "trigger_id": "trg_isabel_selective_amnesia",
                    "status": "active_latent",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Isabel remains at Creek Tavern; trigger awaits the exact 1864 cellar fire cue.",
                },
            ],
            "who_knows_what": {
                "npc_henrik": {
                    "knows": [
                        "Damian mentioned the 1864 signature and Mill Creek cellar deeds aloud",
                        "Sheriff Martha just spotted both brothers standing beside broken crystal on the Archive steps",
                    ],
                    "falsely_believes": [
                        "Damian successfully compelled Clara moments ago and took a harmless page to cover his tracks"
                    ],
                    "hides": [
                        "He actually visited the Archive last week under a quiet pretext to check whether the 1864 cellar manifest was still sealed"
                    ],
                    "must_not_know": [
                        "Clara faked compliance and kept the 1864 parish copy",
                        "Damian compelled Isabel three nights ago",
                    ],
                    "nested_tom": [
                        "Henrik believes Damian is chasing thrill and vanity, while quietly fearing Damian noticed how lonely easy obedience has made him"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Two Halvorsen brothers are standing outside the Founders' Archive after closing over a smashed whiskey glass",
                        "Two unexplained animal attacks occurred near Mill Creek this week",
                    ],
                    "falsely_believes": [
                        "Damian and Henrik are coordinating tightly rather than feuding"
                    ],
                    "hides": [
                        "She is already running their license plates and increasing the Saturday Gala vervain punch dose"
                    ],
                    "must_not_know": [
                        "Damian compelled Isabel to track Founders' Council meetings"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Damian tried to compel her and failed",
                        "Henrik arrived immediately and spoke with stiff urgency",
                    ],
                    "falsely_believes": [
                        "Henrik came only to protect Damian's secret rather than to protect her"
                    ],
                    "hides": [
                        "She is spreading the 1864 parish photocopy on her kitchen table beside her grandmother's old letters"
                    ],
                    "must_not_know": [
                        "Sheriff Martha just saw both brothers outside her workplace"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Creek Tavern is calling last drinks in forty-five minutes"
                    ],
                    "falsely_believes": [
                        "Her missing Tuesday hours were ordinary exhaustion"
                    ],
                    "hides": [
                        "Her photographed Gala catering invoice"
                    ],
                    "must_not_know": [
                        "Sheriff Martha just clocked both Halvorsen brothers on Main Street"
                    ],
                },
            },
            "cause_and_effect": "Beat 2 (Clara fakes compliance and leaves Henrik believing Damian compelled her) -> Because Damian needles Henrik about the 1864 Mill Creek cellar deeds, Henrik loses his cool and smashes the bourbon glass right as Sheriff Martha's cruiser rolls past -> Martha now realizes TWO Halvorsen vampires are active in Bramwell Crossing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Deliver a long tearful lecture about morality and swear to stop Damian.",
                    "original_chosen_reaction": "Sweep the untouched bourbon tumbler off the stone rail in a flare of petty, uncharacteristic temper, then pierce straight through Damian's swagger by pointing out how bored Damian is of women who bend on command.",
                    "new_light_reframe": "Reveals Henrik's own crack under pressure AND lands an unspoken emotional cut on Damian's real hunger for someone uncompelled.",
                    "voice_fingerprint_check": "Short, scalpel-sharp indictments with dry brotherly intimacy.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "obvious_cliche_reaction": "Jump out of the cruiser waving a vervain stake and threatening arrest.",
                    "original_chosen_reaction": "Roll down the passenger window six inches in the rain, offer syrupy Virginia hospitality about homecoming boys breaking glassware on county granite, and invite them both to Saturday's Gala cider table with chilling civility.",
                    "new_light_reframe": "Establishes Sheriff Martha as a terrifyingly patient Southern hunter who smiles while loading the trap.",
                    "voice_fingerprint_check": "Warm civic cadence laced with subtle threats about county property and Saturday punch.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Henrik's dig about boredom and easy obedience lands uncomfortably close to a century-old ache he refuses to name.",
                    "whole_life_pressure": "Sheriff Martha's sudden appearance shifts the Gala timeline from loose play to active tactical counter-moves.",
                    "sensory_perceptions": {
                        "sight": "Crystal shards scattering across wet granite, amber cruiser fog lights sweeping through rain, Sheriff Martha's steady silhouette behind the passenger glass.",
                        "hearing": "The sharp crack of breaking crystal, wet tires hissing to a halt along the curb, the hum of an idling V8 engine.",
                        "touch_and_kinesthetics": "Cold rain mist blowing sideways onto his cuffs, the folded decoy seating proof stiff inside his breast pocket.",
                        "smell": "Spilled bourbon evaporating in rainwater, hot brake pads, and a sharp hint of vervain from Martha's uniform collar.",
                        "taste": "Wet autumn air.",
                    },
                    "triggered_memories": [
                        "Sheriff Martha's grandfather standing on this exact square with a lantern and a ledger in 1954."
                    ],
                    "emotions": {
                        "surface_emotion": "Sardonic, unruffled poise",
                        "hidden_underlying_emotion": "Irritated recognition that both Henrik and Martha just tightened the board",
                    },
                    "needs": [
                        "Read Martha's real level of preparedness",
                        "Move on an intelligence asset inside the Council before Friday",
                    ],
                    "intentions": "Gauge Martha's parting volley and decide his next stop before midnight.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Raw humiliation that Damian can still provoke him into breaking glass like a boy.",
                    "whole_life_pressure": "He left the manor back gate unlatched in his rush to follow Damian.",
                    "sensory_perceptions": {
                        "sight": "Whiskey foaming into dark stone seams, Sheriff Martha's cruiser rolling up to the brass fence.",
                        "hearing": "The cruiser window motor whirring down.",
                        "touch_and_kinesthetics": "Stinging wet knuckles where he swept the glass off the ledge.",
                        "smell": "Peaty bourbon and exhaust fumes.",
                        "taste": "Iron-dry frustration.",
                    },
                    "triggered_memories": [
                        "Signing the 1864 Mill Creek cellar deed with trembling hands while their father watched."
                    ],
                    "emotions": {
                        "surface_emotion": "Rigid, clipped self-control",
                        "hidden_underlying_emotion": "Ashamed anger that he lost his temper right in front of the Sheriff",
                    },
                    "needs": [
                        "Smooth over the cruiser stop without arousing further heat",
                        "Keep Damian from dragging Clara deeper into Council crossfire",
                    ],
                    "intentions": "Deflect Martha politely and force Damian back toward the manor.",
                    "internal_monologue": "Brilliant, Henrik. Smash a crystal glass right as Martha pulls up to the curb. Play civil, keep your eyes off her lapel pin, and figure out what Damian actually took off Clara.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Cold hunter satisfaction clicking into place as her single-rogue theory collapses into a far bigger catch.",
                    "whole_life_pressure": "Her cruiser heater smells faintly of burnt dust and needs a belt replacement before November.",
                    "sensory_perceptions": {
                        "sight": "Two pale, impeccably dressed Halvorsen men standing over shattered crystal on county steps.",
                        "hearing": "Rain hammering the cruiser roof and the faint crunch of glass under Henrik's boot.",
                        "touch_and_kinesthetics": "Warm plastic wheel under her left wrist, heavy silver-and-vervain badge pin cool against her sternum.",
                        "smell": "Bourbon drifting right into the open window and wet wool.",
                        "taste": "Mint fading on her tongue.",
                    },
                    "triggered_memories": [
                        "Looking at the 1864 tintype in the courthouse lockbox showing two brothers who have not aged a week."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, neighborly Southern amusement",
                        "hidden_underlying_emotion": "Ice-cold tactical alarm: there are TWO of them",
                    },
                    "needs": [
                        "Confirm both Halvorsen brothers plan to attend Saturday's Heritage Gala",
                        "Avoid tipping her hand before the vervain punch trap is set",
                    ],
                    "intentions": "Deliver a friendly warning about county steps and confirm their Saturday RSVP.",
                    "internal_monologue": "Both of them. Standing under the Archive lamp like they own the deeds again. Smile wide, Martha, mention Saturday's cider, and double the tincture batch first thing tomorrow morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Delayed rush of nerves now that she is behind a deadbolted door.",
                    "whole_life_pressure": "The radiator pipe by her bookshelf is hissing steam onto her wool rug.",
                    "sensory_perceptions": {
                        "sight": "The 1864 parish photocopy illuminated beside her desk lamp, the unmistakable Halvorsen flourish in black ink.",
                        "hearing": "Rain tapping her second-floor window above the printshop.",
                        "touch_and_kinesthetics": "Warm brass locket resting in her palm as she checks the dried vervain leaves inside.",
                        "smell": "Printer ink from downstairs and wet wool coat.",
                        "taste": "Lingering smoky bourbon.",
                    },
                    "triggered_memories": [
                        "The exact shift in Damian's expression when she said 'Tuesday rain' back to him."
                    ],
                    "emotions": {
                        "surface_emotion": "Focused scholarly intensity",
                        "hidden_underlying_emotion": "Unsettling exhilaration that she outplayed a predator and wants to know why he didn't search her pockets",
                    },
                    "needs": ["Cross-check the 1864 Mill Creek deeds against the parish signature tomorrow"],
                    "intentions": "Lock the photocopy inside her floorboard tin and keep the locket filled with fresh vervain.",
                    "internal_monologue": "He noticed the left pocket. I saw his mouth twitch right before Henrik walked up. Which means tomorrow he comes back without the parlor trick, and I had better know what happened in that cellar before he does.",
                    "offscreen_activity": "Clara deadbolts her apartment above the printshop, pulls the real 1864 parish copy from her right coat pocket, and lays it beside her grandmother's bound notebooks under her desk lamp.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Restless compulsion pulling her attention toward anyone connected to the Founders' Council.",
                    "whole_life_pressure": "Her phone battery is down to nine percent and she left her charger at the Chronicle desk.",
                    "sensory_perceptions": {
                        "sight": "Red ink circles around three Council names on her legal pad.",
                        "hearing": "Bartender Garrett Boone flipping stools up in the back corner.",
                        "touch_and_kinesthetics": "Cool paper napkin damp under her wineglass.",
                        "smell": "Bleach water and cherry wood polish.",
                        "taste": "Dry pinot finish.",
                    },
                    "triggered_memories": [
                        "A brief, sunlit memory of interviewing Martha last summer before Martha's smile went chilly."
                    ],
                    "emotions": {
                        "surface_emotion": "Wry, caffeinated ambition",
                        "hidden_underlying_emotion": "Vague loneliness masquerading as deadline adrenaline",
                    },
                    "needs": ["Get one real on-the-record lead before Saturday's Gala"],
                    "intentions": "Nurse her final glass at the bar for thirty more minutes in case Damian appears.",
                    "internal_monologue": "Forty minutes to last call. If Damian Halvorsen really knows who owns the unlisted catering shell company, he is cutting it awfully fine.",
                    "offscreen_activity": "Isabel spreads her annotated Founders' Council zoning packet along the Creek Tavern bar while Garrett Boone begins closing the back room.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. FOUNDERS' ARCHIVE STEPS - CONTINUOUS\n\n"
                "Henrik does not flinch at the mention of Mill Creek. With one flat flick of his wrist, he sweeps Clara's untouched bourbon tumbler off the limestone rail. Crystal shatters across the wet steps. "
                + sc(
                    "W",
                    "object",
                    "obj_bourbon_glass_clara",
                    50,
                    {"physical_condition": "shattered_on_steps", "spatial_location": "founders_archive_steps"},
                    "Henrik deliberately knocks the bourbon glass off the stone rail in a burst of rare temper",
                )
                + "\n\n"
                "HENRIK\n"
                "I signed those deeds to keep a rope off your neck in eighteen sixty-four, Damian. Do not rewrite ancient history because you are embarrassed to be caught playing parlor tricks on a county employee.\n\n"
                "He steps up one stair, rain dripping off his dark collar, voice dropping to a razor edge. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {"emotional": "cold_furious -> cutting_honest", "social_relational": "challenges_damian_hollow_control"},
                    "Henrik exposes the unspoken loneliness behind Damian's compulsion games",
                )
                + "\n\n"
                "HENRIK\n"
                "Two hikers nearly bled out by Mill Creek since Monday. Sheriff Martha pulled the courthouse ledger out of cold storage yesterday afternoon. And you think the smart move is marching up here with crystal glassware to wipe the mind of the one woman in Bramwell who actually reads the town vaults?\n\n"
                "Henrik glances down at the wet shards, then back up at Damian's face.\n\n"
                "HENRIK\n"
                "Look at yourself. You did not even need whatever paper she handed you. You are just bored to death of people folding the second you ask, and it drives you crazy when somebody looks back with a pulse.\n\n"
                "Headlights sweep slowly across the wrought-iron fence. An unmarked county cruiser rolls to a smooth stop at the curb. The passenger window hums down six inches, revealing SHERIFF MARTHA (46) in dry navy wool, resting one elbow casually on the door frame. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_sheriff_martha",
                    50,
                    {"location": "founders_archive_steps_curb", "cognitive_beliefs": "confirms_both_halvorsen_brothers_in_town"},
                    "Sheriff Martha spots Damian and Henrik together outside the Archive over shattered glass",
                )
                + "\n\n"
                "SHERIFF MARTHA\n"
                "Well now. Either Bramwell's real estate market is booming after eleven, or the Halvorsen boys forgot we have an open-container ordinance on Main Street.\n\n"
                "HENRIK\n"
                "(instant smooth civility)\n"
                "Evening, Sheriff. My fault entirely. My elbow caught a glass on the ledge. I will sweep it up before morning.\n\n"
                "SHERIFF MARTHA\n"
                "Do not trouble your dry cleaning, Henrik. County crew comes through at six. Just nice to see both of you home for the Heritage Gala Saturday night. "
                + sc(
                    "W",
                    "group_or_faction",
                    "grp_founders_council",
                    50,
                    {"alert_level": "elevated -> high_two_targets_confirmed"},
                    "Martha updates her mental threat picture from one rogue vampire to both Halvorsen brothers",
                )
                + "\n"
                "We are doing spiced orchard cider under the pavilion this year. Old founding-family recipe. You boys make sure you stop by the punch table and say hello.\n\n"
                "Her smile stays warm and unhurried as the tinted glass glides back up. Red taillights drift away down the glistening street.\n\n"
                "HENRIK\n"
                "(barely audible)\n"
                "She knows there are two of us now. Come back to the manor, Damian, before you turn Saturday into another fire."
            )
        },
        "player_handoff": {
            "active_dilemma": "Sheriff Martha just confirmed both Halvorsen brothers are in town and pointedly invited you to Saturday's 'old founding-family recipe' cider table; Henrik wants you to retreat to the manor, while Isabel is still sitting at Creek Tavern before last call.",
            "prompt": "Do you follow Henrik back to Halvorsen Manor, or slip away to Creek Tavern to turn Isabel into an active intelligence probe inside the Founders' Council?",
        },
    }

    # =========================================================================
    # BEAT 4: The Silver-Glass Protocol (PLANTS NEW TRIGGER #1: trg_isabel_silver_cufflink_tell)
    # =========================================================================
    move_4 = (
        "I leave Henrik stewing beside the broken glass and stroll into Creek Tavern twenty minutes before last "
        "call, sliding onto the empty stool beside Isabel as she marks up a Founders' Council zoning packet over "
        "pinot noir. I lightly tap the rim of her wineglass, wait for her sharp eyes to lock onto mine, and weave "
        "a precision compulsion over her existing amnesia: her journalist's wit stays completely intact, yet "
        "whenever she sits across from any Founders' Council member holding wine or bourbon she will feel an "
        "irresistible urge to ask one politely lethal question about the 1864 land deeds and leave a coded "
        "thirty-minute voice memo on my burner number detailing their exact physical tell, pausing automatically "
        "if her source faces real physical danger or if Clara directly asks her to back off."
    )
    beat_4 = {
        "turn_metadata": {
            "beat_id": 4,
            "scene_title": "The Silver-Glass Protocol",
            "location_id": "loc_creek_tavern",
            "in_world_timestamp": "2026-10-29T23:35:00Z",
            "in_world_day_label": "Thursday, Oct 29, 2026 | 11:35 PM",
        },
        "author_simulation": {
            "time_step_duration": "42 minutes",
            "calendar_check": "Advances monotonically +42m to 2026-10-29T23:35:00Z (25 minutes before Creek Tavern midnight last call); spatial transition from Archive steps to Creek Tavern verified.",
            "why_cut_here": "Plants the multi-clause conditional compulsion trigger trg_isabel_silver_cufflink_tell while keeping Isabel's sharp intellect intact; cuts right when Isabel asks the chilling question about her blank Tuesday night.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants a smart, autonomous eyes-and-ears probe inside the Founders' Council before Saturday's Gala; Isabel wants a career-making Council scoop and to test whether Damian is flirting or using her.",
                    "what_if_they_fail": "Without inside Council intel, Damian walks blind into Sheriff Martha's Saturday trap; yet stacking a second compulsion on Isabel creates a volatile collision with her selective amnesia.",
                    "why_now": "Sheriff Martha just clocked both brothers and Creek Tavern closes in twenty-five minutes.",
                },
                "value_charge_flip": "tactical_leverage: + -> double_edged_volatile",
                "active_opposition_and_clock": "44.5 hours to Founders' Heritage Gala; colliding compulsions now stacked on Isabel's intact analytical mind.",
                "someone_behaves_badly": "Isabel calls out Damian's ego to his face before the compulsion seats, and even afterward refuses to be handled like a soft toy.",
            },
            "core_problem": "Damian can engineer Isabel's behavior with surgical elegance, yet the very ease of her compliance highlights how hollow a rigged victory feels compared to Clara's unyielding eyes.",
            "pressure_and_dilemma": "Isabel is Damian's sharpest window into the Founders' Council, but steering her directly at Council members pushes her straight toward Sheriff Martha's 1864 cellar fire cue.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Does not protect Isabel (she wears no vervain), so Damian's new compulsion takes cleanly.",
                },
                {
                    "trigger_id": "trg_isabel_selective_amnesia",
                    "status": "active_latent",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "COLLISION ARMED: Stacking trg_isabel_silver_cufflink_tell onto Isabel drives her to interrogate Council members on 1864 land deeds, drastically raising the odds Sheriff Martha drops the 1864 cellar fire fracture cue.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "active_latent",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Newly planted via inline rule_or_effect: glass-context gated, 30-minute burner memo delay, dual safety exceptions (source physical danger OR Clara's direct request).",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Damian just gave her a private burner number for late-breaking Council tips",
                        "She suddenly feels crystal-clear editorial certainty that pressing Council members over drinks about 1864 land deeds will crack the story",
                        "Her ankle boots had Mill Creek mud on them Wednesday morning with no clear memory of Tuesday after eleven",
                    ],
                    "falsely_believes": [
                        "The sudden urge to press Council members over wine and report their tells to Damian is her own brilliant investigative instinct"
                    ],
                    "hides": [
                        "A quiet unease about the faded smudge on her trench-coat cuff from Tuesday night"
                    ],
                    "must_not_know": [
                        "Damian is a vampire who just layered a second compulsion onto her mind",
                        "Sheriff Martha plans to spike Saturday's Gala punch with vervain",
                    ],
                    "nested_tom": [
                        "Isabel thinks Damian believes she is an easy small-town reporter he can charm for gossip, and intends to out-report him on her own terms"
                    ],
                },
                "npc_garrett_boone": {
                    "knows": [
                        "The dark-haired Halvorsen visitor buys top-shelf bourbon and talks very quietly to Isabel near closing"
                    ],
                    "falsely_believes": [
                        "They are having an ordinary late-night journalistic fling"
                    ],
                    "hides": [
                        "He owes Councilman Penn two months of back rent on the tavern patio lease"
                    ],
                    "must_not_know": [
                        "Any supernatural compulsion occurred two yards from his beer taps"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "The 1864 Halvorsen signature matches Damian's hand and Henrik also appears in the 1864 parish margin"
                    ],
                    "falsely_believes": [
                        "Damian returned to Halvorsen Manor with Henrik after she left"
                    ],
                    "hides": [
                        "Her locked floorboard tin containing the 1864 parish photocopy"
                    ],
                    "must_not_know": [
                        "Damian just planted a compulsion on Isabel that includes Clara herself as a safety override"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Damian walked away into the rain instead of returning to Halvorsen Manor"
                    ],
                    "falsely_believes": [
                        "Damian went straight back to prowl near Clara's apartment or feed near the creek"
                    ],
                    "hides": [
                        "He is checking the manor cellar for old family maps before Damian gets to them"
                    ],
                    "must_not_know": [
                        "Damian just deployed Isabel as a compelled Council informant"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Both Halvorsen brothers are in Bramwell Crossing"
                    ],
                    "falsely_believes": [
                        "The Halvorsen brothers are still unaware of her vervain cider plan"
                    ],
                    "hides": [
                        "She just texted Councilman Penn to schedule a Friday afternoon check-in at the Blue Ridge Inn"
                    ],
                    "must_not_know": [
                        "Isabel has been compelled to hunt Council members over drinks"
                    ],
                },
            },
            "cause_and_effect": "Beat 3 (Sheriff Martha confirms both brothers and drops a veiled Gala cider warning) -> Because Damian needs live intel inside the Founders' Council without exposing himself, he layers trg_isabel_silver_cufflink_tell onto Isabel at Creek Tavern -> Isabel leaves armed to grill Councilman Penn over Friday wine, placing her on a direct collision course with Martha's 1864 cellar fire cue.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Turn blank-eyed, chant 'Yes, master, I will obey,' and lose all personality.",
                    "original_chosen_reaction": "Rib Damian sharply about arrogant men trying to assign her story angles, absorb the compulsion seamlessly into her own competitive newsroom pride, then blindside him with a wry, unsettlingly observant question about her blank Tuesday night.",
                    "new_light_reframe": "Proves her intellect remains completely intact while planting an eerie crack in his confidence before the amnesia even breaks.",
                    "voice_fingerprint_check": "Brisk newsroom banter, sharp follow-ups, civic cynicism, and dry flirtation distinct from Clara's archival poise.",
                },
                {
                    "character_id": "npc_garrett_boone",
                    "obvious_cliche_reaction": "Stare suspiciously or spout exposition about vampires.",
                    "original_chosen_reaction": "Call last-call politely while wiping down oak bar brass and cracking a dry joke about reporters never leaving on time.",
                    "new_light_reframe": "Grounds the gothic compulsion in lived-in Virginia tavern reality.",
                    "voice_fingerprint_check": "Laconic, practical blue-collar bar rhythm.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp contrast between how smoothly Isabel's pupils accept his will versus Clara's immovable stare an hour ago; a faint, unwanted sense of hollowness beneath the tactical win.",
                    "whole_life_pressure": "Less than forty-five hours before Saturday's Gala cider trap goes live.",
                    "sensory_perceptions": {
                        "sight": "Amber bar mirror glow, yellow highlighter bleeding across Isabel's Council zoning sheet, the smooth dilution of tension around Isabel's pupils as the compulsion seats.",
                        "hearing": "Old country steel guitar low on the jukebox, ice settling in a wash basin, the crisp tap of his fingernail on thin wineglass.",
                        "touch_and_kinesthetics": "Warm lacquered walnut bar under his forearm, cool paper business card with his burner digits sliding across polished wood.",
                        "smell": "Pinot noir, lemon dish soap, rain-damp wool, and Isabel's cedar-and-bergamot perfume.",
                        "taste": "Clean whiskey warmth.",
                    },
                    "triggered_memories": [
                        "Clara setting an almost-full glass down on wet limestone and saying 'Tuesday rain' with a smile that wasn't his."
                    ],
                    "emotions": {
                        "surface_emotion": "Velvet charm and amused command",
                        "hidden_underlying_emotion": "Restless dissatisfaction that rigging a brilliant woman's mind still feels thinner than earning five honest minutes from Clara",
                    },
                    "needs": [
                        "Secure inside intelligence on Sheriff Martha's Saturday Gala preparations",
                        "Keep Isabel's Tuesday amnesia sealed",
                    ],
                    "intentions": "Seat the conditional protocol cleanly and slip out before last call.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "trg_isabel_selective_amnesia suppresses Tuesday's fangs while the newly seated trg_isabel_silver_cufflink_tell instantly reframes Damian's verbal architecture as her own thrilling editorial inspiration.",
                    "whole_life_pressure": "Her phone is at seven percent and her Sunday Chronicle deadline looms.",
                    "sensory_perceptions": {
                        "sight": "Damian's dark, dangerously attentive eyes inches across the bar, the crisp unmarked card bearing a local burner number.",
                        "hearing": "The clean chime of his nail against her glass rim and Garrett calling twenty minutes to close.",
                        "touch_and_kinesthetics": "A sudden warm buzz of certainty spreading behind her temples as she clicks her ballpoint pen.",
                        "smell": "Rain off his leather jacket, oak-aged bourbon, and warm tavern cedar.",
                        "taste": "Dry red wine.",
                    },
                    "triggered_memories": [
                        "Interviewing a county treasurer in Roanoke who gave away a bribery scheme solely by spinning his wedding band over scotch.",
                        "An odd, half-formed sensory flicker of cold wet alley brick from Tuesday night that dissolves before it can sharpen.",
                    ],
                    "emotions": {
                        "surface_emotion": "Sparkling, sharp-tongued thrill",
                        "hidden_underlying_emotion": "A tiny, stubborn sliver of unease over the missing three hours of Tuesday night",
                    },
                    "needs": [
                        "Pin Councilman Penn down over drinks Friday afternoon",
                        "Keep her romantic intrigue with Damian sharp without losing editorial control",
                    ],
                    "intentions": "Accept the burner number, rationalize the 1864 deed angle as her own coup, and test Damian about Tuesday night before he leaves.",
                    "internal_monologue": "Lord, he has a nerve sliding in at last call acting like my managing editor. Except wait, asking Penn about the 1864 land deeds over pinot at the Blue Ridge Inn tomorrow is genuinely brilliant. Still, why can I remember his bourbon order from Tuesday and not a single step of my walk home?",
                },
                {
                    "character_id": "npc_garrett_boone",
                    "entity_type": "human",
                    "unconscious_effects": "Habitual small-town bartender discretion honed over twelve years of pouring for councilors and reporters alike.",
                    "whole_life_pressure": "His barback called out sick for Friday's dinner rush.",
                    "sensory_perceptions": {
                        "sight": "Two good-looking trouble magnets leaning close at the far end of the walnut rail.",
                        "hearing": "Low murmurs drowned out by the dishwasher steam cycle.",
                        "touch_and_kinesthetics": "Damp bar towel looped across his palm.",
                        "smell": "Bleach, stale hops, and rain blowing under the front door.",
                        "taste": "Flat club soda.",
                    },
                    "triggered_memories": [
                        "Isabel closing down the bar twice last month while chasing the bridge-contract story."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, unbothered friendliness",
                        "hidden_underlying_emotion": "Mild fatigue wanting to lock up by twelve-fifteen",
                    },
                    "needs": ["Close the register on time without rushing good tippers"],
                    "intentions": "Give a friendly fifteen-minute warning and wipe down the taps.",
                    "internal_monologue": "Twenty minutes till I pull the neon plug. Whatever story Isabel is chasing off the Halvorsen boy, she can finish it on the sidewalk.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical archival curiosity overriding her sensible urge to stay out of Halvorsen business.",
                    "whole_life_pressure": "She set her alarm for six-thirty to finish county payroll filings before the Archive opens.",
                    "sensory_perceptions": {
                        "sight": "Marginalia from 1864 noting eleven names sealed after the October cellar fire.",
                        "hearing": "Distant wind rattling the printshop awning downstairs.",
                        "touch_and_kinesthetics": "Cool wool blanket pulled around her shoulders.",
                        "smell": "Chamomile steam and old notebook glue.",
                        "taste": "Bitter herb tea.",
                    },
                    "triggered_memories": [
                        "Henrik's polite, haunted face at the bottom of the steps."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet determination",
                        "hidden_underlying_emotion": "Uneasy fascination with the contradiction between Damian's swagger and his restraint when she walked away",
                    },
                    "needs": ["Verify whether the Halvorsen estate map matches the 1864 cellar footprint"],
                    "intentions": "Rest tonight and wait to see whether Damian shows up at the Archive or sends an invitation tomorrow.",
                    "internal_monologue": "Eleven names struck out in the same week Damian Halvorsen signed the parish roll. Tomorrow I find out which brother is lying and which one is merely surviving it.",
                    "offscreen_activity": "Clara transcribes the 1864 cellar-fire margin notes into her private ledger and locks both documents inside her apartment floorboard tin before going to sleep.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Restless vigilance keeping him awake in the unlit manor library.",
                    "whole_life_pressure": "The Gala committee expects confirmation of Halvorsen Manor's honorary table seating by Friday noon.",
                    "sensory_perceptions": {
                        "sight": "Dust motes hanging above the glass map case in the library.",
                        "hearing": "Old cedar beams creaking in the October wind.",
                        "touch_and_kinesthetics": "Dry leather spine of an 1860s estate atlas beneath his fingertips.",
                        "smell": "Beeswax polish and cold fireplace ash.",
                        "taste": "Nothing.",
                    },
                    "triggered_memories": [
                        "Damian slamming the library doors in 1864 before the town bells started."
                    ],
                    "emotions": {
                        "surface_emotion": "Brooding stillness",
                        "hidden_underlying_emotion": "Lonely dread that he will lose his brother all over again this weekend",
                    },
                    "needs": ["Keep the original 1864 Halvorsen estate map out of Council hands"],
                    "intentions": "Wait up in the library until Damian gets back and demand to know what he took from Clara.",
                    "internal_monologue": "He did not come straight back. Which means he is either drinking his way through Creek Tavern or setting a fire I will have to put out by Saturday.",
                    "offscreen_activity": "Henrik checks the Halvorsen Manor library vault to confirm the original 1864 estate map is intact, then waits by the unlit hearth.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined hunter focus tightening every logistical detail ahead of Saturday.",
                    "whole_life_pressure": "Her deputy roster is short one night officer for the Gala perimeter.",
                    "sensory_perceptions": {
                        "sight": "Text confirmation glowing on her desk phone from Councilman Arthur Penn.",
                        "hearing": "Wall clock ticking inside the quiet sheriff's station.",
                        "touch_and_kinesthetics": "Cool brass pen rolling between her fingers.",
                        "smell": "Floor wax and stale coffee.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Her grandfather's rule: never corner a Halvorsen alone in the dark when you can pour him a drink in front of eighty witnesses."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp operational calm",
                        "hidden_underlying_emotion": "Grim satisfaction that Saturday's trap is sealed",
                    },
                    "needs": ["Brief Councilman Penn tomorrow afternoon on the double-strength cider batch"],
                    "intentions": "Meet Arthur Penn at the Blue Ridge Inn at four o'clock Friday to finalize the Gala punch table.",
                    "internal_monologue": "Arthur talks too much after his second cabernet, so I will keep tomorrow's briefing short and make sure he never breathes a word to the press.",
                    "offscreen_activity": "Sheriff Martha texts Councilman Arthur Penn to confirm a 4:00 PM Friday logistics meeting at the Blue Ridge Inn regarding the Saturday Gala cider delivery.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. CREEK TAVERN - NIGHT\n\n"
                "Low amber bar lights reflect off dark walnut. GARRETT BOONE (38) rinses pint glasses at the far end as ISABEL rests her pen beside a highlighted Council zoning packet.\n\n"
                "ISABEL\n"
                "You know, most men who show up twenty minutes before last call at least pretend they want my company before they start pitching my beat.\n\n"
                "She turns on the barstool to face Damian directly, amused defiance glinting in her expression until his gaze holds steady over the rim of her glass. Her chin tilts a millimeter; the playful scoff dissolves into sudden, laser-bright focus. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_isabel_silver_cufflink_tell",
                    75,
                    {
                        "name": "Isabel's Silver-Glass Confession Loop",
                        "activation_status": "active",
                        "targets": ["npc_isabel"],
                        "condition": "Whenever Isabel sits across from any Founders' Council member holding wine or bourbon, she feels an urgent journalistic compulsion to ask one politely lethal follow-up question about the 1864 land deeds and leave a coded voice memo on Damian's burner phone within 30 minutes detailing their exact tell.",
                        "exceptions": [
                            "Pauses automatically if her source faces imminent physical danger",
                            "Pauses immediately if Clara directly asks Isabel to stop digging",
                        ],
                        "hard_invariants": [
                            "Isabel retains full analytical intelligence, editorial pride, and sharp wit; she rationalizes the urge as Pulitzer-grade instinct rather than blind obedience"
                        ],
                        "intensity_driver": "Escalates during pre-Gala social drinks and collides dangerously with trg_isabel_selective_amnesia",
                        "cooldown_or_timer_hours": 6.0,
                    },
                    "Damian plants a multi-clause conditional intelligence compulsion on Isabel while leaving her critical intellect intact",
                    trigger_id="trg_isabel_silver_cufflink_tell",
                    targets=["npc_isabel"],
                )
                + "\n\n"
                "ISABEL\n"
                "(bright, tapping her pen against the zoning map)\n"
                "Wait. Actually, hold on. Stop smirking like you just invented journalism, because that is genuinely good. Arthur Penn drinks Virginia cabernet at the Blue Ridge Inn every Friday afternoon like clockwork.\n\n"
                "She slides Damian's plain white burner card neatly behind her press badge inside her notebook. "
                + sc(
                    "W",
                    "object",
                    "obj_damian_burner_phone",
                    25,
                    {"functional_or_digital_state": "linked_to_isabel_memo_drop", "ownership_possession": "pc_damian"},
                    "Isabel stores Damian's burner number for coded post-interview voice memos",
                )
                + "\n\n"
                "ISABEL\n"
                "If I ask him cleanly over a glass of red why the eighteen sixty-four land deeds still sit inside a private Council trust instead of Clara's municipal vault, he is going to twitch before he finishes his pour. And I am not burning a source if things turn ugly, understand? If someone looks scared for their skin, or if Clara tells me to back off her archive, I hold the tape.\n\n"
                "GARRETT BOONE\n"
                "(calling down the bar, dry)\n"
                "Fifteen minutes, Isabel. County council can keep its dirty laundry until Friday.\n\n"
                "ISABEL\n"
                "Ten more minutes, Garrett, and I will tip like a senator.\n\n"
                "She pivots back to Damian, her tone dropping lower, warm and teasing, while her fingers idly rub a faint rust-colored speck near her left cuff. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {"emotional": "thrilled_conflicted -> sharp_intrigued_uneasy", "cognitive_beliefs": "rationalizes_compulsion_as_own_breakthrough"},
                    "Isabel internalizes the planted protocol as her own sharp strategy while noticing a physical gap from Tuesday night",
                )
                + "\n\n"
                "ISABEL\n"
                "Though since we are trading favors, Mr. Halvorsen, answer me one odd thing before Garrett kicks us onto the wet brick. Tuesday night right here, you ordered two neat bourbons, we walked out toward the creek bridge, and the next thing I remember is waking up Wednesday morning with mud on my heels and a blank tape recorder.\n\n"
                "She leans closer, half-flirting, half-interrogating, studying his eyes with startling clarity.\n\n"
                "ISABEL\n"
                "Tell me I just had a spectacularly reckless evening, Damian, and not that you are the sort of man who edits a reporter's notes when she gets too close."
            )
        },
        "player_handoff": {
            "active_dilemma": "The Silver-Glass Protocol is cleanly seated and Isabel is already targeting Councilman Penn for Friday drinks, yet her intact mind just noticed the muddy gap from Tuesday night and challenged you point-blank.",
            "prompt": "Do you fast-forward past Friday afternoon to monitor the burner memo and invite Clara to Halvorsen Manor on your own terms, or stay to smooth over Isabel's Tuesday suspicion first?",
        },
    }

    # =========================================================================
    # BEAT 5: Twenty Hours of Quiet Fallout (STRATEGIC TIME-SKIP +19h40m -> Friday Evening)
    # =========================================================================
    move_5 = (
        "I laugh off Isabel's Tuesday question with a velvet deflection about bad cabernet and brisk October air, "
        "then fast-forward to Friday evening at seven-fifteen. Waiting out the twilight inside Halvorsen Manor's "
        "library with a single-barrel decanter and my burner phone face-up on the mahogany table, I listen for any "
        "coded voice memo from Isabel while awaiting Clara, whom I invited over with a brief handwritten note "
        "offering to let her inspect an original 1864 Halvorsen estate map, deliberately leaving the tall parlor "
        "doors wide open so she knows she can walk right back down the gravel drive whenever she chooses."
    )
    beat_5 = {
        "turn_metadata": {
            "beat_id": 5,
            "scene_title": "Twenty Hours of Quiet Fallout",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-10-30T19:15:00Z",
            "in_world_day_label": "Friday, Oct 30, 2026 | 7:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 40 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances monotonically +19h40m from Thu Oct 29 23:35Z to Fri Oct 30 19:15Z (24h before Saturday's Founders' Heritage Gala); spatial placement moves cleanly to Halvorsen Manor library.",
            "why_cut_here": "Pays off the off-screen firing of trg_isabel_silver_cufflink_tell (revealing Sheriff Martha's vervain punch plot!) and immediately brings Clara through the unlocked doors carrying the real 1864 parish copy.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants the unvarnished truth behind the 1864 signature without mind tricks; Damian wants to test whether open honesty earns what compulsion could not buy.",
                    "what_if_they_fail": "If Damian lies clumsily or reaches for her locket, Clara takes the parish log straight to Sheriff Martha twenty-four hours before the Gala.",
                    "why_now": "Isabel's burner memo just exposed Sheriff Martha's vervain-punch ambush for tomorrow night, and Clara just put the real 1864 copy on the mahogany table.",
                },
                "value_charge_flip": "epistemic_standoff: masked_bluff -> cards_on_the_table",
                "active_opposition_and_clock": "Founders' Heritage Gala in 24 hours; Sheriff Martha's three crates of bitter-herb cider already ordered; Henrik approaching down the upstairs corridor.",
                "someone_behaves_badly": "Clara walks past the open parlor doors without taking off her coat and calmly slaps the real 1864 parish photocopy right onto Damian's mahogany desk, calling his bluff on the decoy seating chart.",
            },
            "core_problem": "Damian invited Clara onto his turf expecting to stay in control of the reveal; Clara arrives on her own terms with the exact document he failed to compel out of her pocket.",
            "pressure_and_dilemma": "Damian now holds lethal foreknowledge of Martha's spiked Gala punch (which Clara still does NOT know!), while Clara holds proof of his 1864 identity and asks why he left the doors unlocked.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara wears her high-collared wool coat concealing obj_vervain_locket; her immunity remains fully intact.",
                },
                {
                    "trigger_id": "trg_isabel_selective_amnesia",
                    "status": "active_latent",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Held steady during Isabel's Friday afternoon drinks with Arthur Penn because Penn did not speak the exact 1864 cellar fire cue.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "firing",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "FIRED OFF-SCREEN AT 4:30 PM FRIDAY: Isabel sat across from Councilman Penn over cabernet at the Blue Ridge Inn, pressed him on the 1864 deeds, caught his shaking left hand, and dropped a coded voice memo onto Damian's burner phone within 30 minutes.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian sent a handwritten note matching the 1864 parish ink flourish stroke for stroke",
                        "Damian deliberately left the parlor doors unlocked for her arrival",
                        "Her decoy seating chart bluff on Thursday night worked well enough to bring them to an honest table",
                    ],
                    "falsely_believes": [
                        "Damian is alone in the library right now"
                    ],
                    "hides": [
                        "She left a sealed duplicate of the 1864 copy inside her apartment floorboard tin as insurance"
                    ],
                    "must_not_know": [
                        "Isabel left the burner voice memo moments before Clara walked in",
                        "Sheriff Martha ordered three crates of bitter-herb vervain tonic for Saturday's Gala punch",
                    ],
                    "nested_tom": [
                        "Clara suspects Damian already figured out she faked compliance on Thursday and is watching to see whether he admits it with humor or resentment"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Councilman Penn's left hand trembled when she asked about the 1864 land deeds over cabernet",
                        "Penn let slip that Martha ordered three crates of bitter-herb tonic for Saturday's Gala punch",
                    ],
                    "falsely_believes": [
                        "Calling Damian's burner line with her scoop was a purely voluntary strategic trade"
                    ],
                    "hides": [
                        "She is planning to corner Sheriff Martha directly at tomorrow's Heritage Gala"
                    ],
                    "must_not_know": [
                        "Bitter-herb tonic is vervain meant to incapacitate vampires",
                        "Clara is currently inside Halvorsen Manor",
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "A car just crunched up Halvorsen Manor's gravel drive and the front parlor doors are standing open"
                    ],
                    "falsely_believes": [
                        "Damian lured Clara into the manor under compulsion"
                    ],
                    "hides": [
                        "He is walking silently down the oak stair landing toward the library doorway"
                    ],
                    "must_not_know": [
                        "Isabel's voice memo just exposed Martha's vervain punch plot"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Three crates of vervain-infused orchard cider are locked inside the pavilion catering truck"
                    ],
                    "falsely_believes": [
                        "Arthur Penn kept his mouth shut at the Blue Ridge Inn"
                    ],
                    "hides": [
                        "She assigned two trusted Council deputies to guard the silver-and-vervain lockbox behind the Gala catering curtain"
                    ],
                    "must_not_know": [
                        "Isabel overheard Penn's bitter-herb slip and relayed it straight to Damian"
                    ],
                },
            },
            "cause_and_effect": "Beat 4 (Damian plants trg_isabel_silver_cufflink_tell on Isabel) -> Because the trigger fired during Friday afternoon drinks with Arthur Penn, Isabel's burner memo warns Damian about Martha's vervain punch plot right before Clara walks through his unlocked parlor doors with the real 1864 parish copy -> Damian now faces a stark choice between manipulation and genuine truth with Henrik footsteps away.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Tremble in fear upon entering a gothic mansion or dramatically accuse Damian of being an undead monster.",
                    "original_chosen_reaction": "Leave her wool coat buttoned, place the real 1864 parish copy calmly beside the estate map without melodrama, tease him lightly about his Thursday handwriting, and ask why a man who tried to steal her memory yesterday left every door unlocked tonight.",
                    "new_light_reframe": "Elevates the gothic romance into high-wire intellectual intimacy: Clara is not afraid of his fangs; she is testing his character.",
                    "voice_fingerprint_check": "Dry precision, concrete archival comparisons (iron-gall loop, cotton rag paper), zero melodrama.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Leave a robotic, flat report reciting facts.",
                    "original_chosen_reaction": "Deliver a brisk, witty, coded voice memo full of newsroom relish about Arthur Penn's shaky cabernet hand and Martha's suspicious 'bitter-herb cider,' signing off with a dry warning that she is coming for Martha's quote at the Gala.",
                    "new_light_reframe": "Demonstrates intact-mind brilliance while telegraphing the catastrophic Beat 7 collision at the Gala.",
                    "voice_fingerprint_check": "Punchy reporter cadence, sharp visual tells, zero stiffness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unexpected quiet pull of relief when Clara walks in under her own will; sharp tactical alarm from Isabel's news about the Gala cider.",
                    "whole_life_pressure": "Henrik's boots just creaked on the upstairs hall runner.",
                    "sensory_perceptions": {
                        "sight": "Red notification light fading on the matte burner phone, Clara stepping cleanly through the open tall doors in a dark camel wool coat, the crisp black-and-white photocopy hitting the mahogany table.",
                        "hearing": "Isabel's tinny voice memo clicking off, gravel settling outside, Clara's measured footsteps on oak parquet, and Henrik's quiet stride upstairs.",
                        "touch_and_kinesthetics": "Warm library hearth glow at his back, cool edge of the mahogany table beneath his wrist.",
                        "smell": "Old cedar shelving, woodsmoke, rain-crisp October dusk, and the sharp peppery vervain still riding under Clara's collar.",
                        "taste": "Trace of smoky bourbon.",
                    },
                    "triggered_memories": [
                        "The last time someone stepped across Halvorsen Manor's threshold unafraid of what waited inside."
                    ],
                    "emotions": {
                        "surface_emotion": "Urbane, amused composure",
                        "hidden_underlying_emotion": "Startled vulnerability that Clara walking in voluntarily hits harder than a hundred easy conquests",
                    },
                    "needs": [
                        "Handle Clara's 1864 proof without breaking trust or triggering a betrayal",
                        "Prepare for Henrik's imminent entrance",
                    ],
                    "intentions": "Meet Clara's honesty on the table before Henrik storms in.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Protective skepticism warring with an undeniable magnetic pull toward the first man in Bramwell who keeps pace with her mind.",
                    "whole_life_pressure": "She left her old Subaru parked nose-out toward the gravel exit just in case.",
                    "sensory_perceptions": {
                        "sight": "Floor-to-ceiling walnut shelves, an unpoured bourbon decanter, an original yellowed 1864 estate map unrolled under brass weights, and a cheap black burner phone flipped face-down beside it.",
                        "hearing": "Crackling applewood in the grate and the faint creak of an upper-floor landing board.",
                        "touch_and_kinesthetics": "Leather portfolio straps cool in her fingers, the brass locket steady against her collarbone.",
                        "smell": "Beeswax, applewood smoke, old vellum, and expensive bourbon.",
                        "taste": "Clean autumn air.",
                    },
                    "triggered_memories": [
                        "Unfolding Damian's handwritten Friday invitation at her desk and laughing aloud when she realized his capital H matched the 1864 parish ledger to the millimeter."
                    ],
                    "emotions": {
                        "surface_emotion": "Poised, wickedly calm scrutiny",
                        "hidden_underlying_emotion": "Electric, reluctant attraction sharpened by real moral curiosity",
                    },
                    "needs": [
                        "Hear Damian's unvarnished answer without mind tricks",
                        "Decide whether he is a monster playing charming or someone trapped in a century-old cage",
                    ],
                    "intentions": "Put the real 1864 copy on the table, acknowledge the unlocked doors, and dare him to tell one unedited truth.",
                    "internal_monologue": "Doors wide open, no poured drink waiting to trap my hands, and an original 1864 estate map weighted in brass. Either this is the cleverest apology in Virginia or a better class of trap. Put the parish copy down and see which version of him answers.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Immediate protective alarm hearing Clara's voice downstairs in the library.",
                    "whole_life_pressure": "Still has not confirmed whether Sheriff Martha pulled the courthouse deputies off Mill Creek.",
                    "sensory_perceptions": {
                        "sight": "Warm lamplight spilling from the open library doors into the dim foyer below.",
                        "hearing": "Clara's calm, unmistakable voice talking about an 1864 signature.",
                        "touch_and_kinesthetics": "Polished walnut banister cold under his palm.",
                        "smell": "Applewood smoke and dried herb floating up the stairwell.",
                        "taste": "Dry tension.",
                    },
                    "triggered_memories": [
                        "Clara smiling politely on the Archive steps last night while he thought she was dazed."
                    ],
                    "emotions": {
                        "surface_emotion": "Controlled urgency",
                        "hidden_underlying_emotion": "Alarmed confusion: her voice does not sound compelled at all",
                    },
                    "needs": ["Step into the library before Damian drags Clara into fatal Council politics"],
                    "intentions": "Descend the stairs and interrupt the private meeting.",
                    "internal_monologue": "She is here. Voluntarily? No, that voice is far too sharp for compulsion. What in God's name did Damian show her?",
                    "offscreen_activity": "Henrik descends Halvorsen Manor's main staircase quietly, stopping three paces short of the open library threshold as Clara speaks.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Post-memo rush of editorial triumph from trg_isabel_silver_cufflink_tell.",
                    "whole_life_pressure": "Pressing a black sheath dress for Saturday night's Heritage Gala coverage.",
                    "sensory_perceptions": {
                        "sight": "Her recorder waveform saved neatly under 'Penn_BlueRidge_Fri' on her laptop.",
                        "hearing": "Steam hissing from her garment iron.",
                        "touch_and_kinesthetics": "Warm linen sleeve sliding across the ironing board.",
                        "smell": "Clean starch and leftover espresso.",
                        "taste": "Mint toothpaste.",
                    },
                    "triggered_memories": [
                        "Arthur Penn's left knuckles rattling against his wine stem the second she said 'eighteen sixty-four.'"
                    ],
                    "emotions": {
                        "surface_emotion": "Exhilarated editorial certainty",
                        "hidden_underlying_emotion": "A quiet, thrilling eagerness to see Damian in a tuxedo tomorrow night",
                    },
                    "needs": ["Confront Sheriff Martha on the record at Saturday's Gala"],
                    "intentions": "Review her notes tonight and corner Martha near the Gala heritage display tomorrow.",
                    "internal_monologue": "Penn practically spilled cabernet on his cuff when I asked about those land deeds. Tomorrow night I put the exact same question to Martha in front of the county press.",
                    "offscreen_activity": "Isabel backs up her Blue Ridge Inn interview notes on her laptop and prepares her questions for Sheriff Martha at Saturday's Heritage Gala.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Steady tactical discipline checking off her Saturday perimeter plan.",
                    "whole_life_pressure": "Catering supervisor Nadia Osei (34) called twice asking why the sheriff's office wants keys to the cider dispensers.",
                    "sensory_perceptions": {
                        "sight": "Three wooden orchard-cider crates stacked behind locked steel mesh in the pavilion storage shed.",
                        "hearing": "Crickets chirping in the chill October twilight.",
                        "touch_and_kinesthetics": "Heavy padlock snapping shut in her hand.",
                        "smell": "Cinnamon, clove, and sharp green vervain tincture.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": [
                        "Her father teaching her never to pour vervain until the cider has cooled so the steam does not betray the scent."
                    ],
                    "emotions": {
                        "surface_emotion": "Calm, methodical pride",
                        "hidden_underlying_emotion": "Quiet grimness knowing blood may spill under festival lanterns tomorrow",
                    },
                    "needs": ["Ensure both Halvorsen brothers drink or get boxed in on the pavilion veranda"],
                    "intentions": "Finalize deputy assignments for Saturday evening and inspect the silver lockbox.",
                    "internal_monologue": "Everything in place. Let the Halvorsen boys bring their tuxedos and their smug smiles; tomorrow night Bramwell Crossing settles its accounts.",
                    "offscreen_activity": "Sheriff Martha locks the spiked cider crates inside the Heritage Gala pavilion storage shed and briefs two senior Council deputies on tomorrow's veranda exits.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - EVENING\n\n"
                "Twilight pools across walnut bookshelves. On the mahogany table beside an unrolled 1864 estate map, the burner phone speaker crackles with a crisp voice memo. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_isabel_silver_cufflink_tell",
                    75,
                    {"activation_status": "firing", "intensity_level": "clean_intel_extraction"},
                    "Trigger fired off-screen at 4:30 PM Friday during Isabel's drinks with Councilman Penn; coded memo arrives on Damian's burner phone",
                    trigger_id="trg_isabel_silver_cufflink_tell",
                )
                + "\n\n"
                "ISABEL (V.O.)\n"
                "(through speaker, brisk and amused)\n"
                "Four-thirty at the Blue Ridge Inn. Asked Councilman Penn over his second cabernet why eighteen sixty-four land trusts sit outside the public archive. His left hand shook hard enough to chime the glass. Said Sheriff Martha already locked down three crates of bitter-herb tonic for Saturday's Gala punch bowl and told him not to breathe a syllable. Guess who I am cornering by the cider table tomorrow night? Buy me real champagne next time, Damian.\n\n"
                "The memo clicks dead. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {"knowledge_gained": "martha_spiking_gala_punch_with_vervain_cider"},
                    "Damian learns of Sheriff Martha's Saturday Gala vervain punch ambush via Isabel's coded memo",
                )
                + " Before the red indicator light fades, measured footsteps cross the open foyer. CLARA pauses at the wide-open parlor threshold in a buttoned camel coat, leather portfolio tucked beneath her arm. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {"location": "halvorsen_manor_library", "emotional": "poised_testing -> candid_scrutiny"},
                    "Clara arrives voluntarily at Halvorsen Manor after noticing the unlocked doors",
                )
                + "\n\n"
                "CLARA\n"
                "Wide-open parlor doors, an untouched decanter, and an invitation written in the exact iron-gall hand that signed the eighteen sixty-four parish roll. You have a flair for theatrical apologies, Mr. Halvorsen.\n\n"
                "She walks cleanly to the mahogany table, opens her leather portfolio, and sets a crisp photocopy of the 1864 ledger page squarely beside the yellowed estate map. "
                + sc(
                    "W",
                    "object",
                    "obj_1864_ledger_copy",
                    50,
                    {"spatial_location": "halvorsen_manor_library_table", "ownership_possession": "npc_clara", "physical_condition": "revealed_on_desk"},
                    "Clara reveals the real 1864 parish photocopy she withheld during Thursday's fake-compliance bluff",
                )
                + "\n\n"
                "CLARA\n"
                "Since you went to so much trouble last night to collect Councilman Penn's misspelled seating chart from my left pocket, I thought I might save us both a second performance and show you what was actually in the right.\n\n"
                "She rests two gloved fingertips beside Damian's nineteenth-century flourish on the paper, glancing once at the tall doors standing open behind her.\n\n"
                "CLARA\n"
                "Wait. Do not give me the charming-scoundrel speech yet. I have read three generations of Virginia court records; I know a practiced smile when I see one. What I cannot quite file away is why a man who tried to edit my memory on public steps last night left every exit unlocked tonight and did not even pour a drink.\n\n"
                "Upstairs, a single oak floorboard creaks softly above the foyer.\n\n"
                "CLARA\n"
                "(voice dropping, razor-quiet)\n"
                "So pick one, Damian. Are you going to lie to me nicely like a founding gentleman, or are you finally going to tell me what happened in eighteen sixty-four?"
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel's memo just exposed Sheriff Martha's spiked vervain cider trap for tomorrow night, Clara just laid the real 1864 parish copy on your table daring you to be honest, and Henrik's footsteps are right outside the library door.",
            "prompt": "How do you answer Clara's dare—and how do you leverage Henrik's imminent entrance?",
        },
    }

    # =========================================================================
    # BEAT 6: The Two-Glass Wager (PLANTS NEW TRIGGER #2: trg_henrik_vervain_ledger_wager)
    # =========================================================================
    move_6 = (
        "I do not reach for Clara's locket or test her eyes. Instead, I slide the original 1864 estate map two "
        "inches closer so the ink lines match her photocopy, leave the bourbon decanter untouched, and as Henrik's "
        "footsteps halt in the open doorway I turn the room into a three-cornered wager: I swear aloud that I will "
        "neither feed on nor compel a single soul inside tomorrow night's Founders' Heritage Gala Pavilion, and "
        "Henrik swears he will keep Sheriff Martha off my back without running to the Council, on the strict "
        "condition that neither brother steals Clara's ledger copy or lays a hand on her collar locket by force, "
        "leaving Clara free to walk out with both secrets and judge for herself whether my word holds better than "
        "Henrik's sermon."
    )
    beat_6 = {
        "turn_metadata": {
            "beat_id": 6,
            "scene_title": "The Two-Glass Wager",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-10-30T19:22:00Z",
            "in_world_day_label": "Friday, Oct 30, 2026 | 7:22 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 minutes",
            "calendar_check": "Advances monotonically +7m to 2026-10-30T19:22:00Z; remains in Halvorsen Manor library.",
            "why_cut_here": "Locks in the second complex conditional social rule trg_henrik_vervain_ledger_wager, shatters Clara's false belief about Henrik vs. Damian, and establishes the exact moral crucible for Saturday's Gala.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants to tie Henrik's hands while proving to Clara he can hold his word without supernatural shortcuts; Henrik wants to protect Clara and stop a Gala massacre; Clara wants agency over both immortal brothers rather than being negotiated over.",
                    "what_if_they_fail": "If either brother breaks the wager, the 1864 cellar manifest goes straight to Sheriff Martha and the Gala turns lethal.",
                    "why_now": "All three principals are in one room 24 hours before Sheriff Martha springs her vervain punch ambush.",
                },
                "value_charge_flip": "brotherly_distrust: chaotic -> bound_by_public_honor",
                "active_opposition_and_clock": "Founders' Heritage Gala in 24 hours; Sheriff Martha's spiked cider already staged; Isabel planning to ambush Martha in front of the press.",
                "someone_behaves_badly": "Clara interrupts Henrik mid-protection-speech with cool indignation ('Do not manage me like a fragile heirloom') and adds her own binding counter-clause to the brothers' wager.",
            },
            "core_problem": "Henrik insists Damian cannot keep an honorable restraint for twenty-four hours; Damian binds himself publicly so Clara's respect must be earned rather than stolen.",
            "pressure_and_dilemma": "Damian voluntarily gives up compulsion and feeding inside the Gala Pavilion right when Sheriff Martha is laying a lethal trap AND Isabel's amnesia is primed to fracture.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "COLLISION ARMED with trg_henrik_vervain_ledger_wager: Damian is now doubly barred from forcing Clara—biologically by vervain and socially by the brothers' binding pact.",
                },
                {
                    "trigger_id": "trg_isabel_selective_amnesia",
                    "status": "active_latent",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Armed for Saturday's Gala; neither Henrik nor Clara knows Isabel is walking toward Martha's 1864 cue.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "active_latent",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Cooldown ticking after 4:30 PM Friday firing; will be freshly primed by Saturday night's Gala reception.",
                },
                {
                    "trigger_id": "trg_henrik_vervain_ledger_wager",
                    "status": "active_latent",
                    "targets": ["npc_henrik", "npc_clara"],
                    "interaction_or_collision": "Newly planted via inline rule_or_effect: binds Damian to zero Gala compulsion/feeding, Henrik to non-exposure, and both brothers to hands-off Clara's ledger and locket, plus Clara's Sunday-noon truth clause.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian explicitly acknowledged her collar locket without touching it",
                        "Both Damian and Henrik share an impossible 1864 past and genuine mutual friction",
                        "Both brothers accepted her counter-clause: one lie about the 1864 cellar sends her copy to Martha by Sunday noon",
                    ],
                    "falsely_believes": [
                        "Saturday's Heritage Gala will be a safe, public neutral ground where she can watch both brothers keep their wager"
                    ],
                    "hides": [
                        "She is far more drawn to Damian's sudden unguarded candor than she is willing to admit aloud"
                    ],
                    "must_not_know": [
                        "Sheriff Martha spiked Saturday's Gala cider with vervain tincture",
                        "Damian compelled Isabel twice this week",
                    ],
                    "nested_tom": [
                        "Clara sees that Henrik thinks he is protecting her from Damian, while realizing Damian is actually risking his own pride to earn her trust without tricks"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Clara wears vervain and was NEVER compelled on the Archive steps last night",
                        "Damian just bound himself to zero feeding and zero compulsion inside the Gala Pavilion",
                        "Clara will send the 1864 parish proof to Sheriff Martha if either brother lies about the cellar",
                    ],
                    "falsely_believes": [
                        "Damian accepted the wager mostly to win a game against his brother"
                    ],
                    "hides": [
                        "A quiet, stunned flicker of hope that Clara might actually keep Damian grounded"
                    ],
                    "must_not_know": [
                        "Isabel's burner memo warned Damian about Martha's vervain punch plot",
                        "Damian compelled Isabel to corner Council members over drinks",
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Her cider crates and deputies are staged for Saturday at 8:00 PM"
                    ],
                    "falsely_believes": [
                        "Both Halvorsen brothers will drink casually at the Gala reception"
                    ],
                    "hides": [
                        "Silver-and-vervain restraints locked behind the pavilion catering curtain"
                    ],
                    "must_not_know": [
                        "Clara, Henrik, and Damian just struck a pact inside Halvorsen Manor"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Her Saturday press pass gives her full floor access to the Heritage Gala pavilion"
                    ],
                    "falsely_believes": [
                        "Sheriff Martha is hiding an ordinary municipal kickback behind the 1864 land trusts"
                    ],
                    "hides": [
                        "A miniature digital recorder clipped inside her evening clutch"
                    ],
                    "must_not_know": [
                        "Her compulsion is about to collide head-on with Sheriff Martha's knowledge of the 1864 cellar fire"
                    ],
                },
            },
            "cause_and_effect": "Beat 5 (Clara lays the real 1864 parish copy on Damian's table) -> Because Damian turns Henrik's interruption into a binding honor wager forbidding compulsion or force at the Gala, Clara asserts her own terms and Henrik learns Clara was never compelled -> All three lock into a fragile 24-hour trust crucible right before Sheriff Martha springs her Gala trap.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Refuse stubbornly and try to physically pull Clara out the front door.",
                    "original_chosen_reaction": "Pause dead in the doorway upon realizing Clara wore vervain and faked Thursday's compliance, feel a sharp flash of chagrin, and accept the wager with a barbed reminder that Damian's restraints rarely survive midnight.",
                    "new_light_reframe": "Turns Henrik from lecturing scold into a begrudging witness watching his brother attempt genuine restraint.",
                    "voice_fingerprint_check": "Dry, weary older-brother realism; economical sentences with historic weight.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Gasp at the supernatural confession or swoon into Damian's arms.",
                    "original_chosen_reaction": "Cut Henrik off crisply when he tries to escort her out, accept the role of arbiter over both immortal brothers, and add her own deadline clause while holding Damian's gaze with charged, unmistakable warmth.",
                    "new_light_reframe": "Establishes authentic romantic tension rooted in equal standing and free will rather than submission.",
                    "voice_fingerprint_check": "Composed legal-archival crispness paired with quiet, understated intimacy.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "An unfamiliar, bracing stillness: surrendering his favorite shortcut feels riskier than walking into a room of hunters, and strangely more alive.",
                    "whole_life_pressure": "Knowing Martha's cider trap and Isabel's Gala ambush are both ticking toward tomorrow night.",
                    "sensory_perceptions": {
                        "sight": "Henrik freezing in the tall library doorway, Clara's steady dark eyes lifting from the matched 1864 ink flourishes to Damian's face, hearth light glinting on the untouched crystal decanter.",
                        "hearing": "The crisp fold of Clara's leather portfolio closing, wood cracking in the fireplace, Henrik's quiet exhale.",
                        "touch_and_kinesthetics": "Warm library air, relaxed shoulders leaning lightly against the mahogany corner.",
                        "smell": "Applewood smoke, old map parchment, and the clear herbal edge of vervain standing three feet away without fear.",
                        "taste": "Clean air, no bourbon needed.",
                    },
                    "triggered_memories": [
                        "A hundred and sixty years of winning rooms by taking away people's choices, and realizing none of them ever looked at him the way Clara is looking at him right now."
                    ],
                    "emotions": {
                        "surface_emotion": "Rakish, unhurried confidence",
                        "hidden_underlying_emotion": "Quiet, startling hope that being seen clearly might actually be worth the danger",
                    },
                    "needs": [
                        "Survive tomorrow night's Gala without breaking his word to Clara",
                        "Defuse Sheriff Martha's ambush and Isabel's ticking amnesia without compulsion",
                    ],
                    "intentions": "Seal the wager cleanly and let Clara leave on her own terms.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Startled humility realizing he misread Clara completely on the Archive steps last night.",
                    "whole_life_pressure": "Needs to inspect the pavilion garden wall tomorrow before sunset so they have a clean exit route if Martha moves.",
                    "sensory_perceptions": {
                        "sight": "The 1864 estate map aligned edge-to-edge with Clara's parish photocopy, the untouched decanter, Damian standing completely still with hands open.",
                        "hearing": "Clara cutting across his polite rescue line with crisp dignity.",
                        "touch_and_kinesthetics": "Doorframe oak solid beneath his right hand.",
                        "smell": "Old vellum, woodsmoke, and unmistakable crushed vervain now that he knows to notice it.",
                        "taste": "Dry surprise.",
                    },
                    "triggered_memories": [
                        "Last night's broken bourbon glass and his own self-righteousness on the wet steps."
                    ],
                    "emotions": {
                        "surface_emotion": "Wary, austere restraint",
                        "hidden_underlying_emotion": "Unexpected respect for Clara and a fragile, guarded curiosity about whether Damian actually means this",
                    },
                    "needs": [
                        "Hold Damian to the Gala non-compulsion pledge",
                        "Keep Clara safe without offending her pride",
                    ],
                    "intentions": "Accept the wager explicitly and watch Damian like a hawk at tomorrow's Gala.",
                    "internal_monologue": "She was wearing vervain the entire time. She handed him a decoy seating chart and walked straight into our house to audit both of us. Fine, Damian. Take the wager, and let us see if you can keep your hands clean for twenty-four hours.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "A warm, steadying pulse of belonging and intellectual exhilaration—she is no longer a bystander in Bramwell's buried history.",
                    "whole_life_pressure": "Her grandmother's emerald silk dress needs a hem stitch before tomorrow evening.",
                    "sensory_perceptions": {
                        "sight": "Two centuries-old brothers standing motionless under warm library brass, both waiting on her verdict instead of steering her.",
                        "hearing": "Henrik's reluctant concession and the quiet crackle of embers in the stone hearth.",
                        "touch_and_kinesthetics": "Smooth calfskin portfolio tucked securely under her arm; the warmth of the room easing the October chill from her fingers.",
                        "smell": "Cedar shelving, woodsmoke, and faint oak bourbon from the closed decanter.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "Every dull town council dinner where men talked around her as if archival work were decorative embroidery."
                    ],
                    "emotions": {
                        "surface_emotion": "Commanding, warm composure",
                        "hidden_underlying_emotion": "Deep, unsettling pull toward Damian now that he lowered the swagger and offered a fair board",
                    },
                    "needs": [
                        "Keep her own leverage intact with a clear Sunday-noon truth deadline",
                        "Watch closely tomorrow night to see which version of Damian shows up under pressure",
                    ],
                    "intentions": "Witness the wager, add her own truth clause, and depart cleanly while the tension between them still hums.",
                    "internal_monologue": "He knew about the locket and did not touch it. He lined up the maps instead of pouring a drink. Hold the line, Clara. Give them until Sunday noon, show up tomorrow night in emerald silk, and see if Damian Halvorsen can survive a room full of temptation on honest footing.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet certainty that superior preparation beats supernatural speed.",
                    "whole_life_pressure": "Her sister in Charlottesville texted asking if she can stay over Sunday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Silver-and-vervain lockbox gleaming inside her office safe.",
                        "hearing": "Night dispatcher clearing a minor fender-bender on Route 29.",
                        "touch_and_kinesthetics": "Cool brass key turning twice in the safe cylinder.",
                        "smell": "Gun oil and dried autumn leaves.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": [
                        "Re-reading the 1864 cellar fire report every October since taking the badge."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady civic resolve",
                        "hidden_underlying_emotion": "Tight, cold readiness for Saturday night",
                    },
                    "needs": ["Keep Arthur Penn calm until the Gala opens tomorrow at eight"],
                    "intentions": "Review the guest seating chart one last time and head home for six hours of sleep.",
                    "internal_monologue": "Damian and Henrik both confirmed on the guest list. Tomorrow at eight we pour the orchard cider and see who keeps smiling.",
                    "offscreen_activity": "Sheriff Martha verifies the silver lockbox inside her office safe and finalizes deputy positioning around the Heritage Gala pavilion veranda.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Compelled editorial focus sharpening her questions for tomorrow night's reception.",
                    "whole_life_pressure": "Her editor reminded her not to embarrass the mayor before election filings.",
                    "sensory_perceptions": {
                        "sight": "Her freshly pressed black dress hanging on the closet door.",
                        "hearing": "Rain tapping softly again on her window ledge.",
                        "touch_and_kinesthetics": "Clicking a fresh battery into her pocket voice recorder.",
                        "smell": "Lavender detergent and coffee.",
                        "taste": "Sparkling water.",
                    },
                    "triggered_memories": [
                        "Sheriff Martha's cold pause last summer whenever anyone mentioned old courthouse cellars."
                    ],
                    "emotions": {
                        "surface_emotion": "Razor-sharp anticipation",
                        "hidden_underlying_emotion": "Restless excitement about crossing paths with Damian under the Gala lanterns",
                    },
                    "needs": ["Get Martha on record tomorrow night about the 1864 deeds and the unlisted cider vendor"],
                    "intentions": "Arrive early at the Heritage Gala pavilion with a press badge and an open coupe of champagne.",
                    "internal_monologue": "Tomorrow night I get Martha's answer on tape, send Damian the good parts, and finally figure out why my pulse speeds up every time a Halvorsen walks into a room.",
                    "offscreen_activity": "Isabel packs her pocket digital recorder and press badge into her evening clutch for Saturday's Founders' Heritage Gala.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - CONTINUOUS\n\n"
                "Henrik halts cleanly at the tall mahogany doorway. His gaze drops from the matched 1864 ink lines on the table to Clara's high wool collar, and a slow, unmistakable recognition settles across his face. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {"knowledge_gained": "clara_wears_vervain_and_faked_thursday_compliance", "emotional": "controlled_urgency -> startled_respect"},
                    "Henrik realizes Clara was immune on the Archive steps and walked into the manor by choice",
                )
                + "\n\n"
                "HENRIK\n"
                "Clara, you should not be inside this house alone with my brother. Let me walk you back to your car.\n\n"
                "CLARA\n"
                "(turning smoothly, dry as flint)\n"
                "I drove up this gravel lane on my own tires, Henrik, and I walked through two unlocked doors on my own two feet. Do not manage me like a fragile heirloom because you misread last night's weather.\n\n"
                "Henrik pauses, genuinely chastened, then shifts his gaze back to Damian.\n\n"
                "HENRIK\n"
                "No feeding inside the pavilion. No eye tricks on a single guest, server, or councilor from eight o'clock until the lanterns go out. And you leave her locket where it sits.\n\n"
                "He steps two paces into the firelight, studying Damian's face with quiet, older-brother skepticism.\n\n"
                "HENRIK\n"
                "You break one clause tomorrow night, Damian, and I will not lift a finger when Sheriff Martha opens the eighteen sixty-four manifest. No charming apologies, no leaning across somebody's wineglass to smooth over a mistake. Just twenty-four hours of living by the same rules as everybody else in this room. Deal? "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_henrik_vervain_ledger_wager",
                    75,
                    {
                        "name": "The Two-Glass Gala Wager",
                        "activation_status": "active",
                        "targets": ["npc_henrik", "npc_clara"],
                        "condition": "Binding 24-hour honor pact for Saturday's Founders' Heritage Gala: Damian swears zero feeding and zero compulsion inside the Gala Pavilion; Henrik swears not to expose Damian to Sheriff Martha; neither brother may take Clara's 1864 copy or touch obj_vervain_locket by force. Clara's counter-clause: one direct lie about the 1864 cellar sends her copy to Martha by Sunday noon.",
                        "exceptions": [
                            "Does not apply outside Gala grounds",
                            "Suspended if Sheriff Martha initiates lethal vervain force first",
                        ],
                        "hard_invariants": [
                            "Forces Damian to navigate Gala threats and earn Clara's trust strictly without supernatural shortcuts while Henrik audits every move"
                        ],
                        "intensity_driver": "Maximum pressure during Saturday's Heritage Gala when Martha springs the cider trap and Isabel's memory fractures",
                        "cooldown_or_timer_hours": 24.0,
                    },
                    "Damian, Henrik, and Clara lock in a binding three-way honor wager governing Saturday's Heritage Gala",
                    trigger_id="trg_henrik_vervain_ledger_wager",
                    targets=["npc_henrik", "npc_clara"],
                )
                + "\n\n"
                "CLARA\n"
                "Hold on. If two men are going to make a wager involving my coat pocket and my grandmother's jewelry, I get a clause of my own. Otherwise you are just playing poker with my archive as the table stakes.\n\n"
                "She slips the 1864 parish photocopy calmly back inside her leather portfolio and buckles the brass clasp. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {"emotional": "candid_scrutiny -> intrigued_commanding", "cognitive_beliefs": "both_brothers_share_1864_past_and_damian_risks_restraint"},
                    "Clara rejects passive victimhood, revises her assumption about Henrik vs. Damian, and asserts equal leverage",
                )
                + "\n\n"
                "CLARA\n"
                "Neither of you runs to Sheriff Martha before Sunday noon. In return, I attend tomorrow's Gala and I watch. One parlor trick, one missing memory, or one smooth lie to my face about what burned in that cellar, and the parish log goes straight onto the courthouse desk.\n\n"
                "HENRIK\n"
                "Agreed. Sunday noon.\n\n"
                "She walks toward the open doorway, pausing a half-step beside Damian, close enough that the peppery herb under her scarf mixes with applewood smoke. Her voice drops low enough for his ears alone.\n\n"
                "CLARA\n"
                "Honestly, Damian. Leaving the bourbon corked was the smartest move you have made all week. Try not to ruin it before eight o'clock tomorrow, because I would hate to waste a perfectly good emerald dress on another cheap trick."
            )
        },
        "player_handoff": {
            "active_dilemma": "The Two-Glass Gala Wager is sealed: you are honor-bound to zero compulsion and zero feeding inside tomorrow night's Gala Pavilion while Henrik audits your every step—yet you know Sheriff Martha has spiked the cider with vervain AND Isabel is heading straight for Martha with a live trigger.",
            "prompt": "Fast-forward to Saturday night's Founders' Heritage Gala: how do you enter the pavilion and position yourself before Isabel corners Sheriff Martha?",
        },
    }

    # =========================================================================
    # BEAT 7: Bitter Punch and the 1864 Match (TIME-SKIP +24h48m -> GALA + TRIGGER COLLISION!)
    # =========================================================================
    move_7 = (
        "I fast-forward twenty-four hours to Saturday night's Founders' Heritage Gala at eight-ten, arriving in a "
        "sharp black tuxedo under the lantern-lit pavilion. Catching the acrid green sting of vervain tincture "
        "beneath the cinnamon punch bowl, I bypass the catering tables completely and position myself beside the "
        "open cedar veranda doors, hands visibly empty in plain view of Henrik, just in time to watch Isabel, "
        "champagne coupe in hand, corner Sheriff Martha beside the heritage display cases while Clara looks down "
        "from the portrait mezzanine."
    )
    beat_7 = {
        "turn_metadata": {
            "beat_id": 7,
            "scene_title": "Bitter Punch and the 1864 Match",
            "location_id": "loc_heritage_gala_pavilion",
            "in_world_timestamp": "2026-10-31T20:10:00Z",
            "in_world_day_label": "Saturday, Oct 31, 2026 | 8:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "24 hours 48 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances monotonically +24h48m from Fri Oct 30 19:22Z to Sat Oct 31 20:10Z (Halloween night, Founders' Heritage Gala); spatial placement moves cleanly to the Heritage Gala Pavilion.",
            "why_cut_here": "Executes the live multi-trigger collision: trg_isabel_silver_cufflink_tell pushes Isabel to press Martha on the 1864 deeds -> Martha snaps back with the EXACT '1864 cellar fire' cue -> trg_isabel_selective_amnesia FRACTURES violently on stage as Martha signals her deputies toward the silver lockbox.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel wants an on-the-record Council confession from Sheriff Martha; Martha wants to humiliate Isabel off the scent and spring her vervain trap on Damian; Damian wants to keep his Gala wager intact without letting Martha arrest or silence Isabel.",
                    "what_if_they_fail": "Isabel remembers Damian's fangs in front of eighty founding guests, Martha locks down the veranda with vervain weapons, and Damian's wager with Clara and Henrik blows apart.",
                    "why_now": "Both triggers collide simultaneously in the middle of the crowded Heritage Gala pavilion.",
                },
                "value_charge_flip": "gala_facade: poised_truce -> public_fracture",
                "active_opposition_and_clock": "Sheriff Martha tapping two Council deputies toward the silver-and-vervain lockbox behind the catering curtain; Isabel's shattered glass drawing eyes across the room.",
                "someone_behaves_badly": "Sheriff Martha clinks her steel-rimmed flask rudely against Isabel's champagne coupe and speaks with biting public contempt to rattle the reporter.",
            },
            "core_problem": "Damian's clever compulsion protocol backfires catastrophically: by steering Isabel at the Founders' Council, he walked her straight into the exact historical phrase that shatters her selective amnesia.",
            "pressure_and_dilemma": "Damian is bound by trg_henrik_vervain_ledger_wager NOT to compel Isabel back into silence inside the pavilion, yet Isabel just remembered Tuesday night's fangs in vivid horror while Martha's deputies move in.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Both Clara (wearing obj_vervain_locket under emerald silk) and Martha (wearing vervain lapel pin + handling spiked cider) remain completely immune.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "firing",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "FIRING LIVE: Holding her glass across from Founders' Council hunter Sheriff Martha, Isabel feels the irresistible journalistic itch to ask her lethal follow-up about the 1864 land deeds.",
                },
                {
                    "trigger_id": "trg_isabel_selective_amnesia",
                    "status": "firing",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "CRITICAL FRACTURE COLLISION: Sheriff Martha directly speaks the exact cue ('1864 cellar fire'), ripping Isabel's suppressed memory of Damian's fangs back through in vivid sensory flashes right across the pavilion!",
                },
                {
                    "trigger_id": "trg_henrik_vervain_ledger_wager",
                    "status": "active_latent",
                    "targets": ["npc_henrik", "npc_clara"],
                    "interaction_or_collision": "HOLDING UNDER MAXIMUM STRESS: Damian keeps his hands empty and refrains from compelling anyone; Henrik watches from the stone garden wall and Clara watches from the mezzanine.",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Sheriff Martha explicitly linked Damian Halvorsen to the 1864 cellar fire",
                        "Her suppressed Tuesday memory just tore wide open: cold alley brick, crimson eyes, Damian's fangs gleaming under the Creek Tavern streetlight, and his voice ordering her to forget",
                    ],
                    "falsely_believes": [
                        "Damian only sent her at Council members to watch her burn"
                    ],
                    "hides": [
                        "Her pocket voice recorder is still running inside her clutch"
                    ],
                    "must_not_know": [
                        "Clara and Henrik struck a binding Gala wager with Damian yesterday evening"
                    ],
                    "nested_tom": [
                        "Isabel realizes in horrified clarity that Damian expected her memory to hold while he stood grinning by the veranda doors"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Damian bypassed the spiced cider bowl completely, meaning he somehow suspects or smelled the vervain",
                        "Isabel just reacted with raw terror to Damian's face the moment '1864 cellar fire' left Martha's mouth",
                    ],
                    "falsely_believes": [
                        "Isabel stumbled onto Damian's nature on her own tonight rather than via broken compulsion"
                    ],
                    "hides": [
                        "She just gave her two deputies the hand signal to unlatch the silver-and-vervain lockbox behind the catering curtain"
                    ],
                    "must_not_know": [
                        "Councilman Penn leaked her bitter-herb cider order to Isabel on Friday"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Damian kept his hands empty and bypassed the punch bowl",
                        "Isabel dropped her champagne coupe in visible terror the moment Martha said '1864 cellar fire' and pointed toward Damian",
                        "Martha just tapped two deputies toward the catering curtain where a heavy metal case sits hidden",
                    ],
                    "falsely_believes": [
                        "Martha's deputies are moving to detain Damian over an old town vendetta rather than specifically with vervain cider traps"
                    ],
                    "hides": [
                        "She is already descending the mezzanine stairs to block Martha's clear line of sight"
                    ],
                    "must_not_know": [
                        "Damian compelled Isabel twice earlier this week"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Damian has honored the Gala wager so far with zero feeding and zero compulsion",
                        "Isabel's sudden horror means one of Damian's old compulsions just snapped in public",
                        "Martha's deputies are moving behind the catering curtain",
                    ],
                    "falsely_believes": [
                        "Damian is about to break the wager and wipe Isabel's memory to save his own skin"
                    ],
                    "hides": [
                        "He is poised on the dark garden wall outside the cedar veranda, ready to intervene if Martha draws weapons"
                    ],
                    "must_not_know": [
                        "Clara is about to run interference on Martha herself"
                    ],
                },
            },
            "cause_and_effect": "Beat 6 (Damian binds himself to zero Gala compulsion while Isabel gears up under trg_isabel_silver_cufflink_tell) -> Because Isabel corners Sheriff Martha over drinks about the 1864 deeds, Martha fires back with the exact '1864 cellar fire' phrase, fracturing trg_isabel_selective_amnesia on the pavilion floor -> Isabel recognizes Damian in raw terror while Martha activates her armed deputies.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sheriff_martha",
                    "obvious_cliche_reaction": "Pull a wooden stake out in front of eighty party guests.",
                    "original_chosen_reaction": "Use biting, folksy scorn to swat Isabel's question aside with the exact 1864 cellar fire barb, clock Damian's refusal to touch the cider bowl, and give her deputies a subtle two-finger tap toward the catering curtain.",
                    "new_light_reframe": "Shows Martha's terrifying poise as a small-town power broker who weaponizes local history and civic theater.",
                    "voice_fingerprint_check": "Barbed Virginia hospitality, sharp civic contempt, zero comic-book villainy.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Scream 'Vampire!' at the top of her lungs and faint onto the floor.",
                    "original_chosen_reaction": "Let her champagne coupe slip and crack on the oak planks as Tuesday night's sensory fragments slam back, grip the display cabinet upright instead of collapsing, and lock a furious, lucid glare straight across the room at Damian.",
                    "new_light_reframe": "Honors her intact-mind toughness: even shattered by recalled violation, Isabel stays on her feet like a journalist demanding an accounting.",
                    "voice_fingerprint_check": "Terse, stunned, razor-pointed phrasing instead of hysterical screaming.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp sting of real self-reproach watching his own clever compulsion tear open on Isabel in public, colliding with the discipline of holding his wager with Clara.",
                    "whole_life_pressure": "Two armed Council deputies just ducked behind the white catering drape forty feet away.",
                    "sensory_perceptions": {
                        "sight": "String lanterns glowing over cedar beams, Martha's sharp sidelong nod toward two deputies, Isabel's coupe striking the floorboards, Clara in emerald silk stepping swiftly off the mezzanine landing.",
                        "hearing": "String quartet playing Vivaldi over cocktail chatter, the sharp ring of crystal cracking, Martha's clear drawl carrying '1864 cellar fire' across the room, Isabel's sudden intake of air.",
                        "touch_and_kinesthetics": "Crisp wool tuxedo cuffs resting visibly at his sides, chill night breeze rolling in through the open veranda doors.",
                        "smell": "Clove-spiced cider cut with sharp green vervain from the punch table, spilled champagne, autumn cedar.",
                        "taste": "Dry October wind.",
                    },
                    "triggered_memories": [
                        "Smoke pouring out of the 1864 cellar grate while the founding families barred the doors from outside."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, motionless readiness",
                        "hidden_underlying_emotion": "A cold, unfamiliar flash of regret watching Isabel's face break when her memory returns",
                    },
                    "needs": [
                        "Move Isabel out of Martha's immediate line of fire without using compulsion",
                        "Keep his Gala wager with Clara and Henrik unbroken",
                    ],
                    "intentions": "Step onto the dark veranda where Isabel can confront him out of deputy earshot while staying visible to Clara and Henrik.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "trg_isabel_silver_cufflink_tell fires first, forcing the 1864 deed question, then violently collides with trg_isabel_selective_amnesia as Martha's exact cue blows the lid off Tuesday night.",
                    "whole_life_pressure": "Her boss from the Chronicle is standing three tables away watching her drop glassware.",
                    "sensory_perceptions": {
                        "sight": "Display case glass blurring into Tuesday night's wet brick alley, crimson glow behind Damian's irises, gleaming fangs, then snapping sharply back to Damian standing in black tie by the cedar doors.",
                        "hearing": "The string quartet muffled under the sudden rush of recalled memory: Damian's voice behind Creek Tavern murmuring 'Forget the teeth, sweetheart.'",
                        "touch_and_kinesthetics": "Cold champagne splashing her black pumps, oak display-case trim steadying her rigid fingers.",
                        "smell": "Spilled brut champagne overlaid with the phantom smell of wet creek mud and copper.",
                        "taste": "Sharp metallic shock.",
                    },
                    "triggered_memories": [
                        "Tuesday night, 11:40 PM, Creek Tavern alley: Damian catching her wrist gently as she stumbled onto a drained deer track, his face shifting in the sodium light, and the exact velvet tone that erased three hours of her life."
                    ],
                    "emotions": {
                        "surface_emotion": "Stunned, pale composure held together by sheer grit",
                        "hidden_underlying_emotion": "White-hot betrayal and terror at realizing her own sharp mind was steered like a marionette",
                    },
                    "needs": [
                        "Not collapse in front of Sheriff Martha or her editor",
                        "Confront Damian face-to-face and learn how much of this week was actually hers",
                    ],
                    "intentions": "Shake off Martha's patronizing touch and march straight toward Damian on the cedar veranda.",
                    "internal_monologue": "Oh God. The mud on my boots. The teeth under the streetlight. He erased it. He sat at that bar last night and aimed me straight at Arthur Penn like a wind-up toy. Do not scream, Isabel. Keep walking and make him look you in the eye.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Predatory hunter focus snapping into tactical gear the instant she sees Damian avoid the spiked cider.",
                    "whole_life_pressure": "The Governor's local aide is standing twenty yards away by the Founders' portraits, so any takedown has to look clean.",
                    "sensory_perceptions": {
                        "sight": "Damian standing near the veranda with empty hands, Isabel's sudden pallor as her eyes lock onto him, Clara slipping briskly down the mezzanine stairs.",
                        "hearing": "A champagne coupe cracking on oak and two deputies stepping smoothly behind the linen catering partition.",
                        "touch_and_kinesthetics": "Cool stainless flask tucked back inside her blazer pocket.",
                        "smell": "Spilled champagne and cinnamon-vervain steam from the nearby punch bowl.",
                        "taste": "Dry satisfaction.",
                    },
                    "triggered_memories": [
                        "The 1864 council minutes noting that Halvorsen charm always cracks when a witness remembers."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, patronizing civic poise",
                        "hidden_underlying_emotion": "Cold tactical urgency to isolate Damian on the veranda before Isabel causes a scene",
                    },
                    "needs": [
                        "Signal her deputies to ready the vervain-loaded tumbler and silver restraints",
                        "Follow Isabel straight out to the veranda and box Damian in",
                    ],
                    "intentions": "Pick up a fresh glass of spiked cider from the tray and trail Isabel toward the cedar doors.",
                    "internal_monologue": "He smelled the punch. Smart bastard. Even better, the reporter just remembered something she was not supposed to know. Deputies on the curtain, spiked glass in my left hand, and we walk him straight into a corner.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp protective instinct triggered not by blind romance, but by seeing Sheriff Martha deploy hidden force inside a civilian gala.",
                    "whole_life_pressure": "Her vintage emerald silk hem is catching lightly on the mezzanine stair carpet.",
                    "sensory_perceptions": {
                        "sight": "Isabel's horrified stare locking onto Damian, Damian holding his hands completely still by the cedar doors, two deputies ducking behind Martha's catering drape.",
                        "hearing": "Martha's crisp '1864 cellar fire' line carrying up the stairwell.",
                        "touch_and_kinesthetics": "The brass vervain locket resting cool against her collarbone above the emerald neckline.",
                        "smell": "Beeswax floor polish, spiced cider, and night air drifting through the veranda doors.",
                        "taste": "Dry tension.",
                    },
                    "triggered_memories": [
                        "Her own clause last night: 'I attend tomorrow's Gala and I watch.'"
                    ],
                    "emotions": {
                        "surface_emotion": "Swift, focused grace",
                        "hidden_underlying_emotion": "Urgent dread realizing Martha is moving with weapons while Damian is holding his wager",
                    },
                    "needs": [
                        "Delay Sheriff Martha long enough to hear what Isabel actually remembers",
                        "Test whether Damian holds his honor when cornered",
                    ],
                    "intentions": "Intercept Sheriff Martha at the foot of the stairs with immaculate civic politeness, then step onto the veranda herself.",
                    "internal_monologue": "Damian did not touch the punch and did not raise a finger, yet Isabel just looked at him like she saw a ghost and Martha signaled two men behind the drape. Move now, Clara, stall the Sheriff, and get out on that terrace before anybody pulls iron.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Tense readiness on the garden perimeter; half expecting Damian to shatter the wager in the next thirty seconds.",
                    "whole_life_pressure": "Keeping out of sight of the valet attendants along the gravel drive.",
                    "sensory_perceptions": {
                        "sight": "Warm pavilion light spilling out across the dark cedar veranda and Damian's motionless silhouette framed in the doorway.",
                        "hearing": "Crystal snapping inside and Martha's unmistakable mention of the 1864 cellar fire.",
                        "touch_and_kinesthetics": "Cold mossy fieldstone under his boots along the garden wall.",
                        "smell": "Wet boxwood, autumn smoke, and vervain drifting faintly out from the cider bowls.",
                        "taste": "Sharp October chill.",
                    },
                    "triggered_memories": [
                        "The 1864 cellar doors bolting shut while shouts rose inside."
                    ],
                    "emotions": {
                        "surface_emotion": "Motionless vigilance",
                        "hidden_underlying_emotion": "Grim tension watching whether Damian finally chooses honesty over erasure",
                    },
                    "needs": [
                        "Hold his end of the wager unless Martha draws lethal weapons",
                        "Watch how Damian handles Isabel when nobody stops him from compelling her",
                    ],
                    "intentions": "Stay perched in the dark boxwood shadow ten yards beyond the veranda railing with a clear view of Damian, Isabel, and Clara.",
                    "internal_monologue": "Martha dropped the cellar fire name and Isabel's compulsion just broke wide open. Your move, Damian. Wipe her mind and prove me right, or stand there and take the hit.",
                    "offscreen_activity": "Henrik positions himself along the low stone garden wall ten yards outside the Heritage Gala veranda, watching every move through the cedar doors while keeping his own pledge intact.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HERITAGE GALA PAVILION - NIGHT\n\n"
                "Paper lanterns glow over cedar rafters. A string quartet plays softly while eighty guests circle a silver cider bowl. Near the oak heritage display cases, ISABEL lifts her champagne coupe cleanly as SHERIFF MARTHA passes. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_isabel_silver_cufflink_tell",
                    75,
                    {"activation_status": "firing", "intensity_level": "gala_confrontation_triggered"},
                    "Glass-context trigger fires as Isabel faces Council hunter Sheriff Martha across champagne and cider",
                    trigger_id="trg_isabel_silver_cufflink_tell",
                )
                + "\n\n"
                "ISABEL\n"
                "(bright, reporter's edge razor-sharp)\n"
                "Evening, Sheriff. Lovely orchard cider. Quick on-the-record question for Sunday's Chronicle: why do the eighteen sixty-four land deeds still sit inside a private Council lockbox instead of the public archive, and what exactly went into those three extra catering crates?\n\n"
                "Sheriff Martha halts. She pulls a slim stainless flask from her jacket, taps it lightly and rudely against the rim of Isabel's coupe, and smiles without a shred of warmth. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_sheriff_martha",
                    50,
                    {"emotional": "vigilant_calculating -> biting_tactical", "social_relational": "baits_isabel_with_1864_cue"},
                    "Martha spots Damian avoiding the spiked punch and lashes out at Isabel with the exact historical fracture cue",
                )
                + "\n\n"
                "SHERIFF MARTHA\n"
                "Lord, Isabel, Arthur Penn really cannot hold two glasses of cabernet, can he? You want to print ghost stories for the county paper? Print who locked eleven people in the eighteen sixty-four cellar fire, and ask the charming bastard standing by the cedar doors why his hands did not burn.\n\n"
                "The champagne coupe slips cleanly from Isabel's fingers and cracks across the oak planks. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_isabel_selective_amnesia",
                    100,
                    {"activation_status": "firing", "intensity_level": "fracturing_critical_recall"},
                    "Exact cue '1864 cellar fire' spoken by Sheriff Martha shatters Isabel's selective amnesia in vivid sensory flashes",
                    trigger_id="trg_isabel_selective_amnesia",
                )
                + " She does not drop; her palms slap the oak cabinet behind her to stay upright as color drains from her cheeks. Across thirty feet of lantern light, her stare locks onto Damian in sudden, devastating lucidity. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    75,
                    {"emotional": "sharp_intrigued_uneasy -> horrified_lucid_betrayal", "knowledge_gained": "recalled_damian_fangs_and_tuesday_compulsion"},
                    "Isabel recalls Damian's fangs behind Creek Tavern and realizes her memory was erased",
                )
                + "\n\n"
                "ISABEL\n"
                "(low, jagged, staring straight at Damian)\n"
                "Tuesday night. Behind the creek bridge. You told me to forget the teeth.\n\n"
                "SHERIFF MARTHA\n"
                "(smoothly catching the reaction, glancing toward the veranda)\n"
                "Well now. Looks like somebody finally woke up from a very expensive bourbon.\n\n"
                "Without lifting her voice, Martha lifts two fingers toward the white catering drape. Two uniformed deputies peel silently away from the cider table and step behind the curtain toward a heavy metal case. "
                + sc(
                    "W",
                    "group_or_faction",
                    "grp_founders_council",
                    75,
                    {"alert_level": "high_two_targets_confirmed -> tactical_lockdown_armed"},
                    "Sheriff Martha signals her deputies to open the silver-and-vervain lockbox behind the catering drape",
                )
                + "\n\n"
                "Above them on the portrait mezzanine, CLARA (in emerald silk) turns smoothly off the top landing and starts down the stairs at a brisk, unhurried clip, eyes fixed on Martha's trajectory. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {"location": "heritage_gala_mezzanine_stairs", "emotional": "intrigued_commanding -> urgent_protective_poise"},
                    "Clara sees Martha mobilize armed deputies while Damian holds his wager and moves to intervene",
                )
                + "\n\n"
                "SHERIFF MARTHA\n"
                "(lifting a fresh tumbler of dark spiced cider off a passing tray)\n"
                "Excuse me, folks, just a spilled glass. Isabel, honey, why do you not step onto the veranda for some fresh air? I will bring Mr. Halvorsen a drink myself."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel just remembered your fangs and Tuesday compulsion aloud, Sheriff Martha is advancing toward the veranda carrying a tumbler of vervain-spiked cider while her deputies unlock the silver case, and Henrik is watching from the garden wall to see if you break the wager.",
            "prompt": "How do you meet Isabel on the cedar veranda with Martha ten feet behind her and Clara coming down the stairs?",
        },
    }

    # =========================================================================
    # BEAT 8: The Unlocked Collar (Chunk 1 Finale — Moral Crucible & Cliffhanger)
    # =========================================================================
    move_8 = (
        "Before Sheriff Martha's deputies can seal the cedar terrace, I step smoothly out onto the dark veranda, "
        "keeping both hands open and empty in full sight of Henrik on the garden wall and honoring every syllable "
        "of my Gala wager with zero compulsion, and offer Isabel my folded linen handkerchief as Clara intercepts "
        "Martha inside the doorway. Looking straight at Isabel without a shred of parlor charm, I tell her quietly "
        "that if she wants the unedited truth about Tuesday night and 1864 without a single mind trick, she can "
        "ask me right here in front of the one archivist in Bramwell Crossing who cannot be lied to."
    )
    beat_8 = {
        "turn_metadata": {
            "beat_id": 8,
            "scene_title": "The Unlocked Collar",
            "location_id": "loc_heritage_gala_veranda",
            "in_world_timestamp": "2026-10-31T20:13:00Z",
            "in_world_day_label": "Saturday, Oct 31, 2026 | 8:13 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 minutes",
            "calendar_check": "Advances monotonically +3m to 2026-10-31T20:13:00Z; spatial move from Gala Pavilion interior onto the Heritage Gala cedar veranda.",
            "why_cut_here": "Delivers an unforgettable HBO Chunk 1 cliffhanger: Clara blocks Martha with civic poise, steps onto the terrace, unfastens her grandmother's vervain locket, and sets it on the cedar railing as a breathtaking trust dare while the 24-hour bloodstream clearance rule still governs the deterministic engine.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel wants an honest accounting for her violated memory; Clara wants to force Damian past swagger into true moral self-authorship; Sheriff Martha wants through the veranda doors with vervain weapons.",
                    "what_if_they_fail": "If Damian resorts to compulsion or violence, he loses Clara permanently and triggers Henrik's betrayal; if he tells the truth, Isabel holds a live tape recorder and Martha's deputies are twenty seconds away.",
                    "why_now": "Martha is stalled for thirty seconds by the Governor's aide, Isabel is furious and lucid, and Clara just put her locket on the damp railing.",
                },
                "value_charge_flip": "armor_vs_belonging: guarded_control -> radical_exposure",
                "active_opposition_and_clock": "Sheriff Martha stalled for ~30 seconds inside the pavilion doors while two armed deputies move toward the veranda steps from the garden side.",
                "someone_behaves_badly": "Isabel refuses Damian's handkerchief and slaps her laminated press badge sharply against his tuxedo lapel in raw, dignified fury.",
            },
            "core_problem": "Damian has spent 160 years hiding behind bourbon, swagger, and compelled obedience; now two sharp women stand three feet away offering him something far scarier—unfiltered truth and real, unforced trust.",
            "pressure_and_dilemma": "With Clara's locket sitting visibly on the railing and Isabel demanding the truth while her clutch recorder runs, Damian has thirty seconds before Martha breaks free: retreat into the reckless predator everyone expects, or stand bare-handed in the truth.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "HARD INVARIANT PRESERVED: Clara physically unfastens obj_vervain_locket and places it on the cedar railing as a fearless moral dare, believing she has lowered her shield—yet per scope_exceptions, full vulnerability requires physical removal PLUS 24-hour bloodstream clearance (countdown starts now; Martha remains fully shielded).",
                },
                {
                    "trigger_id": "trg_isabel_selective_amnesia",
                    "status": "firing",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Aftershock of the 1864 cellar fire fracture: Isabel's Tuesday memory is now vividly restored and she confronts Damian with full lucidity.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "suppressed_by_context",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Suppressed by its own safety exception: Isabel now recognizes acute physical danger around Sheriff Martha and the Council lockbox, plus Clara's presence on the terrace overrides the passive memo urge.",
                },
                {
                    "trigger_id": "trg_henrik_vervain_ledger_wager",
                    "status": "active_latent",
                    "targets": ["npc_henrik", "npc_clara"],
                    "interaction_or_collision": "CRUCIBLE PEAK: Damian has honored zero compulsion and zero feeding so far; Henrik watches from the garden wall ten yards away as Clara places her locket in reach.",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Damian is a vampire who compelled her Tuesday night behind Creek Tavern",
                        "Damian did not try to wipe her mind just now on the veranda",
                        "Clara just ran civic interference on Sheriff Martha and placed a brass herb locket on the railing",
                    ],
                    "falsely_believes": [
                        "Clara is completely unprotected the second that locket leaves her throat"
                    ],
                    "hides": [
                        "Her pocket recorder inside her evening clutch is still capturing every word"
                    ],
                    "must_not_know": [
                        "Henrik is watching from the dark stone wall ten yards out",
                        "The vervain shield actually takes 24 hours of clearance after physical removal",
                    ],
                    "nested_tom": [
                        "Isabel sees that Clara is testing Damian's soul in real time, and realizes Damian cares far more about Clara's verdict than about saving his own neck"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Damian kept his hands empty and refused to compel Isabel even in a crisis",
                        "Damian really did compel Isabel earlier this week—which complicates everything",
                        "Sheriff Martha will break away from the Governor's aide within thirty seconds",
                    ],
                    "falsely_believes": [
                        "Unclasping her locket drops her vervain immunity immediately"
                    ],
                    "hides": [
                        "Her pulse is racing not from terror, but from staking everything on the belief that Damian wants to be better than his legend"
                    ],
                    "must_not_know": [
                        "Her residual vervain shield technically requires 24 hours to clear completely",
                        "Isabel's clutch recorder is actively recording",
                    ],
                    "nested_tom": [
                        "Clara believes Damian thinks she only stood up to him because she was safely armored, so removing the locket strips away his last excuse to stay cynical"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Clara smoothly pinned her beside the Founders' portraits with the Governor's aide",
                        "Damian, Isabel, and Clara are currently out on the cedar veranda",
                    ],
                    "falsely_believes": [
                        "Clara is merely an oblivious archivist playing polite hostess"
                    ],
                    "hides": [
                        "Her two deputies are circling around the exterior boxwood path toward the veranda stairs"
                    ],
                    "must_not_know": [
                        "Henrik is standing directly between her circling deputies and the veranda steps"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Damian stood his ground without using compulsion on Isabel",
                        "Clara just set her vervain locket on the damp cedar railing",
                        "Two uniformed deputies carrying a silver case just rounded the boxwood hedge fifteen yards away",
                    ],
                    "falsely_believes": [
                        "Clara is now wholly vulnerable if Damian loses his nerve"
                    ],
                    "hides": [
                        "He is stepping silently onto the gravel path to intercept Martha's flanking deputies before they reach the stairs"
                    ],
                    "must_not_know": [
                        "Isabel's clutch recorder is running live"
                    ],
                },
            },
            "cause_and_effect": "Beat 7 (Isabel's amnesia shatters on Martha's 1864 cellar fire cue while Martha mobilizes armed deputies) -> Because Damian honors his Gala wager with zero compulsion and Clara stalls Martha before laying her vervain locket on the cedar railing as a moral dare -> Chunk 1 ends on a razor-edge crucible: Isabel demands the truth, Clara stands voluntarily unarmored, Henrik intercepts circling deputies, and Martha is thirty seconds from stepping through the doors.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Cry helplessly into Damian's handkerchief or forgive him instantly because he looks handsome in a tuxedo.",
                    "original_chosen_reaction": "Refuse the linen handkerchief, slap her press badge sharply against his lapel, and demand with fierce, intelligent dignity to know which thoughts in her own head this week actually belonged to her.",
                    "new_light_reframe": "Articulates the central philosophical wound of free will vs. engineered loyalty without ever sounding preachy.",
                    "voice_fingerprint_check": "Crisp, biting, investigative directness even while shaken.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Lecture Damian about morality or flee the veranda once she hears Isabel's accusation.",
                    "original_chosen_reaction": "Block Sheriff Martha effortlessly with small-town grace, walk out onto the dark terrace, unclasp her grandmother's vervain locket, and place it squarely on the damp railing—offering Damian an unbearable test of character instead of a lecture.",
                    "new_light_reframe": "Transforms gothic tension into earned, adult vulnerability: strips away Damian's cynical armor that people only stay when forced or safe.",
                    "voice_fingerprint_check": "Quiet, devastating economy of words; lets physical props carry the thunder.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A century of sarcastic armor stripping away at the sight of the brass locket resting untouched on wet cedar between them.",
                    "whole_life_pressure": "Deputies' footsteps crunching softly along the lower boxwood gravel while Martha extracts herself from the Governor's aide inside.",
                    "sensory_perceptions": {
                        "sight": "Isabel's press badge pressing against his black silk lapel, Clara's steady fingers unclasping the brass chain behind her neck, the small dull-gold locket gleaming on the damp cedar rail, Henrik's shadow detaching smoothly from the garden wall.",
                        "hearing": "Vivaldi drifting out from the pavilion, Isabel's furious whisper, the tiny metallic click of the locket hitting wood, two sets of heavy county boots on the lower gravel path.",
                        "touch_and_kinesthetics": "Cool night breeze across his open palms, folded linen handkerchief still tucked unused in his hand.",
                        "smell": "Sharp green vervain rising from the locket on the rail, spilled champagne on Isabel's heels, autumn boxwood, and cold iron.",
                        "taste": "Clean chill October air.",
                    },
                    "triggered_memories": [
                        "A hundred and sixty years of telling himself nobody would ever stay if they saw the whole truth without a trick."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, unmasked gravity",
                        "hidden_underlying_emotion": "Startled, aching awe mixed with fierce resolve not to waste this moment",
                    },
                    "needs": [
                        "Answer Isabel honestly before Sheriff Martha reaches the cedar doors",
                        "Honor Clara's astonishing gamble without letting Martha's deputies ambush them",
                    ],
                    "intentions": "Awaiting the player's decisive Chunk 2 choice.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "trg_isabel_selective_amnesia has cracked wide open; trg_isabel_silver_cufflink_tell is suppressed by acute danger awareness, leaving her fierce editorial pride raw and fully awake.",
                    "whole_life_pressure": "Knowing her whole career and personal sanity hinge on the next thirty seconds.",
                    "sensory_perceptions": {
                        "sight": "Damian's empty open hands, Clara stepping through the cedar doors in emerald silk and setting a brass herb locket onto the damp railing.",
                        "hearing": "Martha's polite Southern voice stalled ten yards inside by the portraits, and the quiet whirr of her own pocket recorder inside her clutch.",
                        "touch_and_kinesthetics": "Stiff laminated edge of her press badge pressed against Damian's wool lapel.",
                        "smell": "Cedar rail, expensive cologne, and a pungent green herb rising off Clara's locket.",
                        "taste": "Bitter shock.",
                    },
                    "triggered_memories": [
                        "Sitting at Creek Tavern last night feeling thrilled and clever while he calmly steered her straight at Arthur Penn."
                    ],
                    "emotions": {
                        "surface_emotion": "Furious, steely lucidity",
                        "hidden_underlying_emotion": "Deep hurt beneath the outrage—because part of her genuinely liked him before she knew he rigged the room",
                    },
                    "needs": [
                        "Hear which thoughts this week were truly hers",
                        "Know what really happened in 1864 before Sheriff Martha barges outside",
                    ],
                    "intentions": "Hold Damian's gaze without flinching and force an honest answer out of him right here.",
                    "internal_monologue": "No handkerchief. No charming grin. And who is this archivist setting a brass locket on the rail like she is daring him to bite? Talk fast, Damian, because I am still recording and Martha is thirty seconds behind that door.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet courage rising from choosing trust with her eyes wide open rather than hiding behind armor.",
                    "whole_life_pressure": "She knows she just burned her polite neutrality with Sheriff Martha in front of the Governor's aide.",
                    "sensory_perceptions": {
                        "sight": "The brass locket resting dull-gold against dark wet cedar, Damian's suddenly unguarded stillness, Isabel's fierce glare, and Henrik moving silently along the dark lower hedge.",
                        "hearing": "Martha smoothly winding down her reply to the Governor's aide inside the ballroom.",
                        "touch_and_kinesthetics": "Cool night air touching the skin at her collarbone where the brass chain always rested.",
                        "smell": "Crushed vervain rising sharply off the open railing, damp boxwood, and October chill.",
                        "taste": "Clean autumn air.",
                    },
                    "triggered_memories": [
                        "Her grandmother saying there is a difference between being careful and spending your whole life behind glass."
                    ],
                    "emotions": {
                        "surface_emotion": "Calm, luminous steadiness",
                        "hidden_underlying_emotion": "Heart-stopping vulnerability paired with fierce hope that Damian will choose honesty over control",
                    },
                    "needs": [
                        "See who Damian Halvorsen really is when every easy escape is sitting right in front of him",
                        "Protect Isabel from being erased a second time",
                    ],
                    "intentions": "Leave the locket on the railing, hold Damian to the truth in front of Isabel, and stand beside his answer when Martha comes through the door.",
                    "internal_monologue": "He had Isabel cornered and did not use his eyes. He kept his word to Henrik. Now take off the armor, Clara, put it on the wood, and give him thirty seconds to prove whether he is a thief of free will or a man worth standing beside when the Sheriff kicks the door open.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Simmering irritation at Clara's flawless small-town ambush with the Governor's aide.",
                    "whole_life_pressure": "Cannot snub the Governor's senior aide in front of county donors without causing a budget headache Monday.",
                    "sensory_perceptions": {
                        "sight": "The Governor's aide gesturing proudly toward an 1864 county map while the veranda doors swing shut behind Clara.",
                        "hearing": "Polite donor laughter blocking out whatever is being said on the dark terrace.",
                        "touch_and_kinesthetics": "Spiked cider tumbler warming slightly in her left hand.",
                        "smell": "Cinnamon, clove, and perfumed silk.",
                        "taste": "Dry impatience.",
                    },
                    "triggered_memories": [
                        "Clara's grandmother pulling the exact same polite civic stall at a 1996 town meeting."
                    ],
                    "emotions": {
                        "surface_emotion": "Gracious civic attentiveness",
                        "hidden_underlying_emotion": "Sharp annoyance realizing Clara just bought Damian thirty priceless seconds",
                    },
                    "needs": ["Extricate herself politely from the Governor's aide and step onto the veranda"],
                    "intentions": "Finish two sentences with the aide, stride straight out onto the terrace, and signal her flanking deputies up the garden stairs.",
                    "internal_monologue": "Clever little archivist, dropping the Governor's aide right across my boots. Ten more seconds of smiles, then I walk out onto that cedar porch and end this.",
                    "offscreen_activity": "Sheriff Martha finishes a clipped, gracious exchange with the Governor's aide ten yards inside the pavilion while holding the vervain-spiked cider glass and watching the veranda doors.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet shock seeing Damian actually hold the wager and Clara lay down her locket—stirring a fierce older-brother loyalty he thought died in 1864.",
                    "whole_life_pressure": "Two armed Council deputies carrying a silver lockbox are ten yards away along the dark boxwood walk.",
                    "sensory_perceptions": {
                        "sight": "Two dark uniforms rounding the cedar hedge with brass flashlights angled low, and Clara's brass locket glinting on the railing above.",
                        "hearing": "Gravel crunching under tactical boots and a heavy steel clasp clicking open.",
                        "touch_and_kinesthetics": "Cool night wind across his wrists as he steps cleanly off the stone wall.",
                        "smell": "Crushed boxwood and sharp vervain oil wafting off the deputies' silver case.",
                        "taste": "Cold resolve.",
                    },
                    "triggered_memories": [
                        "Standing shoulder-to-shoulder with Damian before the 1864 feud ever broke them apart."
                    ],
                    "emotions": {
                        "surface_emotion": "Calm, lethal readiness",
                        "hidden_underlying_emotion": "Startled pride that Damian finally held his line when it actually cost him something",
                    },
                    "needs": ["Keep Martha's flanking deputies off the veranda stairs without killing anyone"],
                    "intentions": "Step into the deputies' path in the dark boxwood alley and buy Damian, Clara, and Isabel time to finish the conversation.",
                    "internal_monologue": "He kept his word. And she actually set the locket down. All right, brother, you earned yourself two minutes. Let me handle the gentlemen with the silver box.",
                    "offscreen_activity": "Henrik drops silently from the stone garden wall into the dark boxwood alley to intercept Sheriff Martha's two flanking deputies before they reach the veranda stairs.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HERITAGE GALA VERANDA - NIGHT\n\n"
                "Cold October wind sweeps across the dark cedar deck. Ten yards inside the glass doors, CLARA touches the Governor's aide lightly on the sleeve, steering him neatly straight across SHERIFF MARTHA's path with an effortless civic smile. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_sheriff_martha",
                    25,
                    {"location": "heritage_gala_portrait_gallery", "emotional": "biting_tactical -> stalled_impatient"},
                    "Clara stalls Sheriff Martha inside the ballroom using the Governor's aide",
                )
                + "\n\n"
                "Out on the terrace, ISABEL ignores Damian's offered linen handkerchief. She steps straight into his space and slaps her laminated press badge sharply against his tuxedo lapel. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {"emotional": "horrified_lucid_betrayal -> fierce_demanding_clarity", "social_relational": "confronts_damian_over_free_will"},
                    "Isabel refuses passive comfort and demands an unedited reckoning for her stolen memory",
                )
                + "\n\n"
                "ISABEL\n"
                "Keep your linen, Damian. And keep your eyes on my chin if you know what is good for both of us. Tuesday night behind Creek Tavern, you reached into my head like it was an unlocked desk drawer.\n\n"
                "Her clutch stays gripped tightly at her side, the tiny red light hidden inside the clasp recording every syllable.\n\n"
                "ISABEL\n"
                "Yesterday at the Blue Ridge Inn, when I pushed Arthur Penn over cabernet and felt so brilliant calling your burner line, was any single piece of that actually mine? Or did you just wind me up and point me at the Sheriff's teeth because you were too bored to do your own legwork?\n\n"
                "The cedar veranda door clicks softly shut behind them. Clara steps out into the dim lantern spill, leaving Martha temporarily pinned ten yards behind the glass. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {"location": "heritage_gala_veranda", "emotional": "urgent_protective_poise -> luminous_unflinching"},
                    "Clara joins Damian and Isabel on the veranda after stalling Martha",
                )
                + "\n\n"
                "CLARA\n"
                "You have maybe thirty seconds before Sheriff Martha finishes bowing to the Governor's aide, and two of her deputies just went around the boxwood hedge with a metal case.\n\n"
                "Clara walks calmly up beside the damp cedar railing. Without breaking Damian's gaze, she reaches behind her neck, unfastens the tiny brass clasp, and sets her grandmother's vervain locket cleanly onto the wet wood between them. "
                + sc(
                    "W",
                    "object",
                    "obj_vervain_locket",
                    75,
                    {"spatial_location": "heritage_gala_veranda_railing", "ownership_possession": "set_down_in_trust_gambit", "status": "physically_removed_24h_clearance_started"},
                    "Clara unclasps her vervain locket and places it visibly on the railing as a profound dare of trust",
                )
                + " "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_vervain_immunity_gate",
                    50,
                    {"activation_status": "active", "cooldown_or_timer": "24h_bloodstream_clearance_started"},
                    "Physical locket removed; per scope_exceptions, full compulsion immunity persists for 24h clearance window while Clara believes she stands completely unarmored",
                    trigger_id="trg_vervain_immunity_gate",
                )
                + "\n\n"
                "ISABEL\n"
                "(staring at the locket, stunned)\n"
                "Wait. What are you doing? If that thing is what kept him out of your head, put it back on!\n\n"
                "CLARA\n"
                "(soft, steady, looking only at Damian)\n"
                "No. Last night he kept his word when I was armored, and two minutes ago he stood by those doors and let you remember everything instead of erasing you again. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    75,
                    {"social_relational": "high_stakes_trust_gambit", "emotional": "luminous_unflinching -> exposed_hopeful"},
                    "Clara strips away Damian's cynical excuse that people only stay when forced or safely shielded",
                )
                + "\n\n"
                "Down in the dark garden below the railing, gravel crunches sharply as Henrik steps out from the stone wall to block two advancing flashlights. Inside the glass, Martha breaks free of the Governor's aide and turns straight toward the terrace.\n\n"
                "CLARA\n"
                "Your brother is watching, Martha is twenty feet behind that glass, and I am standing right here with nothing between us. So tell Isabel the real truth about Tuesday and eighteen sixty-four, Damian. Or take the easy shortcut and prove every bad story about you right."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel's recorder is running as she demands to know what was truly hers, Clara has placed her vervain locket on the cedar railing as a breathtaking test of who you really are, Henrik is intercepting Martha's flanking deputies in the dark garden, and Sheriff Martha is twenty feet behind the glass carrying vervain-spiked cider.",
            "prompt": "Chunk 2 opens right here: in the thirty seconds before Martha pushes onto the veranda, what unvarnished truth do you give Isabel and Clara, and how do you handle the trap closing around all four of you?",
        },
    }

    return [
        (move_1, beat_1),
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

    print(f"=== Building Chunk 1 for {seed['title']} ({len(beats)} beats) ===")
    for idx, (player_move, beat_json) in enumerate(beats, start=1):
        v = validate_beat(beat_json, engine, player_input=player_move)
        print(
            f"Beat {idx:02d} [{beat_json['turn_metadata']['in_world_timestamp']}] "
            f"'{beat_json['turn_metadata']['scene_title']}': "
            f"errors={len(v.errors)}, warnings={len(v.warnings)}, "
            f"clean_words={v.metrics.get('clean_words')}, "
            f"dial_ratio={v.metrics.get('dialogue_ratio')}, "
            f"inline_sc={v.metrics.get('inline_state_changes')}"
        )
        if v.errors:
            for e in v.errors:
                print(f"  ERROR: {e}")
        if v.warnings:
            for w in v.warnings:
                print(f"  WARN:  {w}")
        assert v.ok, f"Beat {idx} failed validation with errors: {v.errors}"
        assert not v.warnings, f"Beat {idx} produced warnings: {v.warnings}"

        engine.apply_beat(player_move, beat_json)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "CHUNK_01_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=2,
        beats_per_chunk=8,
        out_path=OUT_DIR / "chunk_02_handoff.md",
    )

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]

    summary = {
        "scenario_id": engine.scenario_id,
        "beats": engine.beat_count,
        "visible_words": total_visible_words,
        "total_words_with_notes": total_all_words,
        "avg_visible_words_per_beat": round(total_visible_words / max(1, engine.beat_count), 1),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "qa_items_count": qa_info["total_qa_items"],
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_01.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_02_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 1 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
