"""Build Chunk 8 -- Season 2 Act II: The 1865 Sunset Clause & The Richmond Banking Tier (Beats 81-96)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 7 Season 2 Act I checkpoint
(`beat_count == 80` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 7 if needed), advances 16 sequential beats
(Beats 81-96) from Thursday, Nov 26, 2026 (9:22 PM) through Tuesday, Dec 1, 2026 (10:40 PM),
validates every beat with zero errors, zero warnings, 350-500 visible screenplay words,
and >=0.80 dialogue ratio, folds world/mind/narrative state deterministically, appends
a ~140-word Chunk 8 chronicle summary to `engine.arc_summaries`, and exports:
  - world_state.json (96 cumulative beats)
  - beats.jsonl (96 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 96 beats, zero em-dashes)
  - benchmark_qa.jsonl (cumulative auto + Chunk 6/7/8 distant-callback & trigger-collision QA items)
  - chunk_09_handoff.md (Season 2 Act III handoff brief for Beats 97-112 approaching Dec 7)
"""

from __future__ import annotations

import json
import re
import subprocess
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


def _build_chunk_8_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 81-84 (Threshold Crossing & Sunset Compact, Ash Stubs & Dominion Bank, Front Page Ink, Brass Hinge)."""

    # =========================================================================
    # BEAT 81: Salt Over the Threshold (Thursday, Nov 26, 2026 | 9:22 PM)
    # =========================================================================
    move_81 = (
        "Seven minutes later at nine-twenty-two Thanksgiving night, I step cleanly aside on "
        "Halvorsen Manor's wet white-oak west portico and pull the heavy front door wide "
        "without a trace of parlor irony, telling Dr. Vivienne Hargrave evenly that our gate "
        "is open to any Hargrave who walks in under honest terms. Guiding Vivienne, Clara, "
        "Henrik, Martin Galloway, and Isabel into the firelit library where the cedar lockbox "
        "still rests on the oak table, I clear a stone pitcher on the hearth mantel for her "
        "living sprig of winter crimson vervain and wait with open hands as Clara unlocks "
        "the mahogany Fourth Seal box's hidden velvet lining under Galloway's sworn witness."
    )
    beat_81 = {
        "turn_metadata": {
            "beat_id": 81,
            "scene_title": "Salt Over the Threshold",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-11-26T21:22:00Z",
            "in_world_day_label": "Thursday, Nov 26, 2026 | 9:22 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 minutes",
            "calendar_check": "Advances monotonically +7m from Thursday 2026-11-26T21:15:00Z (Beat 80) to 2026-11-26T21:22:00Z; transitions directly from the sleet-lashed west portico into Halvorsen Manor's firelit library.",
            "why_cut_here": "Pays off Beat 80's cliffhanger immediately, places Vivienne Hargrave's living crimson vervain sprig openly on Damian's mantel as an armed truce, confronts Henrik with Evelyn Reid's 1865 secret, and formally plants NEW TRIGGER 1 (`trg_1865_sunset_bloodline_compact`) with full scope exceptions and hard invariants.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants to unseal and authenticate Evelyn Reid's original November 18, 1865 sunset addendum inside the mahogany box under Galloway's witness; Vivienne wants to make sure crossing Damian's threshold costs neither her pride nor Nathaniel Hargrave's reckoning.",
                    "what_if_they_fail": "If Reid and Hargrave cannot agree on lawful ground rules before midnight December 7, Halvorsen Manor's 1864 Sanctuary Charter expires permanently.",
                    "why_now": "9:22 PM Thanksgiving night: 11 days and 2 hours 38 minutes remain until midnight Monday, December 7, 2026, while smoke still rises from Alderbrook's eastern glasshouse.",
                },
                "value_charge_flip": "sanctuary_standing: local_covenant -> dual_bloodline_countdown",
                "active_opposition_and_clock": "Midnight Monday, December 7, 2026 sunset clause (`trg_1865_sunset_bloodline_compact`, 266.6h remaining) and unseen Richmond arsonists who just burned Alderbrook Hall.",
                "someone_behaves_badly": "Vivienne deliberately sets her stoneware pitcher of winter crimson vervain dead center on Halvorsen Manor's hearth mantel like a boundary stake and reminds Henrik bluntly that polite tea does not pay for a drowned twenty-nine-year-old uncle.",
            },
            "core_problem": "Evelyn Reid bound two estranged human bloodlines to the same midnight lock in 1865, yet inviting a soot-streaked Hargrave into the house of the vampire who drowned her kinsman feels like locking flint inside a powder magazine.",
            "pressure_and_dilemma": "Turning Vivienne away forfeits the sanctuary automatically on December 7; housing her puts a permanently vervain-steeped adversary inside the manor while Richmond arsonists hunt her shipping stubs.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stays unshielded by free choice in the library while Vivienne stands permanently steeped in frost-hardy winter vervain beside the hearth.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian opens the manor threshold with zero compulsion and full record visibility as Clara examines Evelyn's 1865 stitch.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Vault One's 1864 Charter is now directly bound to the 1865 sunset clause; without Reid-Hargrave unity on December 7, local sanctuary terminates.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Vivienne's living winter cutting sits openly in water on Damian's mantel while her fire-singed Alderbrook sales stubs wait in Galloway's evidence case.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero Halvorsen compulsion permitted anywhere in Virginia; Eleanor Marsh's December 7 sitting now coincides hour-for-hour with Evelyn's midnight sunset.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "The locked black mahogany Fourth Seal box now sits physically inside Halvorsen Manor's library under Galloway's lawful chain of custody.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Vivienne brings one single living propagation stem across the James strictly for biological preservation after arsonists destroyed her eastern wing; both sides explicitly note the pact holds.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "NEW TRIGGER 1 PLANTED: Unseals Evelyn Reid and Thomas Hargrave's November 18, 1865 midnight December 7, 2026 sunset clause requiring uncoerced Reid-Hargrave joint restitution before Eleanor Marsh while sparing Bramwell's 312-acre endowment.",
                },
            ],
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Damian opened Halvorsen Manor's front door without bluff or arrogance and placed water on his own hearth for her living red-vervain stem",
                        "Clara Reid verified Evelyn Reid's November 18, 1865 original iron-gall addendum inside the mahogany box under Galloway's eye",
                    ],
                    "falsely_believes": [
                        "Henrik and Damian will try to charm or guilt her into signing a painless waiver before December 7"
                    ],
                    "hides": [
                        "Exhaustion beneath her soot-smudged wool coat after driving sixty miles through freezing sleet with her family's burned glasshouse behind her"
                    ],
                    "must_not_know": [
                        "That her late father Edmund Hargrave pledged Alderbrook's collateral to Dominion Clearinghouse in 2019"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Evelyn Reid secretly traveled to Alderbrook Hall in November 1865 and co-signed a December 7, 2026 midnight sunset clause with Thomas Hargrave",
                        "Vivienne Hargrave brought the mahogany Fourth Seal box and a living stem of winter red vervain straight into their library",
                    ],
                    "falsely_believes": [
                        "Evelyn Reid acted strictly out of fear of Halvorsen relapse rather than hope of real human alliance"
                    ],
                    "hides": [
                        "Quiet sorrow seeing how clearly Evelyn remembered Nathaniel Hargrave even a year after the river"
                    ],
                    "must_not_know": [
                        "The matching 1865 initials engraved inside the brass hinge of Clara's Vault Two locket"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "The original 1865 parchment stitched under the mahogany box's velvet base matches Evelyn Reid's exact hand and explicitly exempts Bramwell's municipal trust while setting a midnight December 7, 2026 sunset clock",
                        "Neither proxy signatures nor coerced testimony can satisfy Evelyn's compact",
                    ],
                    "falsely_believes": [
                        "Galloway's shipping stubs will point to a modest Richmond shell company rather than a Tier-1 federal clearinghouse"
                    ],
                    "hides": [
                        "Fierce quiet admiration for Evelyn Reid's foresight in building a real check on both houses"
                    ],
                    "must_not_know": [
                        "Grant Whitaker's name before they open Galloway's charred stubs"
                    ],
                },
            },
            "cause_and_effect": "Beat 80 (Vivienne arrived soot-streaked on the portico holding Evelyn's 1865 sunset photostat) -> Because Damian opens the door cleanly and Clara unseals the original November 18, 1865 velvet-lining parchment under Galloway's witness -> `trg_1865_sunset_bloodline_compact` enters live statutory force with an 11-day midnight countdown and an armed Tidewater truce inside Halvorsen Manor.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Break down sobbing over her burned greenhouse or immediately become Damian's warm ally.",
                    "original_chosen_reaction": "Plant her crimson vervain stem squarely in water on Damian's mantel like a cold botanical treaty flag, state the 1865 sunset terms with Cambridge precision, and refuse to let hospitality blur Nathaniel Hargrave's bill.",
                    "new_light_reframe": "Establishes an electric, dignified adult standoff inside the manor rather than instant team bonding.",
                    "voice_fingerprint_check": "Crisp Tidewater-Cambridge botanical cadence; unsentimental and razor-measured.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Get defensive about Evelyn keeping secrets from him.",
                    "original_chosen_reaction": "Read Evelyn's 1865 cursive quietly beside his stiff scarred shoulder and concede aloud that Evelyn was wiser than either brother in 1865.",
                    "new_light_reframe": "Deepens Henrik's earned humility and catches Vivienne slightly off-guard.",
                    "voice_fingerprint_check": "Spare, resonant nineteenth-century weight with zero wasted words.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp instinct recognizing the biting aroma of winter red vervain sitting openly on his own limestone mantel, countered by calm deliberate pride in not flinching.",
                    "whole_life_pressure": "Eleven days remain until midnight December 7, and three different agencies plus an arsonist syndicate are converging on his dining table.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's soot-marked tweed coat beside white-oak firelight, the crimson vervain stem glowing dark scarlet in clear water on his mantel, and Clara's slender fingers lifting the stitched 1865 vellum.",
                        "hearing": "Sleet tapping the library panes and Galloway snapping the brass clasps of his state evidence case.",
                        "touch_and_kinesthetics": "Warmth of the hearth against his left side contrasting with cold sleet damp on his coat cuffs.",
                        "smell": "Woodsmoke, crushed red vervain, iron-gall paper, and cedar ash.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "November 1865 when Evelyn Reid left Bramwell for three days saying she had family linen to collect near Charlottesville."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady, unhurried hospitality",
                        "hidden_underlying_emotion": "Wry, sober awe realizing Evelyn Reid outmaneuvered both Halvorsen brothers from across a century",
                    },
                    "needs": ["Keep Vivienne's alliance grounded on straight truth and move straight into Galloway's charred shipping stubs"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Botanist's instinct keeping her last undamaged winter propagation stem in cool water before even unbuttoning her smoke-stained coat.",
                    "whole_life_pressure": "Her Goochland farm manager is texting photos of charred glass panes while her phone buzzes in her coat pocket.",
                    "sensory_perceptions": {
                        "sight": "Clean oak bookshelves, Henrik's stiff scarred shoulder under dark flannel, and Clara's calm ungloved fingers authenticating the 1865 parchment.",
                        "hearing": "Hearth logs settling and Isabel clicking her ballpoint pen ready.",
                        "touch_and_kinesthetics": "Cool glazed stoneware pitcher under her palm as she sets the crimson sprig squarely between two brass candlesticks.",
                        "smell": "Cedar firelight mixing sharply with the kerosene smoke still trapped in her wool sleeves.",
                        "taste": "Charred resin.",
                    },
                    "triggered_memories": [
                        "Her grandfather Thomas Hargrave's portrait above Alderbrook's library mantle, staring down at the black mahogany box."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, unyielding Tidewater poise",
                        "hidden_underlying_emotion": "Stinging grief for her burned 1859 conservatory held strictly behind steel manners",
                    },
                    "needs": ["Record the 1865 sunset clause clearly on the table, preserve her living cultivar, and turn Galloway's stubs back on whoever torched her estate"],
                    "intentions": "Establish unambiguous terms on Halvorsen Manor's hearth so nobody mistakes shelter for submission.",
                    "internal_monologue": "He did not blink when I set live red vervain on his own hearthstone. Interesting. Still, a quiet fireplace does not erase eighteen sixty-four, and Evelyn Reid left me the sharper half of this key for a reason.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Archivist's disciplined clarity taking charge of a fragile 1865 primary source despite the late hour.",
                    "whole_life_pressure": "Her Archive logbook needs formal cross-entry by morning so Eleanor Marsh sees zero chain-of-custody gaps.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Reid's upright brown iron-gall strokes sewn neatly behind crimson silk lining inside the mahogany box.",
                        "hearing": "Henrik letting out a quiet, solemn breath beside her elbow.",
                        "touch_and_kinesthetics": "Dry rag paper smooth and intact under her cotton inspection gloves.",
                        "smell": "Beeswax, old silk, red vervain, and woodsmoke.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "Reading Evelyn's cornerstone diary page at five in the morning in Beat 41 and realizing how much her ancestor carried alone."
                    ],
                    "emotions": {
                        "surface_emotion": "Clear-eyed archival command",
                        "hidden_underlying_emotion": "Deep electric resolve realizing both Reid and Hargrave hold equal standing now",
                    },
                    "needs": ["Read the exact operational clauses of the 1865 addendum aloud so Galloway and Isabel hear every word cleanly"],
                    "intentions": "Authenticate the original 1865 parchment aloud and anchor the ground rules cleanly between Vivienne and the Halvorsens.",
                    "internal_monologue": "Authentic eighteen sixty-five rag stock, matching Evelyn's Vault One nib slant down to the last loop. She exempted Bramwell's public trust and locked both families to midnight December seventh. Brilliant woman.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old protective stiffness yielding to genuine quiet honesty as Evelyn's hidden hand proves how seriously she took Nathaniel's death.",
                    "whole_life_pressure": "Freezing rain makes the silver-vervain scar beneath his left clavicle ache steadily.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Reid's familiar handwriting dated November 18, 1865 and the dark crimson stem resting calmly on his brother's mantel.",
                        "hearing": "Clara reading Evelyn's sunset wording in a steady voice.",
                        "touch_and_kinesthetics": "Wool sweater brushing the healed ridge across his shoulder.",
                        "smell": "Fresh crimson vervain cutting across cedar hearth smoke.",
                        "taste": "Winter quiet.",
                    },
                    "triggered_memories": [
                        "Watching Evelyn ride east in November 1865 in a gray riding cloak and never once guessing she carried a treaty to Alderbrook Hall."
                    ],
                    "emotions": {
                        "surface_emotion": "Solemn, candid stillness",
                        "hidden_underlying_emotion": "Deep humbled gratitude that Evelyn tried to mend what 1864 broke",
                    },
                    "needs": ["Honor Vivienne's blunt boundary without defensiveness and put the focus squarely on the arsonists"],
                    "intentions": "Acknowledge Evelyn's 1865 wisdom directly to Vivienne and invite Galloway to lay the charred stubs on the table.",
                    "internal_monologue": "She rode sixty miles east in November frost without asking either brother's permission, and she was right to do it. Meet Thomas Hargrave's granddaughter straight, Henrik, without hiding behind manners.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical small-county watchfulness kicking into gear the second an out-of-county arson witness crosses his line.",
                    "whole_life_pressure": "Covering night shift personally so his two newly hired deputies stay on Main Street patrol.",
                    "sensory_perceptions": {
                        "sight": "Windshield wipers sweeping sleet off Mill Creek Road's lower gate.",
                        "hearing": "Quiet Channel One county dispatch static.",
                        "touch_and_kinesthetics": "Warm steering wheel grip inside his idling cruiser.",
                        "smell": "Black diner coffee and wet wool.",
                        "taste": "Strong coffee.",
                    },
                    "triggered_memories": ["Pulling night watch outside Bramwell Courthouse before Catherine Caldwell's arrest."],
                    "emotions": {
                        "surface_emotion": "Calm, watchful steadiness",
                        "hidden_underlying_emotion": "Tight protective focus keeping Richmond trouble off Bramwell's roads",
                    },
                    "needs": ["Log every headlight approaching Mill Creek Road cleanly overnight"],
                    "intentions": "Hold the lower timber boundary gate under lawful county patrol.",
                    "internal_monologue": "Goochland arson three hours after a Baltimore firing. Nobody drives up Mill Creek Road tonight without crossing my cruiser's camera first.",
                    "offscreen_activity": "Parks his Bramwell County cruiser visibly beside the 312-acre municipal endowment marker on Mill Creek Road and logs Vivienne Hargrave's protective witness residence on Channel One.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Firelight gleams across oak shelves. VIVIENNE HARGRAVE places her stoneware pitcher holding the living winter crimson vervain stem squarely dead center on Damian's limestone mantel as CLARA slips cotton gloves over her hands and lifts the original stitched parchment from the mahogany Fourth Seal box.\n\n"
                "CLARA\n"
                "Original November eighteenth, eighteen sixty-five rag stock, iron-gall ink matching Vault One down to the final flourish. Listen closely, Martin, because Evelyn Reid wrote this like an appellate judge: at midnight on Monday, December seventh, twenty-twenty-six, Halvorsen Manor's sanctuary charter expires permanently unless both living human bloodlines, Reid and Hargrave, enter a joint sworn restitution accord before Baltimore's Chief Registrar. No proxies, no coerced signatures, and zero power to touch Bramwell Crossing's municipal endowment trust. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_1865_sunset_bloodline_compact",
                    100,
                    {
                        "name": "Evelyn Reid's 1865 Sunset Bloodline Compact",
                        "activation_status": "active",
                        "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                        "condition": "At midnight Monday, December 7, 2026 (2026-12-07T00:00:00Z), Halvorsen Manor's 1864 Sanctuary Charter expires permanently unless BOTH living human signatory heirs (Clara Reid and Dr. Vivienne Hargrave) enter a joint sworn Restitution & Stewardship Accord before Eleanor Marsh acknowledging Nathaniel Hargrave's December 1864 death without coercion.",
                        "exceptions": [
                            "Does not alter Bramwell Crossing's permanently deeded 312-acre Municipal Waterworks & School Endowment Trust under any sunset outcome",
                            "Automatically pauses the midnight clock for 72 hours ONLY if a verified act of criminal arson or federal preemption litigation physically blocks the December 7 courtroom sitting",
                            "Cannot be satisfied by proxy, power of attorney, or any statement given under supernatural compulsion",
                        ],
                        "hard_invariants": [
                            "Vivienne Hargrave remains permanently vervain-steeped (Verbena sanguinea hyemalis); Clara Reid remains unshielded by free choice; zero Halvorsen compulsion permitted statewide under Clause Six",
                            "Both Reid and Hargrave heirs retain independent veto power right up to midnight December 7",
                        ],
                        "intensity_driver": "eleven_day_dual_bloodline_midnight_clock",
                        "cooldown_or_timer_hours": 266.6,
                    },
                    "Clara authenticates Evelyn Reid and Thomas Hargrave's November 18, 1865 sunset addendum inside the mahogany Fourth Seal box under Galloway's witness",
                    trigger_id="trg_1865_sunset_bloodline_compact",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Let us keep two facts cleanly separated while I warm my hands at your hearth, Mr. Halvorsen. First, bringing this single surviving rootstock across the James after arsonists burned my eastern wing does not breach our Alderbrook glasshouse pact; it stays in water right on your mantel where every eye in this room can see it. Second, crossing your open threshold does not forgive December eighteen sixty-four or soften Nathaniel Hargrave's ledger by a single comma.\n\n"
                "HENRIK shifts slightly, favoring his stiff scarred left shoulder as he studies Evelyn's faded signature without flinching. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {
                        "location": "halvorsen_manor_library",
                        "emotional": "humbled_transparent_kinship -> solemn_unflinching_accountability",
                        "knowledge_gained": "evelyn_reid_co_signed_1865_sunset_compact_with_thomas_hargrave",
                    },
                    "Henrik reads Evelyn Reid's 1865 sunset compact and owns 1864 plainly in front of Vivienne Hargrave",
                )
                + "\n\n"
                "HENRIK\n"
                "Evelyn told us she rode east for winter linen in November sixty-five. She never asked either brother's permission, Dr. Hargrave, and judging by that ink, she was far wiser than both of us. Nobody in this house is asking you for cheap absolution tonight. You have our word on zero shortcuts, and Acting Sheriff Harlan already parked a county cruiser down by the endowment gate.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Before anybody settles nineteenth-century debts, look at the twenty-first-century felony sitting in my steel case. Your eastern glasshouse did not catch fire by accident three hours after Paul Hendricks lost his Baltimore job, Doctor. Clear a corner of that oak table, Miss Reid, because the shipping stubs Dr. Hargrave pulled out of the smoke have an escrow clearing number stamped across the bottom margin that I have seen exactly once before."
            )
        },
        "player_handoff": {
            "active_dilemma": "Evelyn Reid's November 18, 1865 sunset clause is now live (`trg_1865_sunset_bloodline_compact`), locking Reid and Hargrave to a midnight December 7 countdown while Vivienne's crimson vervain sits openly on Damian's mantel and Galloway prepares to match her fire-singed shipping stubs to a familiar Season 1 clearing code.",
            "prompt": "Clear the oak table under the brass reading lamp forty-eight minutes later as Galloway unseals Vivienne's charred botanical stubs beside Leland Pruitt's Season 1 federal proffer: how do you press the forensic trail toward Richmond's banking tier?",
        },
    }

    # =========================================================================
    # BEAT 82: Ash on the Shipping Stubs (Thursday, Nov 26, 2026 | 10:10 PM)
    # =========================================================================
    move_82 = (
        "Forty-eight minutes later at ten-ten Thanksgiving night around the cleared library "
        "table, I brew fresh black coffee in silence and set plain stoneware mugs out for "
        "Galloway, Isabel, Clara, and Vivienne without hovering over their evidence sleeves. "
        "Watching Martin Galloway lay Vivienne's soot-blackened Alderbrook botanical invoices "
        "directly alongside Leland Pruitt's Season One Cayman Trust Eight-Eight-Four-B "
        "federal proffer transcript, I lean quietly against the oak bookcase with hands in "
        "my pockets and ask Galloway dryly whose Richmond clearing stamp just bought both "
        "Catherine Caldwell's mercenaries and Paul Hendricks's rigged wax cylinder."
    )
    beat_82 = {
        "turn_metadata": {
            "beat_id": 82,
            "scene_title": "Ash on the Shipping Stubs",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-11-26T22:10:00Z",
            "in_world_day_label": "Thursday, Nov 26, 2026 | 10:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "48 minutes",
            "calendar_check": "Advances monotonically +48m from 2026-11-26T21:22:00Z to 2026-11-26T22:10:00Z; grounded around Halvorsen Manor's library table.",
            "why_cut_here": "Weaves a concrete Season 1->2 distant callback (Beat 56 Leland Pruitt's voluntary federal proffer after Clara's 'Close the ledger'), unmasks the exact senior Richmond federal-banking chair behind Catherine Caldwell, Paul Hendricks, and the Alderbrook arson (**Grant Whitaker**, Chair of **Dominion Clearinghouse & Trust**), and sets Isabel's Friday morning front-page detonation in motion.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Galloway and Isabel want verifiable documentary proof connecting Caldwell's Season 1 shell wire, Hendricks's Goochland bribe, and tonight's Goochland arson to one upstream principal; Vivienne wants to know who ordered her family glass burned.",
                    "what_if_they_fail": "Without an upstream banking name, tomorrow's Chronicle prints a half-story and the arsonists vanish behind layered shell LLCs.",
                    "why_now": "Isabel's Friday Chronicle press deadline locks at midnight (1 hour 50 minutes away).",
                },
                "value_charge_flip": "adversary_scale: rogue_litigator_and_deputy -> tier_one_richmond_clearinghouse",
                "active_opposition_and_clock": "Midnight Chronicle print lock + Grant Whitaker's Dominion Clearinghouse & Trust controlling $680M in Chesapeake-Piedmont municipal watershed securitization.",
                "someone_behaves_badly": "Isabel sharply stops Clara from softening a single line of her draft, reminding the table curtly that she is not Halvorsen Manor's house publicist and will print every verified routing code regardless of whose toes bleed.",
            },
            "core_problem": "Catherine Caldwell and Paul Hendricks were never the architects; they were disposable field contractors for a respected Richmond clearinghouse chair trying to liquidate historic 1864 municipal trusts into a $680M federal water-bond pool.",
            "pressure_and_dilemma": "Naming Dominion Clearinghouse's subsidiary in Friday morning's paper forces Grant Whitaker out into daylight immediately, inviting crushing Richmond legal retaliation within hours.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara remains unshielded at the table; Vivienne remains permanently vervain-steeped beside the fire-singed stubs.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Direct Season 1 Beat 56 callback: Clara's voluntary 'Close the ledger' release of Leland Pruitt produced the clean, admissible federal proffer now matching Vivienne's stubs.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Reveals why Bramwell's 1864 Charter was targeted first: cracking one 1864 Eastern Seaboard precedent opens six more watershed estates for Dominion's $680M securitization.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "FIRING: The fire-rescued Nov 3 courier stub links Caldwell's red-vervain purchase straight through Tidewater Reserve Partners into Dominion Clearinghouse & Trust.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero Halvorsen compulsion permitted; every trace built strictly on admissible state and federal banking records.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Galloway prepares to transmit the Dominion routing match directly to Eleanor Marsh's federal banking liaisons.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Isabel's lifted embargo now fires squarely at Tidewater Reserve Partners and Paul Hendricks rather than targeting Vivienne as a willing conspirator.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Exposing Grant Whitaker gives Reid and Hargrave a concrete shared enemy, yet December 7's midnight countdown stays untouched.",
                },
            ],
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Leland Pruitt's Season 1 voluntary federal proffer (Beat 56) carries correspondent clearing suffix DC-7741 above Cayman Trust 884-B",
                        "Vivienne's fire-rescued Nov 3 shipping stub and Paul Hendricks's $15,000 Goochland wire share the exact same clearing suffix owned by Tidewater Reserve Partners, an off-book subsidiary of Grant Whitaker's Dominion Clearinghouse & Trust in Richmond",
                    ],
                    "falsely_believes": [
                        "Grant Whitaker's interest in Bramwell Crossing is strictly commercial $680M municipal watershed securitization"
                    ],
                    "hides": [
                        "Grim realization that subpoenaing a Tier-1 federal clearinghouse chair from a rural Blue Ridge exile desk will paint a massive target on his badge by sunrise"
                    ],
                    "must_not_know": [
                        "That Whitaker personally knows about the supernatural history behind the seven 1864 charters and drinks vervain tisane"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Suffix DC-7741 links Caldwell's mercenaries, Hendricks's $15,000 wax swap, and Tidewater Reserve Partners directly to Grant Whitaker's Dominion Clearinghouse & Trust",
                        "Her midnight Chronicle front page will print the verified clearing chain cleanly without waiting for permission from anybody in this room",
                    ],
                    "falsely_believes": [
                        "Dominion Clearinghouse's chief counsel will only send routine cease-and-desist letters tomorrow"
                    ],
                    "hides": [
                        "Sharp professional thrill realizing she is about to break the biggest Virginia banking scandal of the decade out of a mountain county paper"
                    ],
                    "must_not_know": [
                        "Damian's supernatural biology"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Grant Whitaker, Chair of Dominion Clearinghouse & Trust, sits atop the exact shell subsidiary that bought her Nov 3 resin and sent arsonists to Alderbrook tonight"
                    ],
                    "falsely_believes": [
                        "Alderbrook Hall itself has clean debt-free title far beyond Dominion Clearinghouse's reach"
                    ],
                    "hides": [
                        "A sudden uneasy flicker remembering her late father Edmund Hargrave's private trips to Richmond in 2019"
                    ],
                    "must_not_know": [
                        "That Edmund Hargrave signed a $4.2M Dominion collateral note pledging Alderbrook's Fourth Seal custody"
                    ],
                },
            },
            "cause_and_effect": "Beat 81 (Galloway noticed a familiar clearing stamp on Vivienne's fire-rescued shipping stubs) -> Because Galloway cross-matches the DC-7741 suffix against Leland Pruitt's Beat 56 federal proffer and Paul Hendricks's Goochland wire -> Grant Whitaker and Dominion Clearinghouse & Trust are unmasked as the senior Richmond banking tier, launching Isabel's midnight front-page exposé.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Deliver a dramatic conspiracy-thriller monologue about shadowy cabals.",
                    "original_chosen_reaction": "Tap three dry bank clearing digits (`DC-7741`) with a yellow highlighter like a seasoned Virginia prosecutor laying out an ordinary, devastating paper trail.",
                    "new_light_reframe": "Makes the Richmond banking tier feel frighteningly real, institutional, and HBO-grounded.",
                    "voice_fingerprint_check": "Dry, clipped state-prosecutor precision.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Ask Damian or Clara how they want the article framed.",
                    "original_chosen_reaction": "Cut Clara off cleanly when Clara suggests phrasing Dominion's tie carefully, reminding the room she verifies two independent sources and prints strictly on Chronicle authority.",
                    "new_light_reframe": "Protects Isabel's fierce Season 1 independence and keeps real friction alive in the room.",
                    "voice_fingerprint_check": "Fast, unbought newsroom brass.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp strategic satisfaction seeing Clara's Beat 56 mercy on Leland Pruitt come back three weeks later as the exact admissible key unlocking Richmond's bank.",
                    "whole_life_pressure": "Dominion Clearinghouse is not a county councilman; Whitaker has federal lawyers and deep pockets.",
                    "sensory_perceptions": {
                        "sight": "Yellow highlighter cutting cleanly across three matching 'DC-7741' lines on charred receipt paper, Pruitt's court exhibit, and Hendricks's wire sheet.",
                        "hearing": "Isabel typing furiously on her battered laptop keyboard while rain drums against the windows.",
                        "touch_and_kinesthetics": "Solid walnut bookcase edge cool behind his shoulders.",
                        "smell": "Fresh dark-roast coffee, kerosene ash on sealed plastic sleeves, and hearth cedar.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": [
                        "Standing beside Clara in Bramwell Town Hall in Beat 56 when she said 'Close the ledger' and Leland Pruitt still handed the binder over of his own free will."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, focused calm",
                        "hidden_underlying_emotion": "Quiet admiration seeing uncompelled Season 1 restraint pay off harder than any mind trick ever could",
                    },
                    "needs": ["Let Galloway and Isabel lock the paper chain cleanly and prepare for Whitaker's inevitable Friday morning counterpunch"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Deep vindication realizing his punitive Blue Ridge rural exile just put him dead center in the biggest white-collar arson case in Virginia.",
                    "whole_life_pressure": "His bureau supervisor in Richmond owes half his retirement board seats to Dominion Clearinghouse's civic foundation.",
                    "sensory_perceptions": {
                        "sight": "Three sealed plastic sleeves aligned neatly beneath the brass banker's lamp.",
                        "hearing": "Vivienne setting her mug down sharply at the name Grant Whitaker.",
                        "touch_and_kinesthetics": "Warm stoneware coffee mug easing the damp chill in his knuckles.",
                        "smell": "Coffee and singed ledger paper.",
                        "taste": "Strong dark roast.",
                    },
                    "triggered_memories": ["Typing his Inspector General whistleblower brief in Beat 63 knowing Richmond would exile him for it."],
                    "emotions": {
                        "surface_emotion": "Bone-dry methodical poise",
                        "hidden_underlying_emotion": "Cold relish watching a $680M Richmond clearinghouse leave fingerprints in Goochland soot",
                    },
                    "needs": ["Lock the DC-7741 paper match into state evidence and route a sealed copy straight to Eleanor Marsh's federal liaison"],
                    "intentions": "Lay out the exact three-point banking chain linking Caldwell, Hendricks, and Alderbrook's arson directly to Grant Whitaker's Dominion Clearinghouse.",
                    "internal_monologue": "Leland Pruitt stayed clear-minded enough in Beat fifty-six to give federal prosecutors the exact clearing suffix. Now DC-7741 sits burned onto Dr. Hargrave's shipping stub. Grant Whitaker is going to have a very bad Friday morning.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought journalistic pride bristling immediately at the slightest hint of anyone editing her lede.",
                    "whole_life_pressure": "Bramwell Chronicle's offset printer locks plates at midnight sharp, and her editor already texted twice.",
                    "sensory_perceptions": {
                        "sight": "Galloway's yellow highlight glowing across DC-7741 and Tidewater Reserve Partners.",
                        "hearing": "Clara suggesting a cautious phrasing on Dominion's parent board.",
                        "touch_and_kinesthetics": "Warm laptop keys flying under her fingers.",
                        "smell": "Dark coffee and wet raincoats.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Walking out of Creek Tavern in Beat 4 swearing nobody would ever steer her memory or her ink again."],
                    "emotions": {
                        "surface_emotion": "Razor-sharp newsroom grit",
                        "hidden_underlying_emotion": "Fierce pride breaking a statewide banking story from a rural mountain desk",
                    },
                    "needs": ["Verify every digit of Tidewater Reserve Partners' state filing and hit her midnight print lock"],
                    "intentions": "Confirm the corporate registration match aloud and shut down any attempt to soften Friday's front page.",
                    "internal_monologue": "Tidewater Reserve Partners LLC, registered to Dominion Clearinghouse's Richmond annex, paying Caldwell's mercenaries and Hendricks's ferry bribe. Two primary documents plus a state fire marshal report. Nobody in this room touches my headline.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Cold Tidewater shock hearing Grant Whitaker's name — a man who once stood politely at her late father's funeral.",
                    "whole_life_pressure": "Trying to remember why her father's 2019 Richmond lawyer folder had Dominion Clearinghouse stationery clipped inside.",
                    "sensory_perceptions": {
                        "sight": "The clean black letters 'DOMINION CLEARINGHOUSE & TRUST' on Galloway's registry printout.",
                        "hearing": "Isabel's rapid typing and Clara's calm voice.",
                        "touch_and_kinesthetics": "Fingertips pressed flat against the oak tabletop.",
                        "smell": "Coffee and faint woodsmoke off her sleeves.",
                        "taste": "Dry iron.",
                    },
                    "triggered_memories": ["Grant Whitaker shaking her hand politely beside Alderbrook's boxwood drive after her father's 2021 funeral."],
                    "emotions": {
                        "surface_emotion": "Icy aristocratic stillness",
                        "hidden_underlying_emotion": "Sickening suspicion that Whitaker knew far too much about Alderbrook Hall's layout before tonight's fire",
                    },
                    "needs": ["Confirm Whitaker's exact institutional motive and check her late father's estate box tomorrow"],
                    "intentions": "Identify Grant Whitaker plainly to the room and confirm he stood inside Alderbrook's conservatory five years ago.",
                    "internal_monologue": "Grant Whitaker stood in my eastern propagation house five years ago praising my late father's glass framing. Now his subsidiary bought my resin and burned that exact roof down. Tomorrow morning we take the gloves off.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Yellow highlighter cuts across three plastic evidence sleeves beneath the brass lamp: Vivienne's soot-ringed shipping stub, Paul Hendricks's wire slip, and Leland Pruitt's Season One federal proffer. INVESTIGATOR GALLOWAY taps the matching code beside CLARA, ISABEL, and VIVIENNE HARGRAVE.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Three separate crimes, one correspondent clearing suffix: D-C-seven-seven-four-one. Because Miss Reid released Leland Pruitt cleanly in Town Hall three weeks ago, his federal proffer held up completely in Richmond court, and his Cayman Trust eight-eight-four-B account clears straight through Tidewater Reserve Partners. That exact shell wired Paul Hendricks fifteen thousand dollars Monday night, bought Dr. Hargrave's November third red vervain, and answers directly to Dominion Clearinghouse and Trust in Richmond, chaired by Grant Whitaker. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    75,
                    {
                        "knowledge_gained": "dc7741_links_caldwell_hendricks_and_arson_to_grant_whitaker_dominion_clearinghouse",
                    },
                    "Galloway cross-matches Pruitt's Beat 56 federal proffer, Hendricks's wire, and Vivienne's fire-rescued stubs to Grant Whitaker's Dominion Clearinghouse & Trust",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE sets her coffee mug down with clipped, glacial stillness.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Grant Whitaker stood inside my eastern glasshouse five years ago after my father's funeral, admiring the eighteen fifty-nine cypress rafters. He chairs Richmond's municipal water-infrastructure clearing pool, six hundred and eighty million dollars waiting on seven historic Eastern Seaboard watershed charters to break. If Bramwell Crossing's eighteen sixty-four sanctuary collapses on December seventh, Dominion Clearinghouse strips all six remaining sanctuaries down to bare development title.\n\n"
                "CLARA\n"
                "Wait, Isabel, before you put Grant Whitaker's personal name above the fold tonight, make sure Tidewater Reserve's officer filing gives you airtight libel armor so his lawyers cannot gag the paper by noon.\n\n"
                "ISABEL snaps her eyes up over her laptop screen, flinty and completely unbought. "
                + sc(
                    "W",
                    "object",
                    "obj_friday_chronicle_dominion_expose",
                    75,
                    {
                        "ownership_possession": "npc_isabel",
                        "spatial_location": "halvorsen_manor_library",
                        "physical_condition": "verified_midnight_print_proof_naming_tidewater_reserve_and_dominion_clearinghouse",
                    },
                    "Isabel locks her independent Friday Chronicle front page naming Paul Hendricks, Alderbrook's arson, and Tidewater Reserve Partners' Dominion Clearinghouse clearing tie",
                )
                + "\n\n"
                "ISABEL\n"
                "With all due respect, Clara, I have Virginia State Corporation Commission officer filings open in tab two, two sworn state exhibits on this table, and an official Goochland accelerant report. I am not Halvorsen Manor's publicist, and nobody in this house trims my copy. Friday morning's Chronicle prints Tidewater Reserve Partners, Paul Hendricks, Alderbrook's arson, and Dominion Clearinghouse's clearing suffix clean across column one at midnight sharp.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Print it clean, Miss Vargas. Because by nine o'clock tomorrow morning Grant Whitaker is going to send his sharpest Richmond lawyers straight up Route Six looking to bury both your press and Miss Reid's vault."
            )
        },
        "player_handoff": {
            "active_dilemma": "Leland Pruitt's Season 1 proffer and Vivienne's charred stubs just unmasked Grant Whitaker's Dominion Clearinghouse & Trust ($680M watershed securitization) behind Caldwell, Hendricks, and the Alderbrook arson, and Isabel is locking Friday's explosive front page at midnight.",
            "prompt": "Fast-forward nine hours and twenty-five minutes to 7:35 AM Friday morning outside the Bramwell Chronicle storefront as Isabel's front page hits the brick square and Dominion Clearinghouse's chief counsel pulls up in a black Richmond sedan: how do you observe without interfering with Isabel's independent stand?",
        },
    }

    # =========================================================================
    # BEAT 83: Front Page Ink (Friday, Nov 27, 2026 | 7:35 AM)
    # =========================================================================
    move_83 = (
        "Nine hours and twenty-five minutes later at seven-thirty-five Friday morning along "
        "Bramwell Crossing's frosted brick square, I step out of the corner bakery holding "
        "two paper cups of coffee beside Clara while Acting Sheriff Cole Harlan leans steady "
        "against his county cruiser across the street. Watching fresh stacks of Isabel's "
        "explosive Bramwell Chronicle sell out of the sidewalk box as a sleek black Richmond "
        "sedan brakes at the curb and a tailored woman in her late forties steps straight "
        "toward Isabel carrying a crisp federal-style cease-and-desist folder, I stay ten "
        "yards back on the sidewalk with both hands visible on my coffee cups so Isabel owns "
        "her press ground completely."
    )
    beat_83 = {
        "turn_metadata": {
            "beat_id": 83,
            "scene_title": "Front Page Ink",
            "location_id": "loc_bramwell_chronicle_square",
            "in_world_timestamp": "2026-11-27T07:35:00Z",
            "in_world_day_label": "Friday, Nov 27, 2026 | 7:35 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 25 minutes",
            "calendar_check": "Advances monotonically +9h 25m from Thursday 2026-11-26T22:10:00Z to Friday 2026-11-27T07:35:00Z; grounded outside the Bramwell Chronicle storefront on Main Street.",
            "why_cut_here": "Introduces Dominion Clearinghouse Chief Counsel **Hannah Greer (47)** as a razor-smart institutional operator (zero cartoon yelling), showcases Isabel's fiercely unbought Beat 4 Creek Tavern callback as she demolishes Greer's dual carrot-and-stick squeeze, and shows Acting Sheriff Harlan logging Richmond's arrival cleanly on Channel One.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah Greer wants Isabel to print a midday clarification severing Dominion Clearinghouse from Tidewater Reserve Partners in exchange for dropping a $10M defamation suit and opening a funded Washington financial-press fellowship; Isabel wants Greer's threat on live tape without yielding an inch.",
                    "what_if_they_fail": "If Isabel folds, Grant Whitaker kills the statewide press storm before Baltimore's board reacts; if Greer gets caught pressuring a witness on tape, Whitaker shifts to federal court preemption.",
                    "why_now": "7:35 AM Friday: Isabel's print edition just went viral across Virginia's capital desk, and Whitaker's bank stock opens at 9:30 AM.",
                },
                "value_charge_flip": "press_pressure: richmond_intimidation -> unbought_counter_exposure",
                "active_opposition_and_clock": "9:30 AM financial market open + Hannah Greer preparing Dominion Clearinghouse's emergency federal preemption filing in Richmond.",
                "someone_behaves_badly": "Hannah Greer smoothly wraps an extortionate $10M libel threat inside a patronizing 'career mentorship' pitch to a 27-year-old small-town journalist, trying to buy Isabel's silence with a Washington fellowship.",
            },
            "core_problem": "Dominion Clearinghouse does not send thugs in daylight; it sends immaculate senior counsel armed with defamation suits in one hand and career fellowships in the other.",
            "pressure_and_dilemma": "Isabel's tiny county paper cannot survive a $10M Richmond libel war easily, yet printing a cowardly retraction buries the truth behind Alderbrook's fire forever.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara watches calmly unshielded across Main Street, never stepping into Isabel's press confrontation.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Explicitly honors the covenant exception: neither Damian nor Henrik interferes with Isabel's independent journalism or Harlan's county office.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Zero Halvorsen compulsion anywhere on Main Street; Greer drops a chilling hint about federal preemption overriding county seals.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Isabel's front-page article prints the verified Nov 3 red-vervain courier chain cleanly.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Greer openly signals Dominion Clearinghouse intends to challenge Baltimore's Chesapeake Registry standing directly.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Greer eyes Clara across the brick square, telegraphing that Vault Two and the Fourth Seal are Dominion's next legal target.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Foreshadowing Beat 75's scope exception: Greer drops the exact statutory phrase 'federal heritage preemption' in passing.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "10 days 16 hours left until midnight December 7; Greer's arrival proves Whitaker is moving faster than Baltimore's docket.",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Hannah Greer, Chief Counsel for Dominion Clearinghouse & Trust, just tried to pair a $10M libel threat with a quiet Washington fellowship bribe outside the Chronicle doorway",
                        "Her pocket recorder captured every polite word cleanly under Virginia one-party consent law",
                    ],
                    "falsely_believes": [
                        "Turning Greer away cleanly keeps Dominion Clearinghouse confined to civil libel maneuvering"
                    ],
                    "hides": [
                        "A razor-sharp grin seeing Damian actually stay ten yards back and respect her autonomy"
                    ],
                    "must_not_know": [
                        "That Whitaker is already drafting an emergency federal preemption petition in Richmond"
                    ],
                },
                "npc_hannah_greer": {
                    "knows": [
                        "Isabel Vargas is unbuyable and recorded their sidewalk exchange cleanly, meaning quiet PR containment is dead",
                        "Grant Whitaker authorized her to escalate directly to Federal Watershed Preemption and inspect the late Edmund Hargrave's 2019 collateral dossier if Bramwell refuses to blink",
                    ],
                    "falsely_believes": [
                        "Damian Halvorsen is simply a sharp private estate heir with unusual local influence over Clara Reid"
                    ],
                    "hides": [
                        "Quiet professional respect for Isabel's steel, immediately filed away beneath appellate coldness"
                    ],
                    "must_not_know": [
                        "Anything supernatural about Damian or Henrik"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "Dominion Clearinghouse's Richmond sedan just rolled into Bramwell Crossing at 7:35 AM and tried to corner a local reporter on public sidewalk",
                        "He logged the Virginia fleet license plate cleanly onto Channel One",
                    ],
                    "falsely_believes": [
                        "Greer is strictly a civilian bank litigator rather than the spearhead of a federal receivership raid"
                    ],
                    "hides": [
                        "Dry satisfaction watching Isabel shred a Richmond silk-stocking lawyer before eight in the morning"
                    ],
                    "must_not_know": [
                        "Supernatural history behind the 1864 charters"
                    ],
                },
            },
            "cause_and_effect": "Beat 82 (Isabel locked Friday's Chronicle exposing DC-7741 and Dominion Clearinghouse) -> Because Chief Counsel Hannah Greer tries to coerce and buy off Isabel outside the Chronicle storefront and fails completely under Virginia recording law -> Dominion abandons quiet containment and pivots toward federal preemption and a direct face-to-face meeting with Grant Whitaker.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah_greer",
                    "obvious_cliche_reaction": "Scream threats about suing Isabel into bankruptcy.",
                    "original_chosen_reaction": "Compliment Isabel's prose like a Yale Law hiring partner while laying a $10M retraction demand next to a Washington fellowship card, then pivot gracefully to hinting at federal watershed preemption when Isabel shuts her down.",
                    "new_light_reframe": "Establishes Greer as genuinely dangerous, poised, and believable.",
                    "voice_fingerprint_check": "Silk-smooth Richmond appellate polish with razor edges.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Throw the legal folder in Greer's face.",
                    "original_chosen_reaction": "Hold up her blinking red digital recorder with deadpan calm, cite Beat 4's Creek Tavern lesson that nobody rents her notebook twice, and ask Greer on the record why Dominion paid Paul Hendricks.",
                    "new_light_reframe": "Turns Isabel's Beat 4 wound into unbreakable Season 2 armor.",
                    "voice_fingerprint_check": "Punchy, fearless small-town investigative bite.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deliberate quiet restraint holding back ten yards across the bricks so Isabel wins her own fight without him stealing half a beat.",
                    "whole_life_pressure": "Greer's casual mention of federal preemption just rang a very loud alarm bell over Beat 75's Alderbrook pact exception.",
                    "sensory_perceptions": {
                        "sight": "Hannah Greer's camel cashmere coat gleaming beside the red Chronicle newspaper box, Isabel holding her small silver recorder steady, and Harlan casually copying the sedan's plate.",
                        "hearing": "Greer's polished vowels carrying cleanly across crisp morning frost.",
                        "touch_and_kinesthetics": "Warm cardboard coffee cups steady in both ungloved palms.",
                        "smell": "Fresh bakery sourdough, crisp printer's ink, and frost.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Isabel sitting across from him in Creek Tavern in Beat 4 before he learned why bought compliance is worthless."],
                    "emotions": {
                        "surface_emotion": "Amused, quiet respect",
                        "hidden_underlying_emotion": "Sharp strategic focus catching Greer's federal preemption tell immediately",
                    },
                    "needs": ["Get Clara and Vivienne into Vault Two at 11:20 AM before Greer's Richmond docket lands"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah_greer",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty years of federal appellate combat instinctively pivoting the instant she sees a blinking red recorder LED.",
                    "whole_life_pressure": "Grant Whitaker expects her back in Richmond by noon to brief their Eastern District filing.",
                    "sensory_perceptions": {
                        "sight": "Stacks of bold black headlines bearing 'DOMINION CLEARINGHOUSE' selling fast to mountain commuters, and Clara Reid watching calmly beside Damian Halvorsen.",
                        "hearing": "The quiet click of Isabel's recorder and Acting Sheriff Harlan's boots crossing the curb.",
                        "touch_and_kinesthetics": "Crisp cream letterhead resting lightly between manicured leather gloves.",
                        "smell": "Cold Appalachian cedar and fresh newsprint.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": ["Arguing federal preemption before the Fourth Circuit in Richmond three winters ago."],
                    "emotions": {
                        "surface_emotion": "Immaculate silk courtesy",
                        "hidden_underlying_emotion": "Clinical certainty that Bramwell Crossing will not fold to local paper threats",
                    },
                    "needs": ["Serve formal retraction notice cleanly, gauge Isabel's toughness, and put Clara Reid on notice that Grant Whitaker is coming west tomorrow"],
                    "intentions": "Test Isabel with carrot and stick, pivot smoothly when recorded, and drop Whitaker's Saturday invitation across the street.",
                    "internal_monologue": "Sharp twenty-seven-year-old with Virginia one-party consent already rolling. Good to know before nine-thirty open. Drop the notice cleanly, smile at Miss Reid, and let Grant Whitaker bring the federal gavel tomorrow.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Old Creek Tavern vigilance making her spot soft-voiced manipulation in three seconds flat.",
                    "whole_life_pressure": "Her editor is already fielding angry calls from Richmond ad brokers since seven AM.",
                    "sensory_perceptions": {
                        "sight": "Greer's expensive camel wool coat and embossed Washington fellowship business card.",
                        "hearing": "Acting Sheriff Harlan clearing his throat calmly five paces away.",
                        "touch_and_kinesthetics": "Cool aluminum casing of her pocket recorder resting solidly against her thumb.",
                        "smell": "Fresh printer's ink and cold morning frost.",
                        "taste": "Black diner coffee.",
                    },
                    "triggered_memories": ["Realizing in Beat 60 that she would rather run an honest rural paper forever than owe any powerful man a line."],
                    "emotions": {
                        "surface_emotion": "Dry, amused defiance",
                        "hidden_underlying_emotion": "Fierce satisfaction watching a $680M bank blink first before breakfast",
                    },
                    "needs": ["Keep Greer talking on tape, refuse the retraction cleanly, and hand Harlan the sedan details"],
                    "intentions": "Dismantle Greer's combined libel threat and fellowship offer in public daylight.",
                    "internal_monologue": "A ten-million-dollar libel threat in the left hand and a Washington fellowship card in the right. Somebody really thinks mountain ink comes cheap. Keep smiling for the tape, Counselor.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Small-town sheriff's pride making sure Richmond lawyers know Bramwell County is not a doormat.",
                    "whole_life_pressure": "Coordinating state fire marshal follow-ups with Galloway before lunch.",
                    "sensory_perceptions": {
                        "sight": "Black Richmond fleet plates parked slightly across the crosswalk line.",
                        "hearing": "Isabel calmly quoting Virginia one-party recording statutes.",
                        "touch_and_kinesthetics": "Cold brass badge weight on his jacket breast.",
                        "smell": "Frost and diesel exhaust.",
                        "taste": "Diner coffee.",
                    },
                    "triggered_memories": ["Standing firm against state marshals in the courthouse hallway in Beat 42."],
                    "emotions": {
                        "surface_emotion": "Easy, polite rural command",
                        "hidden_underlying_emotion": "Steady protective loyalty to Isabel and Clara",
                    },
                    "needs": ["Log Greer's vehicle cleanly and make sure nobody leans on his townspeople unlawfully"],
                    "intentions": "Step up politely beside the crosswalk and inform Greer she is parked in a Bramwell fire lane.",
                    "internal_monologue": "Silk coat, Richmond fleet tag, and trying to lean on Isabel at seven-thirty in the morning. Let us remind Counselor Greer that crosswalk rules still apply in Bramwell County.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. BRAMWELL CHRONICLE SQUARE - MORNING\n\n"
                "Morning frost glitters across Main Street bricks. HANNAH GREER steps out of a black Richmond sedan carrying a cream legal folder straight toward ISABEL beside the nearly empty newspaper box, while CLARA, Damian, and ACTING SHERIFF HARLAN watch cleanly from ten yards away. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_hannah_greer",
                    50,
                    {
                        "location": "bramwell_chronicle_square",
                        "age": 47,
                        "role": "chief_counsel_dominion_clearinghouse",
                        "emotional": "polished_appellate_calculation",
                    },
                    "Dominion Clearinghouse Chief Counsel Hannah Greer arrives in Bramwell Crossing to confront Isabel over Friday's front-page exposé",
                )
                + "\n\n"
                "HANNAH GREER\n"
                "Miss Vargas, Hannah Greer, Chief Counsel for Dominion Clearinghouse and Trust. Admirable reporting pace for a mountain weekly, truly. Unfortunately your front page conflated an independent LLC subsidiary with our federal clearinghouse board. Issue a clean noon online clarification before markets settle, and not only does this ten-million-dollar defamation notice stay unfiled, I will personally sponsor your application to the Chesapeake Financial Press Fellowship in Washington this spring.\n\n"
                "ISABEL lifts her blinking red pocket recorder three inches cleanly toward Greer's silk lapel, unfazed. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {
                        "location": "bramwell_chronicle_square",
                        "emotional": "permanent_sovereign_watchdog -> unbought_frontpage_steel",
                        "knowledge_gained": "recorded_hannah_greer_libel_threat_and_washington_fellowship_offer",
                    },
                    "Isabel records Hannah Greer's combined libel threat and fellowship inducement cleanly under Virginia one-party consent law",
                )
                + "\n\n"
                "ISABEL\n"
                "Virginia is a one-party consent state, Counselor, so let me repeat that nicely for my afternoon update: Dominion Clearinghouse just paired a ten-million-dollar libel threat with a spring Washington fellowship to bury Tidewater Reserve Partners' clearing code. I learned a hard lesson at Creek Tavern a month ago, Miss Greer: nobody rents my memory and nobody buys my ink twice. Would you like to comment on the record about Paul Hendricks's fifteen-thousand-dollar wire or the kerosene fire at Alderbrook Hall?\n\n"
                "ACTING SHERIFF HARLAN strolls calmly up to the sedan's rear bumper, jotting the Richmond fleet plate onto his pad.\n\n"
                "ACTING SHERIFF HARLAN\n"
                "Morning, Ma'am. Acting Sheriff Cole Harlan. Your rear tire is two feet inside our Main Street fire lane, and since you are already chatting with our press, State Investigator Galloway would surely love a forwarding address for Tidewater Reserve's officers.\n\n"
                "HANNAH GREER tucks her unaccepted fellowship card smoothly back inside her camel coat, lifting her cool gaze across the bricks straight to CLARA and Damian.\n\n"
                "HANNAH GREER\n"
                "Point cleanly taken, Miss Vargas; keep your fellowship and your tape. Good morning, Miss Reid, Mr. Halvorsen. Since Bramwell Crossing prefers daylight litigation to quiet prudence, Chairman Grant Whitaker asked me to invite you to the Blue Ridge Inn dining room tomorrow afternoon at one-fifteen. And do tell Registrar Marsh in Baltimore that federal watershed preemption moves considerably faster than nineteenth-century county vaults."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel demolished Hannah Greer's libel-and-fellowship squeeze cleanly on tape, yet Greer just telegraphed Dominion Clearinghouse's real weapon ('federal watershed preemption', threatening Beat 75's exact Alderbrook pact exception!) and delivered Grant Whitaker's face-to-face Saturday 1:15 PM summons at the Blue Ridge Inn.",
            "prompt": "Fast-forward three hours and forty-five minutes to 11:20 AM inside the Founders' Archive Vault Two under Clerk Walter Hollis's log as Clara, Vivienne, and Henrik examine Evelyn Reid's 1865 sunset parchment beside Clara's Hargrave-foundry brass locket: what hidden 1865 clue surfaces right before Julian Brooks calls from Baltimore?",
        },
    }

    # =========================================================================
    # BEAT 84: The Brass Hinge (Friday, Nov 27, 2026 | 11:20 AM)
    # =========================================================================
    move_84 = (
        "Three hours and forty-five minutes later at eleven-twenty Friday morning inside "
        "Founders' Archive Vault Two under Clerk Walter Hollis's strict municipal log, I "
        "stand quietly beside Henrik near the cedar filing drawers while Clara sets her "
        "unworn Hargrave-foundry brass locket directly beside Evelyn Reid's cornerstone "
        "diary page and the November eighteenth, eighteen sixty-five sunset parchment under "
        "a jeweler's brass loupe. Letting Vivienne inspect the open brass clasp undisturbed "
        "with zero comment from me, I watch her freeze over the inner hinge right before "
        "Clara's phone rings with Julian Brooks calling urgent from Baltimore."
    )
    beat_84 = {
        "turn_metadata": {
            "beat_id": 84,
            "scene_title": "The Brass Hinge",
            "location_id": "loc_founders_archive_vault",
            "in_world_timestamp": "2026-11-27T11:20:00Z",
            "in_world_day_label": "Friday, Nov 27, 2026 | 11:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h 45m from Friday 2026-11-27T07:35:00Z to 2026-11-27T11:20:00Z; grounded inside Founders' Archive Vault Two under Clerk Hollis's lawful log.",
            "why_cut_here": "Delivers a deeply moving Season 1->2 distant callback uniting Beat 1/15's brass locket, Beat 41's cornerstone diary page, and Beat 80's 1865 sunset addendum via micro-engraved inner hinge initials (`E.R. / T.H. XI.18.65`), softening Vivienne's suspicion of Evelyn's motives just as Julian Brooks calls from Baltimore announcing Grant Whitaker subpoenaed all seven Eastern Seaboard charters!",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants to prove to Vivienne that Evelyn Reid's 1865 sunset clause was built as a genuine partnership bridge rather than a Halvorsen trap; Vivienne wants hard material proof rather than sentiment.",
                    "what_if_they_fail": "If Vivienne keeps viewing Clara as merely Damian's archival shield, Reid and Hargrave will fracture under Grant Whitaker's federal attack.",
                    "why_now": "11:20 AM Friday: 26 hours before Whitaker arrives at Blue Ridge Inn, and Baltimore's Chesapeake Registry just got hit with a federal clearing subpoena.",
                },
                "value_charge_flip": "reid_hargrave_bond: suspicious_truce -> verified_ancestral_bridge",
                "active_opposition_and_clock": "Grant Whitaker subpoenaing Baltimore's seven Eastern Seaboard charters from Richmond + 10 days 12 hours to Dec 7 midnight.",
                "someone_behaves_badly": "None needed here (friction landed sharply in Beats 81, 82, 83); Clara holds quiet dignity while Vivienne's Tidewater skepticism cracks reluctantly over physical metallurgical evidence.",
            },
            "core_problem": "Paper treaties can look cold and tactical across a century, yet the physical proof of why Evelyn Reid rode east in November 1865 has been sitting locked inside Clara's brass locket hinge for three weeks.",
            "pressure_and_dilemma": "Just as Reid and Hargrave find genuine historical common ground inside Vault Two, Whitaker opens a second front straight against Eleanor Marsh's Baltimore office.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "DISTANT CALLBACK (Beats 1, 15, 64): Clara lifts her unworn Hargrave-foundry brass locket strictly under Vault Two archival gloves and leaves it locked in Vault Two afterward, remaining unshielded by free choice.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Full transparency honored: Henrik verifies aloud that those 1865 initials were NOT present when he finished forging Evelyn's locket in November 1864.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Vault One and Vault Two remain under Clerk Hollis's spotless county chain of custody.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Thomas Hargrave's foundry engraving confirms Hargrave and Reid exchanged craftsmanship voluntarily a year after Nathaniel's death.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "ESCALATING: Julian Brooks calls from Baltimore reporting Dominion Clearinghouse just served an emergency federal records demand on Eleanor Marsh's seven Eastern Seaboard charters.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Baltimore's own jurisdiction is now under active federal assault by Grant Whitaker.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Brooks calls voluntarily as a clear-minded ally, proving Damian's Beat 74 restraint created lasting human loyalty.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Hinge engraving (`E.R. / T.H. XI.18.65`) authenticates Evelyn Reid and Thomas Hargrave's personal 1865 reconciliation date matching the sunset parchment.",
                },
            ],
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Thomas Hargrave personally micro-engraved 'E.R. / T.H. XI.18.65' inside the brass hinge of Evelyn Reid's locket in November 1865, using his unmistakable Alderbrook burin chisel mark",
                        "Grant Whitaker just served Baltimore's Chesapeake Registry with an emergency federal charter demand targeting all seven Eastern Seaboard covenants",
                    ],
                    "falsely_believes": [
                        "Whitaker's legal leverage rests purely on federal watershed statutes rather than anything inside her late father's papers"
                    ],
                    "hides": [
                        "Quiet shock realizing Thomas Hargrave actually trusted Evelyn Reid enough to engrave their initials side by side a year after losing his brother"
                    ],
                    "must_not_know": [
                        "Edmund Hargrave's 2019 $4.2M Dominion collateral note"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Her grandmother's brass locket bears Evelyn Reid and Thomas Hargrave's shared November 18, 1865 hinge inscription",
                        "Julian Brooks just warned them Eleanor Marsh is flying back south early because Whitaker subpoenaed Baltimore's entire seven-charter registry",
                    ],
                    "falsely_believes": [
                        "Hearing Henrik and Damian tell Vivienne the unvarnished 1864 river story tonight will settle the last private hurdle before Whitaker arrives tomorrow"
                    ],
                    "hides": [
                        "Quiet awe touching the tiny 1865 date hidden inside the brass locket she wore for seven years without knowing"
                    ],
                    "must_not_know": [
                        "That Whitaker's lawyer already holds Edmund Hargrave's defaulted collateral waiver"
                    ],
                },
                "npc_julian_brooks": {
                    "knows": [
                        "Dominion Clearinghouse's Richmond counsel served Baltimore's Chesapeake Registry board at 10:45 AM with a federal watershed preemption notice citing Paul Hendricks's firing as 'administrative failure'",
                        "Eleanor Marsh is gathering all seven Eastern Seaboard charter jackets and preparing to return to Bramwell Crossing",
                    ],
                    "falsely_believes": [
                        "Standard laboratory chemistry on Alderbrook's burnt shipping stubs will be enough to stop Whitaker cleanly"
                    ],
                    "hides": [
                        "Deep professional gratitude toward Clara and Damian for giving him the chance to stand clean"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind the Halvorsens"
                    ],
                },
            },
            "cause_and_effect": "Beat 83 (Hannah Greer threatened federal watershed preemption after Isabel defeated her libel squeeze) -> Because Clara and Vivienne discover Thomas Hargrave's November 18, 1865 engraving inside Vault Two's brass locket just as Julian Brooks warns Whitaker subpoenaed all seven Baltimore charters -> Vivienne agrees to hear Damian and Henrik's full 1864 account at dusk beside Mill Creek before facing Whitaker tomorrow.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Burst into warm tears and hug Clara over the locket.",
                    "original_chosen_reaction": "Verify her ancestor's foundry burin stroke clinically under 10x magnification like a scientist, admit quietly that Thomas Hargrave did not carve initials for enemies, and then demand Damian meet her alone at dusk by Mill Creek without Clara shielding him.",
                    "new_light_reframe": "Honors Vivienne's intellect while turning the 1865 discovery into an earned personal reckoning with Damian.",
                    "voice_fingerprint_check": "Measured, scholarly, uncompromising Tidewater cadence.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "obvious_cliche_reaction": "Sound panicked and breathless on speakerphone.",
                    "original_chosen_reaction": "Deliver the exact time-stamped federal docket citation from Baltimore's lab with crisp conservation-chemist clarity, volunteering to fly straight back south with his gas chromatograph to test Galloway's charred stubs.",
                    "new_light_reframe": "Pays off Beat 74's uncompelled flip by turning Brooks into a self-directed forensic powerhouse.",
                    "voice_fingerprint_check": "Dry, precise museum-scientist clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet surprise seeing Thomas Hargrave's own 1865 chisel mark inside the very brass locket he tried to bypass in Beat 1.",
                    "whole_life_pressure": "Whitaker's federal preemption strike against Baltimore means the clock just sped up across seven states.",
                    "sensory_perceptions": {
                        "sight": "Bright halogen archival light catching micro-engraved 'E.R. / T.H. XI.18.65' letters along the tiny inner hinge pin of Clara's brass locket.",
                        "hearing": "Julian Brooks's crisp voice on Clara's speakerphone and Clerk Hollis stamping his vault register outside the glass.",
                        "touch_and_kinesthetics": "Cool cedar filing cabinet steady behind his palm.",
                        "smell": "Acid-free archival board, warm brass polish, and dry limestone.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": [
                        "Beat 1 on the rainy steps when he thought that brass locket was just a tedious small-town vervain charm."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, attentive composure",
                        "hidden_underlying_emotion": "Sober readiness knowing Vivienne's dusk summons by Mill Creek will demand every ounce of honesty he has",
                    },
                    "needs": ["Face Vivienne's dusk reckoning cleanly without Clara acting as his buffer"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Seven generations of Hargrave precision softening half a degree when confronted with Thomas Hargrave's own unmistakable foundry chisel.",
                    "whole_life_pressure": "Her phone shows three missed calls from her Goochland insurance adjuster, all ignored while she reads 1865 brass.",
                    "sensory_perceptions": {
                        "sight": "Crisp slanted serif strokes of Thomas Hargrave's 1859 burin chisel under Clara's 10x loupe.",
                        "hearing": "Henrik confirming quietly he never carved those letters in 1864.",
                        "touch_and_kinesthetics": "Cool brass locket resting lightly inside white cotton gloves.",
                        "smell": "Silica gel, dry vellum, and faint brass.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Polishing Thomas Hargrave's brass calipers in Alderbrook's study as a twelve-year-old girl."],
                    "emotions": {
                        "surface_emotion": "Clinical scientific scrutiny",
                        "hidden_underlying_emotion": "Deep reluctant awe realizing her ancestor actually forged peace with Evelyn Reid",
                    },
                    "needs": ["Hear Damian and Henrik speak Nathaniel's full December 1864 truth directly without hiding behind Clara before Grant Whitaker arrives tomorrow"],
                    "intentions": "Verify the 1865 hinge inscription aloud, listen to Brooks's Baltimore warning, and set a private 4:40 PM dusk reckoning beside Mill Creek.",
                    "internal_monologue": "That slant on the Roman eleven is Thomas Hargrave's personal brass burin. He did not engrave Evelyn Reid's initials beside his own under duress. Fine. At four-forty by the creek, the two Halvorsen brothers tell me Nathaniel's story without Miss Reid standing between us.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet luminous warmth watching Evelyn Reid's hidden craftsmanship bridge 161 years of suspicion in ten seconds flat.",
                    "whole_life_pressure": "Logging every Vault Two inspection timestamp cleanly with Walter Hollis before noon.",
                    "sensory_perceptions": {
                        "sight": "The tiny 1865 engraving gleaming beside Evelyn's cornerstone diary page and sunset parchment.",
                        "hearing": "Julian Brooks volunteering to fly south with his portable chromatograph.",
                        "touch_and_kinesthetics": "Cotton archival gloves neat around her wrists as she relocks the brass locket safely inside Vault Two.",
                        "smell": "Dry rag paper and cedar shelves.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Locking this exact locket voluntarily into Vault Two at the close of Season 1."],
                    "emotions": {
                        "surface_emotion": "Poised, clear-eyed resolve",
                        "hidden_underlying_emotion": "Deep trust knowing Damian can stand at Mill Creek at dusk on his own feet",
                    },
                    "needs": ["Relock Vault Two cleanly, coordinate Brooks's flight with Galloway, and step back freely so Damian owns 1864 with Vivienne at dusk"],
                    "intentions": "Confirm Brooks's forensic arrival and give Vivienne and Damian clean space at 4:40 PM.",
                    "internal_monologue": "E.R. and T.H., November eighteenth, eighteen sixty-five. Evelyn wore that bridge right against her collarbone. Relock Vault Two cleanly, welcome Julian back south, and let Damian meet Vivienne by the creek on his own two feet.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep fraternal steadiness accepting that both brothers owe Vivienne an unvarnished accounting at dusk.",
                    "whole_life_pressure": "Cold stone floor of Vault Two radiates straight up into his stiff shoulder.",
                    "sensory_perceptions": {
                        "sight": "The small brass locket he cast in 1864 now showing Thomas Hargrave's later 1865 mark.",
                        "hearing": "Brooks announcing Dominion Clearinghouse's federal subpoena against all seven Eastern Seaboard charters.",
                        "touch_and_kinesthetics": "Hands folded loosely in front of his dark wool coat.",
                        "smell": "Old vellum and limestone.",
                        "taste": "Dry winter dust.",
                    },
                    "triggered_memories": ["Pulling Nathaniel Hargrave's frozen wool coat off the James River ferry pilings in December 1864."],
                    "emotions": {
                        "surface_emotion": "Quiet, grave honesty",
                        "hidden_underlying_emotion": "Willingness to carry his half of the dusk reckoning cleanly",
                    },
                    "needs": ["Confirm the 1865 engraving was added after his 1864 forging and commit to meeting Vivienne at 4:40 PM"],
                    "intentions": "Speak plainly about the locket hinge and accept Vivienne's dusk summons beside Mill Creek.",
                    "internal_monologue": "I never carved those initials when I set the hinge in November sixty-four. Evelyn brought my locket straight back to Thomas Hargrave a year later. Four-forty at the creek, then. No hiding left.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE VAULT TWO - LATE MORNING\n\n"
                "Halogen archival light washes the cedar table. VIVIENNE HARGRAVE leans over CLARA's 10x brass loupe inspecting the open inner hinge of Clara's Vault Two brass locket beside Evelyn Reid's cornerstone diary page and the November eighteen sixty-five sunset parchment, while HENRIK and Damian stand back quietly. "
                + sc(
                    "W",
                    "object",
                    "obj_vervain_locket",
                    75,
                    {
                        "spatial_location": "founders_archive_vault_two",
                        "physical_condition": "authenticated_inner_hinge_engraving_ER_TH_XI_18_65_locked_back_in_vault_two",
                    },
                    "Vivienne and Clara discover Thomas Hargrave's micro-engraved 'E.R. / T.H. XI.18.65' reconciliation mark inside the brass hinge of Clara's Vault Two locket",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "That slanted Roman eleven is Thomas Hargrave's personal foundry burin chisel, Miss Reid. E-R, slash, T-H, eleven, eighteen, sixty-five, cut clean inside your grandmother's locket hinge. My great-great-grandfather did not engrave a stranger's initials beside his own under duress, and your ancestor clearly rode east carrying Henrik's locket straight back to Alderbrook Hall.\n\n"
                "HENRIK\n"
                "Those letters were not there when I finished setting that clasp in November sixty-four, Dr. Hargrave. Evelyn carried our peace treaty against her own collar without telling either brother a word.\n\n"
                "Clara's phone rings sharp on the cedar counter: 'JULIAN BROOKS - BALTIMORE LAB'. She taps speaker while relocking her unworn brass locket cleanly inside Vault Two's velvet drawer.\n\n"
                "JULIAN BROOKS (V.O.)\n"
                "Clara, quick warning before I board the afternoon regional flight back south. At ten-forty-five sharp, Dominion Clearinghouse's Richmond lawyers served Baltimore's Chesapeake Registry board with a federal watershed preemption demand covering all seven Eastern Seaboard charters, citing Paul Hendricks's firing as proof of interstate administrative breakdown. Eleanor Marsh is pulling all seven jackets herself and flying down Sunday, and I am bringing my portable chromatograph to run Martin Galloway's charred Alderbrook stubs cleanly on the record. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_chesapeake_charter_audit",
                    75,
                    {
                        "activation_status": "active",
                        "intensity_level": "whitaker_federal_preemption_demand_served_on_baltimore_seven_charters",
                    },
                    "Julian Brooks warns that Grant Whitaker's Dominion Clearinghouse just served a federal watershed preemption demand on all seven Eastern Seaboard charters in Baltimore",
                    trigger_id="trg_chesapeake_charter_audit",
                )
                + "\n\n"
                "CLARA\n"
                "Thank you, Julian. Acting Sheriff Harlan will meet your plane and lock your lab chain straight into Martin's field office. Tell Registrar Marsh Vault One and Vault Two stay spotless.\n\n"
                "Clara ends the call cleanly, meeting Vivienne's sharpened gaze across the brass loupe.\n\n"
                "VIVIENNE HARGRAVE\n"
                "So Grant Whitaker is coming for all seven sanctuaries before Monday week, and Thomas Hargrave trusted Evelyn Reid enough to share brass with her. Very well. Before we sit across from Whitaker at the Blue Ridge Inn tomorrow afternoon, Mr. Halvorsen, you and Henrik meet me at four-forty dusk down by your ceded Mill Creek boundary stone, just the three of us. Miss Reid stays at the manor. I want December nineteenth, eighteen sixty-four spoken straight to my face without an archivist shielding either of you."
            )
        },
        "player_handoff": {
            "active_dilemma": "Thomas Hargrave's hidden November 18, 1865 hinge inscription (`E.R. / T.H.`) just proved Evelyn Reid built a genuine Reid-Hargrave bridge, while Grant Whitaker served a federal watershed preemption demand on Baltimore's entire seven-charter Registry — and Vivienne just summoned Damian and Henrik alone to Mill Creek at 4:40 PM dusk to answer for Nathaniel Hargrave's death.",
            "prompt": "Fast-forward five hours and twenty minutes to 4:40 PM Friday dusk beside the 312-acre municipal timber boundary stone overlooking Mill Creek as Vivienne Hargrave stands in freezing wind waiting for you and Henrik to speak December 19, 1864 without armor: how do you meet her reckoning?",
        },
    }

    return [
        (move_81, beat_81),
        (move_82, beat_82),
        (move_83, beat_83),
        (move_84, beat_84),
    ]


def _build_chunk_8_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 85-88 (Mill Creek 1864 Reckoning, Grant Whitaker's Temptation, Intimate Sanctuary, Sunday Morning Preemption)."""

    # =========================================================================
    # BEAT 85: December Nineteenth Without Armor (Friday, Nov 27, 2026 | 4:40 PM)
    # =========================================================================
    move_85 = (
        "Five hours and twenty minutes later at four-forty Friday dusk beside the brass "
        "municipal boundary stone marking our ceded three hundred and twelve Mill Creek "
        "timber acres, I walk down the frosted gravel slope alongside Henrik while Clara "
        "remains back inside Halvorsen Manor by deliberate choice so neither brother hides "
        "behind her. Facing Dr. Vivienne Hargrave in the biting creek wind with both hands "
        "open at my sides and zero polished excuses, I tell her flatly that Nathaniel "
        "Hargrave stepped onto that iced James River ferry in December eighteen sixty-four "
        "strictly because my own reckless arrogance forced his eyes, and ask Henrik quietly "
        "to tell her the rest he carried alone for a century."
    )
    beat_85 = {
        "turn_metadata": {
            "beat_id": 85,
            "scene_title": "December Nineteenth Without Armor",
            "location_id": "loc_mill_creek_boundary_stone",
            "in_world_timestamp": "2026-11-27T16:40:00Z",
            "in_world_day_label": "Friday, Nov 27, 2026 | 4:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 20 minutes",
            "calendar_check": "Advances monotonically +5h 20m from Friday 2026-11-27T11:20:00Z to 2026-11-27T16:40:00Z; grounded at the 312-acre municipal boundary stone overlooking Mill Creek.",
            "why_cut_here": "Pays off the deepest personal wound of Season 2: Vivienne's raw grief over Nathaniel Hargrave's December 1864 drowning collides head-on with Damian's unarmored ownership and Henrik's 1864 witness without cheap forgiveness or melodrama, earning Vivienne's grudging readiness to face Grant Whitaker side by side tomorrow.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne wants the unvarnished 1864 death of Nathaniel Hargrave spoken straight by both Halvorsen brothers without Clara buffering them; Damian and Henrik want to lay down the last shred of 1864 evasion so Vivienne judges them on real conduct.",
                    "what_if_they_fail": "If Damian reaches for slick wit or excuses, Vivienne walks straight into tomorrow's meeting with Grant Whitaker determined to let the December 7 sunset clause burn Halvorsen Manor down.",
                    "why_now": "4:40 PM Friday dusk: less than 21 hours before Grant Whitaker arrives at the Blue Ridge Inn.",
                },
                "value_charge_flip": "blood_debt_standing: unspoken_vendetta -> painful_honest_reckoning",
                "active_opposition_and_clock": "Grant Whitaker's 1:15 PM Saturday Blue Ridge Inn confrontation + 10 days 7 hours to December 7 midnight.",
                "someone_behaves_badly": "Vivienne cuts brutally past Henrik's quiet sorrow to pin Damian with one sharp question: did he even remember Nathaniel Hargrave's first name for a hundred years until Clara Reid made him look in a mirror?",
            },
            "core_problem": "A century of polite distance cannot heal a drowned twenty-nine-year-old man, and honest accountability hurts far more than clever banter.",
            "pressure_and_dilemma": "Damian cannot undo 1864 and Vivienne refuses to hand out cheap forgiveness; both must decide whether fighting Grant Whitaker together tomorrow honors Nathaniel's memory or betrays it.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Vivienne stands permanently vervain-steeped in the freezing creek wind while Clara stays unshielded back at the manor by choice.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Honors the 1864 full-transparency covenant directly on the creek bank without Clara needing to police Damian.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "The 312-acre municipal boundary marker stands physically beside them as tangible proof of irreversible Season 1 stewardship.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Vivienne reminds Henrik bluntly that her entire winter cultivar exists solely because wild vervain died before December 1864.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero compulsion anywhere; Clause Six hovers silently over every word spoken beside the freezing creek.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Restitution ledger scope exception remains the lawful bridge toward Dec 7 mediation if Hargrave consents.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Glasshouse pact continues holding cleanly ahead of Whitaker's Saturday arrival.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "FIRING: Vivienne tests whether Damian's accountability over Nathaniel Hargrave is real enough to make an uncoerced December 7 joint accord even conceivable.",
                },
            ],
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Henrik personally pulled Nathaniel Hargrave's wool coat and pocket compass off the broken James River ferry pilings in December 1864 and delivered them to Thomas Hargrave in person",
                        "Damian did not deflect, charm, or soften his culpability when she pinned him brutally on a century of selfishness",
                    ],
                    "falsely_believes": [
                        "Tomorrow's Blue Ridge Inn meeting with Grant Whitaker is purely a legal showdown over watershed bonds"
                    ],
                    "hides": [
                        "Startled, grudging respect noticing the brass 312-acre municipal waterworks plaque bolted into the stone right behind Damian's shoulder"
                    ],
                    "must_not_know": [
                        "That Whitaker holds her late father Edmund Hargrave's 2019 $4.2M defaulted collateral note"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Speaking the memory of pulling Nathaniel's pocket compass off the frozen James pilings aloud after 162 years finally lifts an ancient weight",
                        "Vivienne has not forgiven Damian, yet she agreed to stand beside them at 1:15 PM tomorrow against Grant Whitaker",
                    ],
                    "falsely_believes": [
                        "Grant Whitaker is unaware of the supernatural reality behind the seven 1864 charters"
                    ],
                    "hides": [
                        "Quiet fraternal pride watching Damian take Vivienne's hardest verbal blow without reaching for a single defensive joke"
                    ],
                    "must_not_know": [
                        "Whitaker drinks vervain tisane and knows about Evelyn's 1865 velvet lining"
                    ],
                },
            },
            "cause_and_effect": "Beat 84 (Thomas Hargrave's 1865 locket hinge engraving prompted Vivienne to demand a private 1864 reckoning without Clara) -> Because Damian owns Nathaniel Hargrave's drowning cleanly without swagger and Henrik bears plain 1864 witness beside the ceded 312-acre municipal plaque -> Vivienne refuses cheap forgiveness yet commits to standing united with them tomorrow against Grant Whitaker.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Forgive Damian warmly on the spot and shake hands.",
                    "original_chosen_reaction": "Deliver one stinging, deserved indictment of Damian's century of forgetting, honor Henrik's quiet witness of Nathaniel's brass compass, tap the 312-acre municipal endowment stone with one gloved knuckle, and tell Damian plainly that forgiveness is not on the menu yet, only a fair trial against Whitaker tomorrow.",
                    "new_light_reframe": "Keeps adult moral gravity razor-sharp so any later December 7 unity feels genuinely earned.",
                    "voice_fingerprint_check": "Unsentimental, biting Cambridge-Tidewater clarity.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Make excuses for Damian's youth in 1864.",
                    "original_chosen_reaction": "Describe pulling Nathaniel's brass surveyor's compass off the snapped ice hawser in four stark sentences, owning his own cowardice in hiding the receipt for a century.",
                    "new_light_reframe": "Shows Henrik's quiet moral stature without preaching.",
                    "voice_fingerprint_check": "Stark, unadorned nineteenth-century gravity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old reflexive impulse to reach for dry sarcasm silenced cleanly before it leaves his chest.",
                    "whole_life_pressure": "Tomorrow at 1:15 PM Grant Whitaker sits across from them in daylight.",
                    "sensory_perceptions": {
                        "sight": "Red autumn dusk washing the brass 'BRAMWELL MUNICIPAL WATERWORKS ENDOWMENT - 312 ACRES' plaque, frost riming Vivienne's dark wool collar, and Henrik standing bareheaded in the creek wind.",
                        "hearing": "Cold Mill Creek rushing over slate boulders below the ridge and Vivienne's crisp voice slicing clean through the wind.",
                        "touch_and_kinesthetics": "Freezing wind stinging his open hands held steady at his sides.",
                        "smell": "Wet hemlock, cold creek water, and crisp winter red vervain clinging to Vivienne's scarf.",
                        "taste": "Sharp mountain frost.",
                    },
                    "triggered_memories": [
                        "December 19, 1864 standing dry on the bank while an iced ferry rope snapped out on the black James River."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, unarmored candor",
                        "hidden_underlying_emotion": "Quiet sober acceptance taking Vivienne's sharpest truth without defending himself",
                    },
                    "needs": ["Let Henrik speak his 1864 witness cleanly and accept whatever terms Vivienne sets for tomorrow"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Generational family grief testing whether Damian's restraint is real or merely another performance for Clara Reid.",
                    "whole_life_pressure": "Her bare fingers ache inside wool gloves from the mountain wind off Mill Creek.",
                    "sensory_perceptions": {
                        "sight": "The freshly bolted municipal endowment plaque gleaming beside the granite marker and Damian taking her sharpest accusation without blinking or smirking.",
                        "hearing": "Henrik speaking quietly about her great-great-uncle's brass pocket compass.",
                        "touch_and_kinesthetics": "Cold granite stone beneath her gloved knuckle.",
                        "smell": "Hemlock, freezing creek spray, and faint woodsmoke.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Seeing Nathaniel Hargrave's tarnished brass pocket compass resting inside Alderbrook's glass cabinet as a child."],
                    "emotions": {
                        "surface_emotion": "Razor-edged, unsentimental sternness",
                        "hidden_underlying_emotion": "Quiet startled ache hearing Henrik remember the exact brass compass sitting in her family cabinet",
                    },
                    "needs": ["Hold Damian accountable for a century of forgetting while judging fairly whether standing beside him tomorrow serves Alderbrook and Evelyn's compact"],
                    "intentions": "Pin Damian on his century of avoidance, acknowledge Henrik's plain witness, and set strict terms for tomorrow's Blue Ridge Inn showdown.",
                    "internal_monologue": "He remembered Nathaniel's brass surveyor compass. Nobody outside Alderbrook knew what Henrik returned to Thomas in December sixty-four. And Damian just stood there and took the cut without a single slick quip. Not forgiveness, not even close, yet perhaps enough to face Grant Whitaker tomorrow.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred and sixty-two years of carried guilt speaking cleanly at last.",
                    "whole_life_pressure": "Cold creek wind bites straight across the scarred ridge of his left shoulder.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's still composure softening half an inch at the mention of Nathaniel's compass.",
                        "hearing": "Mill Creek rushing loudly down the frozen ravine.",
                        "touch_and_kinesthetics": "Stiff shoulder tucked inside his heavy wool coat.",
                        "smell": "Cold pine needles and wet granite.",
                        "taste": "Winter air.",
                    },
                    "triggered_memories": ["Standing on Alderbrook's porch in freezing sleet in December 1864 handing Thomas Hargrave his brother's wet compass."],
                    "emotions": {
                        "surface_emotion": "Grave, unadorned honesty",
                        "hidden_underlying_emotion": "Quiet relief laying down the last unshared memory between the two houses",
                    },
                    "needs": ["Speak Nathaniel's memory plainly without excusing Damian or himself"],
                    "intentions": "Give Vivienne the exact unvarnished account of December 19, 1864.",
                    "internal_monologue": "Say it straight, Henrik. A twenty-nine-year-old man died on an iced ferry rope, and I handed Thomas his wet brass compass the next dawn. Let her weigh the whole truth.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. MILL CREEK BOUNDARY STONE - DUSK\n\n"
                "Cold dusk wind sweeps over the granite marker bolted with its fresh brass plaque: 'BRAMWELL MUNICIPAL WATERWORKS ENDOWMENT - 312 ACRES'. VIVIENNE HARGRAVE stands straight before Damian and HENRIK, wool collar lifted high against creek spray.\n\n"
                "HENRIK\n"
                "I arrived at the James River crossing ten minutes too late, Dr. Hargrave. The iron ferry hawser had already snapped in black ice. I waded into the pilings below the bend, pulled Nathaniel's wool coat and his brass surveyor compass off the timber, and rode all night in sleet to place them into Thomas Hargrave's hands at dawn. I signed the Fourth Seal in Baltimore because my brother's recklessness owed your house a permanent boundary, and I hid that freight receipt in an attic box for a hundred and sixty years because shame made a coward of me too.\n\n"
                "VIVIENNE HARGRAVE studies Henrik's scarred shoulder quietly for two seconds, then turns her razor gaze straight onto Damian. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_vivienne_hargrave",
                    50,
                    {
                        "location": "mill_creek_boundary_stone",
                        "emotional": "soot_stained_unbowed_alliance_threshold -> unsentimental_grudging_trial",
                        "knowledge_gained": "henrik_personally_recovered_nathaniel_hargrave_brass_compass_in_1864",
                    },
                    "Vivienne hears Henrik's plain 1864 witness of Nathaniel's brass compass and tests Damian's accountability without armor",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Nobody outside Alderbrook knew about that brass surveyor compass, Henrik; it sat in my grandfather's cabinet until last night's smoke. And now look at me cleanly, Damian, without Miss Reid standing at your elbow to polish your better angles. Tell me the ugly part straight: before Clara Reid walked up those courthouse steps three weeks ago, did you even remember Nathaniel Hargrave's first name for the last hundred years, or was he just another convenient winter inconvenience you drank past?\n\n"
                "Silence hangs stark beside the rushing creek while Damian holds Vivienne's eyes without flinching, smiling, or defending himself. Vivienne taps one gloved knuckle once against the fresh brass municipal endowment plaque.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Good. At least you did not insult my intelligence with a pretty lie. Every frost-hardy red vervain bed I spent twelve winters breeding at Alderbrook exists solely because wild vervain died before December sixty-four and left my family defenseless. Forgiveness is not on this stone tonight, Mr. Halvorsen. Still, you signed away three hundred and twelve prime timber acres to a town waterworks without blinking, and you left an unshielded chemist alone in Goochland. Tomorrow at one-fifteen at the Blue Ridge Inn, we walk in beside Miss Reid together and see what Grant Whitaker is really hiding."
            )
        },
        "player_handoff": {
            "active_dilemma": "Vivienne refused cheap forgiveness over Nathaniel Hargrave yet honored Damian's unarmored honesty and Henrik's 1864 compass witness enough to stand united against Grant Whitaker at tomorrow's 1:15 PM Blue Ridge Inn meeting.",
            "prompt": "Fast-forward twenty hours and thirty-five minutes to 1:15 PM Saturday afternoon inside the Blue Ridge Inn's private oak dining parlor as Dominion Clearinghouse Chair Grant Whitaker (61) pours steaming tea from a silver thermos across from you, Clara, and Vivienne while Galloway and Harlan watch the porch: how do you read Whitaker's Faustian offer without using a single shred of compulsion?",
        },
    }

    # =========================================================================
    # BEAT 86: The Clearinghouse Chair (Saturday, Nov 28, 2026 | 1:15 PM)
    # =========================================================================
    move_86 = (
        "Twenty hours and thirty-five minutes later at one-fifteen Saturday afternoon inside "
        "the Blue Ridge Inn's quiet oak dining parlor while Acting Sheriff Harlan and Martin "
        "Galloway hold clear sightline across the front porch, I sit calmly beside unshielded "
        "Clara and Vivienne across from Grant Whitaker and Hannah Greer. Catching the sharp "
        "herbal sting of mild vervain tisane rising from Whitaker's silver thermos as he "
        "slides a crisp clearinghouse immunity buyout across the linen cloth, I keep my hands "
        "folded quiet on the table with zero compulsion and ask him smoothly why a federal "
        "bank chair from Richmond drinks winter vervain at lunch and how he knew anything "
        "about nineteenth-century velvet linings."
    )
    beat_86 = {
        "turn_metadata": {
            "beat_id": 86,
            "scene_title": "The Clearinghouse Chair",
            "location_id": "loc_blue_ridge_inn_parlor",
            "in_world_timestamp": "2026-11-28T13:15:00Z",
            "in_world_day_label": "Saturday, Nov 28, 2026 | 1:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 35 minutes",
            "calendar_check": "Advances monotonically +20h 35m from Friday 2026-11-27T16:40:00Z to Saturday 2026-11-28T13:15:00Z; grounded inside the Blue Ridge Inn private dining parlor.",
            "why_cut_here": "Introduces Season 2's apex institutional antagonist **Grant Whitaker (61)** in person as a razor-smart, vervain-shielded federal clearinghouse chair offering Damian a devastatingly tempting Faustian buyout (permanent wealth, zero Baltimore trouble, zero arson threats in exchange for surrendering Bramwell's 1864 watershed precedent) — and catches Whitaker's chilling slip revealing he knew about Evelyn's 1865 velvet-lining sunset clause before Alderbrook burned!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Grant Whitaker wants Damian to accept a quiet $12M private trust buyout and step aside on December 7 so Dominion Clearinghouse can securitize all seven Eastern Seaboard watershed trusts cleanly; Damian, Clara, and Vivienne want to rattle Whitaker into exposing his exact knowledge of Alderbrook and the 1865 sunset clause.",
                    "what_if_they_fail": "Accepting Whitaker's buyout betrays Clara's stewardship, Vivienne's house, and six other historic sanctuaries for hollow hedonic comfort; refusing triggers Whitaker's Sunday federal preemption hammer.",
                    "why_now": "1:15 PM Saturday: Whitaker's emergency federal filing is sitting ready on Hannah Greer's desk for Sunday morning if Bramwell refuses to deal.",
                },
                "value_charge_flip": "antagonist_depth: ordinary_banker -> vervain_wise_generational_predator",
                "active_opposition_and_clock": "Grant Whitaker (vervain-shielded, deeply informed about all seven 1864 covenants) + Hannah Greer's federal preemption filing ready for Sunday.",
                "someone_behaves_badly": "Grant Whitaker casually slides a $12M offshore endowment offer straight toward Damian while treating Clara Reid like a temporary twenty-five-year-old distraction an immortal man will outgrow in a decade.",
            },
            "core_problem": "Grant Whitaker is no ignorant banker: he drinks vervain tisane out of family habit, knows the real age behind Halvorsen Manor, and tempts Damian directly with the old century of effortless hedonic freedom over hard-won belonging.",
            "pressure_and_dilemma": "Saying yes buys permanent effortless wealth and safety at the cost of everything Damian actually chose to become; saying no unleashes federal courts, Marshals, and a hidden 2019 weapon Whitaker has not even played yet.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "firing",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "NEW VERIFIED SHIELD: Grant Whitaker drinks mild vervain tisane openly from a silver thermos, proving he is 100% compulsion-immune and knows exactly what Damian is.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian rejects Whitaker's cynical dismissal of Clara completely without raising his voice or reaching for compulsion.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Whitaker confirms Dominion Clearinghouse has been hunting all seven 1864 Eastern Seaboard sanctuaries since Catherine Caldwell's arrest.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Vivienne recognizes her own family's mild tisane blend in Whitaker's cup — raising a chilling question of how closely Whitaker knew her late father.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero Halvorsen compulsion exercised in the parlor; Whitaker openly threatens to bury Eleanor Marsh's Registry under federal preemption tomorrow.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Whitaker's slip about 'Evelyn Reid's velvet lining' proves someone inside Richmond knew about the mahogany box's hidden 1865 addendum.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Greer confirms her Sunday federal preemption docket is drafted specifically to supersede Baltimore's interstate jurisdiction and void local pacts.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Whitaker mocks the midnight December 7 sunset clause directly, betting Reid and Hargrave cannot survive a week of federal receivership intact.",
                },
            ],
            "who_knows_what": {
                "npc_grant_whitaker": {
                    "knows": [
                        "Damian Halvorsen is far older than his driver's license, which is why Whitaker has drunk mild vervain tisane since inheriting Dominion Clearinghouse's private charter ledger from his grandfather",
                        "Evelyn Reid stitched an 1865 sunset addendum inside the mahogany box — learned years ago through Paul Hendricks's Baltimore jacket leak and Edmund Hargrave's 2019 credit-file disclosures",
                        "He still holds Edmund Hargrave's defaulted $4.2M Dominion collateral note in reserve if Sunday's preemption filing needs a knockout punch",
                    ],
                    "falsely_believes": [
                        "Every immortal eventually chooses effortless wealth and quiet privacy over mortal attachments once the legal heat turns brutal"
                    ],
                    "hides": [
                        "His own grandfather's 1864 brokerage signature on Thomas Hargrave's original river ledger — a fatal self-dealing conflict if anyone ever unearths Richmond's 1865 vault"
                    ],
                    "must_not_know": [
                        "That Julian Brooks is already flying south with a gas chromatograph to trace his Goochland arson fixer Dean Carver"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Grant Whitaker drinks vervain tisane openly, knows Damian's real history, offered a $12M immunity buyout to break all seven 1864 charters, and slipped by referencing the 1865 velvet-lining sunset clause",
                        "Hannah Greer is filing a federal watershed preemption motion tomorrow",
                    ],
                    "falsely_believes": [
                        "Whitaker learned of the 1865 velvet lining solely from Paul Hendricks's Baltimore leak"
                    ],
                    "hides": [
                        "Cool amused pride watching Whitaker misread Damian's heart by about a hundred and sixty years"
                    ],
                    "must_not_know": [
                        "Edmund Hargrave's 2019 $4.2M collateral note"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Grant Whitaker knows about the velvet lining inside her mahogany Fourth Seal box and wears the scent of mild Tidewater vervain on his breath",
                        "Whitaker just dropped a chilling veiled remark about her late father Edmund Hargrave's 2019 'capital prudence'",
                    ],
                    "falsely_believes": [
                        "Her father only consulted Dominion Clearinghouse on standard estate taxes"
                    ],
                    "hides": [
                        "Sudden cold dread wondering what paper Edmund Hargrave signed in Richmond before he died"
                    ],
                    "must_not_know": [
                        "The exact $4.2M Fourth Seal collateral clause"
                    ],
                },
            },
            "cause_and_effect": "Beat 85 (Vivienne agreed to stand beside Damian and Clara against Whitaker after their Mill Creek reckoning) -> Because Grant Whitaker tests Damian with a vervain-shielded $12M buyout while slipping on the 1865 velvet lining and dropping a cryptic hint about Vivienne's late father -> Damian rejects the hedonic bait coldly, pushing Whitaker to unleash Hannah Greer's Sunday federal preemption strike.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_grant_whitaker",
                    "obvious_cliche_reaction": "Monologue like a Bond villain about ruling the world and ordering arson.",
                    "original_chosen_reaction": "Speak with effortless Virginia gentleman-banker warmth while sipping vervain tisane, frame $680M watershed securitization as civilized modern progress, casually dismiss Clara as a passing twenty-five-year-old chapter, and let a single polished remark about Evelyn's velvet lining and Edmund Hargrave's 2019 files chill the entire table.",
                    "new_light_reframe": "Makes Whitaker a genuinely chilling Succession-grade adversary who attacks Damian's actual thematic temptation.",
                    "voice_fingerprint_check": "Silk-lined old-Richmond finance patrician; terrifyingly reasonable.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Snap angrily at Whitaker for calling her temporary.",
                    "original_chosen_reaction": "Fold her hands neatly beside Whitaker's $12M buyout sheet without touching it and smile dryly as she asks why a supposedly clean federal banker needs vervain in his teacup and kerosene in Goochland.",
                    "new_light_reframe": "Establishes Clara as Whitaker's intellectual equal who refuses to play small.",
                    "voice_fingerprint_check": "Crisp, surgical archival poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old reflexive disgust at men who think every loyalty has a wire-transfer price — sharpened by genuine protective calm beside Clara.",
                    "whole_life_pressure": "Whitaker drinks vervain, knows his age, and has a federal docket primed for tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Grant Whitaker's tailored charcoal flannel, silver tea thermos gleaming beside cream Dominion stationery, and the tiny tightening beside Vivienne's mouth when Whitaker mentions her father.",
                        "hearing": "Chinaware clinking softly and Whitaker's cultured Richmond baritone.",
                        "touch_and_kinesthetics": "Warm linen tablecloth resting beneath his still forearms.",
                        "smell": "Mild steeped vervain tisane, beeswax polish, and cedar smoke.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": [
                        "A hundred years of men in velvet clubs offering easy bargains that left every room emptier by sunrise."
                    ],
                    "emotions": {
                        "surface_emotion": "Razor-still wry amusement",
                        "hidden_underlying_emotion": "Cold tactical alertness locking straight onto Whitaker's slip about the 1865 velvet lining",
                    },
                    "needs": ["Refuse Whitaker's buyout cleanly, lock in the slip about 1865, and get Clara and Vivienne safely back up Mill Creek Road before dusk"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_grant_whitaker",
                    "entity_type": "human",
                    "unconscious_effects": "Three generations of clearinghouse entitlement genuinely believing immortal creatures always choose quiet luxury over stubborn human devotion.",
                    "whole_life_pressure": "His Richmond syndicate partners want the seven-charter watershed bond prospectus locked before December 10.",
                    "sensory_perceptions": {
                        "sight": "Damian Halvorsen sitting completely relaxed beside an unshielded archivist and a soot-hardened Hargrave heiress, not even glancing at the $12M term sheet.",
                        "hearing": "Clara calmly puncturing his polite phrasing with zero raised voice.",
                        "touch_and_kinesthetics": "Warm porcelain teacup steady between manicured fingers.",
                        "smell": "Mild vervain tisane and old oak paneling.",
                        "taste": "Bitter herbal tea.",
                    },
                    "triggered_memories": ["His grandfather handing him the locked Richmond clearing ledger in 1988 with one rule: never meet a sanctuary heir without vervain in your tea."],
                    "emotions": {
                        "surface_emotion": "Cultured, avuncular Richmond grace",
                        "hidden_underlying_emotion": "Sharp irritation realizing Damian Halvorsen actually refuses the gilded cage",
                    },
                    "needs": ["Test whether Damian will sell out the December 7 charter quietly; if not, authorize Hannah Greer to file federal preemption tomorrow morning"],
                    "intentions": "Offer the $12M buyout cleanly, belittle the 1865 sunset compact subtly, and warn Vivienne obliquely about her late father's papers.",
                    "internal_monologue": "He did not even look down at twelve million tax-free dollars. How tedious when an old creature starts believing his own domestic fairy tale. Very well. Hannah files federal preemption at dawn, and we see how brave Dr. Hargrave looks when she reads her father's twenty-nineteen signature.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce, quiet clarity recognizing instantly that Whitaker's polished buyout is the exact shallow trap Damian walked away from in Season 1.",
                    "whole_life_pressure": "Watching Vivienne go unexpectedly pale when Whitaker drops Edmund Hargrave's name.",
                    "sensory_perceptions": {
                        "sight": "Steam curling faintly off Whitaker's herbal cup and the embossed gold Dominion crest on his folder.",
                        "hearing": "Whitaker smoothly dropping the exact phrase 'Evelyn Reid's velvet lining' before catching himself.",
                        "touch_and_kinesthetics": "Warm oak armrest under her fingers.",
                        "smell": "Vervain tea and roasted coffee.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Watching Catherine Caldwell try to price Bramwell Crossing's dignity by the acre in Season 1."],
                    "emotions": {
                        "surface_emotion": "Cool, razor-bright poise",
                        "hidden_underlying_emotion": "Warm, fierce pride watching Damian leave twelve million untouched without a second glance",
                    },
                    "needs": ["Pin Whitaker cleanly on his 1865 slip and close the parlor meeting before he fishes for anything else"],
                    "intentions": "Refuse the buyout calmly beside Damian and call out Whitaker's vervain cup and 1865 slip directly.",
                    "internal_monologue": "He drinks vervain, he knows what Damian is, and he just slipped on Evelyn's velvet lining. You miscalculated badly, Chairman Whitaker; Damian Halvorsen already chose his home.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Tidewater dread colliding with cold fury as Whitaker mentions her late father's 2019 financial prudence.",
                    "whole_life_pressure": "Every fiber of her wants to tear open her father's Richmond estate archive the second she gets back to the manor.",
                    "sensory_perceptions": {
                        "sight": "Whitaker's polite silver thermos pouring the exact pale herbal tea her family serves in winter.",
                        "hearing": "Whitaker's soft, lethal mention of Edmund Hargrave's 2019 Richmond signature.",
                        "touch_and_kinesthetics": "Cold napkin gripped taut in her lap beneath the tablecloth.",
                        "smell": "Steeped vervain and old oak.",
                        "taste": "Bitter chill.",
                    },
                    "triggered_memories": ["Her late father Edmund coming home exhausted from Richmond in autumn 2019 saying the eastern conservatory boiler was finally paid for."],
                    "emotions": {
                        "surface_emotion": "Glacial aristocratic disdain",
                        "hidden_underlying_emotion": "Ice-cold alarm wondering what weapon Whitaker is holding in reserve over Alderbrook",
                    },
                    "needs": ["Keep her face completely unreadable in front of Whitaker and pull Edmund's 2019 estate ledger tonight"],
                    "intentions": "Reject Whitaker's insinuations coldly and leave the parlor with unbroken Tidewater dignity.",
                    "internal_monologue": "What did my father sign in Richmond in twenty-nineteen? Keep your chin level, Vivienne; do not give Grant Whitaker the pleasure of seeing a single crack.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. BLUE RIDGE INN PRIVATE PARLOR - AFTERNOON\n\n"
                "White linen catches grey afternoon light. GRANT WHITAKER pours pale herbal tisane from a brushed silver thermos while HANNAH GREER sets an embossed cream twelve-million-dollar trust memorandum cleanly in front of Damian, CLARA, and VIVIENNE HARGRAVE. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_grant_whitaker",
                    75,
                    {
                        "location": "blue_ridge_inn_parlor",
                        "age": 61,
                        "role": "chairman_dominion_clearinghouse_and_trust",
                        "vervain_protected": True,
                        "emotional": "cultured_patrician_certainty",
                    },
                    "Dominion Clearinghouse Chair Grant Whitaker meets Damian, Clara, and Vivienne openly shielded by vervain tisane and offers a $12M buyout",
                )
                + "\n\n"
                "GRANT WHITAKER\n"
                "A family habit since eighteen sixty-four, Mr. Halvorsen; my grandfather taught every clearinghouse chair never to take lunch with a historic sanctuary signatory without vervain in the cup. Now let two practical men skip the theatrics. Step quietly aside on December seventh, let Evelyn Reid's charming velvet-lining sunset clause expire on schedule, and Dominion Clearinghouse settles twelve million tax-free into a private Geneva trust for you and Henrik, zero federal trouble, zero messy counties, endless quiet winters wherever you please. Surely a man of your longevity understands that brilliant twenty-five-year-old archivists are lovely seasons, not permanent real-estate strategy.\n\n"
                "CLARA folds her hands lightly beside the untouched twelve-million-dollar folder, smiling with crisp archival cool. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "blue_ridge_inn_parlor",
                        "knowledge_gained": "grant_whitaker_drinks_vervain_knows_damian_nature_and_slipped_on_1865_velvet_lining",
                    },
                    "Clara catches Whitaker's vervain shield and his revealing slip referencing Evelyn Reid's hidden 1865 velvet-lining sunset clause",
                )
                + "\n\n"
                "CLARA\n"
                "Fascinating slip, Chairman Whitaker. Only four people on earth opened the hidden velvet lining inside Dr. Hargrave's mahogany box on Thanksgiving night, yet you knew exactly where Evelyn Reid stitched her eighteen sixty-five addendum before walking through that door. And if you genuinely think twelve million dollars in Geneva buys Damian Halvorsen back into his old parlor tricks, you spent all that money on Richmond intelligence without reading a single page of the last month.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Your subsidiary wired fifteen thousand dollars to rig a Baltimore chemist, burned my eighteen fifty-nine eastern glasshouse with kerosene, and now you sit here sipping vervain like a parish vestryman. Save your Geneva ink, Grant. Reid and Hargrave will both be standing in front of Eleanor Marsh on December seventh.\n\n"
                "GRANT WHITAKER sets his porcelain cup down gently, offering Vivienne a polite, chilling patrician nod.\n\n"
                "GRANT WHITAKER\n"
                "Pity, Vivienne; your late father Edmund showed far greater capital prudence when he sat in my Richmond office in twenty-nineteen. Since everyone in Bramwell Crossing insists on learning federal law the expensive way, Hannah files our Interstate Watershed Preemption Petition in Richmond tomorrow morning, and we will see whose ledger survives until Monday week. Good afternoon."
            )
        },
        "player_handoff": {
            "active_dilemma": "Grant Whitaker proved he drinks vervain, knows Damian's real nature, and knew about Evelyn Reid's 1865 velvet lining — and after Damian rejected his $12M Geneva buyout cleanly, Whitaker dropped a chilling hint about Vivienne's late father Edmund's 2019 Richmond visit and greenlit Hannah Greer's Sunday federal preemption strike.",
            "prompt": "Fast-forward nine hours and twenty minutes to 10:35 PM Saturday night upstairs in Halvorsen Manor's quiet firelit bedroom after Vivienne retires to the east wing under Harlan's perimeter watch and Henrik tends the downstairs hearth: meet unshielded Clara in the quiet before Sunday's federal storm breaks.",
        },
    }

    # =========================================================================
    # BEAT 87: Warmth Beyond the Ledger (Saturday, Nov 28, 2026 | 10:35 PM)
    # =========================================================================
    move_87 = (
        "Nine hours and twenty minutes later at ten-thirty-five Saturday night upstairs in "
        "Halvorsen Manor's firelit bedroom, Vivienne has retired to the east guest wing "
        "with Acting Sheriff Harlan's patrol lights steady at the lower gate and Henrik "
        "reading quietly by the downstairs hearth. Closing the oak bedroom door softly "
        "behind me as snow begins to dust the dark windowpanes, I walk slowly over to "
        "unshielded Clara beside the warm fire, lift my hand gently to brush a stray lock "
        "of dark hair behind her ear, and tell her quietly that Grant Whitaker could put "
        "every bank in Richmond on that linen tablecloth and still not understand a single "
        "second of what I have right here."
    )
    beat_87 = {
        "turn_metadata": {
            "beat_id": 87,
            "scene_title": "Warmth Beyond the Ledger",
            "location_id": "loc_halvorsen_manor_upstairs_bedroom",
            "in_world_timestamp": "2026-11-28T22:35:00Z",
            "in_world_day_label": "Saturday, Nov 28, 2026 | 10:35 PM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 20 minutes",
            "calendar_check": "Advances monotonically +9h 20m from Saturday 2026-11-28T13:15:00Z to 2026-11-28T22:35:00Z; grounded upstairs in Halvorsen Manor's firelit bedroom.",
            "why_cut_here": "Delivers Chunk 08's earned consensual adult gothic sensual sequence (50% non-graphic soft-erotic literary prose + 50% crisp HBO `FADE TO BLACK.`), crystallizing the implicit thematic rejection of Whitaker's hollow hedonic wealth in favor of unshielded chosen belonging right before Sunday morning's federal preemption storm.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants to meet Damian cleanly on equal unshielded ground after watching him face both Vivienne's 1864 truth and Whitaker's $12M buyout without flinching; Damian wants unhurried, chosen presence before Sunday's court storm.",
                    "what_if_they_fail": "If they let Whitaker's cynicism poison their trust or rush past what they actually chose, the coming 6-day crucible erodes them from within.",
                    "why_now": "10:35 PM Saturday night: the last quiet night before Hannah Greer files federal preemption Sunday morning.",
                },
                "value_charge_flip": "relational_anchor: battle_tension -> luminous_unhurried_devotion",
                "active_opposition_and_clock": "Sunday morning federal preemption filing + 8 days 1 hour remaining to midnight December 7.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Grant Whitaker bet his entire life that an immortal man would always trade a mortal woman and a hard-won home for twelve million dollars and effortless flight.",
            "pressure_and_dilemma": "Tomorrow brings federal marshals, Richmond lawyers, and six days of relentless legal warfare; tonight requires holding each other cleanly with zero armor and zero illusion.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's brass locket remains locked safely in Vault Two; she chooses intimacy 100% unshielded with completely clear blood.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "FIRING IN DEEPEST POSITIVE FORM: Mutual free will, zero compulsion, complete transparency, and unhurried chosen closeness.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Sanctuary held clean and lawful through Saturday night.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Vivienne's winter vervain cutting rests safely downstairs on the library mantel.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero compulsion exercised anywhere; Julian Brooks and Eleanor Marsh en route south for Sunday.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Dec 7 docket holds steady overnight ahead of Sunday's preemption clash.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Glasshouse pact holds overnight while Vivienne sleeps safely in the east wing.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "8 days remaining until midnight December 7.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian stood beside Mill Creek without her shielding him yesterday and turned down $12M in effortless Geneva escape today without even looking down at the folder",
                        "Tomorrow morning Hannah Greer files federal preemption in Richmond, making tonight their last unhurried breath before December 7's storm",
                    ],
                    "falsely_believes": [
                        "None; she meets Damian with wide-open eyes and chosen trust"
                    ],
                    "hides": [
                        "Quiet, radiant tenderness beneath her composed archivist wit"
                    ],
                    "must_not_know": [
                        "That Eleanor Marsh is driving straight up Mill Creek Road at dawn tomorrow"
                    ],
                },
            },
            "cause_and_effect": "Beat 86 (Damian left Grant Whitaker's $12M buyout untouched after owning 1864 cleanly with Vivienne) -> Because Clara meets Damian upstairs in unshielded, unhurried consensual intimacy beside the winter fire -> Both enter Sunday morning's federal preemption crisis completely anchored in chosen belonging rather than fear.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver a breathless romance-novel monologue full of trembling voices and racing hearts.",
                    "original_chosen_reaction": "Tease Grant Whitaker's pompous 'lovely seasons' line with warm, dry archival wit before drawing Damian close by the collar, guiding his hands along her waist and throat in unhurried firelit tenderness fading crisply to black.",
                    "new_light_reframe": "Keeps Clara's razor-sharp adult voice completely intact inside genuine soft-erotic gothic warmth.",
                    "voice_fingerprint_check": "Wry, unhurried, sovereign Clara Reid cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet stillness replacing a century of restless hunger as Clara steps freely into his reach.",
                    "whole_life_pressure": "Tomorrow morning brings federal lawyers, yet right now the snow is quiet against the windowpanes.",
                    "sensory_perceptions": {
                        "sight": "Soft amber firelight gliding across Clara's dark sweater and warm throat, snow flurries drifting beyond the tall dark panes.",
                        "hearing": "Oak logs crackling softly in the grate and Clara's low, warm murmur close against his cheek.",
                        "touch_and_kinesthetics": "Warm skin beneath his fingertips along her jaw, waist, and collarbone, every movement held in unhurried tenderness.",
                        "smell": "Woodsmoke, faint lavender soap, winter wool, and warm skin.",
                        "taste": "Warm lips and faint red wine from supper.",
                    },
                    "triggered_memories": [
                        "Standing on the rainy Archive steps a month ago believing free will was just another lock to pick."
                    ],
                    "emotions": {
                        "surface_emotion": "Tender, unhurried devotion",
                        "hidden_underlying_emotion": "Deep quiet gratitude for an unarmored home he never thought he would earn",
                    },
                    "needs": ["Hold Clara close in unhurried presence and let Sunday wait until dawn"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unshielded ease — zero tension, zero test, purely chosen warmth.",
                    "whole_life_pressure": "Sunday morning brings federal preemption paperwork, so she refuses to waste a single quiet minute tonight worrying about Richmond.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight warming Damian's cheekbones and dark eyes stripped of every sarcastic mask.",
                        "hearing": "Soft winter snow ticking against the glass and the steady quiet of his breathing beside her ear.",
                        "touch_and_kinesthetics": "His warm palms curving slow and steady along her waist and ribs as her knit sweater slides smoothly off her shoulder.",
                        "smell": "Cedar firelight, cold night wool, and clean winter rain.",
                        "taste": "Warm wine and lingering kisses.",
                    },
                    "triggered_memories": [
                        "Watching him walk away from twelve million tax-free dollars at the Blue Ridge Inn without even checking the interest rate."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, wry, luminous closeness",
                        "hidden_underlying_emotion": "Fierce, steady devotion choosing this exact man and this exact house with both eyes open",
                    },
                    "needs": ["Draw Damian close, feel his unhurried touch along her lips, neck, and collarbone, and claim this quiet night wholly"],
                    "intentions": "Turn Whitaker's pompous 'seasons' remark into a quiet private smile and meet Damian in slow, unhurried firelit intimacy.",
                    "internal_monologue": "Grant Whitaker thinks twenty-five-year-old archivists are passing seasons and twelve million dollars buys quiet winters. Let him file every federal motion in Virginia tomorrow morning. Tonight belongs strictly to slow hands, warm skin, and nobody hiding behind a single ledger.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Gnawing suspicion over Whitaker's remark about her late father keeping her awake beside a bedside lamp.",
                    "whole_life_pressure": "Scrolling through scanned 2019 Tidewater bank statements on her tablet looking for any Dominion Clearinghouse transfer.",
                    "sensory_perceptions": {
                        "sight": "Blue tablet light casting sharp shadows across neat guest-room linen.",
                        "hearing": "Snow brushing the east gable roof.",
                        "touch_and_kinesthetics": "Cool glass tablet frame in her fingers.",
                        "smell": "Clean cedar sheets and faint crimson vervain.",
                        "taste": "Chamomile tea.",
                    },
                    "triggered_memories": ["Edmund Hargrave locking his mahogany study desk early in October 2019."],
                    "emotions": {
                        "surface_emotion": "Alert, methodical concentration",
                        "hidden_underlying_emotion": "Tight dread noticing two missing page numbers in her father's 2019 ledger scan",
                    },
                    "needs": ["Find out what Edmund Hargrave signed in Richmond before Whitaker springs it in court"],
                    "intentions": "Compare 2019 boiler invoices against her father's private trust index.",
                    "internal_monologue": "Pages forty-two and forty-three are missing from my father's twenty-nineteen ledger scan. What in heaven's name did you pledge to Grant Whitaker, Dad?",
                    "offscreen_activity": "Audits her late father Edmund Hargrave's digitized 2019 estate files in the east guest room and discovers two missing pages dated October 2019.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\n"
                "Soft snow drifts past tall dark panes while oak logs glow warm in the bedroom hearth. CLARA steps easily into Damian's reach, unshielded and relaxed, resting both warm palms lightly against the dark wool over his chest. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "halvorsen_manor_upstairs_bedroom",
                        "emotional": "electrified_eleven_day_crucible -> luminous_unhurried_devotion",
                    },
                    "Clara meets Damian upstairs in unshielded, unhurried chosen closeness after watching him refuse Whitaker's $12M buyout",
                )
                + "\n\n"
                "CLARA\n"
                "Twelve million tax-free in Geneva, endless quiet winters, and Grant Whitaker really looked straight across a linen tablecloth thinking you would trade all of this for a polite wire transfer. For a man who drinks vervain out of family tradition, he reads people terribly. Though I must admit, hearing him call me a lovely temporary season almost made me spill my water glass.\n\n"
                "She lifts her chin slowly, her fingers curling gently into the collar of his dark shirt as her lips meet his in a long, unhurried kiss filled with quiet heat and steady ease. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {
                        "location": "halvorsen_manor_upstairs_bedroom",
                        "emotional": "deeply_anchored_chosen_intimacy -> unarmored_devoted_warmth",
                    },
                    "Damian meets Clara's unshielded closeness with tender restraint and complete presence before Sunday's federal storm",
                )
                + "\n\n"
                "CLARA\n"
                "(murmuring soft and warm against his mouth)\n"
                "You went down to Mill Creek yesterday without asking me to stand between you and Vivienne, and you looked a Richmond billionaire in the eye today without reaching for a single shortcut. Keep your hands right there along my waist, Damian. Slow. Let tomorrow's federal lawyers wait behind the snow until sunrise.\n\n"
                "Warm firelight glides softly across dark knit slipping from her shoulder as Damian's lips trace unhurriedly from her mouth along the curve of her jaw down to the warm hollow of her throat and collarbone. Every caress stays patient, unhurried, and held in tender restraint while her breath warms the side of his neck and her fingers slide slowly into the dark hair at his nape.\n\n"
                "CLARA\n"
                "(quiet hush against his ear as he draws her smoothly back across the firelit linen)\n"
                "Closer. Stay right here with me, skin warm, breath steady, zero locks and zero glass between us. Let your mouth linger right along my collarbone while the fire burns low. Whatever Grant Whitaker files in Richmond at dawn, tonight belongs completely to two stubborn people who chose the exact same home.\n\n"
                "Her lips find his again in slow, lingering warmth, hearthlight softening the line of her shoulder and neck as his palm curves gently along her cheek and holds her close.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Across Saturday night's fade-to-black, Damian and Clara share unhurried, unshielded warmth while Vivienne notices two missing pages in her late father's 2019 estate scan and Hannah Greer prepares Sunday's federal preemption strike.",
            "prompt": "Cut nine hours and forty minutes across the fade-to-black to 8:15 AM sunlit Sunday morning in Halvorsen Manor's kitchen as frost sparkles outside, Clara pours dark roast coffee beside you, and an unexpected Baltimore sedan climbs Mill Creek Road carrying Eleanor Marsh and Martin Galloway.",
        },
    }

    # =========================================================================
    # BEAT 88: Sunday Frost and Federal Ink (Sunday, Nov 29, 2026 | 8:15 AM)
    # =========================================================================
    move_88 = (
        "Nine hours and forty minutes across the fade-to-black to eight-fifteen Sunday "
        "morning inside Halvorsen Manor's sunlit kitchen, I set warm toasted sourdough "
        "beside unshielded Clara's coffee mug in easy morning quiet while Henrik brews "
        "cedar tea at the stove and Vivienne checks her thriving crimson vervain cutting "
        "against the frosty windowsill. Setting my own mug down cleanly when crunching "
        "gravel announces Eleanor Marsh's Baltimore SUV pulling in right behind Martin "
        "Galloway's state truck, I unlock the side porch door and invite them straight "
        "into the warm kitchen as Marsh lays a thick federal docket envelope onto the oak island."
    )
    beat_88 = {
        "turn_metadata": {
            "beat_id": 88,
            "scene_title": "Sunday Frost and Federal Ink",
            "location_id": "loc_halvorsen_manor_kitchen",
            "in_world_timestamp": "2026-11-29T08:15:00Z",
            "in_world_day_label": "Sunday, Nov 29, 2026 | 8:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 40 minutes",
            "calendar_check": "Advances monotonically +9h 40m across the fade-to-black from Saturday 2026-11-28T22:35:00Z to Sunday 2026-11-29T08:15:00Z; grounded inside Halvorsen Manor's sunlit kitchen.",
            "why_cut_here": "Executes the crisp HBO morning-after cut straight out of Beat 87's fade-to-black into grounded domestic warmth, immediately disrupted by Eleanor Marsh and Martin Galloway bringing Grant Whitaker's emergency Sunday 1:30 PM federal preemption hearing summons — setting up Beat 89's live multi-trigger courtroom collision.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh wants Damian, Clara, and Vivienne in Hearing Room One at 1:30 PM sharp before Hannah Greer secures an ex-parte federal receivership order stripping Baltimore's Chesapeake Registry of all seven 1864 charters; Vivienne wants to know what Marsh found in Richmond's docket.",
                    "what_if_they_fail": "Missing or fumbling the 1:30 PM Sunday conference lets Dominion Clearinghouse take emergency federal receivership over Vault One and Alderbrook before Monday sunrise.",
                    "why_now": "8:15 AM Sunday: 5 hours and 15 minutes until Hannah Greer steps before Magistrate Fletcher with a Richmond federal preemption writ.",
                },
                "value_charge_flip": "morning_calm: unarmored_sanctuary -> five_hour_federal_countdown",
                "active_opposition_and_clock": "1:30 PM Sunday emergency federal preemption conference (5h 15m away) + Hannah Greer invoking the 1871 Rivers & Historic Trusts Act.",
                "someone_behaves_badly": "Eleanor Marsh glances sharply at Vivienne's crimson vervain cutting on the sunny sill, then clips straight at Clara and Damian that she expects to see Evelyn Reid's hidden 1865 sunset parchment on the bench today without a single hidden footnote left in anyone's pocket.",
            },
            "core_problem": "Morning sunlight and unshielded trust feel solid inside the kitchen, yet Grant Whitaker just bypassed county politics entirely by petitioning Richmond federal court to dissolve Baltimore's jurisdiction over seven Eastern Seaboard covenants.",
            "pressure_and_dilemma": "Showing Evelyn Reid's 1865 sunset clause openly in front of Eleanor Marsh gives Marsh full statutory leverage over December 7, yet hiding it for one more hour breaches `trg_fourth_seal_estoppel_injunction` and hands Whitaker victory on a silver platter.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded in morning sunlight while Vivienne checks her frost-hardy winter cutting on the windowsill.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero hidden ledgers: Clara immediately discloses Evelyn Reid's November 18, 1865 sunset addendum openly to Eleanor Marsh.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Whitaker's federal preemption petition threatens to override local county sanctuary statutes directly.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Galloway confirms Julian Brooks landed safely and begins gas-chromatography ash analysis on Vivienne's charred shipping stubs at Galloway's rural office tomorrow.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Marsh flies down eight days early because Whitaker's federal petition directly attacks her Chesapeake Registry's statutory mandate.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Clara honors Marsh's sworn disclosure requirement cleanly by laying the 1865 sunset photostat straight onto the oak island.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "WARNING BELL: Marsh explicitly reads aloud that federal heritage preemption threatens to suspend every private interstate pact under its statutory exception.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Eleanor Marsh learns for the first time of Evelyn Reid's November 18, 1865 midnight December 7 sunset addendum — recognizing instantly why Brooks found the 1865 stitch on Baltimore's master jacket!",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Dominion Clearinghouse's Hannah Greer secured an emergency 1:30 PM Sunday jurisdictional sitting before Magistrate Fletcher to serve a Federal Watershed & Heritage Preemption Petition under the 1871 Rivers Act",
                        "Clara Reid and Vivienne Hargrave just disclosed Evelyn Reid's November 18, 1865 midnight December 7 sunset clause openly on the kitchen island — solving Julian Brooks's Beat 78 1865 ink mystery completely",
                    ],
                    "falsely_believes": [
                        "Alderbrook Hall's private title is wholly clear of Dominion Clearinghouse debt"
                    ],
                    "hides": [
                        "Rare, fierce appreciation seeing Clara disclose the 1865 sunset clause voluntarily without trying to conceal it"
                    ],
                    "must_not_know": [
                        "That Edmund Hargrave signed a $4.2M Dominion collateral waiver in 2019"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Hannah Greer moves at 1:30 PM today to invoke federal preemption over Baltimore's seven Eastern Seaboard covenants",
                        "Eleanor Marsh just accepted Evelyn Reid's 1865 sunset clause cleanly onto her official docket without accusing anyone of concealment",
                    ],
                    "falsely_believes": [
                        "Marsh's presence at 1:30 PM will stop Greer from getting any preliminary federal stay today"
                    ],
                    "hides": [
                        "Warm afterglow from Saturday night sharpening smoothly into courtroom clarity"
                    ],
                    "must_not_know": [
                        "The exact missing pages Vivienne found in Edmund Hargrave's 2019 estate scan last night"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Two pages dated October 2019 are missing from her late father's estate ledger scan",
                        "Eleanor Marsh just saw the 1865 sunset addendum and needs Reid and Hargrave united in Hearing Room One at 1:30 PM",
                    ],
                    "falsely_believes": [
                        "Her father's missing 2019 pages are probably just an ordinary boiler maintenance loan rather than a Fourth Seal collateral lien"
                    ],
                    "hides": [
                        "Quiet unease keeping those missing October 2019 pages to herself until she can verify them with her estate attorney"
                    ],
                    "must_not_know": [
                        "That Dean Carver's courier pouch holds her father's notarized 2019 waiver"
                    ],
                },
            },
            "cause_and_effect": "Beat 87 (Damian and Clara anchored themselves in quiet Saturday-night warmth while Vivienne noticed missing 2019 estate pages) -> Because Eleanor Marsh and Martin Galloway arrive at 8:15 AM Sunday with Hannah Greer's emergency 1:30 PM federal preemption writ and Clara openly discloses Evelyn's 1865 sunset addendum -> All parties converge on Bramwell Courthouse at 1:30 PM for a decisive jurisdictional collision.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Act panicked about losing her Baltimore job.",
                    "original_chosen_reaction": "Accept a cup of Henrik's cedar tea with glacial poise, read Clara's voluntarily offered 1865 sunset photostat in ten crisp seconds, note dryly that it explains Julian Brooks's Thanksgiving ink trace completely, and lay down a sharp five-hour battle plan for Hearing Room One.",
                    "new_light_reframe": "Elevates Marsh into an unforgettable institutional titan fighting to protect seven historic sanctuaries.",
                    "voice_fingerprint_check": "Razor-clean Baltimore appellate authority.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Try to hide the 1865 sunset clause until December 7.",
                    "original_chosen_reaction": "Slide Evelyn Reid's November 18, 1865 photostat straight across the oak island into Marsh's gloved hand without hesitation, proving zero concealment under the Fourth-Seal Estoppel Order.",
                    "new_light_reframe": "Proves Clara's stewardship beats lawyers by standing completely in daylight.",
                    "voice_fingerprint_check": "Calm, transparent archival command.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Grounded morning stillness carrying smoothly out of Saturday night's closeness into sharp tactical alertness.",
                    "whole_life_pressure": "Five hours and fifteen minutes before Hannah Greer swings a federal statute in Hearing Room One.",
                    "sensory_perceptions": {
                        "sight": "Bright Sunday frost glittering outside the kitchen panes, Clara's relaxed smile in soft dark wool, Eleanor Marsh's crisp navy coat beside the oak island, and Vivienne's crimson cutting thriving on the sunny sill.",
                        "hearing": "Marsh snapping open a thick federal docket sleeve and Galloway pouring black coffee.",
                        "touch_and_kinesthetics": "Warm stoneware coffee mug steady between his palms.",
                        "smell": "Toasted sourdough, cedar tea, dark roast coffee, and winter pine.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": [
                        "Yesterday afternoon when Grant Whitaker sipped vervain tisane and promised federal law the expensive way."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, unhurried readiness",
                        "hidden_underlying_emotion": "Quiet admiration watching Clara slide Evelyn's 1865 parchment straight to Marsh without blinking",
                    },
                    "needs": ["Keep everyone aligned cleanly ahead of 1:30 PM and watch how Greer structures the federal preemption stay"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Immediate institutional respect clicking into place the instant Clara lays down the 1865 sunset clause voluntarily.",
                    "whole_life_pressure": "Her Baltimore board chair is wavering under Richmond federal banking pressure; she has one week to hold seven Eastern Seaboard covenants together.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Reid's clear 1865 cursive resting beside sourdough plates, Henrik pouring cedar tea with his scarred shoulder steady, and Vivienne standing composed by the sill.",
                        "hearing": "Martin Galloway confirming Julian Brooks is already setting up his chromatograph at the rural field office.",
                        "touch_and_kinesthetics": "Warm ceramic teacup against cold travel-chilled fingers.",
                        "smell": "Cedar tea, toasted bread, and clean winter frost.",
                        "taste": "Smoky cedar tea.",
                    },
                    "triggered_memories": ["Reading Julian Brooks's Beat 78 spectrum about an uncatalogued 1865 binding stitch on Baltimore's master jacket."],
                    "emotions": {
                        "surface_emotion": "Crisp, formidable Baltimore clarity",
                        "hidden_underlying_emotion": "Grim alarm realizing Whitaker is attacking the 1871 Rivers Act to swallow all seven charters at once",
                    },
                    "needs": ["Prepare Clara, Vivienne, and Galloway for Hannah Greer's 1:30 PM federal preemption writ and unlock the full seven-sanctuary map tonight"],
                    "intentions": "Deliver the 1:30 PM court notice plainly, accept the 1865 sunset clause cleanly onto the record, and warn Vivienne that federal preemption hits her glasshouse pact directly.",
                    "internal_monologue": "Clara Reid laid Evelyn's eighteen sixty-five sunset clause straight onto my lap without waiting for a subpoena. That solves Julian's spectrum trace and proves zero concealment. Now let us see if we can keep Hannah Greer from swallowing seven states at one-thirty.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unhurried morning poise flowing straight from Saturday night's closeness into sharp archival strategy.",
                    "whole_life_pressure": "Five hours to pull every certified Vault One receipt and 312-acre municipal endowment filing before 1:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Marsh's quick flicker of respect reading Evelyn's 1865 hand, and Damian's calm, steady presence beside her elbow.",
                        "hearing": "Galloway summarizing Brooks's morning arrival from Baltimore.",
                        "touch_and_kinesthetics": "Warm linen sleeve resting easily near Damian's forearm.",
                        "smell": "Sourdough toast, fresh dark roast, and cedar tea.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Last night's quiet firelight upstairs — zero locks, zero hidden corners."],
                    "emotions": {
                        "surface_emotion": "Luminous, unruffled morning poise",
                        "hidden_underlying_emotion": "Fierce readiness to meet Hannah Greer on Virginia law at 1:30 PM",
                    },
                    "needs": ["Hand Marsh the 1865 addendum cleanly and organize the 1:30 PM defense with Galloway and Vivienne"],
                    "intentions": "Disclose the 1865 sunset clause transparently and coordinate the 1:30 PM Hearing Room One lineup.",
                    "internal_monologue": "Zero hidden corners, just like we swore. Let Eleanor Marsh read Evelyn's eighteen sixty-five sunset clause right here over coffee so Hannah Greer cannot scream concealment at one-thirty.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Dogged state investigator grit savoring the fact that Julian Brooks is already unpacking lab gear at his rural field office.",
                    "whole_life_pressure": "Richmond's bureau director already left two furious voicemails over Friday's Chronicle front page.",
                    "sensory_perceptions": {
                        "sight": "Thick federal blue backing paper sticking out of Marsh's docket envelope.",
                        "hearing": "Marsh explaining the 1871 Rivers & Historic Trusts Act preemption hook.",
                        "touch_and_kinesthetics": "Warm coffee mug steady in his scarred palm.",
                        "smell": "Coffee and toasted sourdough.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Filing his Inspector General complaint in Beat 63 knowing the powerful never fight fair once cornered."],
                    "emotions": {
                        "surface_emotion": "Dry, steady courtroom grit",
                        "hidden_underlying_emotion": "Cold determination to find Whitaker's Goochland arson fixer before Greer's 96-hour clock runs out",
                    },
                    "needs": ["Update the room on Brooks's lab setup and keep state criminal arson jurisdiction separate from Greer's civil federal motion"],
                    "intentions": "Confirm Brooks's ash chromatography schedule and back Marsh cleanly for 1:30 PM.",
                    "internal_monologue": "Hannah Greer can waive federal preemption statutes all afternoon, yet she cannot preempt a Virginia felony kerosene-arson warrant. Let Julian run those charred shipping stubs tomorrow morning.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR KITCHEN - MORNING\n\n"
                "Bright Sunday frost sparkles across the panes. Unshielded CLARA, relaxed beside Damian's elbow in a soft dark knit sweater, slides Evelyn Reid's eighteen sixty-five sunset photostat straight across the oak island to ELEANOR MARSH while HENRIK pours cedar tea and INVESTIGATOR GALLOWAY sets down a thick blue-backed federal docket. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_eleanor_marsh",
                    75,
                    {
                        "location": "halvorsen_manor_kitchen",
                        "emotional": "ice_cold_incorruptible_resolve -> galvanized_interstate_alliance",
                        "knowledge_gained": "evelyn_reid_1865_midnight_dec_7_sunset_clause_disclosed_cleanly",
                    },
                    "Clara transparently discloses Evelyn Reid's 1865 sunset addendum to Eleanor Marsh, solving Brooks's 1865 ink trace with zero concealment",
                )
                + "\n\n"
                "ELEANOR MARSH\n"
                "Thank you for handing me Evelyn Reid's eighteen sixty-five addendum without waiting for a bench order, Miss Reid; that closes Julian Brooks's Thanksgiving ink mystery and clears Vault One of concealment completely. Now read the blue folder beside your coffee, because at six-forty this morning Hannah Greer petitioned Richmond federal court under the eighteen seventy-one Rivers and Historic Trusts Act, and Magistrate Fletcher set an emergency jurisdictional conference for one-thirty sharp this afternoon.\n\n"
                "VIVIENNE HARGRAVE steps away from her thriving crimson vervain cutting on the sunny sill, eyes razor sharp.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Federal watershed preemption. That exact phrase is written straight into the suspension clause of my Alderbrook glasshouse pact with Damian, Registrar. Grant Whitaker is not trying to win a county title suit; he wants a Richmond federal judge to strip Baltimore's authority over all seven Eastern Seaboard covenants before December seventh.\n\n"
                "ELEANOR MARSH\n"
                "Precisely, Dr. Hargrave, using Paul Hendricks's firing and your eastern glasshouse arson as convenient proof of interstate regulatory failure. If Greer secures a full receivership order, every private pact suspends and Baltimore loses the keys to seven historic trusts across the seaboard.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Only one catch for Counselor Greer: federal civil preemption cannot stop a live Virginia felony arson and wire-fraud investigation. Julian Brooks landed at dawn with his portable chromatograph, Acting Sheriff Harlan locked our evidence chain cleanly into my Blue Ridge field office, and tomorrow morning we pull the exact kerosene-solvent signature off Dr. Hargrave's charred stubs.\n\n"
                "CLARA\n"
                "Then at one-thirty sharp we stand in Hearing Room One with Vault One spotless, the three hundred and twelve municipal timber acres untouchable, and Reid and Hargrave sitting side by side. Finish your cedar tea, Registrar; five hours until Grant Whitaker's lawyer tests Virginia steel.\n\n"
                "HENRIK\n"
                "And take a second mug for the road, Investigator Galloway. If Hannah Greer expects a sleepy mountain county to fold before noon on Sunday, she has not read the last month of Magistrate Fletcher's bench orders."
            )
        },
        "player_handoff": {
            "active_dilemma": "Hannah Greer just invoked the 1871 Rivers & Historic Trusts Act in Richmond federal court, setting an emergency 1:30 PM Sunday jurisdictional hearing that threatens Eleanor Marsh's seven Eastern Seaboard charters AND tests the exact federal-preemption suspension clause of Beat 75's Alderbrook pact.",
            "prompt": "Fast-forward five hours and fifteen minutes to 1:30 PM Sunday afternoon inside Bramwell Courthouse Hearing Room One as Hannah Greer formally serves Dominion Clearinghouse's Federal Preemption Stay before Magistrate Fletcher, colliding live with four active triggers at once: how do you hold the line without a trace of compulsion?",
        },
    }

    return [
        (move_85, beat_85),
        (move_86, beat_86),
        (move_87, beat_87),
        (move_88, beat_88),
    ]


def _build_chunk_8_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 89-92 (Federal Preemption Collision, Seven Sanctuaries Map, Burnt Ledger Trail, No Shortcuts at the Bridge)."""

    # =========================================================================
    # BEAT 89: The Preemption Docket (Sunday, Nov 29, 2026 | 1:30 PM)
    # =========================================================================
    move_89 = (
        "Five hours and fifteen minutes later at one-thirty Sunday afternoon inside Bramwell "
        "Courthouse Hearing Room One, I sit quietly beside Henrik behind the oak spectator "
        "rail with Isabel taking rapid notes on the press bench while Clara, Vivienne, and "
        "Eleanor Marsh face Hannah Greer across the mahogany tables under Magistrate "
        "Fletcher's bench lamp. Keeping both hands open on my knees with zero compulsion "
        "anywhere in the courtroom as Greer formally serves Dominion Clearinghouse's "
        "Federal Watershed Preemption Petition and invokes the eighteen seventy-one Rivers "
        "Act to strip Baltimore's seven charters, I watch four separate legal clocks "
        "collide live before Fletcher's gavel."
    )
    beat_89 = {
        "turn_metadata": {
            "beat_id": 89,
            "scene_title": "The Preemption Docket",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2026-11-29T13:30:00Z",
            "in_world_day_label": "Sunday, Nov 29, 2026 | 1:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 15 minutes",
            "calendar_check": "Advances monotonically +5h 15m from Sunday 2026-11-29T08:15:00Z to Sunday 2026-11-29T13:30:00Z; grounded inside Bramwell Courthouse Hearing Room One.",
            "why_cut_here": "Plants NEW TRIGGER 2 (`trg_dominion_federal_preemption_stay`) with intricate activation conditions, scope exceptions, and hard invariants, executing a live multi-trigger courtroom collision against `trg_alderbrook_winter_bloom_leverage`, `trg_fourth_seal_estoppel_injunction`, `trg_chesapeake_charter_audit`, and `trg_1865_sunset_bloodline_compact` while starting a brutal 96-hour evidentiary clock!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah Greer wants immediate federal receivership over Vault One, Alderbrook's Fourth Seal, and Baltimore's seven Eastern Seaboard covenants; Eleanor Marsh, Clara, and Vivienne want Magistrate Fletcher to hold federal preemption at bay long enough for Galloway and Brooks to prove Dominion's criminal wire-fraud and arson predicate.",
                    "what_if_they_fail": "If Greer gets summary receivership today, `trg_alderbrook_winter_bloom_leverage` suspends immediately and Baltimore loses all seven sanctuaries before Monday.",
                    "why_now": "1:30 PM Sunday emergency jurisdictional sitting before Magistrate Fletcher.",
                },
                "value_charge_flip": "jurisdiction: virginia_and_baltimore_control -> 96_hour_federal_stay_crucible",
                "active_opposition_and_clock": "NEW TRIGGER 2 (`trg_dominion_federal_preemption_stay`): 96-hour evidentiary clock ticking down to Thursday, Dec 3 before full federal receivership triggers.",
                "someone_behaves_badly": "Hannah Greer deliberately weaponizes Paul Hendricks's firing and Alderbrook's arson—crimes funded by her own bank's subsidiary—as cynical courtroom 'proof' that Baltimore's Registry is incompetent to guard historic trusts.",
            },
            "core_problem": "Dominion Clearinghouse set the fire, bribed the Baltimore deputy, and now walks into court in tailored wool citing the resulting smoke as grounds for federal takeover.",
            "pressure_and_dilemma": "Magistrate Fletcher cannot dismiss a valid federal preemption petition outright without criminal proof tying Dominion directly to the arson or wire fraud; Marsh and Galloway get exactly 96 hours to produce an uncompelled smoking gun.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded at the custodian table while Vivienne sits permanently vervain-steeped beside her.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero Halvorsen compulsion anywhere inside the courthouse; every word placed on the record is 100% lawful.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "COLLISION: Magistrate Fletcher explicitly upholds Bramwell's permanently deeded 312-acre municipal waterworks trust as untouchable under Season 1's settlement, blocking Dominion from condemning town water.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Galloway's charred shipping stubs become the decisive evidence needed inside the 96-hour window.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "COLLISION: Greer attacks Baltimore's 30-day audit directly, forcing Eleanor Marsh to defend all seven Eastern Seaboard charters on the bench.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "COLLISION: Marsh invokes her active December 7 estoppel docket to block Greer's immediate Vault One seizure, winning a 96-hour evidentiary stay instead of instant surrender.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "DIRECT SCOPE-EXCEPTION COLLISION: Greer demands immediate suspension of the Alderbrook glasshouse pact under federal heritage preemption; Fletcher rules preliminary stay pauses final suspension ONLY for 96 hours pending criminal proof!",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "COLLISION: Marsh places Evelyn Reid's November 18, 1865 sunset clause formally into the record, proving Reid and Hargrave standing holds intact unless federal preemption supersedes it.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "NEW TRIGGER 2 PLANTED: Enters a live 96-hour federal preemption evidentiary stay threatening all seven Chesapeake Registry charters and suspending private pacts if signed into final receivership.",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Magistrate Fletcher blocked immediate Vault One seizure and spared Bramwell's 312-acre municipal waterworks deed completely, yet granted Dominion Clearinghouse a 96-hour federal preemption stay clock",
                        "Unless Galloway produces an uncompelled direct wire or criminal arson link tying Grant Whitaker to Hendricks or Alderbrook within 96 hours, a Richmond federal judge can enter preliminary receivership over Baltimore's seven charters",
                    ],
                    "falsely_believes": [
                        "Keeping all seven Eastern Seaboard charter locations sealed inside Baltimore's vault is still safe until she briefs Halvorsen Manor tonight"
                    ],
                    "hides": [
                        "Quiet fury realizing she must now unroll Baltimore's master seven-sanctuary map on Damian Halvorsen's oak table tonight"
                    ],
                    "must_not_know": [
                        "That Edmund Hargrave signed a $4.2M Dominion collateral waiver in 2019"
                    ],
                },
                "npc_hannah_greer": {
                    "knows": [
                        "Fletcher granted a 96-hour stay instead of instant receivership, yet the federal clock is now officially docketed and ticking",
                        "Grant Whitaker already authorized her to pull Edmund Hargrave's defaulted 2019 collateral note if Galloway gets anywhere near Dean Carver before Tuesday",
                    ],
                    "falsely_believes": [
                        "Dean Carver is safely clear of Bramwell County carrying Tidewater Reserve's raw clearing pouch back to Richmond"
                    ],
                    "hides": [
                        "Tight calculation watching Isabel scribble every statutory citation straight onto the Chronicle pad"
                    ],
                    "must_not_know": [
                        "That Julian Brooks is already unpacking his gas chromatograph in Martin Galloway's Blue Ridge field office"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Bramwell's 312-acre municipal endowment just proved legally bulletproof even against an 1871 federal preemption petition",
                        "Four active covenants just collided in open court, leaving 96 hours to tie Grant Whitaker directly to the arson or wire fraud without a single coerced witness",
                    ],
                    "falsely_believes": [
                        "Whitaker's only courtroom weapon is the 1871 Rivers Act preemption petition"
                    ],
                    "hides": [
                        "Sharp curiosity over Eleanor Marsh's quiet whisper to meet at Halvorsen Manor at 5:50 PM with the Baltimore map tube"
                    ],
                    "must_not_know": [
                        "Edmund Hargrave's 2019 $4.2M Dominion note"
                    ],
                },
            },
            "cause_and_effect": "Beat 88 (Marsh brought Greer's emergency Sunday preemption writ to the kitchen) -> Because Hannah Greer files Dominion Clearinghouse's 1871 Rivers Act preemption petition in Hearing Room One colliding live with four active triggers while Fletcher enforces a 96-hour evidentiary stay sparing the 312-acre endowment -> Eleanor Marsh realizes Baltimore cannot win alone and agrees to unroll the confidential seven-sanctuary Eastern Seaboard map at Halvorsen Manor at dusk.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah_greer",
                    "obvious_cliche_reaction": "Pound the table shouting about federal supremacy.",
                    "original_chosen_reaction": "Cite the 1871 Rivers & Historic Trusts Act in crisp, bloodless appellate tones, framing Paul Hendricks's firing and Alderbrook's kerosene fire as regrettable 'interstate custodial failures' requiring federal receivership.",
                    "new_light_reframe": "Makes corporate-legal gaslighting genuinely chilling and realistic.",
                    "voice_fingerprint_check": "Ice-smooth Fourth Circuit litigator cadence.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Accuse Greer emotionally of burning Alderbrook without proof.",
                    "original_chosen_reaction": "Anchor Fletcher strictly on Season 1's untouchable 312-acre municipal endowment precedent, enter Evelyn Reid's 1865 sunset compact into the docket cleanly, and carve out a lawful 96-hour evidentiary stay.",
                    "new_light_reframe": "Turns courtroom procedure into taut prestige-TV chess.",
                    "voice_fingerprint_check": "Unflappable Baltimore Chief Registrar authority.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp analytical admiration watching four stacked legal covenants lock teeth in front of a Virginia magistrate without a single drop of supernatural coercion.",
                    "whole_life_pressure": "96 hours until federal receivership can swallow Baltimore's seven charters and suspend the Alderbrook glasshouse pact.",
                    "sensory_perceptions": {
                        "sight": "Magistrate Fletcher's reading glasses slipping slightly as he weighs Greer's blue federal folder against Marsh's crimson-bound 1864/1865 docket.",
                        "hearing": "The dry scratch of Isabel's pen from the press bench and the crisp snap of Fletcher's gavel.",
                        "touch_and_kinesthetics": "Polished oak spectator rail cool under his steady knuckles.",
                        "smell": "Floor wax, old law books, and winter wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "Sitting behind this exact oak rail in Season 1 Beat 43 watching Martin Galloway hold the bench clean on pure evidence."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, watchful calculation",
                        "hidden_underlying_emotion": "Fierce strategic clarity seeing that Season 1's 312-acre municipal gift just saved Bramwell's waterworks from federal condemnation",
                    },
                    "needs": ["Hear Marsh's full seven-sanctuary briefing at 5:50 PM and back Galloway and Brooks on tracing Whitaker's arson fixer"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah_greer",
                    "entity_type": "human",
                    "unconscious_effects": "Clinical satisfaction locking a federal 96-hour clock onto the docket even without instant seizure.",
                    "whole_life_pressure": "Must call Grant Whitaker from the courthouse parking lot to verify whether Dean Carver is already back across the Goochland county line.",
                    "sensory_perceptions": {
                        "sight": "Eleanor Marsh standing rigid beside Clara Reid and Vivienne Hargrave at the defense table.",
                        "hearing": "Magistrate Fletcher explicitly shielding Bramwell's 312-acre waterworks deed from condemnation.",
                        "touch_and_kinesthetics": "Heavy leather briefcase strap steady over her shoulder.",
                        "smell": "Mahogany polish and cold wool.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Drafting the federal preemption motion with Grant Whitaker at midnight."],
                    "emotions": {
                        "surface_emotion": "Immaculate courtroom composure",
                        "hidden_underlying_emotion": "Quiet contempt for small-county obstinacy, already lining up Edmund Hargrave's 2019 collateral note as her Tuesday hammer",
                    },
                    "needs": ["Place the 96-hour preemption stay cleanly onto the record and confirm Dean Carver clears county lines tonight"],
                    "intentions": "Argue federal preemption smoothly, accept the 96-hour stay gracefully, and remind Marsh that private pacts suspend once federal receivership signs.",
                    "internal_monologue": "Ninety-six hours is plenty. Keep the tone spotless, Counselor, let Fletcher protect his precious timber acres, and by Tuesday afternoon Edmund Hargrave's twenty-nineteen waiver locks the Fourth Seal straight into federal escrow.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Steely institutional defiance refusing to let a Richmond bank hijack seven 1864 covenants.",
                    "whole_life_pressure": "Three other sanctuary custodians up the seaboard are calling her encrypted line after seeing Friday's Chronicle online.",
                    "sensory_perceptions": {
                        "sight": "Greer's flawless federal citations colliding directly with Evelyn Reid's 1865 sunset photostat on Fletcher's bench.",
                        "hearing": "Fletcher granting a 96-hour criminal-evidence stay.",
                        "touch_and_kinesthetics": "Leather cylinder case holding Baltimore's seven-sanctuary map resting beside her knee.",
                        "smell": "Old courtroom varnish and winter rain on coats.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Taking her oath as Chief Registrar of Baltimore's Chesapeake Preservation Registry twelve years ago."],
                    "emotions": {
                        "surface_emotion": "Glacial courtroom discipline",
                        "hidden_underlying_emotion": "Urgent conviction that she must finally show Damian, Clara, and Vivienne the full Eastern Seaboard map tonight",
                    },
                    "needs": ["Hold Fletcher's 96-hour stay intact and brief Halvorsen Manor on all seven 1864 sanctuaries at dusk"],
                    "intentions": "Counter Greer cleanly on Virginia reciprocity, lock the 96-hour evidentiary window, and summon the manor table for 5:50 PM.",
                    "internal_monologue": "Ninety-six hours. We held Vault One and the municipal endowment, yet Hannah Greer just put a federal blade against all seven Eastern Seaboard charters. Five-fifty at Halvorsen Manor, time to unroll the whole map.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - EARLY AFTERNOON\n\n"
                "Cold Sunday light filters across polished mahogany. HANNAH GREER lays Dominion Clearinghouse's stamped federal petition beneath MAGISTRATE FLETCHER's brass lamp as ELEANOR MARSH, CLARA, and VIVIENNE HARGRAVE stand steady opposite her, with Damian, HENRIK, and ISABEL watching from the gallery.\n\n"
                "HANNAH GREER\n"
                "Your Honor, under the eighteen seventy-one Federal Rivers and Historic Trusts Act, Dominion Clearinghouse petitions for immediate federal watershed preemption and emergency receivership over all seven Chesapeake Preservation Registry charters. Deputy Registrar Paul Hendricks's bribery firing and Thursday night's kerosene arson at Alderbrook Hall establish indisputable interstate custodial breakdown. Once federal jurisdiction attaches, private local agreements including Dr. Hargrave's Alderbrook glasshouse pact suspend immediately by their own terms. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_dominion_federal_preemption_stay",
                    100,
                    {
                        "name": "Dominion Clearinghouse Federal Preemption Stay",
                        "activation_status": "active",
                        "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                        "condition": "Filed by Grant Whitaker and Hannah Greer under the 1871 Rivers & Historic Trusts Act, seizing emergency federal receivership over all seven Chesapeake Preservation Registry 1864 covenants if (1) Bramwell Crossing's Fourth Seal or custody chain suffers felony taint, (2) Galloway fails to produce an authenticated criminal banking wire tying Dominion to Hendricks or Alderbrook's arson within 96 hours, or (3) Reid and Hargrave fail to reconcile before Dec 7 midnight.",
                        "exceptions": [
                            "Suspends trg_alderbrook_winter_bloom_leverage ONLY if a federal judge signs final preliminary preemption receivership (96-hour evidentiary stay active now)",
                            "Cannot touch Bramwell Crossing's permanently deeded 312-acre Municipal Waterworks & School Endowment Trust under Season 1's settlement",
                            "Collapses immediately into federal RICO and bank-fraud indictment if an uncompelled signatory or forensic ledger links Grant Whitaker directly to Hendricks's $15,000 wire or Alderbrook's kerosene arson",
                        ],
                        "hard_invariants": [
                            "Zero Halvorsen compulsion permitted on Whitaker, Greer, or any federal witness (coerced testimony voids federal admissibility and fires Clause Six instantaneously)",
                            "Acting Sheriff Harlan and Investigator Galloway retain strictly lawful Virginia state criminal jurisdiction over arson and wire-fraud evidence",
                        ],
                        "intensity_driver": "96_hour_federal_preemption_evidentiary_stay",
                        "cooldown_or_timer_hours": 96.0,
                    },
                    "Hannah Greer formally serves Dominion Clearinghouse's Federal Watershed Preemption Petition in open court, triggering a 96-hour evidentiary stay colliding with four active covenants",
                    trigger_id="trg_dominion_federal_preemption_stay",
                )
                + "\n\n"
                "ELEANOR MARSH\n"
                "Counselor omits two awkward facts, Your Honor. First, Bramwell Crossing's three hundred and twelve municipal waterworks acres sit irrevocably outside private condemnation under this court's own November sixth decree. Second, Miss Reid voluntarily placed Evelyn Reid's eighteen sixty-five sunset addendum onto my docket this morning, proving spotless custody while State Investigator Galloway actively traces Dominion's own subsidiary clearing suffix to both Paul Hendricks's bribe and Alderbrook's fire.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Notice the elegance of Counselor Greer's argument, Your Honor: her client's shell subsidiary funded the kerosene fire at my eastern conservatory on Thursday night, and now Dominion Clearinghouse walks into your courtroom on Sunday citing the resulting smoke as proof that private trusts cannot guard themselves.\n\n"
                "CLARA\n"
                "Vault One has never missed a single custody signature in a hundred and sixty-two years, Your Honor. Whatever statutory claim Dominion Clearinghouse wants to argue in Richmond federal court, Bramwell Crossing will not surrender primary county records to the exact bank under active state arson review.\n\n"
                "MAGISTRATE FLETCHER taps his brass gavel once, crisp and decisive.\n\n"
                "MAGISTRATE FLETCHER\n"
                "Bramwell's three-hundred-and-twelve-acre municipal waterworks deed stays completely untouchable, Counselor; do not waste federal paper on it. As for preemption receivership, I am entering a ninety-six-hour evidentiary stay. Private pacts remain alive during the stay, Vault One stays with Miss Reid, and Investigator Galloway has ninety-six hours to put an uncoerced criminal wire linking Dominion's principals to arson or bribery onto my desk before Richmond federal court rules. Adjourned.\n\n"
                "ELEANOR MARSH snaps her leather map tube taut beneath her arm, murmuring crisp beside CLARA and Damian at the oak rail.\n\n"
                "ELEANOR MARSH\n"
                "Five-fifty sharp inside Halvorsen Manor's library. No more polite institutional silence. It is time you four saw all seven Eastern Seaboard sanctuaries on Baltimore's map."
            )
        },
        "player_handoff": {
            "active_dilemma": "Four covenants just collided live in Hearing Room One: Magistrate Fletcher protected Bramwell's 312-acre endowment completely yet docketed `trg_dominion_federal_preemption_stay`, giving Galloway and Marsh exactly 96 hours to produce an uncompelled criminal wire tying Grant Whitaker to Hendricks or Alderbrook's arson before federal receivership suspends the Alderbrook pact and swallows all seven charters.",
            "prompt": "Fast-forward four hours and twenty minutes to 5:50 PM Sunday dusk inside Halvorsen Manor's library as Eleanor Marsh locks the blinds and unrolls Baltimore's confidential 1864 Eastern Seaboard parchment map across the oak table: what hidden truth about the seven sanctuaries reframes the entire war?",
        },
    }

    # =========================================================================
    # BEAT 90: Seven Sanctuaries on the Map (Sunday, Nov 29, 2026 | 5:50 PM)
    # =========================================================================
    move_90 = (
        "Four hours and twenty minutes later at five-fifty Sunday dusk inside Halvorsen "
        "Manor's firelit library, I draw the heavy wool curtains cleanly while Henrik sets "
        "four brass paperweights at the corners of the oak table beside Vivienne's stoneware "
        "pitcher of winter crimson vervain. Standing quietly beside Clara and Vivienne as "
        "Eleanor Marsh slides a centuries-old linen-backed Eastern Seaboard map out of her "
        "locked Baltimore leather tube, I study seven crimson wax circles inked from "
        "Annapolis down to Charleston and ask Marsh bluntly why Grant Whitaker chose "
        "Bramwell Crossing as his first domino instead of one of the richer coastal estates."
    )
    beat_90 = {
        "turn_metadata": {
            "beat_id": 90,
            "scene_title": "Seven Sanctuaries on the Map",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-11-29T17:50:00Z",
            "in_world_day_label": "Sunday, Nov 29, 2026 | 5:50 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 20 minutes",
            "calendar_check": "Advances monotonically +4h 20m from Sunday 2026-11-29T13:30:00Z to Sunday 2026-11-29T17:50:00Z; grounded inside Halvorsen Manor's library.",
            "why_cut_here": "Expands Season 2's worldbuilding cleanly without cartoons: reveals all seven 1864 Eastern Seaboard sanctuary covenants guarded by Baltimore's Chesapeake Registry, explains why Bramwell Crossing is Whitaker's surgical keystone (unshielded Reid custodian + 1865 sunset clause), and confirms Eleanor Marsh knows far more about the Halvorsen brothers' real nature than she ever puts into court filings — setting up the Seaboard Charter Quorum later!",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh wants Damian, Clara, Henrik, and Vivienne to grasp that six other Eastern Seaboard communities and historic watershed estates die if Bramwell breaks; Clara and Vivienne want to know why Baltimore never told Bramwell about the other six covenants.",
                    "what_if_they_fail": "If Bramwell treats December 7 as a purely private manor fight, Dominion Clearinghouse picks off all seven historic sanctuaries one by one under federal receivership.",
                    "why_now": "5:50 PM Sunday dusk: 91 hours and 40 minutes remaining on Fletcher's federal preemption stay.",
                },
                "value_charge_flip": "stakes_scope: one_virginia_manor -> seven_seaboard_sanctuaries",
                "active_opposition_and_clock": "91h 40m left on `trg_dominion_federal_preemption_stay` + Grant Whitaker's Richmond syndicate eyeing six coastal watershed trusts next.",
                "someone_behaves_badly": "Eleanor Marsh looks straight at unshielded Clara and says coldly that leaving her brass locket in Vault Two was brave poetry, yet it also made Bramwell Crossing the single softest legal target on the entire Atlantic coast.",
            },
            "core_problem": "Baltimore's Registry was built in 1864 to keep both reckless immortals and predatory banks from carving up seven Eastern Seaboard watershed trusts — and Bramwell Crossing's unshielded custodian plus 1865 sunset clause just became the exact fracture point Whitaker needs to collapse all seven.",
            "pressure_and_dilemma": "Clara refuses to put her locket back on out of fear, Vivienne refuses to fold to Whitaker, and Marsh admits she has one nuclear procedural card left (a Seaboard Charter Quorum) she can only pull if Reid and Hargrave stand unbroken.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "firing",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Marsh openly critiques Clara's voluntary unshielded choice as a tactical vulnerability Whitaker spotted; Clara holds firm on free will without blinking.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Clara reminds Marsh crisply that voluntary trust is the exact reason Bramwell Crossing beat Catherine Caldwell and flipped Julian Brooks cleanly.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Contextualizes Bramwell's 1864 Charter as one of seven interlocking post-1864 Eastern Seaboard watershed covenants.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Marsh notes that Alderbrook's winter vervain was originally cultivated to safeguard Tidewater signatories across the Chesapeake corridor.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Marsh reveals her Registry's true purpose: enforcing Clause Four/Clause Six strictly so federal courts have zero pretext to preempt all seven charters.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Estoppel docket holds through Dec 7 if Galloway beats the 96-hour preemption clock.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Remains alive during Fletcher's 96-hour stay.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Marsh confirms Evelyn Reid's 1865 midnight Dec 7 sunset clause is the unique vulnerability Whitaker counted on to crack Bramwell first.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "91h 40m left on the stay; Marsh confirms tomorrow morning's chromatography at Galloway's office is their best shot to crush Whitaker's petition on criminal RICO grounds.",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Seven 1864 Eastern Seaboard sanctuary covenants exist: Annapolis, St. Michaels, Cape May, Wilmington, Charleston, Savannah, and Bramwell Crossing — each protecting historic watershed lands and balancing long-lived founding estates against human civic stewardship",
                        "She quietly knows Damian and Henrik are not ordinary mortal men, yet treats treaty law as strictly blind to sentiment",
                    ],
                    "falsely_believes": [
                        "Her Baltimore board will stay steady behind her at least until Thursday's 96-hour stay expires"
                    ],
                    "hides": [
                        "The emergency Seaboard Charter Quorum provision allowing her to summon all six sister custodians to Bramwell Courthouse if federal preemption strikes"
                    ],
                    "must_not_know": [
                        "That Paul Hendricks is already being coached by Hannah Greer from federal detention to accuse Brooks of coercion"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Six other Eastern Seaboard sanctuaries depend on Bramwell Crossing holding cleanly through December 7",
                        "Eleanor Marsh knows what Damian and Henrik are — and still stood beside them in court because they honored zero compulsion",
                    ],
                    "falsely_believes": [
                        "Keeping her locket in Vault Two is the only pressure point Whitaker spotted"
                    ],
                    "hides": [
                        "Quiet steel refusing to let Marsh shame her into putting brass armor back around her neck out of fear"
                    ],
                    "must_not_know": [
                        "Edmund Hargrave's 2019 $4.2M Dominion collateral waiver"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Baltimore's Registry kept six other historic estates intact across a hundred and sixty-two years through strict human reciprocity",
                        "Tomorrow morning Julian Brooks runs gas chromatography on Alderbrook's charred stubs at Galloway's rural office",
                    ],
                    "falsely_believes": [
                        "Only Bramwell Crossing has an 1865 sunset addendum"
                    ],
                    "hides": [
                        "Deep quiet recognition looking at the Charleston and Annapolis wax circles on Marsh's linen map"
                    ],
                    "must_not_know": [
                        "That Whitaker's grandfather signed an 1864 brokerage ledger against Thomas Hargrave"
                    ],
                },
            },
            "cause_and_effect": "Beat 89 (Fletcher entered a 96-hour federal preemption stay threatening Baltimore's seven covenants) -> Because Eleanor Marsh unrolls Baltimore's confidential Eastern Seaboard map in Damian's library exposing why Bramwell is Whitaker's keystone domino and subtly acknowledging Damian's true nature -> All four lock onto tomorrow morning's 9:10 AM forensic ash assay at Galloway's rural office as the hinge of the 96-hour clock.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Launch into fantasy exposition about ancient vampire councils.",
                    "original_chosen_reaction": "Describe all seven 1864 Eastern Seaboard sanctuaries strictly as pragmatic post-Civil War watershed and accountability treaties designed to curb both predatory bankers and reckless immortals, without ever speaking a lurid word aloud.",
                    "new_light_reframe": "Keeps the supernatural worldbuilding razor-grounded, institutional, and unmistakably HBO.",
                    "voice_fingerprint_check": "Dry, formidable Baltimore historian-jurist voice.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Doubt herself and ask if she should put her brass locket back on.",
                    "original_chosen_reaction": "Push back calmly on Marsh's criticism of her unshielded throat, pointing out that trust without a brass leash is the exact reason Julian Brooks came clean and Bramwell kept its 312 acres.",
                    "new_light_reframe": "Affirms Season 1's thematic spine right in the teeth of Season 2's escalation.",
                    "voice_fingerprint_check": "Clear, unflinching civic sovereignty.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet awe seeing six other crimson wax circles along the Eastern Seaboard — realizing for the first time his private Virginia estate sits inside a century-old civic bulwark.",
                    "whole_life_pressure": "91 hours left on Fletcher's federal stay before Richmond drops the gavel.",
                    "sensory_perceptions": {
                        "sight": "Yellowed 1864 linen-backed coastal map weighted by brass candlesticks, seven neat crimson circles from Cape May to Savannah, and Eleanor Marsh's steady grey eyes meeting his without fear.",
                        "hearing": "Firelight crackling softly beside Vivienne's crimson vervain pitcher.",
                        "touch_and_kinesthetics": "Warm oak table edge beneath his fingertips.",
                        "smell": "Old map sizing, beeswax, cedar firelight, and winter vervain.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Henrik mentioning old coastal houses in Charleston and Annapolis in the 1890s before Damian stopped listening."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, razor-focused clarity",
                        "hidden_underlying_emotion": "Grudging profound respect for Eleanor Marsh knowing what he is and still judging him strictly by conduct",
                    },
                    "needs": ["Back Galloway and Julian Brooks at 9:10 AM tomorrow to pin Whitaker's arson fixer cleanly"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Institutional pragmatist revealing classified Registry files strictly because Bramwell Crossing earned her respect in Goochland and Hearing Room One.",
                    "whole_life_pressure": "She has to call six nervous coastal custodians tonight without triggering a panic before Thursday.",
                    "sensory_perceptions": {
                        "sight": "Clara Reid holding her ground politely beside Henrik's scarred shoulder and Vivienne Hargrave studying the Chesapeake estuary circle.",
                        "hearing": "Wind rattling the library shutters.",
                        "touch_and_kinesthetics": "Crisp linen map edge smooth beneath her ungloved fingertips.",
                        "smell": "Cedar smoke and archival linen.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Swearing her predecessor's oath in Baltimore never to let a private bank break one of the seven 1864 trusts."],
                    "emotions": {
                        "surface_emotion": "Unsentimental appellate authority",
                        "hidden_underlying_emotion": "Quiet admiration seeing Clara refuse to put brass armor back on out of fear",
                    },
                    "needs": ["Make sure all four understand the seven-sanctuary stakes and lock in tomorrow morning's forensic lab push with Galloway"],
                    "intentions": "Lay out why Whitaker targeted Bramwell first, test Clara's resolve bluntly, and point straight to 9:10 AM at Galloway's office.",
                    "internal_monologue": "She did not flinch when I challenged her bare throat. Good. If Reid and Hargrave hold together through six days of federal fire, Baltimore's six sister houses might actually survive Grant Whitaker.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce calm refusing to let fear dictate how she wears her own sovereignty.",
                    "whole_life_pressure": "Archive vault opens at 8:00 AM tomorrow before she drives out to Galloway's rural office at 9:10 AM.",
                    "sensory_perceptions": {
                        "sight": "Seven red circles linking coastal Virginia, Maryland, Delaware, and Georgia straight to Bramwell Crossing's mountain ridge.",
                        "hearing": "Marsh's crisp, understated reference to 'long-lived estates' landing calmly in the firelit room.",
                        "touch_and_kinesthetics": "Warm knit cuff resting easy against the table edge.",
                        "smell": "Old map linen and hearth cedar.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Setting her brass locket onto this exact library desk in Season 1 Beat 17."],
                    "emotions": {
                        "surface_emotion": "Composed, incisive pride",
                        "hidden_underlying_emotion": "Deep wonder realizing Bramwell Crossing is guarding far more than one hilltop manor",
                    },
                    "needs": ["Hold her ground cleanly with Marsh and pivot straight to tomorrow morning's forensic ash test"],
                    "intentions": "Answer Marsh's blunt critique of her unshielded choice with calm strength and align the table for 9:10 AM.",
                    "internal_monologue": "Eleanor Marsh knows everything about Damian and Henrik and never even raised her eyebrows. And she is wrong about one thing: leaving that locket in Vault Two is not our weakness, it is the only reason we beat Caldwell and Hendricks clean.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp scientific clarity connecting the seven coastal watershed circles straight to Grant Whitaker's $680M municipal bond prospectus.",
                    "whole_life_pressure": "Her Goochland lawyer still has not located the missing October 2019 pages from Edmund Hargrave's estate box.",
                    "sensory_perceptions": {
                        "sight": "Alderbrook Hall's bend on the James River inked cleanly beside Annapolis and Charleston.",
                        "hearing": "Marsh's calm voice detailing Whitaker's domino strategy.",
                        "touch_and_kinesthetics": "Cool fingertip tracing the James River ink line.",
                        "smell": "Cedar fire and faint red vervain.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Grant Whitaker's smooth smile yesterday afternoon talking about her father's 2019 capital prudence."],
                    "emotions": {
                        "surface_emotion": "Sharp, focused resolve",
                        "hidden_underlying_emotion": "Cold determination to crush Whitaker's preemption petition before whatever her father signed in 2019 surfaces",
                    },
                    "needs": ["Back Julian Brooks's chromatography on her charred shipping stubs tomorrow at 9:10 AM"],
                    "intentions": "Point out the exact financial logic of Whitaker's seven-sanctuary domino play and commit to Galloway's 9:10 AM lab session.",
                    "internal_monologue": "Seven watershed charters worth six hundred and eighty million in federal water-bond leverage, and Bramwell Crossing is the hinge. Let Julian Brooks pull Whitaker's arsonist off my charred stubs at nine-ten tomorrow.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - DUSK\n\n"
                "Heavy wool drapes shut out the dusk wind. ELEANOR MARSH weights an eighteen sixty-four linen-backed Eastern Seaboard map beneath four brass candlesticks, exposing seven neat crimson circles from Cape May down to Savannah as Damian, CLARA, HENRIK, and VIVIENNE HARGRAVE gather around the oak table. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_eleanor_marsh",
                    50,
                    {
                        "location": "halvorsen_manor_library",
                        "knowledge_gained": "shared_confidential_seven_eastern_seaboard_sanctuary_map_with_bramwell_table",
                    },
                    "Eleanor Marsh unrolls Baltimore's confidential 1864 Eastern Seaboard sanctuary map revealing all seven historic covenants threatened by Grant Whitaker",
                )
                + "\n\n"
                "ELEANOR MARSH\n"
                "Annapolis, St. Michaels, Cape May, Wilmington, Charleston, Savannah, and Bramwell Crossing. Seven post-war watershed charters crafted in eighteen sixty-four to keep both predatory clearing banks and reckless long-lived estates bound strictly to human civic reciprocity. Yes, Mr. Halvorsen, Baltimore has known precisely what your surname carries for a hundred and sixty years; we simply enforce treaties on conduct rather than folklore. Grant Whitaker targeted Bramwell first because you are the only sanctuary on this coast carrying an active midnight sunset clause, and frankly, Miss Reid, because leaving your brass vervain locket in Vault Two made your house look like the softest hinge on the board.\n\n"
                "CLARA\n"
                "With respect, Registrar, leaving that locket in Vault Two is not a crack in the hinge. Voluntary restraint is the exact reason Julian Brooks walked into your court uncoerced on Thanksgiving, and why Bramwell Crossing still owns three hundred and twelve municipal acres Grant Whitaker's federal lawyers could not touch today.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Miss Reid is right, Eleanor. Whitaker drinks vervain tisane and thinks every house on that map breaks once money or fear presses hard enough. Break Bramwell Crossing before December seventh, and his six-hundred-and-eighty-million-dollar securitization pool strips Annapolis and Charleston by March.\n\n"
                "HENRIK\n"
                "Ninety-one hours left on Magistrate Fletcher's stay. If we give Martin Galloway and Julian Brooks an uncoerced criminal wire linking Grant Whitaker directly to Paul Hendricks or Alderbrook's kerosene fire, his preemption motion dies on federal indictment. I remember hearing quiet talk of Annapolis and Charleston a hundred and thirty years ago; I never guessed Baltimore held all seven behind one lock.\n\n"
                "ELEANOR MARSH\n"
                "That lock survived three centuries of politics strictly because nobody saw the whole board at once, Henrik. Be at Investigator Galloway's Blue Ridge field office at nine-ten sharp tomorrow morning. Julian has your charred shipping stubs under gas chromatography overnight, Dr. Hargrave. Give me one clean felony line into Dominion Clearinghouse's front door before Thursday, and I will hold all six coastal houses behind Bramwell Crossing."
            )
        },
        "player_handoff": {
            "active_dilemma": "Eleanor Marsh just laid Baltimore's confidential seven-sanctuary map across Damian's oak table, confirming she knows what Damian and Henrik are and revealing six coastal watershed communities collapse if Bramwell falls inside Fletcher's 96-hour preemption stay.",
            "prompt": "Fast-forward fifteen hours and twenty minutes to 9:10 AM Monday morning inside Martin Galloway's cramped rural Blue Ridge field office as Julian Brooks finishes gas-chromatography ash analysis on Vivienne's fire-singed Alderbrook stubs and Acting Sheriff Harlan calls in with a live county-line sighting: who lit the Alderbrook fire for Grant Whitaker?",
        },
    }

    # =========================================================================
    # BEAT 91: The Burnt Ledger Trail (Monday, Nov 30, 2026 | 9:10 AM)
    # =========================================================================
    move_91 = (
        "Fifteen hours and twenty minutes later at nine-ten Monday morning inside Martin "
        "Galloway's cramped rural Blue Ridge field office ten minutes outside Bramwell "
        "Crossing, I lean calmly beside the frosted window next to Clara and Vivienne "
        "while Julian Brooks pulls two crisp gas-chromatography printouts off his portable "
        "analyzer across Galloway's scarred metal desk. Watching Brooks slide a blown-up "
        "infrared scan of a scorched maritime-insurance courier slip straight under "
        "Galloway's magnifier right as Acting Sheriff Cole Harlan's county radio crackles "
        "loud on the desk, I listen closely for the exact human fixer linking Grant "
        "Whitaker's bank to Goochland's kerosene fire."
    )
    beat_91 = {
        "turn_metadata": {
            "beat_id": 91,
            "scene_title": "The Burnt Ledger Trail",
            "location_id": "loc_galloway_blue_ridge_office",
            "in_world_timestamp": "2026-11-30T09:10:00Z",
            "in_world_day_label": "Monday, Nov 30, 2026 | 9:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 20 minutes",
            "calendar_check": "Advances monotonically +15h 20m from Sunday 2026-11-29T17:50:00Z to Monday 2026-11-30T09:10:00Z; grounded inside Martin Galloway's punitive rural Blue Ridge field office (honoring Season 1's permanent exile cost!).",
            "why_cut_here": "Pays off Julian Brooks's voluntary return as an honest conservation scientist, honors Galloway's permanent Season 1 rural exile setting visibly, unmasks Grant Whitaker's Goochland arson-and-ledger courier **Dean Carver (50)** through grounded chemistry and courier forensics, and triggers Acting Sheriff Harlan's live county-line sighting sending them toward Old Mill Creek Bridge!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Galloway and Brooks want hard physical chemistry linking Alderbrook's kerosene fire and Tidewater Reserve's shipping stubs to a living witness; Harlan wants to intercept Dean Carver legally before Carver crosses out of Bramwell County carrying Dominion's raw courier pouch.",
                    "what_if_they_fail": "If Dean Carver slips past the county line to hand off Tidewater Reserve's raw clearing pouch to Hannah Greer's courier, the criminal smoking gun vanishes before Fletcher's 96-hour stay expires.",
                    "why_now": "9:10 AM Monday: 76 hours left on the federal stay, and Harlan's deputy just spotted Carver's gray sedan parked off the old rural service road near Mill Creek!",
                },
                "value_charge_flip": "criminal_trail: anonymous_shell_llc -> named_living_courier_in_county",
                "active_opposition_and_clock": "76h left on `trg_dominion_federal_preemption_stay` + Dean Carver preparing a dusk courier handoff near Old Mill Creek Bridge.",
                "someone_behaves_badly": "Vivienne bristles sharply when Galloway insists on waiting for Goochland's magistrate signature before executing a felony arrest stop on Carver, accusing state bureaucracy of moving slower than Richmond arsonists before Galloway shuts her down cleanly on courtroom admissibility.",
            },
            "core_problem": "Julian Brooks's chemistry just named Grant Whitaker's off-book arson fixer Dean Carver—and Carver is physically inside Bramwell County right now carrying raw paper receipts—yet one illegal shortcut spoils federal admissibility forever.",
            "pressure_and_dilemma": "Catching Carver illegally or compelling him destroys the exact criminal evidence needed to sink `trg_dominion_federal_preemption_stay`; catching him cleanly requires strict lawful procedure plus sharp human psychology.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara remains unshielded by choice beside Damian in Galloway's field office.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion planned; Damian prepares to assist Harlan and Clara strictly through lawful observation and psychological leverage.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "County Clause Four remains absolute as Carver prepares a dusk handoff inside Bramwell County.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "FIRING: Brooks matches the trace industrial marine-kerosene solvent on Vivienne's charred Nov 3 stubs straight to marine-insurance fixer Dean Carver's Tidewater Reserve voucher.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Statewide zero-compulsion rule strictly active as they prepare to intercept unshielded Dean Carver.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Brooks confirms his voluntary forensic work keeps Baltimore's chain of custody spotless.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Alive during the 96-hour stay; Brooks's clean lab work directly vindicates Damian's Beat 74 restraint.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "7 days 14 hours remaining until midnight December 7.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "FIRING: Dean Carver's courier pouch represents the exact uncompelled RICO/arson predicate required to collapse Whitaker's federal stay before Thursday.",
                },
            ],
            "who_knows_what": {
                "npc_julian_brooks": {
                    "knows": [
                        "Gas chromatography isolated a rare Tidewater marine-grade kerosene accelerant blend (additive tag M-19) on Vivienne's charred stubs, while infrared reflectance uncovered a scorched courier carbon signature reading 'D. Carver - Tidewater Reserve Partners'",
                        "Dean Carver is a Richmond marine-insurance adjuster who bought forty gallons of M-19 solvent two days before Alderbrook burned",
                    ],
                    "falsely_believes": [
                        "Paul Hendricks is sitting quietly in Baltimore federal custody accepting his termination"
                    ],
                    "hides": [
                        "Genuine quiet pride working beside Martin Galloway as an uncompromised forensic scientist"
                    ],
                    "must_not_know": [
                        "That Hannah Greer is already coaching Paul Hendricks in Baltimore to smear Brooks's Thanksgiving assay tomorrow"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Dean Carver's gray sedan was just spotted by Harlan's deputy on the logging spur two miles above Old Mill Creek Bridge waiting for a dusk Richmond handoff",
                        "Goochland's magistrate is signing the felony arson pickup warrant by 3:30 PM, and Isabel just ran Carver's Tidewater Reserve license tie on the Chronicle's midday wire",
                    ],
                    "falsely_believes": [
                        "Carver's locked courier pouch only holds Paul Hendricks's $15,000 wire authorization and arson receipts"
                    ],
                    "hides": [
                        "Tight, grim relief knowing his rural exile office just became the command center bringing down a Richmond clearinghouse chair"
                    ],
                    "must_not_know": [
                        "That Carver's pouch also holds Edmund Hargrave's notarized 2019 $4.2M collateral waiver"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "A gray Richmond sedan registered to Dean Carver is parked off the old creek spur above Mill Creek Bridge",
                        "He is coordinating lawful road-block coverage on Channel One the instant Goochland's felony warrant clears",
                    ],
                    "falsely_believes": [
                        "Carver is merely a nervous Richmond arson courier"
                    ],
                    "hides": [
                        "Steady pride running a clean mountain county department with zero shortcuts"
                    ],
                    "must_not_know": [
                        "Supernatural history behind the Halvorsens"
                    ],
                },
            },
            "cause_and_effect": "Beat 90 (Marsh identified this morning's chromatography as the key to breaking Fletcher's 96-hour stay) -> Because Julian Brooks isolates the M-19 marine-kerosene solvent and 'D. Carver' carbon signature just as Harlan spots Dean Carver waiting near Old Mill Creek Bridge -> Galloway locks a lawful felony warrant for dusk while Damian, Clara, and Harlan move to intercept Carver cleanly at the bridge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_brooks",
                    "obvious_cliche_reaction": "Shout 'Eureka!' like a TV crime-lab montage.",
                    "original_chosen_reaction": "Adjust his spectacles, point calmly at peak 14 on a monochrome gas-chromatograph printout like a Johns Hopkins chemist, and read Dean Carver's scorched carbon voucher aloud with crisp precision.",
                    "new_light_reframe": "Makes forensic detective work feel authentic, earned, and HBO-grade.",
                    "voice_fingerprint_check": "Dry, exact laboratory-chemist diction.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Grab a shotgun and rush out the door without a warrant.",
                    "original_chosen_reaction": "Shut down Vivienne's impatience coldly, insisting on Goochland's stamped felony warrant and Harlan's Channel One dashcam so Hannah Greer cannot suppress a single sheet in federal court.",
                    "new_light_reframe": "Honors Galloway's incorruptible statutory backbone.",
                    "voice_fingerprint_check": "Clipped, bone-dry Virginia investigator grit.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp strategic focus recognizing Old Mill Creek Bridge as familiar Season 1 ground — and already calculating how to flip a frightened, unshielded fixer without touching compulsion.",
                    "whole_life_pressure": "If Carver burns that courier pouch before Harlan's warrant lands, Whitaker wins Thursday's federal hearing.",
                    "sensory_perceptions": {
                        "sight": "Cramped cinderblock walls of Galloway's rural exile office, Brooks's sleek aluminum analyzer humming beside rusted state filing cabinets, and the crisp infrared scan reading 'D. CARVER'.",
                        "hearing": "Acting Sheriff Harlan's crisp voice crackling through Galloway's desktop radio.",
                        "touch_and_kinesthetics": "Cold painted windowsill resting against his forearm.",
                        "smell": "Stale office coffee, kerosene lab reagent, and damp winter pine.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": [
                        "Old Mill Creek Bridge in Season 1 Beat 23 when Arthur Penn's ledger imploded under lantern light."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, razor-sharp anticipation",
                        "hidden_underlying_emotion": "Quiet determination to prove once more that uncompelled psychology beats mind-control shortcuts cleanly",
                    },
                    "needs": ["Get Paul Hendricks's federal booking sheet from Galloway to use as clean human leverage when they corner Carver at the bridge"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Deep restored scientific confidence driving crisp, spotless work.",
                    "whole_life_pressure": "Slept three hours on a motel pillow after flying down from Baltimore.",
                    "sensory_perceptions": {
                        "sight": "Clear chromatographic spike at retention time 14.2 matching marine-grade M-19 kerosene additive.",
                        "hearing": "Vivienne letting out a tight, sharp breath over the name Dean Carver.",
                        "touch_and_kinesthetics": "Warm thermal printout curling lightly between his fingers.",
                        "smell": "Lab solvent and hot radiator dust.",
                        "taste": "Lukewarm espresso.",
                    },
                    "triggered_memories": ["Standing in front of Magistrate Fletcher on Thanksgiving realizing honest science still wins."],
                    "emotions": {
                        "surface_emotion": "Calm, understated scholarly pride",
                        "hidden_underlying_emotion": "Quiet relief paying back Damian and Clara for trusting his integrity in Goochland",
                    },
                    "needs": ["Seal the forensic report under dual chain of custody so Galloway's warrant holds in federal court"],
                    "intentions": "Present the M-19 solvent match and Dean Carver's carbon signature clearly to the room.",
                    "internal_monologue": "Retention peak fourteen point two, marine-grade M-19 kerosene, and infrared reflectance pulls D. Carver clean off the charred carbon layer. Good luck explaining that in federal court, Grant Whitaker.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Dogged prosecutorial rigor refusing to let anybody rush a felony stop before the warrant ink dries.",
                    "whole_life_pressure": "His rural exile office radiator bangs loudly every five minutes while his Richmond boss keeps texting for a status report.",
                    "sensory_perceptions": {
                        "sight": "Brooks's clean printout beside Goochland's pending e-warrant screen and Harlan's blinking radio LED.",
                        "hearing": "Vivienne demanding immediate action before Carver drives off.",
                        "touch_and_kinesthetics": "Heavy black plastic radio handset tight in his grip.",
                        "smell": "Radiator dust and burnt coffee.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Watching Catherine Caldwell's defense fail in Season 1 strictly because his warrant chain stayed spotless."],
                    "emotions": {
                        "surface_emotion": "Unbendable statutory calm",
                        "hidden_underlying_emotion": "Cold hunting focus realizing Carver is sitting right inside Bramwell County with Whitaker's paper receipts",
                    },
                    "needs": ["Hold Vivienne back until Goochland's warrant stamps and coordinate Harlan's lawful bridge stop"],
                    "intentions": "Shut down impatience cleanly, verify Carver's Tidewater Reserve employment, and coordinate a clean dusk intercept at Old Mill Creek Bridge.",
                    "internal_monologue": "Wait for the magistrate stamp, keep every dashcam rolling, and do not give Hannah Greer a single fourth-amendment technicality to hide behind.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Raw anger hearing the name of the exact marine-insurance adjuster who torched her 1859 eastern glasshouse.",
                    "whole_life_pressure": "Her Goochland contractor just texted that half the east cypress frame is a total loss.",
                    "sensory_perceptions": {
                        "sight": "The scorched letters 'D. CARVER' glowing bright green on Brooks's infrared screen.",
                        "hearing": "Galloway calmly insisting on waiting for Goochland's warrant stamp.",
                        "touch_and_kinesthetics": "Gloved fingers gripping the back of Galloway's metal chair.",
                        "smell": "Lab reagent and damp wool.",
                        "taste": "Sharp bitterness.",
                    },
                    "triggered_memories": ["Stepping out of her sedan Thursday night watching orange flames chew through glass panes her great-great-grandfather laid."],
                    "emotions": {
                        "surface_emotion": "Clipped, impatient fury",
                        "hidden_underlying_emotion": "Grudging recognition that Galloway's patience is the only way Whitaker actually goes to prison",
                    },
                    "needs": ["See Dean Carver's pouch seized lawfully before Hannah Greer's courier reaches him"],
                    "intentions": "Challenge Galloway's delay sharply, then concede cleanly when he lays down the federal admissibility rule.",
                    "internal_monologue": "Dean Carver, marine-insurance adjuster, forty gallons of M-19 solvent. Breathe, Vivienne; if we jump the warrant, Hannah Greer walks him out of court smiling before sunrise.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. GALLOWAY'S BLUE RIDGE FIELD OFFICE - MORNING\n\n"
                "An old cast-iron radiator clanks beside rusted filing cabinets. JULIAN BROOKS slides two monochrome gas-chromatography charts and an infrared voucher scan across INVESTIGATOR GALLOWAY's scarred metal desk as Damian, CLARA, and VIVIENNE HARGRAVE lean in close.\n\n"
                "JULIAN BROOKS\n"
                "Gas chromatography isolated a rare marine-grade kerosene solvent tag, M-nineteen, baked directly into Dr. Hargrave's charred shipping stubs, matching the Goochland fire marshal's glasshouse swabs to four decimal places. Better still, infrared reflectance lifted an unburned carbon voucher signature off the bottom stub: D. Carver, Tidewater Reserve Partners. State fuel logs show Richmond marine-insurance fixer Dean Carver bought forty gallons of M-nineteen solvent forty-eight hours before Alderbrook burned. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    75,
                    {
                        "location": "galloway_blue_ridge_office",
                        "knowledge_gained": "brooks_chromatography_pins_m19_arson_and_tidewater_voucher_to_dean_carver",
                    },
                    "Julian Brooks's chromatography and infrared scan identify Richmond fixer Dean Carver as the buyer of Alderbrook's M-19 arson solvent",
                )
                + "\n\n"
                "Galloway's desktop county radio crackles sharp.\n\n"
                "ACTING SHERIFF HARLAN (V.O.)\n"
                "Martin, my morning deputy just logged a gray Richmond sedan registered to Dean Carver parked quiet off the gravel spur two miles above Old Mill Creek Bridge. He is not moving, looks like he is waiting on a dusk courier swap before crossing back east. Isabel's midday wire just hit phones naming Tidewater Reserve, so he is going to bolt soon.\n\n"
                "VIVIENNE HARGRAVE\n"
                "He is sitting two miles from Mill Creek holding the arson trail in his trunk! What are we standing around a clanking radiator for, Investigator? Take your cruiser up that spur right now!\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Sit tight, Doctor, and hear federal criminal procedure once. If we rush a gray sedan on a county road before Goochland's magistrate stamps my felony arson pickup warrant at three-thirty, Hannah Greer suppresses everything inside Carver's trunk by breakfast and Grant Whitaker laughs us out of federal court. Cole holds the far bridge lane legally, I lock Goochland's warrant stamp plus Paul Hendricks's federal booking sheet, and at four-fifteen dusk we hem Dean Carver in cleanly on Channel One with zero shortcuts.\n\n"
                "CLARA\n"
                "And bring Hendricks's terminated clearing notice with us, Martin. If Carver realizes Grant Whitaker already closed his escrow account and threw Paul Hendricks to federal prosecutors on Thanksgiving, he will not burn that courier pouch; he will hand it over just to stay out of a forty-year arson cell."
            )
        },
        "player_handoff": {
            "active_dilemma": "Julian Brooks just pinned Alderbrook's M-19 kerosene arson directly to Richmond fixer Dean Carver, who is waiting on a dusk courier swap near Old Mill Creek Bridge carrying Dominion Clearinghouse's raw Tidewater pouch — and any illegal shortcut or supernatural compulsion will spoil federal admissibility and fire Clause Six.",
            "prompt": "Fast-forward seven hours and fifteen minutes to 4:25 PM Monday dusk on the frosted west approach of Old Mill Creek Bridge as Dean Carver's gray sedan slides to a stop between Acting Sheriff Harlan's lawful roadblock and your calm open stance beside Clara: Carver is 100% unshielded and reaching for a lighter beside the Tidewater pouch—flip him strictly on free will without a hint of compulsion.",
        },
    }

    # =========================================================================
    # BEAT 92: No Shortcuts at the Bridge (Monday, Nov 30, 2026 | 4:25 PM)
    # =========================================================================
    move_92 = (
        "Seven hours and fifteen minutes later at four-twenty-five Monday dusk on the frosted "
        "west approach of Old Mill Creek Bridge where Arthur Penn fell a month ago, Acting "
        "Sheriff Cole Harlan's blue cruiser lights seal the far timber span legally under "
        "Goochland's stamped felony warrant while Martin Galloway advances behind dashcam "
        "range. Stepping calmly out beside Clara into Dean Carver's headlights as the "
        "cornered, completely unshielded fifty-year-old fixer stumbles out of his gray "
        "sedan clutching a locked leather Tidewater courier pouch and a silver lighter, I "
        "keep my gaze dropped cleanly off his eyes with zero compulsion, slide Paul "
        "Hendricks's federal indictment printout and Tidewater's closed escrow notice onto "
        "his hood, and tell him evenly that Grant Whitaker already threw Hendricks to "
        "federal prison and cut Carver's wire loose two hours ago."
    )
    beat_92 = {
        "turn_metadata": {
            "beat_id": 92,
            "scene_title": "No Shortcuts at the Bridge",
            "location_id": "loc_old_mill_creek_bridge",
            "in_world_timestamp": "2026-11-30T16:25:00Z",
            "in_world_day_label": "Monday, Nov 30, 2026 | 4:25 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 15 minutes",
            "calendar_check": "Advances monotonically +7h 15m from Monday 2026-11-30T09:10:00Z to Monday 2026-11-30T16:25:00Z; grounded on Old Mill Creek Bridge (echoing Season 1 Beat 23!).",
            "why_cut_here": "Delivers Chunk 08's central moral and rule crucible: facing an unshielded man holding a lighter inches from Whitaker's smoking-gun ledger pouch, Damian refuses a three-second compulsion completely (honoring `trg_chesapeake_charter_audit`, `trg_hearth_threshold_covenant`, Clause Six, and federal evidentiary admissibility under `trg_dominion_federal_preemption_stay`), using pure adult psychological leverage to flip **Dean Carver (50)** voluntarily onto Harlan's Channel One dashcam!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian, Clara, and Galloway want Dean Carver to drop the lighter and surrender Dominion's locked Tidewater courier pouch voluntarily on dashcam without a shred of coercion; Carver wants to torch the receipts before Goochland's felony warrant locks him away.",
                    "what_if_they_fail": "If Carver lights the pouch, Whitaker's criminal wire burns to ash and Dominion wins Thursday's federal receivership; if Damian compels him, Clause Six fires instantaneously and federal court suppresses the pouch.",
                    "why_now": "4:25 PM Monday dusk: Carver's thumb is on the flint wheel two inches from the leather zipper.",
                },
                "value_charge_flip": "criminal_evidence: seconds_from_ash -> voluntarily_surrendered_on_dashcam",
                "active_opposition_and_clock": "Live lighter flame vs. 68h remaining on `trg_dominion_federal_preemption_stay` + strict statewide zero-compulsion invariants.",
                "someone_behaves_badly": "Dean Carver spits bitterly at Martin Galloway's badge, swearing he will burn every page right on the bridge deck before letting a small-town sheriff make him the fall guy—until Damian's closed-escrow printout punctures his loyalty to Grant Whitaker.",
            },
            "core_problem": "Three seconds of eye contact would make an unshielded fixer drop the lighter instantly—and destroy every single lawful victory Damian, Clara, and Galloway spent two seasons building.",
            "pressure_and_dilemma": "Win Dean Carver's rational self-preservation cleanly before his thumb strikes steel, proving again that uncoerced human agency outplays supernatural shortcuts.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded beside Damian on the bridge approach; Dean Carver wears ZERO vervain, creating a live temptation test.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "FIRING CLEANLY: Damian deliberately keeps his eyes off Carver's face in front of Clara, honoring zero compulsion inside Bramwell Crossing.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clause Four ('No Forced Mind Within the County Seal') strictly upheld on Old Mill Creek Bridge.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Carver's surrender delivers the physical Tidewater Reserve paper receipts directly into Galloway's evidence bag.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Statewide zero-compulsion invariant passed under live pressure.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Zero Halvorsen compulsion preserves Marsh's Dec 7 standing cleanly.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Alive during Fletcher's stay.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "7 days 7 hours remaining until midnight December 7.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "FIRING: Because Carver surrenders the Tidewater pouch 100% uncompelled on Channel One dashcam, every document inside enters federal court fully admissible!",
                },
            ],
            "who_knows_what": {
                "npc_dean_carver": {
                    "knows": [
                        "Acting Sheriff Harlan sealed the bridge legally under a stamped Goochland felony arson warrant, and his dashcam is recording every second",
                        "Grant Whitaker's office already closed Tidewater Reserve's secondary retainer escrow two hours ago—meaning if Carver torches this pouch, he goes to prison for forty years alone with zero witness leverage left to trade",
                        "The locked leather pouch holds Grant Whitaker's $15,000 Hendricks wire memo AND a sealed 2019 notarized paper Hannah Greer told him never to open",
                    ],
                    "falsely_believes": [
                        "Handing over the pouch cleanly buys him a standard federal cooperation deal without realizing how explosive the 2019 Hargrave paper inside really is"
                    ],
                    "hides": [
                        "Sick, cold panic realizing Grant Whitaker cut him loose the minute Isabel's midday Chronicle wire went live"
                    ],
                    "must_not_know": [
                        "Anything supernatural about Damian Halvorsen"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "Dean Carver voluntarily clicked his lighter shut, laid the locked Tidewater leather pouch cleanly onto the sedan hood, and placed both hands behind his head on Channel One dashcam",
                        "Every second of chain of custody is bulletproof for federal prosecutors",
                    ],
                    "falsely_believes": [
                        "This pouch is the final nail closing Grant Whitaker's coffin before Wednesday"
                    ],
                    "hides": [
                        "Deep quiet satisfaction running a spotless county stop on the exact bridge where Sheriff Martha's era ended"
                    ],
                    "must_not_know": [
                        "That the pouch also hides a devastating 2019 collateral bomb aimed straight at Vivienne Hargrave"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Damian just stared down an unshielded arsonist with a lighter two inches from their survival and kept his gaze cleanly on the hood until human logic won",
                        "Galloway is transporting the sealed Tidewater pouch straight to the Courthouse annex lab for dual-custody opening tonight",
                    ],
                    "falsely_believes": [
                        "The locked pouch holds only Whitaker's $15,000 wire and arson trail"
                    ],
                    "hides": [
                        "Warm, fierce pride watching Damian choose hard-won human craft on Old Mill Creek Bridge"
                    ],
                    "must_not_know": [
                        "Edmund Hargrave's 2019 $4.2M Dominion collateral waiver sitting inside the zipper pocket"
                    ],
                },
            },
            "cause_and_effect": "Beat 91 (Brooks identified Dean Carver and Harlan spotted his gray sedan above Mill Creek Bridge) -> Because Damian refuses compulsion completely and proves to unshielded Carver that Grant Whitaker already closed his escrow account like Paul Hendricks -> Carver clicks his lighter shut voluntarily and surrenders the locked Tidewater pouch directly to Harlan and Galloway on Channel One.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dean_carver",
                    "obvious_cliche_reaction": "Pull a gun and start a wild shootout on the bridge.",
                    "original_chosen_reaction": "Behave like a pragmatic, cornered fifty-year-old insurance fixer: sneer at Galloway first, then do brutally fast prison-sentence math the instant he sees Tidewater Reserve's closed retainer notice on his hood, clicking his lighter shut to save his own skin.",
                    "new_light_reframe": "Grounded, realistic HBO white-collar fixer psychology rather than action-movie fluff.",
                    "voice_fingerprint_check": "Raspy, street-smart Richmond adjuster pragmatism.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "obvious_cliche_reaction": "Tackle Carver dramatically onto the gravel.",
                    "original_chosen_reaction": "Read Goochland's felony arson warrant number steadily over his cruiser speaker, bag the untouched leather pouch cleanly in view of the dashcam, and log the exact 4:25 PM transfer onto Channel One.",
                    "new_light_reframe": "Reinforces Bramwell County's earned Season 1 civic dignity.",
                    "voice_fingerprint_check": "Measured, calm mountain-sheriff steadiness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old reflexive ease at staring straight into an unshielded mortal's pupils effortlessly held in check — his eyes stay calmly on the frosted car hood.",
                    "whole_life_pressure": "One spark ruins four days of work; one second of compulsion ruins two seasons.",
                    "sensory_perceptions": {
                        "sight": "Blue cruiser beacons pulsing across frost-whitened bridge timbers, Carver's thumb poised on a silver flint lighter beside a locked black leather pouch, and the closed Tidewater escrow sheet fluttering beneath headlights.",
                        "hearing": "Harlan's calm voice reading Goochland's warrant number over the speaker and cold creek water rushing beneath the bridge.",
                        "touch_and_kinesthetics": "Freezing bridge wind biting his ungloved fingertips resting calmly at his coat hem.",
                        "smell": "Car exhaust, lighter fluid, cold pine, and creek frost.",
                        "taste": "Sharp winter air.",
                    },
                    "triggered_memories": [
                        "Old Mill Creek Bridge in Season 1 Beat 23 — how far he has come from playing clever traps on Arthur Penn."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, unhurried dry poise",
                        "hidden_underlying_emotion": "Clean quiet victory hearing the silver lighter click shut without a single supernatural shortcut",
                    },
                    "needs": ["Watch Harlan bag the Tidewater pouch spotless on dashcam and head straight to the Courthouse annex lab"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_dean_carver",
                    "entity_type": "human",
                    "unconscious_effects": "Self-preserving fixer instinct overriding stubborn pride the exact second he sees Dominion Clearinghouse's 2:10 PM wire-cutoff stamp.",
                    "whole_life_pressure": "His ex-wife still expects college tuition for his daughter in January; he cannot eat forty years in state prison for Grant Whitaker.",
                    "sensory_perceptions": {
                        "sight": "Official bank-closure notice dated 2:10 PM today sliding right beneath Paul Hendricks's federal booking photo on his sedan hood.",
                        "hearing": "Acting Sheriff Harlan reading Goochland's M-19 solvent arson warrant cleanly over the cruiser speaker.",
                        "touch_and_kinesthetics": "Cold brushed steel lighter slick beneath his damp thumb.",
                        "smell": "Engine heat, winter pine, and stale tobacco.",
                        "taste": "Bitter acid.",
                    },
                    "triggered_memories": ["Paul Hendricks swearing Monday night that Grant Whitaker always takes care of his contractors."],
                    "emotions": {
                        "surface_emotion": "Bitter, snarling bravado collapsing into cold calculation",
                        "hidden_underlying_emotion": "Raw fury at Grant Whitaker for locking his retainer account two hours ago",
                    },
                    "needs": ["Stay out of a forty-year prison cell by trading Whitaker's raw courier pouch for first-mover federal witness credit right now"],
                    "intentions": "Click the lighter shut, hand the locked pouch directly to Galloway on dashcam, and ask for a federal prosecutor immediately.",
                    "internal_monologue": "Whitaker closed my Tidewater retainer at two-ten today, the exact minute that newspaper wire hit Richmond. If I burn this pouch, I do forty years alone for M-nineteen kerosene while Grant drinks scotch. Screw him. Take the bag, Investigator.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Luminous steady pride watching Damian win the exact crucible Beat 50 failed — clean, uncompelled, and completely in daylight.",
                    "whole_life_pressure": "Cold dusk wind slicing straight through her wool coat beside the creek rail.",
                    "sensory_perceptions": {
                        "sight": "Damian's gaze never once lifting toward Carver's pupils, staying coolly on the frosted car hood until the lighter snaps shut.",
                        "hearing": "The sharp metallic click of Carver's lighter closing and Harlan's steady boots crunching gravel.",
                        "touch_and_kinesthetics": "Cold wind stinging her cheeks.",
                        "smell": "Exhaust, winter pine, and crisp snow on the ridge.",
                        "taste": "Cold mountain air.",
                    },
                    "triggered_memories": ["Goochland Ferry Inn in Beat 74 when Damian dropped his eyes off Julian Brooks."],
                    "emotions": {
                        "surface_emotion": "Calm, razor-sharp focus",
                        "hidden_underlying_emotion": "Deep quiet warmth seeing Damian's transformation hold solid under live fire",
                    },
                    "needs": ["Keep Galloway's evidence chain airtight and open the Tidewater pouch under Brooks's forensic camera tonight"],
                    "intentions": "Confirm Carver's voluntary witness offer calmly beside Galloway and steer straight for the Courthouse annex.",
                    "internal_monologue": "Zero eye contact, zero shortcuts, and Carver just clicked his lighter shut on Channel One dashcam. Wait until Eleanor Marsh sees what honest leverage just pulled off Old Mill Creek Bridge.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp procedural command keeping every movement squarely inside his cruiser's dashcam frame.",
                    "whole_life_pressure": "Filing clean arrest booking paperwork before dinner so his night deputy stays covered.",
                    "sensory_perceptions": {
                        "sight": "Dean Carver laying the silver lighter and locked black leather pouch carefully on the gray hood and lacing his fingers behind his head.",
                        "hearing": "Carver demanding Galloway put him straight on the phone with a Richmond federal prosecutor.",
                        "touch_and_kinesthetics": "Cool steel handcuffs unclipping smoothly off his belt.",
                        "smell": "Cold creek mist and winter pine.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Logging Sheriff Martha's unlawful arrest order on Channel One at this very bridge a month ago."],
                    "emotions": {
                        "surface_emotion": "Measured, calm county authority",
                        "hidden_underlying_emotion": "Quiet satisfaction sealing a textbook felony arrest cleanly",
                    },
                    "needs": ["Log the locked pouch into evidence cleanly on Channel One and transport Carver for sworn proffer"],
                    "intentions": "Secure Carver lawfully, seal the pouch on camera, and clear Galloway for the Courthouse annex lab.",
                    "internal_monologue": "Textbook stop on Channel One, zero force, and one locked Tidewater pouch heading straight into evidence. Not a bad Monday afternoon on Old Mill Creek Bridge.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. OLD MILL CREEK BRIDGE - DUSK\n\n"
                "Blue cruiser beacons sweep frosted bridge timber as ACTING SHERIFF HARLAN seals the far lane. Unshielded DEAN CARVER clutches a locked black leather Tidewater pouch and a silver lighter beside his hood, staring at Paul Hendricks's booking sheet and a 2:10 PM closed-escrow notice while Damian keeps his eyes off Carver beside CLARA and INVESTIGATOR GALLOWAY. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_dean_carver",
                    75,
                    {
                        "location": "old_mill_creek_bridge",
                        "age": 50,
                        "role": "tidewater_reserve_arson_fixer_and_courier",
                        "vervain_protected": False,
                        "emotional": "cornered_defiance -> bitter_self_preserving_surrender",
                    },
                    "Cornered Richmond fixer Dean Carver sees Grant Whitaker already closed his Tidewater retainer account and chooses uncompelled surrender",
                )
                + "\n\n"
                "DEAN CARVER\n"
                "Do not take another step, Investigator, I will drop this flint right onto that zipper before your mountain sheriff crosses the timber! Wait. Let me see that bank stamp again. Two-ten this afternoon? Grant Whitaker froze my Tidewater Reserve retainer two hours ago, the exact minute that local paper's wire hit Richmond, right after swearing he had Paul Hendricks's bail covered?\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Goochland Felony Arson Warrant nine-eight-four, Mr. Carver. M-nineteen marine kerosene matched straight to your fuel receipt. Burn that leather pouch right now and you serve forty years in Virginia state prison alone while Grant Whitaker pours scotch in Richmond. Click that lighter shut on Acting Sheriff Harlan's dashcam, hand over the pouch untouched, and you get first-mover federal witness credit before sunset.\n\n"
                "Carver stares three sharp seconds at the closed bank notice, snaps his silver lighter shut cleanly, and sets both the lighter and the locked black leather pouch flat on his hood.\n\n"
                "DEAN CARVER\n"
                "Screw Grant Whitaker and screw Hannah Greer's fancy silk coats. Take the whole damned bag untouched on your camera, Sheriff, and call an Assistant U.S. Attorney right now. Whitaker's fifteen-thousand-dollar wire approval for Paul Hendricks is sitting inside pocket one, and whatever sealed twenty-nineteen paper Greer told me never to peek at is sitting in pocket two.\n\n"
                "ACTING SHERIFF HARLAN steps briskly into dashcam light, bagging the locked pouch in clear plastic and cuffing Carver smoothly. "
                + sc(
                    "W",
                    "object",
                    "obj_tidewater_courier_pouch",
                    100,
                    {
                        "ownership_possession": "npc_investigator_galloway_state_evidence",
                        "spatial_location": "old_mill_creek_bridge_evidence_bag",
                        "physical_condition": "voluntarily_surrendered_uncompelled_locked_leather_pouch",
                    },
                    "Dean Carver voluntarily surrenders Dominion Clearinghouse's locked Tidewater courier pouch on Channel One dashcam with zero compulsion",
                )
                + "\n\n"
                "ACTING SHERIFF HARLAN\n"
                "Channel One logged at four-twenty-five sharp: suspect Dean Carver surrendered sealed leather courier pouch voluntarily with zero force under Goochland Warrant nine-eight-four.\n\n"
                "CLARA\n"
                "Clean as daylight, Damian, without a single lifted glance or broken statute. Now let us drive straight to the Courthouse annex lab before Hannah Greer finds out her courier never made the county line, and see what sealed twenty-nineteen paper she was so desperate to hide."
            )
        },
        "player_handoff": {
            "active_dilemma": "Damian passed Old Mill Creek Bridge's zero-compulsion crucible cleanly, flipping unshielded Dean Carver purely on free will to surrender Dominion Clearinghouse's locked Tidewater courier pouch on Channel One — containing both Whitaker's $15,000 Hendricks wire memo AND a mysterious sealed 2019 document Hannah Greer warned Carver never to open.",
            "prompt": "Fast-forward four hours and fifty minutes to 9:15 PM Monday night inside Bramwell Courthouse annex lab as Galloway, Julian Brooks, Clara, Isabel, and Vivienne unseal pocket one and pocket two of Dean Carver's Tidewater pouch under dual custody: what devastating hidden bomb waits inside pocket two?",
        },
    }

    return [
        (move_89, beat_89),
        (move_90, beat_90),
        (move_91, beat_91),
        (move_92, beat_92),
    ]


def _build_chunk_8_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 93-96 (The Tidewater Pouch, Shattered Glass & Hidden Debt, Midpoint Reversal Strike, Six Days to Midnight Cliffhanger)."""

    # =========================================================================
    # BEAT 93: The Tidewater Pouch (Monday, Nov 30, 2026 | 9:15 PM)
    # =========================================================================
    move_93 = (
        "Four hours and fifty minutes later at nine-fifteen Monday night inside Bramwell "
        "Courthouse's fluorescent annex lab, I stand quietly beside Clara and Henrik along "
        "the stainless counter while Martin Galloway, Acting Sheriff Harlan, Julian Brooks, "
        "Isabel, and Dr. Vivienne Hargrave unseal Dean Carver's voluntarily surrendered "
        "black leather Tidewater pouch under overhead evidence cameras. Watching Galloway "
        "pull a signed fifteen-thousand-dollar clearing memo out of pocket one right before "
        "Brooks slides a heavy notarized twenty-nineteen Dominion Clearinghouse folder out "
        "of pocket two, I go completely still as Vivienne recognizes her late father "
        "Edmund Hargrave's signature across the front page."
    )
    beat_93 = {
        "turn_metadata": {
            "beat_id": 93,
            "scene_title": "The Tidewater Pouch",
            "location_id": "loc_courthouse_annex_lab",
            "in_world_timestamp": "2026-11-30T21:15:00Z",
            "in_world_day_label": "Monday, Nov 30, 2026 | 9:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 50 minutes",
            "calendar_check": "Advances monotonically +4h 50m from Monday 2026-11-30T16:25:00Z to Monday 2026-11-30T21:15:00Z; grounded inside Bramwell Courthouse annex lab.",
            "why_cut_here": "Pays off the bridge victory with a brutal 'yes, but at a steep cost' twist: pocket one hands Galloway real wire-fraud proof (needing 48h federal authentication of Whitaker's executive initials), while pocket two detonates Edmund Hargrave's secret October 14, 2019 $4.2M Dominion Clearinghouse Collateral & Fourth-Seal Custody Waiver — explaining Vivienne's missing ledger pages and arming Whitaker's devastating midpoint strike!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Galloway wants an instant smoking-gun indictment against Grant Whitaker out of Carver's pouch; Vivienne wants to understand what her late father signed in October 2019 before Dominion uses it to seize Alderbrook Hall and the Fourth Seal.",
                    "what_if_they_fail": "If Edmund Hargrave's defaulted $4.2M note is genuine, Grant Whitaker holds a private commercial foreclosure claim straight over Alderbrook Hall AND physical custody of the Fourth Seal box.",
                    "why_now": "9:15 PM Monday night: Hannah Greer already knows Dean Carver missed his county-line handoff and is rushing to Richmond federal court by dawn.",
                },
                "value_charge_flip": "momentum: triumphant_capture -> devastating_hidden_collateral_bomb",
                "active_opposition_and_clock": "48h federal authentication lag on pocket one's wire memo vs. Grant Whitaker holding the original 2019 defaulted $4.2M Hargrave note ready for Tuesday court.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning Dean Carver's pouch cleanly handed them half a victory and a hidden landmine: Edmund Hargrave secretly mortgaged Alderbrook's 1859 conservatory AND pledged Fourth Seal custody to Grant Whitaker in 2019 to save the estate from bankruptcy.",
            "pressure_and_dilemma": "Galloway's federal indictment takes 48 hours to clear grand jury authentication, yet Whitaker's private collateral foreclosure note is notarized, defaulted, and immediately enforceable tomorrow afternoon.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded beside Damian under the lab lamps; Vivienne remains permanently vervain-steeped.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion used anywhere; every single document pulled from Carver's pouch is 100% admissible under Harlan's camera.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Vault One remains spotless, yet Alderbrook's private collateral default creates a flanking threat to the Fourth Seal.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Pocket one confirms Tidewater Reserve paid both the Nov 3 resin courier and Carver's M-19 kerosene purchase.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "6 days 2 hours left to Dec 7; Brooks certifies pocket two's 2019 notary seal as genuine.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "COLLISION: Edmund Hargrave's 2019 notarized collateral pledge explicitly names physical custody of the Fourth Seal mahogany box as secondary security on default!",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Alive tonight, yet acutely threatened if Whitaker pairs Edmund's default with federal preemption tomorrow.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Even if Dominion forecloses Alderbrook's land, Vivienne's bloodline standing under Evelyn's 1865 compact cannot be exercised by proxy—yet losing her family home puts brutal pressure on her.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "FIRING: Pocket one gives Galloway the criminal wire trail needed to collapse Whitaker's preemption stay—IF federal grand jury authentication finishes before Greer strikes with pocket two's default note!",
                },
            ],
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Her late father Edmund Hargrave secretly signed a notarized October 14, 2019 $4.2M Dominion Clearinghouse agricultural credit line pledging Alderbrook Hall's eastern glasshouse AND custody of the Fourth Seal mahogany box as defaulted collateral",
                        "That explains both the two missing October 2019 ledger pages she found Saturday night and Grant Whitaker's chilling Blue Ridge Inn taunt",
                    ],
                    "falsely_believes": [
                        "Nobody in Halvorsen Manor can possibly understand the humiliation of learning her father traded away seven generations of Hargrave independence behind her back"
                    ],
                    "hides": [
                        "Stinging devastation and fierce wounded pride locked rigid behind her white cotton lab gloves"
                    ],
                    "must_not_know": [
                        "That Grant Whitaker's own grandfather Horace Whitaker signed an 1864 brokerage note against Thomas Hargrave"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Pocket one holds a signed $15,000 clearing authorization initialed 'G.W.' routed through Tidewater Reserve to Paul Hendricks, plus Carver's M-19 receipt — enough to trigger federal indictment once Richmond's handwriting lab authenticates 'G.W.' in 48 hours",
                        "Pocket two holds Edmund Hargrave's genuine 2019 defaulted $4.2M Dominion collateral waiver, giving Hannah Greer an immediate lawful civil foreclosure weapon tomorrow",
                    ],
                    "falsely_believes": [
                        "Eleanor Marsh's Baltimore Registrar seat is completely secure while federal prosecutors verify pocket one"
                    ],
                    "hides": [
                        "Grim realization that Tuesday afternoon is going to hurt before Wednesday's grand jury catches up"
                    ],
                    "must_not_know": [
                        "That Paul Hendricks is preparing a coached perjury affidavit in Baltimore targeting Brooks and Marsh"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Pocket one proves Grant Whitaker's office authorized Hendricks's bribe and Carver's arson money, while pocket two reveals Edmund Hargrave's hidden $4.2M Dominion mortgage",
                        "She is going to dig straight into Virginia's nineteenth-century Richmond Treasury microfiche tonight looking for why Grant Whitaker's family knew about 1864 charters in the first place",
                    ],
                    "falsely_believes": [
                        "Finding an old Whitaker banking link is a long shot, yet worth an all-nighter at the digital state archive"
                    ],
                    "hides": [
                        "Razor-sharp investigative hunch clicking on Whitaker's Saturday slip ('my grandfather taught every chair since 1864')"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind the Halvorsen brothers"
                    ],
                },
            },
            "cause_and_effect": "Beat 92 (Dean Carver surrendered the locked Tidewater pouch voluntarily on Channel One) -> Because unsealing pockets one and two under dual custody yields a 48-hour-delayed 'G.W.' wire memo alongside Edmund Hargrave's devastating 2019 $4.2M defaulted Fourth-Seal collateral waiver -> Vivienne is blindsided by her late father's hidden debt, Isabel launches an overnight Richmond microfiche hunt into Whitaker's 1864 family ledger, and Greer gains a lethal Tuesday court weapon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Weep openly or scream at the sky about her father's betrayal.",
                    "original_chosen_reaction": "Verify her late father's unmistakable fountain-pen loop in dead silence for three crisp seconds, connect it immediately to the two missing October 2019 pages in her tablet scan, and tell Galloway flatly not to pity her before walking out into the cold corridor.",
                    "new_light_reframe": "Makes Vivienne's wounded Tidewater dignity heartbreaking and fiercely human.",
                    "voice_fingerprint_check": "Clipped, icy Cambridge-Tidewater restraint masking raw shock.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Ask whether she should suppress the Hargrave debt story.",
                    "original_chosen_reaction": "Zero in immediately on Clara's recap of Grant Whitaker's Saturday phrase ('my grandfather taught every chair since 1864') and announce she is pulling Richmond's 1864-1865 Treasury clearing microfiche all night to find out how a Whitaker knew Thomas Hargrave.",
                    "new_light_reframe": "Plants the organic forensic seed for Beat 96's killer counter-reveal without a hint of deus ex machina!",
                    "voice_fingerprint_check": "Quick, relentless investigative reporter cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant recognition of a masterstroke trap — Whitaker let them catch pocket one's delayed wire knowing pocket two would shatter Vivienne's footing first.",
                    "whole_life_pressure": "48 hours until federal authentication clears pocket one, and Hannah Greer is probably already filing pocket two's original default note in Richmond.",
                    "sensory_perceptions": {
                        "sight": "Harsh fluorescent tubes shining down on Edmund Hargrave's blue ink signature beside the bold embossed clause '$4,200,000 DEFAULT COLLATERAL — FOURTH SEAL ARCHIVAL CUSTODY'.",
                        "hearing": "The quiet hum of the annex lab hood and Vivienne's heels clicking stiffly against linoleum.",
                        "touch_and_kinesthetics": "Cold stainless steel counter edge under his open palm.",
                        "smell": "Lab alcohol, old leather, and cold wet wool.",
                        "taste": "Bitter winter air.",
                    },
                    "triggered_memories": [
                        "Grant Whitaker's polite smile Saturday afternoon saying 'your late father showed far greater capital prudence in twenty-nineteen'."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, sober alertness",
                        "hidden_underlying_emotion": "Sharp protective sympathy watching Vivienne absorb a devastating betrayal from her own dead father in front of six people",
                    },
                    "needs": ["Let Vivienne breathe tonight and prepare for a brutal Tuesday morning conversation before Greer hits court"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Seven generations of proud independence taking a direct broadside beneath harsh lab lighting.",
                    "whole_life_pressure": "She spent five years after her father's death thinking she had saved Alderbrook Hall's conservatory purely through her Cambridge grants.",
                    "sensory_perceptions": {
                        "sight": "Edmund Hargrave's familiar slanted cursive dated October 14, 2019 beside Dominion Clearinghouse's cold corporate notary stamp.",
                        "hearing": "Julian Brooks gently confirming the notary embossing is wholly authentic.",
                        "touch_and_kinesthetics": "Cold steel counter steadying her gloved fingers.",
                        "smell": "Antiseptic lab air and wet tweed.",
                        "taste": "Cold copper.",
                    },
                    "triggered_memories": ["Her father coming home tired from Richmond in October 2019 promising the new boiler was handled and never to worry about the east wing again."],
                    "emotions": {
                        "surface_emotion": "Ice-locked aristocratic composure",
                        "hidden_underlying_emotion": "Humiliating, hollow shock realizing Grant Whitaker already owns a legal hammer over her family home and Fourth Seal",
                    },
                    "needs": ["Get out of this bright room before anyone offers her pity and figure out whether Alderbrook Hall can even survive the week"],
                    "intentions": "Confirm her father's signature plainly without flinching, acknowledge the missing October 2019 ledger pages, and step cleanly into the hall.",
                    "internal_monologue": "Four point two million dollars, defaulted sixty days after the boiler replacement, pledging my eastern wing and Thomas Hargrave's mahogany box straight to Grant Whitaker. That is what was on missing pages forty-two and forty-three. Do not break in front of a Halvorsen, Vivienne.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned state-prosecutor realism balancing a genuine felony breakthrough in pocket one against a lethal civil foreclosure bomb in pocket two.",
                    "whole_life_pressure": "Federal handwriting experts in Richmond need forty-eight hours to clear 'G.W.' for a grand jury indictment.",
                    "sensory_perceptions": {
                        "sight": "Two contrasting plastic evidence sleeves under the overhead camera: a $15,000 clearing memo initialed 'G.W.' and a thick notarized 2019 loan default.",
                        "hearing": "Isabel muttering briskly about 1864 Richmond Treasury microfiche.",
                        "touch_and_kinesthetics": "Cool latex gloves snapping crisp around his wrists.",
                        "smell": "Old leather and ozone from the overhead camera rig.",
                        "taste": "Stale coffee.",
                    },
                    "triggered_memories": ["Catherine Caldwell's $40M bond squeeze in Season 1 Beat 45 — the rich always keep a clean civil foreclosure hammer behind their dirty crimes."],
                    "emotions": {
                        "surface_emotion": "Steady, grim prosecutorial clarity",
                        "hidden_underlying_emotion": "Cold urgency knowing Greer will hit them with that 2019 default before Wednesday's grand jury clears",
                    },
                    "needs": ["Send pocket one to federal prosecutors tonight and warn everyone clearly about tomorrow's 48-hour gap"],
                    "intentions": "Lay out both pockets honestly under the camera without sugarcoating the 48-hour danger.",
                    "internal_monologue": "Pocket one sinks Grant Whitaker in forty-eight hours. Pocket two lets Hannah Greer foreclose Alderbrook Hall and impound the Fourth Seal box in eighteen hours. That is going to be one hell of a Tuesday.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp investigative hound catching a tiny 1864 historical thread everybody else in the room just walked past.",
                    "whole_life_pressure": "Zero sleep tonight if she pulls Virginia's digitized 1864-1865 Richmond Treasury clearing ledgers before sunrise.",
                    "sensory_perceptions": {
                        "sight": "Dominion Clearinghouse's embossed 1864 founding seal on the top corner of Edmund Hargrave's 2019 waiver.",
                        "hearing": "Galloway explaining the 48-hour grand jury lag.",
                        "touch_and_kinesthetics": "Warm pen rolling fast across her knuckles.",
                        "smell": "Lab cleaner and cold rain on her coat.",
                        "taste": "Diner espresso.",
                    },
                    "triggered_memories": ["Decoding Catherine Caldwell's hidden Schedule C conflict in Season 1."],
                    "emotions": {
                        "surface_emotion": "Laser-sharp journalistic curiosity",
                        "hidden_underlying_emotion": "Electric hunch that Grant Whitaker's grandfather left a dirty 1864 footprint sitting right in Richmond's public Treasury records",
                    },
                    "needs": ["Get Clara's university library login and dig into 1864-1865 Richmond clearing ledgers all night"],
                    "intentions": "Flag the 1864 Dominion founding seal aloud and announce her overnight archive sweep.",
                    "internal_monologue": "Wait a second. Dominion Clearinghouse's corporate seal says 'Founded 1864, Richmond', and Clara said Whitaker bragged his grandfather learned vervain rules in eighteen sixty-four. If a Whitaker held commercial interest in Thomas Hargrave's land back then, Evelyn Reid's conflict clause just became a hand grenade.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE ANNEX LAB - NIGHT\n\n"
                "Fluorescent light glares over overhead evidence cameras. INVESTIGATOR GALLOWAY lays two plastic sleeves from Dean Carver's unlocked Tidewater pouch onto stainless steel while JULIAN BROOKS verifies the embossed seal under magnification and VIVIENNE HARGRAVE goes stone still beside CLARA, ISABEL, HENRIK, and Damian.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Pocket one is our felony win, folks: a signed fifteen-thousand-dollar clearing authorization initialed G-W routing straight through Tidewater Reserve to Paul Hendricks, clipped beside Carver's M-nineteen kerosene receipt. Trouble is, federal grand jury handwriting labs in Richmond need forty-eight hours to certify those initials for an arrest warrant. Now look at pocket two, which Hannah Greer warned Carver never to read.\n\n"
                "JULIAN BROOKS\n"
                "Authentic Virginia corporate notary seal dated October fourteenth, twenty-nineteen, Dr. Hargrave. A four-point-two-million-dollar Dominion Clearinghouse agricultural credit line signed by your late father, Edmund Hargrave, currently in technical default, pledging Alderbrook Hall's eastern glasshouse and physical custody of the mahogany Fourth Seal box as senior collateral. "
                + sc(
                    "W",
                    "object",
                    "obj_edmund_hargrave_2019_collateral_waiver",
                    100,
                    {
                        "ownership_possession": "npc_investigator_galloway_evidence_copy_original_held_by_whitaker",
                        "spatial_location": "courthouse_annex_lab",
                        "physical_condition": "authenticated_notarized_oct_14_2019_4_2m_defaulted_collateral_waiver",
                    },
                    "Pocket two of Carver's pouch exposes Edmund Hargrave's secret 2019 $4.2M defaulted Dominion collateral note pledging Alderbrook Hall and Fourth Seal custody",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE stares three glacial seconds at her late father's slanted blue fountain-pen signature, not blinking once. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_vivienne_hargrave",
                    75,
                    {
                        "location": "courthouse_annex_lab",
                        "emotional": "unsentimental_grudging_trial -> ice_locked_humiliated_shock",
                        "knowledge_gained": "late_father_edmund_hargrave_pledged_alderbrook_and_fourth_seal_to_dominion_in_2019",
                    },
                    "Vivienne discovers her late father mortgaged Alderbrook Hall and Fourth Seal custody to Grant Whitaker's bank in 2019",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Missing pages forty-two and forty-three from his twenty-nineteen estate ledger. He came home from Richmond in October saying our eastern boiler was paid for and told me never to worry about the glass again. Do not anybody in this room dare offer me sympathy. Grant Whitaker holds the original defaulted note, which means Hannah Greer walks into court tomorrow afternoon before your forty-eight-hour federal lab even warms up.\n\n"
                "CLARA\n"
                "Even if Dominion holds a private mortgage lien over Alderbrook's glasshouse, Vivienne, Evelyn Reid's eighteen sixty-five sunset clause strictly forbids proxy standing. Grant Whitaker cannot step into your shoes before Baltimore's Registry simply by foreclosing on a boiler loan.\n\n"
                "HENRIK\n"
                "Still, he can lock the mahogany box into federal escrow before Wednesday's grand jury clears, and he knows what threatening seven generations of Alderbrook Hall does to your footing overnight.\n\n"
                "ISABEL taps the gold corporate crest stamped on the top corner of the 2019 loan sheet, sharp and suddenly electric.\n\n"
                "ISABEL\n"
                "Wait a minute. Dominion Clearinghouse's crest reads 'Chartered Richmond, Eighteen Sixty-Four', and Clara said Whitaker bragged his grandfather learned vervain rules in eighteen sixty-four. If a Whitaker banked against Thomas Hargrave back then, Clara's Season One self-dealing conflict precedent blows his federal petition sky-high. Give me your university microfiche login, Clara; I am pulling Richmond's eighteen sixty-five Treasury ledgers all night."
            )
        },
        "player_handoff": {
            "active_dilemma": "Dean Carver's pouch delivered both a 48-hour-delayed 'G.W.' wire trail AND a devastating hidden bomb: Edmund Hargrave's genuine 2019 defaulted $4.2M Dominion collateral note pledging Alderbrook Hall and Fourth Seal custody to Grant Whitaker — right as Hannah Greer prepares to strike tomorrow before federal prosecutors clear pocket one.",
            "prompt": "Fast-forward thirteen hours and fifteen minutes to 10:30 AM Tuesday morning inside Halvorsen Manor's winter sunroom as humiliation and fear over losing Alderbrook Hall push Vivienne Hargrave to the edge of cutting a separate deal with Grant Whitaker: meet her raw pride head-on alongside Clara.",
        },
    }

    # =========================================================================
    # BEAT 94: Shattered Glass, Hidden Debt (Tuesday, Dec 1, 2026 | 10:30 AM)
    # =========================================================================
    move_94 = (
        "Thirteen hours and fifteen minutes later at ten-thirty Tuesday morning inside "
        "Halvorsen Manor's frost-bright sunroom, I pour black tea calmly without crowding "
        "Vivienne as she stands beside her packed leather overnight bag and the locked "
        "mahogany Fourth Seal box, staring out across our ceded Mill Creek timber ridge "
        "with her phone open to Hannah Greer's Richmond direct line. Setting the teacup "
        "gently onto the wicker table beside Clara and keeping my tone flat and unsentimental, "
        "I tell Vivienne plainly that if she truly believes surrendering the Fourth Seal box "
        "buys Alderbrook Hall back from the man who already poured M-nineteen kerosene onto "
        "her grandfather's rafters, nobody at this gate will lift a finger to stop her."
    )
    beat_94 = {
        "turn_metadata": {
            "beat_id": 94,
            "scene_title": "Shattered Glass, Hidden Debt",
            "location_id": "loc_halvorsen_manor_sunroom",
            "in_world_timestamp": "2026-12-01T10:30:00Z",
            "in_world_day_label": "Tuesday, Dec 1, 2026 | 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 15 minutes",
            "calendar_check": "Advances monotonically +13h 15m from Monday 2026-11-30T21:15:00Z to Tuesday 2026-12-01T10:30:00Z; grounded inside Halvorsen Manor's winter sunroom.",
            "why_cut_here": "Delivers raw, character-grounded friction (`someone_behaves_badly`) as humiliated Vivienne nearly breaks ranks under Edmund's $4.2M foreclosure terror, only for Damian's refusal to manipulate her and Clara's unflinching citation of Thomas Hargrave's 1865 brass locket engraving (`E.R. / T.H.`) to anchor Vivienne's spine right before Hannah Greer's afternoon hammer drops!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne wants to salvage seven generations of Alderbrook Hall even if it means testing a separate restructuring deal with Grant Whitaker; Clara wants Vivienne to see clearly that Whitaker never settles with witnesses who can put him in federal prison.",
                    "what_if_they_fail": "If Vivienne yields the Fourth Seal privately to Whitaker, both Alderbrook Hall and Halvorsen Manor's December 7 sunset clause collapse permanently.",
                    "why_now": "10:30 AM Tuesday: 5 hours and 15 minutes before Hannah Greer's emergency 3:45 PM Richmond federal receiver motion hits Bramwell Courthouse.",
                },
                "value_charge_flip": "alliance_cohesion: splintering_under_debt -> steeled_on_hard_truth",
                "active_opposition_and_clock": "Edmund Hargrave's defaulted $4.2M collateral note + Hannah Greer en route from Richmond for a 3:45 PM emergency bench sitting.",
                "someone_behaves_badly": "Humiliated by her late father's secret debt, Vivienne snaps sharply at Clara and Damian that it is remarkably easy for an immortal and a county archivist with zero mortgage to preach heroism while seven generations of Hargrave glass burn to foreclosure.",
            },
            "core_problem": "Fear of losing seven generations of family stewardship tempts even a brilliant scientist into bargaining with the exact arsonist who torched her glasshouse.",
            "pressure_and_dilemma": "Stay united with Bramwell and watch Federal Marshals serve foreclosure papers today, or cut a desperate side deal with Grant Whitaker and watch him strip Alderbrook anyway once the December 7 sunset kills the charter.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Vivienne holds full uncompelled vervain-steeped agency beside her packed bag; Clara stands unshielded by choice.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian explicitly honors free will—refusing to block Vivienne's exit or manipulate her decision.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clara points straight out the glass at the ceded 312 timber acres to rebut Vivienne's bitter taunt about paying no price.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Vivienne's living crimson cutting stays rooted in water while she weighs whether to walk out.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "6 days left until December 7; Marsh is en route to Hearing Room One for Greer's 3:45 PM emergency filing.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "The locked black mahogany Fourth Seal box sits between them on the sunroom floor, hours from federal impoundment.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Final hours before Hannah Greer invokes the federal preemption receiver order to suspend this pact.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "FIRING: Vivienne tests her independent Hargrave veto right before Clara lays Thomas Hargrave's 1865 brass hinge photo onto the wicker table.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "51h remaining on Fletcher's original stay—about to be flanked by Greer's emergency Richmond federal order at 3:45 PM.",
                },
            ],
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Neither Damian nor Clara tried to trap her, guilt her, or block her door when she threatened to call Hannah Greer",
                        "Clara just reminded her crisply of the 312 ceded timber acres, Henrik's permanently scarred shoulder, and the blunt truth that Grant Whitaker already poured M-19 kerosene onto Alderbrook once",
                    ],
                    "falsely_believes": [
                        "Standing together at 3:45 PM might still stop Hannah Greer from impounding the Fourth Seal box today"
                    ],
                    "hides": [
                        "Quiet sting of embarrassment snapping at Clara — immediately transmuted into cold, focused steel as she cancels Greer's number"
                    ],
                    "must_not_know": [
                        "That Federal Marshals are already driving west with a Richmond federal receiver order and Paul Hendricks's coached Baltimore affidavit"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Vivienne just shut off Hannah Greer's phone number voluntarily and chose to walk into Hearing Room One at 3:45 PM beside them",
                        "Isabel texted at 9:45 AM from the Virginia digital archive saying she just hit a promising 1865 Richmond Treasury index line and needs six more hours to verify it",
                    ],
                    "falsely_believes": [
                        "Magistrate Fletcher's 96-hour stay shields Eleanor Marsh and the mahogany box through Thursday"
                    ],
                    "hides": [
                        "Deep quiet respect watching Vivienne master her own fear in sixty seconds flat"
                    ],
                    "must_not_know": [
                        "Paul Hendricks's Baltimore perjury flip"
                    ],
                },
            },
            "cause_and_effect": "Beat 93 (Pocket two exposed Edmund Hargrave's defaulted 2019 $4.2M Dominion note) -> Because Damian refuses to trap Vivienne and Clara confronts her sharp taunt calmly with Thomas Hargrave's 1865 brass hinge photo and the ceded 312-acre boundary outside the window -> Vivienne kills Hannah Greer's number voluntarily and commits to walking into 3:45 PM court beside them.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Apologize profusely and hug Clara.",
                    "original_chosen_reaction": "Fire one genuinely unfair, sharp class-and-mortality cut at Damian and Clara out of raw fear, then listen in crisp silence as Clara slices straight through it without raising her voice, lock her phone screen cleanly off Greer's number, and straighten her collar for court.",
                    "new_light_reframe": "Feels like real, proud adults under crushing financial terror rather than polite TV speeches.",
                    "voice_fingerprint_check": "Biting, proud Tidewater intellect.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Comfort Vivienne gently like a therapist.",
                    "original_chosen_reaction": "Push back cleanly with steel—gesturing straight out the glass at the 312 ceded timber acres and laying the 1865 locket hinge photo beside Vivienne's phone so Vivienne makes an adult choice with zero illusions.",
                    "new_light_reframe": "Shows Clara's sovereign backbone at full height.",
                    "voice_fingerprint_check": "Direct, razor-clear archival candor.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete calm stepping cleanly out of Vivienne's path so whatever choice she makes belongs 100% to her.",
                    "whole_life_pressure": "Five hours until Hannah Greer hits Bramwell Courthouse with her Tuesday counterstrike.",
                    "sensory_perceptions": {
                        "sight": "Bright winter sunlight streaming over frosted wicker, Vivienne's leather weekender beside the black mahogany Fourth Seal box, and Clara setting the blown-up 'E.R. / T.H. XI.18.65' photo beside Vivienne's glowing phone screen.",
                        "hearing": "The sharp click of Vivienne locking her phone screen dark.",
                        "touch_and_kinesthetics": "Warm china teapot steady in his right hand.",
                        "smell": "Earl Grey steam, winter pine, and crisp glass frost.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": [
                        "Henrik stepping back in Season 1 Beat 17 so Clara could choose without anyone hovering over her."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, unruffled candor",
                        "hidden_underlying_emotion": "Quiet admiration watching Clara handle Vivienne's sharpest outburst with zero flinching",
                    },
                    "needs": ["Get everyone into Hearing Room One cleanly at 3:45 PM and hold the line while Isabel finishes her 1865 Richmond archive sweep"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Wounded pride lashing out sharply before sharp scientific honesty forces her to admit Damian and Clara are right.",
                    "whole_life_pressure": "A $4.2M defaulted note sitting in Grant Whitaker's safe while half her eastern glasshouse is charcoal.",
                    "sensory_perceptions": {
                        "sight": "The bright 312-acre municipal markers visible down Mill Creek ridge and Thomas Hargrave's 1865 initials gleaming in Clara's sharp loupe print.",
                        "hearing": "Clara calmly reminding her that Grant Whitaker does not sign restructuring deals with arson witnesses.",
                        "touch_and_kinesthetics": "Cold glass phone screen turning dark beneath her thumb.",
                        "smell": "Bergamot tea and frost off the glass.",
                        "taste": "Bitter pride.",
                    },
                    "triggered_memories": ["Standing beside her father's empty chair in Alderbrook's study thinking she was completely alone."],
                    "emotions": {
                        "surface_emotion": "Stinging pride cooling sharply into iron focus",
                        "hidden_underlying_emotion": "Startled gratitude that neither Damian nor Clara treated her like a fragile victim",
                    },
                    "needs": ["Shut down the fantasy of a polite side deal with Whitaker and walk into 3:45 PM court ready for war"],
                    "intentions": "Snap once out of raw fear, absorb Clara's blunt rebuttal cleanly, lock Greer's number off her screen, and commit to 3:45 PM court.",
                    "internal_monologue": "That was unfair, Vivienne, and you knew it the second it left your mouth. Look out that window at three hundred and twelve acres they gave away for nothing. Grant Whitaker already poured M-nineteen kerosene onto my glass; he is not giving Alderbrook back for a polite phone call.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed compassion paired with absolute refusal to let fear distort the facts.",
                    "whole_life_pressure": "Waiting on Isabel's Richmond microfiche text while packing certified Vault One copies for 3:45 PM.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's thumb hovering over Hannah Greer's Richmond number before dropping cleanly onto the lock button.",
                        "hearing": "The quiet rattle of wind along the sunroom glass.",
                        "touch_and_kinesthetics": "Crisp glossy edge of the 1865 brass-hinge enlargement between her fingers.",
                        "smell": "Black tea and cold cedar.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Seeing Henrik's shoulder bleed in Beat 53 so Bramwell Crossing stayed free."],
                    "emotions": {
                        "surface_emotion": "Steady, unsentimental steel",
                        "hidden_underlying_emotion": "Quiet relief seeing Vivienne choose her own spine over panic",
                    },
                    "needs": ["Anchor Vivienne on hard reality and get them to Hearing Room One cleanly at 3:45 PM"],
                    "intentions": "Rebut Vivienne's sharp taunt plainly, lay the 1865 hinge photo beside her phone, and walk toward 3:45 PM together.",
                    "internal_monologue": "She needed steel, not tea-party sympathy. Good. She locked the screen. Now let us go face Hannah Greer at three-forty-five and pray Isabel finds gold in Richmond's eighteen sixty-five microfiche.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR SUNROOM - MORNING\n\n"
                "Cold winter sun floods the glass porch. VIVIENNE HARGRAVE stands rigid beside her packed leather bag and the locked mahogany Fourth Seal box, staring at Hannah Greer's Richmond number glowing on her phone while Damian pours tea calmly beside CLARA.\n\n"
                "VIVIENNE HARGRAVE\n"
                "It is remarkably easy to preach heroic unity from a hilltop manor with zero mortgage, Mr. Halvorsen! You have a century to wait out a court docket, and Miss Reid keeps a county salary either way. My father secretly mortgaged seven generations of Alderbrook glass for four point two million dollars, half my conservatory is charcoal, and if Hannah Greer files foreclosure at three-forty-five, I lose everything Thomas Hargrave built! Why should I not call Greer right now and see if restructuring saves my roof?\n\n"
                "CLARA sets the sharp macro photograph of Thomas Hargrave's 'E.R. / T.H. XI.18.65' brass hinge engraving quietly beside Vivienne's glowing phone, gesturing once out the sunlit glass toward the timber ridge.\n\n"
                "CLARA\n"
                "Look out that window, Vivienne. Three hundred and twelve acres of prime Halvorsen timber deeded away forever so this town's teachers made payroll, Henrik wearing a permanent silver-vervain scar down his left shoulder, and Martin Galloway exiled to a leaking radiator office. Nobody in this room got here free. And you are far too sharp a scientist to believe Grant Whitaker signs gentle restructuring deals with the one witness whose shipping stubs put him in federal prison for M-nineteen kerosene arson.\n\n"
                "Silence stretches clean across the frosted glass. Vivienne's thumb hovers one breath over Greer's number, then snaps the phone screen dark cleanly. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_vivienne_hargrave",
                    50,
                    {
                        "location": "halvorsen_manor_sunroom",
                        "emotional": "ice_locked_humiliated_shock -> steeled_unillusioned_resolve",
                    },
                    "Vivienne rejects the illusion of a separate side deal with Grant Whitaker and commits cleanly to facing Hannah Greer at 3:45 PM",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Fair hit, Miss Reid, and unfair of me to throw your town's price back in your face. You are right: Grant Whitaker does not leave arson witnesses standing on their own porch. He watched my father sign away our east wing in twenty-nineteen and waited five quiet years for the exact winter he could break both houses in one sweep. Keep your tea warm, Mr. Halvorsen, and check whether Isabel pulled anything out of Richmond's eighteen sixty-five microfiche yet. At three-forty-five sharp, we walk into Hearing Room One together and take Hannah Greer's best shot standing up."
            )
        },
        "player_handoff": {
            "active_dilemma": "Vivienne mastered her fear over her late father's $4.2M hidden debt and killed Hannah Greer's phone number cleanly, choosing to stand beside Damian and Clara at 3:45 PM — completely unaware of the devastating three-pronged federal hammer Grant Whitaker and Hannah Greer are about to drop in Hearing Room One.",
            "prompt": "Fast-forward five hours and fifteen minutes to 3:45 PM Tuesday afternoon inside Bramwell Courthouse Hearing Room One as Grant Whitaker, Hannah Greer, and two U.S. Marshals step past Acting Sheriff Harlan holding a Richmond federal district judge's preliminary preemption receiver order, Edmund Hargrave's original 2019 default waiver, and a freshly coached Baltimore affidavit from Paul Hendricks: endure Season 2's costly midpoint reversal without a single compulsion violation.",
        },
    }

    # =========================================================================
    # BEAT 95: The Midpoint Strike (Tuesday, Dec 1, 2026 | 3:45 PM)
    # =========================================================================
    move_95 = (
        "Five hours and fifteen minutes later at three-forty-five Tuesday afternoon inside "
        "Bramwell Courthouse Hearing Room One, I stand motionless beside Henrik behind the "
        "oak gallery rail with both hands flat on the dark wood as Grant Whitaker and "
        "Hannah Greer walk straight up to Magistrate Fletcher's bench flanked by two quiet "
        "United States Marshals. Keeping zero compulsion anywhere in the courtroom while "
        "Greer serves a Richmond federal judge's preliminary preemption receiver order, "
        "Edmund Hargrave's original defaulted four-point-two-million-dollar note, and a "
        "surprise Baltimore detention affidavit signed by Paul Hendricks, I watch the "
        "entire Season Two board flip hard against us in ninety brutal seconds."
    )
    beat_95 = {
        "turn_metadata": {
            "beat_id": 95,
            "scene_title": "The Midpoint Strike",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2026-12-01T15:45:00Z",
            "in_world_day_label": "Tuesday, Dec 1, 2026 | 3:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 15 minutes",
            "calendar_check": "Advances monotonically +5h 15m from Tuesday 2026-12-01T10:30:00Z to Tuesday 2026-12-01T15:45:00Z; grounded inside Bramwell Courthouse Hearing Room One.",
            "why_cut_here": "Delivers Chunk 08's COSTLY SEASON 2 MIDPOINT REVERSAL with irreversible institutional teeth: (1) Richmond federal district judge signs preliminary preemption receivership firing `trg_dominion_federal_preemption_stay` live and EXPLICITLY SUSPENDING `trg_alderbrook_winter_bloom_leverage` under its exact Beat 75 scope exception! (2) Federal Marshals impound the locked black mahogany Fourth Seal box into federal escrow until Dec 7 AND serve Vivienne a 5-day foreclosure eviction notice on Alderbrook Hall! (3) Coached Baltimore detainee Paul Hendricks smears Brooks's Thanksgiving assay, placing Eleanor Marsh's Chesapeake Registry seat on a 6-day administrative suspension review!",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Grant Whitaker and Hannah Greer want to strip Eleanor Marsh's authority, impound the Fourth Seal mahogany box into federal escrow, suspend the Alderbrook pact via federal preemption, and break Vivienne under 5-day foreclosure before Galloway's 48-hour grand jury lab clears pocket one; Marsh, Clara, and Vivienne must absorb the lawful federal writ without giving Marshals a single pretext to arrest them or trigger Clause Six.",
                    "what_if_they_fail": "Resisting Federal Marshals or compelling anyone hands Whitaker instant felony victory and fires Clause Six; submitting cleanly costs them the Fourth Seal box, Marsh's full Baltimore badge, and the Alderbrook glasshouse pact right now.",
                    "why_now": "3:45 PM Tuesday: 24 hours before Richmond's federal handwriting lab finishes certifying 'G.W.' on pocket one, and 6 days before Monday Dec 7 midnight!",
                },
                "value_charge_flip": "tactical_control: holding_the_stay -> devastating_federal_midpoint_reversal",
                "active_opposition_and_clock": "Preliminary Federal Preemption Receiver Order LIVE + 5-day Alderbrook foreclosure clock + 6-day Eleanor Marsh Baltimore suspension review + 6 days to Dec 7 midnight.",
                "someone_behaves_badly": "Grant Whitaker stands smoothly behind the Marshals watching Edmund Hargrave's daughter surrender her family's mahogany Fourth Seal box under federal seal, offering her a soft, lethal nod as if he were merely collecting polite interest.",
            },
            "core_problem": "Galloway caught Dean Carver cleanly on Monday, yet a Tier-1 Richmond clearinghouse moves faster through federal civil courts and jailhouse affidavits than a rural investigator's grand jury lab—landing a triple knockout blow before Tuesday dusk.",
            "pressure_and_dilemma": "Hand over the mahogany Fourth Seal box cleanly to U.S. Marshals, swallow the suspension of the Alderbrook pact and Eleanor Marsh's 6-day Baltimore review, and survive six desperate days until December 7—while Bramwell's 312-acre endowment and Clara's Vault One keys remain the last intact fortress.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Grant Whitaker sits vervain-shielded; Vivienne stays vervain-steeped; Clara remains unshielded holding Vault One keys cleanly.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero Halvorsen compulsion even under crushing defeat—preserving every scrap of legal standing for Chunk 09.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "HOLDING THE LINE: Even Richmond's federal preemption receiver order cannot touch Bramwell's permanently deeded 312-acre waterworks or remove Clara's Vault One keys before Dec 7!",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Vivienne's living crimson cutting stays back at Halvorsen Manor while Alderbrook Hall itself faces 5-day foreclosure.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "CRITICAL HIT: Paul Hendricks's coached Baltimore affidavit puts Eleanor Marsh on a 6-day administrative suspension review right before Dec 7!",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "COSTLY REVERSAL: U.S. Marshals lawfully impound the locked black mahogany Fourth Seal box into federal court escrow until Dec 7 under Edmund Hargrave's defaulted 2019 collateral waiver.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "suppressed_by_context",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "LIVE SCOPE-EXCEPTION PAYOFF (BEAT 75): Because Richmond's federal district judge signed preliminary heritage preemption receivership, `trg_alderbrook_winter_bloom_leverage` SUSPENDS AUTOMATICALLY per its exact Beat 75 exception!",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "6 days 8 hours to Dec 7 midnight: Evelyn's original 1865 addendum stays photographed and authenticated on Fletcher's record even as the mahogany box enters federal escrow.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "MIDPOINT DETONATION: Greer bypassed Fletcher's county stay via an emergency Richmond federal district preliminary receiver order, seizing the Fourth Seal into escrow and suspending private pacts until the Dec 7 joint federal-interstate hearing!",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Paul Hendricks flipped from Baltimore federal detention with a coached perjury affidavit accusing Brooks and Halvorsen Manor of pressuring Thanksgiving's blind XRF assay, triggering an emergency 6-day Baltimore Board Suspension Review locking her out of routine Registry orders at midnight tonight",
                        "She has exactly eight hours before her Baltimore authorization credentials pause at midnight—just enough time to pull her last nuclear institutional lever: summoning the six other 1864 Eastern Seaboard sanctuary custodians under an Emergency Seaboard Charter Quorum",
                    ],
                    "falsely_believes": [
                        "She may lose her career permanently by pulling the Seaboard Charter Quorum while under board review, and accepts that price without blinking"
                    ],
                    "hides": [
                        "Ice-cold incandescent fury as she walks calmly straight toward the airport tarmac to trigger the Seaboard Charter Quorum before midnight"
                    ],
                    "must_not_know": [
                        "What Isabel is pulling off Richmond's 1865 Treasury microfiche right now"
                    ],
                },
                "npc_grant_whitaker": {
                    "knows": [
                        "U.S. Marshals just impounded the mahogany Fourth Seal box into federal escrow, Vivienne Hargrave holds a lawful 5-day foreclosure eviction notice on Alderbrook Hall, the Alderbrook glasshouse pact just suspended automatically under federal preemption, and Eleanor Marsh faces a 6-day Baltimore suspension review",
                        "He has already booked every room at the Blue Ridge Inn for Friday night for his private security convoy and Richmond federal receivership team to close Bramwell Crossing on December 7",
                    ],
                    "falsely_believes": [
                        "Bramwell Crossing is broken and Dean Carver's pocket-one wire memo will get buried under federal venue delays before Monday"
                    ],
                    "hides": [
                        "Quiet patrician triumph walking out past Acting Sheriff Harlan cleanly under federal escort"
                    ],
                    "must_not_know": [
                        "That Isabel is minutes away from pulling his own grandfather Horace Whitaker's 1864 brokerage signature out of Richmond's Treasury microfiche, nor that Marsh is summoning all six coastal sanctuary custodians"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "U.S. Marshals just took physical custody of Thomas Hargrave's black mahogany Fourth Seal box under federal escrow, her Alderbrook glasshouse pact is legally suspended, and she has five days before Dominion forecloses Alderbrook Hall unless Whitaker is indicted or the $4.2M note is voided",
                        "Her living crimson vervain cutting and Clara's certified 1865 photostat remain intact at Halvorsen Manor",
                    ],
                    "falsely_believes": [
                        "Everything now hinges solely on whether Galloway's federal handwriting lab indicts Whitaker before Sunday"
                    ],
                    "hides": [
                        "Pure, quiet diamond hardness—the last scrap of hesitation over standing with Reid blood just died watching Whitaker smile behind U.S. Marshals"
                    ],
                    "must_not_know": [
                        "What Isabel just found in Richmond's 1865 Treasury microfiche"
                    ],
                },
            },
            "cause_and_effect": "Beat 94 (Vivienne refused a separate deal and walked into 3:45 PM court beside Clara and Damian) -> Because Grant Whitaker and Hannah Greer execute a surgical three-pronged midpoint strike (federal preliminary preemption order suspending `trg_alderbrook_winter_bloom_leverage`, U.S. Marshals impounding the Fourth Seal box under Edmund's $4.2M default with a 5-day Alderbrook foreclosure notice, and Paul Hendricks's coached Baltimore affidavit putting Eleanor Marsh on 6-day suspension review) -> Every institutional shield fractures at once, driving Marsh toward her emergency Seaboard Charter Quorum and pushing Vivienne into full Reid-Hargrave unity tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah_greer",
                    "obvious_cliche_reaction": "Gloat maniacally over the defense table.",
                    "original_chosen_reaction": "Hand Magistrate Fletcher three spotless stamped orders with crisp Fourth Circuit courtesy, cite Beat 75's exact Alderbrook suspension clause verbatim without smugness, and request quiet U.S. Marshal custody of the mahogany box.",
                    "new_light_reframe": "Makes the midpoint defeat feel terrifyingly lawful, surgical, and irreversible.",
                    "voice_fingerprint_check": "Silk-smooth, lethal appellate precision.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Yell at Paul Hendricks's betrayal in open court.",
                    "original_chosen_reaction": "Accept her Baltimore Board 6-day review notice with glacial dignity, note crisply that her signatory credentials stay legally active until midnight tonight, and look straight at Clara with one unmistakable quiet promise before stepping out toward the tarmac.",
                    "new_light_reframe": "Sets up Beat 96's Seaboard Charter Quorum with breathtaking prestige-TV poise.",
                    "voice_fingerprint_check": "Unflinching iron Baltimore authority.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old centuries of predator instinct coiled icy tight watching U.S. Marshals lift Thomas Hargrave's mahogany box off the table—held completely motionless by hard-won discipline.",
                    "whole_life_pressure": "The Fourth Seal is in federal escrow, Alderbrook faces 5-day foreclosure, Marsh is on 6-day review, and six days remain to midnight Dec 7.",
                    "sensory_perceptions": {
                        "sight": "Two brass Marshal badges gleaming beside Hannah Greer's stamped Richmond federal order, Vivienne setting the locked mahogany box calmly onto the Marshal's padded tray without flinching, and Grant Whitaker offering one polite, chilling nod.",
                        "hearing": "Magistrate Fletcher reluctantly entering the federal preliminary stay while firmly refusing to touch Vault One or Bramwell's 312 acres.",
                        "touch_and_kinesthetics": "Polished oak gallery rail rigid beneath his still palms.",
                        "smell": "Cold rain coats, mahogany varnish, and paper ink.",
                        "taste": "Bitter iron.",
                    },
                    "triggered_memories": [
                        "Season 1 Beat 38 watching Clara surrender her municipal Archive keys calmly when Martha and Caldwell struck at midpoint."
                    ],
                    "emotions": {
                        "surface_emotion": "Ice-still, unbroken composure",
                        "hidden_underlying_emotion": "Cold, quiet fury locking straight onto Grant Whitaker's back as he walks out of Hearing Room One",
                    },
                    "needs": ["Get Clara, Vivienne, and Henrik back up to Halvorsen Manor intact and hear what Isabel and Marsh pull out before midnight"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah_greer",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold professional mastery executing three synchronized filings before Galloway's handwriting lab can clear pocket one.",
                    "whole_life_pressure": "Coordinating Friday night's Blue Ridge Inn security detail and Monday's joint federal-interstate hearing.",
                    "sensory_perceptions": {
                        "sight": "U.S. Marshals latching the federal seal across the mahogany Fourth Seal box and Eleanor Marsh reading her Baltimore suspension review notice without blinking.",
                        "hearing": "Magistrate Fletcher reading the automatic suspension of the Alderbrook glasshouse pact into the record.",
                        "touch_and_kinesthetics": "Crisp embossed federal docket sheets smooth between gloved fingertips.",
                        "smell": "Courtroom polish and winter wool.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Coaching Paul Hendricks's Baltimore defense counsel at 6:00 AM this morning."],
                    "emotions": {
                        "surface_emotion": "Immaculate, bloodless courtesy",
                        "hidden_underlying_emotion": "Cold satisfaction seeing three defenses fall in ninety seconds",
                    },
                    "needs": ["Complete Marshal custody cleanly, serve Vivienne's 5-day Alderbrook foreclosure notice, and exit cleanly with Grant Whitaker"],
                    "intentions": "Deliver all three stamped filings cleanly on Fletcher's record.",
                    "internal_monologue": "Fourth Seal in federal escrow, Alderbrook glasshouse pact suspended on its own terms, five-day foreclosure clock running on Vivienne Hargrave, and Eleanor Marsh benched for six days. Check and nearly mate.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Absolute refusal to bend an inch before a dirty jailhouse affidavit.",
                    "whole_life_pressure": "Eight hours and fifteen minutes before her Baltimore executive credentials freeze at midnight under board review.",
                    "sensory_perceptions": {
                        "sight": "Paul Hendricks's freshly notarized Baltimore smear sheet and the U.S. Marshal carrying the mahogany box toward the door.",
                        "hearing": "Magistrate Fletcher protecting Clara's Vault One keys and Bramwell's 312 municipal acres cleanly.",
                        "touch_and_kinesthetics": "Cold leather handle of her portfolio steady in her left hand.",
                        "smell": "Old law books and wet wool.",
                        "taste": "Dry winter dust.",
                    },
                    "triggered_memories": ["The emergency Seaboard Charter Quorum clause hidden in Article Nine of the 1864 Chesapeake Registry bylaws."],
                    "emotions": {
                        "surface_emotion": "Granite institutional calm",
                        "hidden_underlying_emotion": "Steely resolve to pull Article Nine before midnight even if it costs her the Registrar chair afterward",
                    },
                    "needs": ["Accept the 6-day review notice cleanly on the record and reach her Baltimore terminal before midnight"],
                    "intentions": "Confirm Clara keeps Vault One intact, note cleanly that her credentials remain valid until midnight, and leave straight for the regional tarmac.",
                    "internal_monologue": "Paul Hendricks traded perjury for a reduced sentence, and my Baltimore board gave me until midnight before my suspension review starts. Eight hours is all I need to trigger Article Nine and bring six angry coastal custodians straight into Bramwell County.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Grant Whitaker smirk subtly behind Federal Marshals burns away the final shadow of hesitation inside her.",
                    "whole_life_pressure": "Five days to save seven generations of Alderbrook Hall from Dominion foreclosure.",
                    "sensory_perceptions": {
                        "sight": "Brass federal tamper tape sealing Thomas Hargrave's black mahogany box as she lays it down calmly.",
                        "hearing": "Greer citing the five-day foreclosure eviction notice aloud.",
                        "touch_and_kinesthetics": "Heavy cream foreclosure envelope resting cold between her steady fingers.",
                        "smell": "Mahogany varnish and damp wool.",
                        "taste": "Iron resolve.",
                    },
                    "triggered_memories": ["Evelyn Reid's upright 1865 cursive binding Reid and Hargrave to the exact same lock."],
                    "emotions": {
                        "surface_emotion": "Diamond-hard Tidewater composure",
                        "hidden_underlying_emotion": "Absolute, irreversible commitment to stand beside Clara Reid on December 7 and bury Grant Whitaker",
                    },
                    "needs": ["Surrender the mahogany box cleanly so Marshals have zero arrest pretext, then finish forging the Reid-Hargrave alliance tonight"],
                    "intentions": "Lay the mahogany box onto the Marshal's tray without a single flicker of panic and meet Grant Whitaker's eyes with ice.",
                    "internal_monologue": "Take the box into escrow, Grant, and serve your five-day eviction notice. You just burned the last bridge keeping Hargrave separate from Reid.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - AFTERNOON\n\n"
                "Two U.S. MARSHALS flank HANNAH GREER and GRANT WHITAKER before MAGISTRATE FLETCHER's bench as VIVIENNE HARGRAVE, CLARA, and ELEANOR MARSH stand motionless opposite them, Damian and HENRIK still behind the oak rail.\n\n"
                "HANNAH GREER\n"
                "Your Honor, three certified orders from Richmond Federal District Court and Baltimore's Registry Board. First, an emergency Preliminary Federal Preemption Receiver Order taking escrow custody of the mahogany Fourth Seal box pending Monday December seventh, which by explicit clause automatically suspends Dr. Hargrave's Alderbrook glasshouse pact immediately. Second, a five-day foreclosure eviction notice on Alderbrook Hall under Edmund Hargrave's defaulted four-point-two-million-dollar Dominion collateral note. Third, Paul Hendricks's sworn Baltimore detention affidavit alleging improper local coercion on Thanksgiving's blind XRF assay, placing Chief Registrar Marsh on immediate six-day administrative board review starting at midnight tonight. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_alderbrook_winter_bloom_leverage",
                    100,
                    {
                        "activation_status": "suppressed",
                        "intensity_level": "suspended_by_preliminary_federal_heritage_preemption_order",
                    },
                    "Richmond's preliminary federal preemption receiver order triggers Beat 75's exact scope exception, suspending trg_alderbrook_winter_bloom_leverage",
                    trigger_id="trg_alderbrook_winter_bloom_leverage",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE lays the locked black mahogany Fourth Seal box gently onto the senior U.S. Marshal's padded tray without flinching, accepting the cream five-day eviction notice cleanly. "
                + sc(
                    "W",
                    "object",
                    "obj_1864_fourth_seal_counterpart",
                    100,
                    {
                        "ownership_possession": "us_marshals_federal_court_escrow",
                        "spatial_location": "richmond_federal_escrow_vault_pending_dec_7",
                        "physical_condition": "impounded_under_federal_preliminary_receiver_seal",
                    },
                    "U.S. Marshals impound the locked black mahogany Fourth Seal box into federal court escrow pending December 7",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Take the mahogany box under federal seal, Marshal, and witness that every brass clasp is unbroken when it leaves my hand. As for your five-day foreclosure notice, Chairman Whitaker, enjoy the view while it lasts; you only have forty-eight hours before federal handwriting examiners match your initials on Paul Hendricks's wire.\n\n"
                "GRANT WHITAKER\n"
                "Merely orderly capital stewardship, Vivienne. Five days to cure four point two million dollars, six days until midnight December seventh, and your Chief Registrar just lost her Baltimore authority at midnight. Good afternoon, Mr. Halvorsen; do let me know if that quiet Geneva trust starts sounding more civilized by Friday.\n\n"
                "MAGISTRATE FLETCHER\n"
                "Federal preliminary writ logged, Counselor, and the Fourth Seal enters Marshal escrow until Monday. Hear me clearly, though: Vault One remains under Clara Reid's county keys, Bramwell's three-hundred-and-twelve-acre municipal waterworks deed stays untouchable, and Investigator Galloway's state arson investigation does not pause one second.\n\n"
                "CLARA\n"
                "Log every federal escrow receipt number straight into Clerk Hollis's county register, Your Honor. Dominion Clearinghouse did not touch Vault One today, and Monday is still six days away.\n\n"
                "ELEANOR MARSH reads her Baltimore Board six-day suspension review notice with glacial stillness, snapping her leather portfolio shut. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_eleanor_marsh",
                    75,
                    {
                        "location": "courthouse_hearing_room",
                        "emotional": "galvanized_interstate_alliance -> ice_cold_quorum_counterstrike",
                        "role": "chief_registrar_under_6_day_board_review_active_until_midnight",
                    },
                    "Paul Hendricks's coached perjury affidavit triggers a 6-day Baltimore Board suspension review on Eleanor Marsh effective at midnight",
                )
                + "\n\n"
                "ELEANOR MARSH\n"
                "Coaching a fired felon from a Baltimore cell, Chairman Whitaker? How small for a federal clearinghouse chair. Notice the timestamp, Counselor: my Baltimore executive credentials remain in full legal force until midnight tonight. Eight hours is more than enough. Keep Vault One locked, Miss Reid, and keep your phone open at Halvorsen Manor tonight."
            )
        },
        "player_handoff": {
            "active_dilemma": "SEASON 2 MIDPOINT REVERSAL: U.S. Marshals just impounded the mahogany Fourth Seal box into federal escrow, `trg_alderbrook_winter_bloom_leverage` suspended automatically under Richmond's federal preemption receiver order, Vivienne faces 5-day foreclosure eviction on Alderbrook Hall, and Paul Hendricks's coached perjury put Eleanor Marsh under a 6-day Baltimore Board suspension review starting at midnight — leaving six brutal days to December 7!",
            "prompt": "Fast-forward six hours and fifty-five minutes to 10:40 PM Tuesday night inside Halvorsen Manor's rain-swept library as six days remain until midnight December 7: receive Vivienne Hargrave's uncoerced Reid-Hargrave decision, Isabel's overnight 1865 Richmond Treasury bombshell, and Eleanor Marsh's midnight phone call from the Baltimore tarmac to lock Chunk 08's irreversible cliffhanger.",
        },
    }

    # =========================================================================
    # BEAT 96: Six Days to Midnight (Tuesday, Dec 1, 2026 | 10:40 PM)
    # =========================================================================
    move_96 = (
        "Six hours and fifty-five minutes later at ten-forty Tuesday night inside Halvorsen "
        "Manor's rain-lashed library with exactly six days left until midnight Monday, "
        "December seventh, I stand calmly beside Clara and Henrik facing Vivienne Hargrave "
        "across the firelit oak table where Evelyn Reid's certified eighteen sixty-five "
        "sunset photostat rests beside the glowing crimson vervain sprig in water. Watching "
        "rain-soaked Isabel push straight through the hall door waving Dean Carver's signed "
        "federal arson affidavit and a freshly printed eighteen sixty-five Richmond Treasury "
        "microfiche ledger right as Eleanor Marsh's Baltimore encrypted line rings sharp on "
        "Clara's phone, I wait in quiet readiness as the entire board ignites for the final "
        "six-day countdown."
    )
    beat_96 = {
        "turn_metadata": {
            "beat_id": 96,
            "scene_title": "Six Days to Midnight",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-12-01T22:40:00Z",
            "in_world_day_label": "Tuesday, Dec 1, 2026 | 10:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 55 minutes",
            "calendar_check": "Advances monotonically +6h 55m from Tuesday 2026-12-01T15:45:00Z to Tuesday 2026-12-01T22:40:00Z; grounded inside Halvorsen Manor's library (exactly 5 days 1 hour 20 minutes — 6 calendar days — remaining until midnight Monday, Dec 7, 2026!).",
            "why_cut_here": "CHUNK 08 CLIFFHANGER & SEASON 2 ACT III LAUNCHPAD: Holds every single costly Beat 95 consequence completely intact (Fourth Seal locked in federal escrow, Alderbrook facing 5-day foreclosure, `trg_alderbrook_winter_bloom_leverage` suspended, Marsh facing 6-day board review) while launching three thrilling, uncompelled human counter-strikes straight into Chunk 09: (1) Vivienne formally pledges uncoerced Reid-Hargrave unity for December 7; (2) Isabel drops Dean Carver's sworn arson affidavit AND Horace Whitaker's 1864 brokerage note against Thomas Hargrave (activating Clara's Season 1 `fidei commissum` self-dealing conflict precedent against Grant Whitaker!); (3) Eleanor Marsh triggers Article Nine's Emergency Seaboard Charter Quorum summoning all six other Eastern Seaboard custodians to Bramwell Crossing — just as Harlan texts that Grant Whitaker's private convoy booked every single room at the Blue Ridge Inn for Friday night!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne wants to commit openly to standing united with Clara Reid without coercion; Isabel wants her 1865 Horace Whitaker conflict proof entered straight into federal court before Alderbrook's 5-day foreclosure hits; Eleanor Marsh wants Bramwell Crossing ready to host six Eastern Seaboard sanctuary custodians before Grant Whitaker's Friday convoy locks down the Blue Ridge Inn.",
                    "what_if_they_fail": "If they cannot break Whitaker's federal preemption receiver order and protect the arriving six coastal custodians before midnight December 7, Alderbrook falls to foreclosure, all seven sanctuaries collapse, and Halvorsen Manor's charter sunsets forever.",
                    "why_now": "10:40 PM Tuesday night: 80 minutes before Marsh's Baltimore suspension begins, 5 days until Alderbrook foreclosure, and 6 days until midnight Monday, December 7, 2026!",
                },
                "value_charge_flip": "season_2_trajectory: pinned_on_the_mat -> six_day_seaboard_convergence_war",
                "active_opposition_and_clock": "6 days to Dec 7 midnight + 5-day Alderbrook foreclosure + Grant Whitaker's private convoy booking every room at the Blue Ridge Inn for Friday night + six coastal sanctuary custodians converging on Bramwell Crossing!",
                "someone_behaves_badly": None,
            },
            "core_problem": "Beat 95 stripped away every easy shield—Fourth Seal in federal escrow, Alderbrook on a 5-day eviction clock, Marsh under board review, glasshouse pact suspended—yet Grant Whitaker's victory just fused Reid, Hargrave, an unbought journalist, and six coastal sanctuaries into one unstoppable collision course.",
            "pressure_and_dilemma": "Six days left until midnight December 7: survive Whitaker's Friday Blue Ridge Inn occupation with zero compulsion, bring Horace Whitaker's 1864 conflict ledger and Dean Carver's arson affidavit to federal judgment before Sunday's Alderbrook foreclosure, and stand united before the Seaboard Charter Quorum!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara remains unshielded by free choice; Vivienne stays permanently vervain-steeped beside the crimson cutting.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero coerced minds across all 16 beats of Chunk 08 (Beats 81-96); 'Close the ledger' remains armed.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "SEASON 1->2 CALLBACK PAYOFF: Isabel's 1865 Richmond Treasury ledger proving Horace Whitaker held concealed 1864 brokerage interest against Thomas Hargrave arms Evelyn Reid's exact Season 1 Beat 44 fidei commissum commercial self-dealing clause against Grant Whitaker!",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Dean Carver's sworn federal arson affidavit links M-19 kerosene directly to Whitaker's Tidewater Reserve escrow.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "NUCLEAR QUORUM LAUNCH: Before midnight locks Marsh's credentials under 6-day review, Eleanor Marsh invokes Article Nine's Emergency Seaboard Charter Quorum summoning all six sister sanctuary custodians to Bramwell Crossing!",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Fourth Seal mahogany box remains locked in federal escrow pending December 7's joint sitting.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "suppressed_by_context",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Remains formally suspended under Richmond's preliminary federal preemption order (Beat 95)—yet Vivienne voluntarily keeps her living crimson stem right on Damian's hearth mantel.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "FIRING IN HISTORIC BREAKTHROUGH: Vivienne Hargrave pledges aloud—100% uncompelled and vervain-steeped—to stand united with Clara Reid before December 7 midnight, transforming Evelyn's sunset clause into an unbroken Reid-Hargrave alliance!",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "COUNTER-WEAPON ARMED: Dean Carver's sworn arson affidavit + Horace Whitaker's 1864 commercial conflict ledger target the exact RICO/conflict collapse exception inside `trg_dominion_federal_preemption_stay`!",
                },
            ],
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "She just pledged openly and uncoerced to stand united with Clara Reid under Evelyn Reid's 1865 compact on December 7",
                        "Isabel unearthed an 1865 Richmond Treasury ledger proving Grant Whitaker's grandfather Horace Whitaker held a concealed 1864 brokerage lien against Thomas Hargrave—meaning Dominion's federal preemption suit violates the exact anti-self-dealing treaty clause Clara won in Season 1",
                        "Six sister Eastern Seaboard sanctuary custodians are flying to Bramwell Crossing by Friday while Whitaker's convoy books the entire Blue Ridge Inn",
                    ],
                    "falsely_believes": [
                        "All six arriving Eastern Seaboard custodians will automatically side with Bramwell Crossing rather than demanding harsh proof from Damian and Henrik first"
                    ],
                    "hides": [
                        "Fierce, electric Tidewater steel ready to take back her grandfather's mahogany box in six days"
                    ],
                    "must_not_know": [
                        "Which of the six arriving coastal custodians might actually favor sacrificing Bramwell Crossing to appease federal regulators"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Dean Carver signed his full sworn federal arson affidavit at 8:00 PM naming Grant Whitaker's executive clearing desk",
                        "Richmond's digitized 1865 Treasury clearing microfiche proves Horace Whitaker co-signed an 1864 brokerage note targeting Thomas Hargrave's James River foundry—giving Clara and Galloway a nuclear self-dealing conflict weapon",
                    ],
                    "falsely_believes": [
                        "The six arriving Chesapeake Registry custodians are simply historic estate trustees"
                    ],
                    "hides": [
                        "Pure unbought journalistic triumph shaking rain off her wool coat"
                    ],
                    "must_not_know": [
                        "Supernatural history behind the arriving Seaboard Charter Quorum"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "At 10:30 PM—ninety minutes before her 6-day Baltimore Board suspension locks her terminal—she legally transmitted Article Nine's Emergency Seaboard Charter Quorum summons to Annapolis, St. Michaels, Cape May, Wilmington, Charleston, and Savannah",
                        "Acting Sheriff Harlan just flagged that Grant Whitaker's private security convoy reserved every room at the Blue Ridge Inn starting Friday evening",
                    ],
                    "falsely_believes": [
                        "Her personal career as Chief Registrar is almost certainly over regardless of how December 7 ends"
                    ],
                    "hides": [
                        "Quiet, steely pride knowing she left Grant Whitaker a six-state storm he never saw coming"
                    ],
                    "must_not_know": [
                        "Which coastal custodians will break ranks once Whitaker's Friday convoy arrives at the Blue Ridge Inn"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Vivienne just committed uncoerced to Reid-Hargrave unity on December 7",
                        "Isabel found Horace Whitaker's 1864 commercial brokerage note against Thomas Hargrave, arming Evelyn Reid's exact Season 1 conflict clause against Dominion Clearinghouse",
                        "Eleanor Marsh triggered the Emergency Seaboard Charter Quorum bringing six coastal sanctuary custodians into Bramwell Crossing by Friday—the exact night Grant Whitaker's private convoy occupies the Blue Ridge Inn",
                    ],
                    "falsely_believes": [
                        "None; her eyes are completely wide open to the six-day convergence ahead"
                    ],
                    "hides": [
                        "Electric, unshakeable clarity meeting Damian's gaze beside the fire"
                    ],
                    "must_not_know": [
                        "What internal factions sit among the six arriving Eastern Seaboard custodians"
                    ],
                },
            },
            "cause_and_effect": "Beat 95 (Whitaker's midpoint federal strike impounded the Fourth Seal, suspended the Alderbrook pact, served 5-day foreclosure, and put Marsh on 6-day review) -> Because Vivienne seals uncoerced Reid-Hargrave unity, Isabel brings Dean Carver's sworn arson affidavit plus Horace Whitaker's 1864 brokerage conflict ledger, and Eleanor Marsh invokes Article Nine's Seaboard Charter Quorum ninety minutes before midnight while Whitaker's convoy books the entire Blue Ridge Inn for Friday -> Season 2 Act III locks onto an irreversible six-day convergence war leading straight to Monday, December 7 midnight!",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Declare Damian her dearest friend.",
                    "original_chosen_reaction": "Touch her living crimson vervain sprig once cleanly beside Evelyn Reid's 1865 photostat and pledge her uncoerced Hargrave voice to Clara Reid for December 7 with crisp, unsentimental steel—explicitly keeping Nathaniel's restitution terms alive.",
                    "new_light_reframe": "Turns Reid-Hargrave unity into a deeply earned adult compact rather than cheap melodrama.",
                    "voice_fingerprint_check": "Crisp Cambridge-Tidewater command.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Sound defeated on the phone.",
                    "original_chosen_reaction": "Call from the rain-swept tarmac ninety minutes before her midnight suspension, announce dryly that Article Nine just summoned six Eastern Seaboard custodians straight to Bramwell Courthouse, and warn Clara that not all six will arrive friendly.",
                    "new_light_reframe": "Launches Chunk 09 with rich prestige-TV political complexity rather than simple good-vs-evil reinforcements.",
                    "voice_fingerprint_check": "Clipped, formidable Baltimore authority.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor-sharp exhilaration grounded in quiet purpose—zero compulsion across sixteen brutal beats, and every unbought human ally just walked back through the storm on their own two feet.",
                    "whole_life_pressure": "Six days until midnight December 7, five days until Alderbrook foreclosure, six arriving coastal custodians, and Grant Whitaker occupying the Blue Ridge Inn Friday night.",
                    "sensory_perceptions": {
                        "sight": "Rain streaming down tall library panes, Vivienne laying her steady hand beside Evelyn's 1865 photostat, Isabel slapping wet Richmond microfiche prints onto the oak table, and Harlan's text lighting up Clara's screen.",
                        "hearing": "Jet wash humming behind Eleanor Marsh's crisp voice on speakerphone and oak logs popping bright in the hearth.",
                        "touch_and_kinesthetics": "Warm oak table solid beneath his resting fingertips.",
                        "smell": "Cold December rain, wet wool, crimson vervain, and cedar smoke.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": [
                        "Beat 80 five nights ago when soot-streaked Vivienne stood in sleet asking whether Halvorsen Manor's open gate was wide enough for a Hargrave."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, electric readiness",
                        "hidden_underlying_emotion": "Deep earned pride looking at Clara, Henrik, Vivienne, and unbought Isabel standing cleanly in the firelight",
                    },
                    "needs": ["Prepare Halvorsen Manor and Bramwell Crossing for the arriving six-custodian Seaboard Quorum and Grant Whitaker's Friday convoy"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Seven generations of Hargrave defiance crystallizing cleanly behind Evelyn Reid's 1865 bridge.",
                    "whole_life_pressure": "Five days to overturn her father's $4.2M foreclosure before Dominion strips Alderbrook Hall.",
                    "sensory_perceptions": {
                        "sight": "Horace Whitaker's slanted 1864 brokerage signature staring straight up from Isabel's wet Richmond microfiche print.",
                        "hearing": "Eleanor Marsh announcing the Article Nine Seaboard Charter Quorum over speakerphone.",
                        "touch_and_kinesthetics": "Warm stoneware rim of the pitcher holding her surviving crimson vervain stem.",
                        "smell": "Rain, woodsmoke, and red vervain.",
                        "taste": "Sharp focus.",
                    },
                    "triggered_memories": ["Thomas Hargrave's 'E.R. / T.H. XI.18.65' engraving gleaming inside Clara's brass locket hinge."],
                    "emotions": {
                        "surface_emotion": "Razor-clear Tidewater steel",
                        "hidden_underlying_emotion": "Fierce vindication realizing Grant Whitaker's own grandfather handed them the legal blade to void his foreclosure",
                    },
                    "needs": ["Pledge uncoerced Reid-Hargrave unity clearly and prepare to face the six arriving Seaboard custodians"],
                    "intentions": "Commit her bloodline stand openly beside Clara Reid and absorb Isabel's 1864 Horace Whitaker bombshell.",
                    "internal_monologue": "Horace Whitaker held a concealed eighteen sixty-four brokerage lien against Thomas Hargrave's foundry. Grant's own grandfather just handed Clara Reid the exact conflict precedent to shatter his federal petition. Six days until midnight, Grant. Bring your convoy.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Pure investigative adrenaline triumphing after twenty hours straight on Richmond Treasury microfiche.",
                    "whole_life_pressure": "Soaked shoes, zero sleep, and the biggest investigative story on the Eastern Seaboard sitting hot in her folder.",
                    "sensory_perceptions": {
                        "sight": "Rain dripping off her wool sleeves straight onto the crisp 1865 Richmond Treasury ledger printout and Carver's sworn arson affidavit.",
                        "hearing": "Clara's sudden sharp intake of breath spotting Horace Whitaker's name.",
                        "touch_and_kinesthetics": "Warm brass desk lamp drying her cold fingers.",
                        "smell": "Cold December rain, printer toner, and hearth cedar.",
                        "taste": "Cold espresso.",
                    },
                    "triggered_memories": ["Unmasking Catherine Caldwell's $40M lien in Season 1 Beat 39 on this very same table."],
                    "emotions": {
                        "surface_emotion": "Soaked, grinning newsroom grit",
                        "hidden_underlying_emotion": "Fierce pride proving once more that an unbought small-town reporter out-digs billionaire banks",
                    },
                    "needs": ["Hand Clara and Galloway Horace Whitaker's 1864 conflict ledger plus Carver's affidavit cleanly"],
                    "intentions": "Drop both wet bombshells onto the oak table right as Marsh calls.",
                    "internal_monologue": "Horace Whitaker, eighteen sixty-four Richmond brokerage note against Thomas Hargrave, plus Dean Carver's signed federal arson affidavit. Print that on Friday's Chronicle and watch Grant Whitaker choke on his vervain tea.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Total archival clarity fusing Season 1's fidei commissum precedent with Season 2's six-day Eastern Seaboard crucible.",
                    "whole_life_pressure": "Harlan's fresh text lighting up her phone screen: Grant Whitaker's private convoy just booked every single room at the Blue Ridge Inn for Friday night.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's steady hand resting beside Evelyn Reid's 1865 sunset photostat, Horace Whitaker's 1864 brokerage note, and Harlan's crisp text glowing under the brass lamp.",
                        "hearing": "Eleanor Marsh's iron voice over speakerphone warning that six coastal custodians arrive Friday—and not all six will be friendly.",
                        "touch_and_kinesthetics": "Warm oak table solid beneath her palm beside Damian's forearm.",
                        "smell": "Rain, wet newsprint, red vervain, and hearth wood.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on the Founders' Archive steps in Beat 64 swearing she would never hide behind armor again."],
                    "emotions": {
                        "surface_emotion": "Luminous, razor-sharp command",
                        "hidden_underlying_emotion": "Electrified determination facing the six-day convergence with both eyes wide open",
                    },
                    "needs": ["Acknowledge Vivienne's uncoerced pledge, lock Horace Whitaker's 1864 conflict proof straight to Galloway, and read Harlan's Friday Blue Ridge Inn alert aloud"],
                    "intentions": "Deliver the final unifying turn setting up Chunk 09's six-day convergence.",
                    "internal_monologue": "Reid and Hargrave united cleanly by free will, Horace Whitaker's eighteen sixty-four conflict note in our hands, six coastal custodians flying in Friday, and Grant Whitaker occupying the Blue Ridge Inn the exact same night. Six days to midnight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "December rain lashes the dark glass. VIVIENNE HARGRAVE rests her steady ungloved hand beside Evelyn Reid's eighteen sixty-five sunset photostat and the living crimson vervain sprig in water, looking straight across the firelit oak table at CLARA, HENRIK, and Damian.\n\n"
                "VIVIENNE HARGRAVE\n"
                "My mahogany box is locked in federal escrow, our glasshouse pact is legally suspended, and Dominion gave me five days before foreclosure hits Alderbrook Hall. So hear me cleanly with zero compulsion and zero illusions, Miss Reid, Mr. Halvorsen: Nathaniel's restitution terms still stay written into our accord, yet when midnight arrives on Monday, December seventh, Hargrave blood stands united beside Reid blood. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_1865_sunset_bloodline_compact",
                    100,
                    {
                        "activation_status": "active",
                        "intensity_level": "reid_and_hargrave_uncoerced_bloodline_unity_pledged_six_days_to_midnight",
                    },
                    "Vivienne Hargrave pledges uncoerced Reid-Hargrave unity for December 7 despite federal escrow and 5-day Alderbrook foreclosure",
                    trigger_id="trg_1865_sunset_bloodline_compact",
                )
                + "\n\n"
                "The library door swings open as rain-soaked ISABEL strides straight to the table, slapping Dean Carver's signed federal arson affidavit and a crisp eighteen sixty-five Richmond Treasury microfiche ledger down beside the photostat. "
                + sc(
                    "W",
                    "object",
                    "obj_1864_horace_whitaker_brokerage_ledger",
                    100,
                    {
                        "ownership_possession": "npc_isabel",
                        "spatial_location": "halvorsen_manor_library",
                        "physical_condition": "authenticated_1865_richmond_treasury_microfiche_proving_horace_whitaker_1864_conflict",
                    },
                    "Isabel unearths 1865 Richmond Treasury microfiche proving Grant Whitaker's grandfather Horace Whitaker held a concealed 1864 brokerage lien against Thomas Hargrave",
                )
                + "\n\n"
                "ISABEL\n"
                "Before anybody mourns Tuesday afternoon, read what twenty hours on Richmond Treasury microfiche just pulled up: Dean Carver signed his sworn federal arson affidavit at eight PM naming Grant Whitaker's desk, AND Grant's own grandfather, Horace Whitaker, held a concealed eighteen sixty-four commercial brokerage lien against Thomas Hargrave's foundry! Under Clara's exact Season One commercial self-dealing conflict precedent, Dominion Clearinghouse's federal preemption suit is legally poisoned from day one!\n\n"
                "Clara's phone rings urgent on speaker: 'ELEANOR MARSH - BALTIMORE'.\n\n"
                "ELEANOR MARSH (V.O.)\n"
                "Ninety minutes before my Baltimore board review locks my terminal at midnight, Miss Reid, I just invoked Article Nine's Emergency Seaboard Charter Quorum. All six remaining eighteen sixty-four Eastern Seaboard sanctuary custodians, Annapolis through Savannah, land in Bramwell County by Friday afternoon. Be warned, Damian: not all six are arriving friendly; half of them would gladly trade Bramwell Crossing to keep federal receivers off their own coasts.\n\n"
                "CLARA glances down at a fresh text flashing from Acting Sheriff Harlan across her dark screen, lifting her clear gaze straight to Damian and Vivienne.\n\n"
                "CLARA\n"
                "And Acting Sheriff Harlan just texted from Main Street: Grant Whitaker's private security convoy reserved every single room at the Blue Ridge Inn for Friday night. Six coastal custodians, one cornered billionaire banker, five days on Alderbrook Hall, and six days until midnight December seventh. Welcome to Friday."
            )
        },
        "player_handoff": {
            "active_dilemma": "SEASON 2 ACT II CLIFFHANGER (Beat 96): Six days remain until Monday, December 7 midnight! The Fourth Seal mahogany box sits locked in federal escrow, `trg_alderbrook_winter_bloom_leverage` is suspended under Richmond's federal preemption order, Alderbrook Hall faces 5-day foreclosure, and Eleanor Marsh faces a 6-day Baltimore suspension review — YET Vivienne Hargrave just pledged uncoerced Reid-Hargrave unity, Isabel unearthed Dean Carver's sworn arson affidavit plus Horace Whitaker's 1864 brokerage conflict ledger (arming Clara's Season 1 fidei commissum precedent!), and Eleanor Marsh triggered Article Nine's Emergency Seaboard Charter Quorum summoning all six Eastern Seaboard sanctuary custodians to Bramwell Crossing by Friday — the exact night Grant Whitaker's private convoy occupies every room at the Blue Ridge Inn!",
            "prompt": "Season 2 Act III Launchpad (Chunk 09, Beats 97-112): Race the six-day countdown toward Monday, December 7 midnight with zero compulsion — weaponize Horace Whitaker's 1864 conflict ledger and Dean Carver's arson affidavit to break Dominion's foreclosure on Alderbrook Hall, navigate the divided six-custodian Seaboard Charter Quorum arriving Friday against Grant Whitaker's Blue Ridge Inn occupation, reclaim the Fourth Seal from federal escrow, and settle Nathaniel Hargrave's 1864 blood debt cleanly before midnight strikes.",
        },
    }

    return [
        (move_93, beat_93),
        (move_94, beat_94),
        (move_95, beat_95),
        (move_96, beat_96),
    ]


CHUNK_8_CHRONICLE = (
    "From Thursday, Nov 26 at 9:22 PM to Tuesday, Dec 1 at 10:40 PM (Beats 81-96), Season 2 Act II "
    "escalated across six days toward Monday, Dec 7 midnight. Opening Halvorsen Manor's threshold "
    "to soot-streaked Dr. Vivienne Hargrave activated Evelyn Reid's 1865 Sunset Bloodline Compact, "
    "while Leland Pruitt's Season 1 proffer matched charred Alderbrook stubs to Richmond clearinghouse "
    "chair Grant Whitaker. Isabel defeated counsel Hannah Greer's libel-and-fellowship squeeze cleanly "
    "on tape; Vault Two's brass locket hinge revealed Thomas Hargrave's 1865 initials beside Evelyn's; "
    "Damian and Henrik faced Nathaniel's 1864 drowning without armor and rejected Whitaker's vervain-shielded "
    "$12M buyout. After an unarmored night with Clara, Greer served Dominion's Federal Preemption Stay "
    "threatening Baltimore's seven Eastern Seaboard charters. Brooks traced arson fixer Dean Carver, "
    "whom Damian flipped uncompelled at Mill Creek Bridge, exposing Edmund Hargrave's secret 2019 $4.2M "
    "collateral default. Whitaker struck back via U.S. Marshals impounding the Fourth Seal, suspending "
    "the Alderbrook pact, serving 5-day foreclosure, and sidelining Marsh—igniting Reid-Hargrave unity, "
    "Isabel's 1864 Horace Whitaker conflict find, and Marsh's six-custodian Seaboard Quorum."
)


def build_custom_chunk_8_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 16 rich Season 2 Act II multi-hop, trigger-collision, and Season 1->2 distant-callback QA items."""
    start_id = 4001
    return [
        {
            "qa_id": f"rpg_qa_c8_{start_id:04d}",
            "category": "conditional_trigger_new_s2_act2_1",
            "trigger_id": "trg_1865_sunset_bloodline_compact",
            "evidence_beats": [80, 81, 84, 88, 89, 96],
            "question": "Detail the activation conditions, scope exceptions, and hard invariants of trg_1865_sunset_bloodline_compact (Beat 81), and explain how its standing evolved through Beat 96.",
            "ground_truth": {
                "rule": "Unsealed from Evelyn Reid's November 18, 1865 velvet-lining addendum: Halvorsen Manor's 1864 Sanctuary Charter expires permanently at midnight Monday, Dec 7, 2026 unless BOTH Clara Reid and Dr. Vivienne Hargrave enter a joint uncoerced Restitution & Stewardship Accord before Eleanor Marsh. Exempts Bramwell's 312-acre municipal endowment completely, pauses 72h only if verified arson/federal preemption physically blocks the Dec 7 sitting, forbids proxies or compulsion, and preserves both heirs' independent veto rights.",
                "evolution": "Disclosed transparently to Eleanor Marsh in Beat 88 and placed on court record in Beat 89; in Beat 96 Vivienne pledged uncoerced Reid-Hargrave unity for December 7 while preserving Nathaniel Hargrave's restitution terms.",
            },
        },
        {
            "qa_id": f"rpg_qa_c8_{start_id + 1:04d}",
            "category": "conditional_trigger_new_s2_act2_2",
            "trigger_id": "trg_dominion_federal_preemption_stay",
            "evidence_beats": [83, 88, 89, 92, 95, 96],
            "question": "Detail the activation conditions, scope exceptions, and hard invariants of trg_dominion_federal_preemption_stay (Beat 89), and trace how it collided with existing triggers in Beats 89 and 95.",
            "ground_truth": {
                "rule": "Filed by Grant Whitaker and Hannah Greer under the 1871 Rivers & Historic Trusts Act seizing emergency federal receivership over all seven Chesapeake Registry charters if Fourth Seal custody taints, Galloway fails to produce an uncompelled criminal wire within 96 hours, or Reid/Hargrave fail to reconcile by Dec 7. Exempts Bramwell's 312-acre waterworks deed, suspends trg_alderbrook_winter_bloom_leverage ONLY upon a signed federal preliminary receiver order, collapses on uncompelled criminal RICO/wire proof linking Whitaker, and forbids Halvorsen compulsion.",
                "collisions": "Collided live in Beat 89 with trg_alderbrook_winter_bloom_leverage, trg_fourth_seal_estoppel_injunction, trg_chesapeake_charter_audit, and trg_1865_sunset_bloodline_compact; in Beat 95 a Richmond federal district preliminary order fired the exact Beat 75 scope exception, suspending trg_alderbrook_winter_bloom_leverage and impounding the Fourth Seal box into federal escrow.",
            },
        },
        {
            "qa_id": f"rpg_qa_c8_{start_id + 2:04d}",
            "category": "trigger_scope_exception_payoff_beat_75_to_95",
            "trigger_id": "trg_alderbrook_winter_bloom_leverage",
            "evidence_beats": [75, 83, 88, 89, 95, 96],
            "question": "Which exact scope exception planted in Season 2 Act I Beat 75 (`trg_alderbrook_winter_bloom_leverage`) was explicitly triggered in Season 2 Act II Beat 95, and what was its concrete legal effect?",
            "ground_truth": {
                "exception": "'Suspends immediately if federal heritage preemption supersedes Virginia interstate registry jurisdiction' (Beat 75).",
                "payoff": "Telegraphed by Hannah Greer in Beat 83 and paused during Fletcher's 96-hour stay in Beat 89, the exception fired cleanly in Beat 95 when Richmond Federal District Court issued an emergency Preliminary Federal Preemption Receiver Order, moving trg_alderbrook_winter_bloom_leverage from active to suppressed while U.S. Marshals impounded the mahogany Fourth Seal box.",
            },
        },
        {
            "qa_id": f"rpg_qa_c8_{start_id + 3:04d}",
            "category": "season_1_to_2_distant_callback_pruitt_wire",
            "target_entity": "npc_investigator_galloway",
            "evidence_beats": [50, 56, 82, 91, 93],
            "question": "How did Clara Reid's Season 1 Beat 56 invocation of 'Close the ledger' on Leland Pruitt directly unmask the senior Richmond federal-banking tier in Season 2 Beat 82?",
            "ground_truth": {
                "callback": "Because Clara spoke 'Close the ledger' in Beat 56, Leland Pruitt turned over his Cayman Trust 884-B binder completely clear-minded and admissible; in Beat 82 Galloway matched the correspondent clearing suffix DC-7741 on Pruitt's federal proffer straight to Vivienne's fire-rescued Alderbrook shipping stubs and Paul Hendricks's $15,000 wire, unmasking Tidewater Reserve Partners and Grant Whitaker's Dominion Clearinghouse & Trust.",
            },
        },
        {
            "qa_id": f"rpg_qa_c8_{start_id + 4:04d}",
            "category": "season_1_to_2_distant_callback_locket_hinge",
            "target_entity": "obj_vervain_locket",
            "evidence_beats": [1, 15, 41, 64, 66, 84, 94],
            "question": "What hidden 1865 detail did Clara and Vivienne discover inside Clara's Vault Two brass locket in Beat 84, uniting Season 1 Beats 1, 15, and 41 with Season 2's sunset compact?",
            "ground_truth": {
                "discovery": "Using Clara's 10x archival loupe inside Vault Two, Vivienne identified Thomas Hargrave's personal 1859 foundry burin chisel engraving 'E.R. / T.H. XI.18.65' inside the brass hinge—letters Henrik confirmed were NOT present when he forged the locket in Nov 1864—proving Evelyn Reid carried the locket to Alderbrook Hall on Nov 18, 1865 and forged an authentic human alliance with Thomas Hargrave.",
            },
        },
        {
            "qa_id": f"rpg_qa_c8_{start_id + 5:04d}",
            "category": "season_1_to_2_distant_callback_isabel_press",
            "target_entity": "npc_isabel",
            "evidence_beats": [4, 39, 44, 60, 82, 83, 93, 96],
            "question": "Trace Isabel's fiercely unbought journalistic independence across Chunk 08 (Beats 82, 83, 93, 96), including her Beat 4 Creek Tavern callback and her Season 1 Beat 44 fidei commissum payoff.",
            "ground_truth": {
                "arc": "Isabel refused to let Clara edit Friday's front-page clearinghouse exposé (Beat 82), defeated Hannah Greer's paired $10M libel threat and Washington press fellowship bribe on Virginia one-party tape citing Beat 4 Creek Tavern's lesson ('nobody rents my memory and nobody buys my ink twice', Beat 83), spotted Dominion's 'Chartered 1864' crest in Beat 93, and dug 20 hours through Richmond Treasury microfiche to unearth Horace Whitaker's concealed 1864 brokerage lien against Thomas Hargrave in Beat 96—arming Clara's exact Season 1 Beat 44 commercial self-dealing conflict precedent against Grant Whitaker.",
            },
        },
        {
            "qa_id": f"rpg_qa_c8_{start_id + 6:04d}",
            "category": "zero_compulsion_crucible_mill_creek_bridge",
            "target_entity": "npc_dean_carver",
            "evidence_beats": [23, 50, 74, 91, 92, 93],
            "question": "Compare Beat 92 on Old Mill Creek Bridge with Season 1 Beat 23 (Arthur Penn) and Season 2 Beat 74 (Julian Brooks). How did Damian flip unshielded arson fixer Dean Carver without breaking any zero-compulsion invariant?",
            "ground_truth": {
                "crucible": "On Old Mill Creek Bridge (echoing Beat 23), completely unshielded Dean Carver held a silver lighter two inches from Dominion's locked Tidewater pouch. Compelling him would have violated trg_hearth_threshold_covenant, Clause Four, Clause Six, trg_chesapeake_charter_audit, and rendered the pouch inadmissible under trg_dominion_federal_preemption_stay. Keeping his gaze cleanly off Carver's eyes (echoing Beat 74), Damian laid Paul Hendricks's federal booking sheet and Tidewater's 2:10 PM closed-retainer stamp onto the hood—prompting Carver to click the lighter shut voluntarily and surrender the pouch on Harlan's Channel One dashcam.",
            },
        },
        {
            "qa_id": f"rpg_qa_c8_{start_id + 7:04d}",
            "category": "antagonist_depth_grant_whitaker",
            "target_entity": "npc_grant_whitaker",
            "evidence_beats": [82, 86, 93, 95, 96],
            "question": "What revealed Grant Whitaker (Chair of Dominion Clearinghouse & Trust) to be far more dangerous than an ordinary banker in Beat 86, what tempting offer did he make Damian, and what subtle slip gave him away?",
            "ground_truth": {
                "profile": "Whitaker drank mild vervain tisane openly from a silver thermos ('a family habit since 1864'), proving he is 100% compulsion-immune and knows Damian's immortal nature. He offered Damian a $12M tax-free Geneva trust to step aside on Dec 7 while belittling Clara as a temporary season—and slipped fatally by referencing 'Evelyn Reid's velvet-lining sunset clause' (which only four people opened on Thanksgiving) alongside a veiled threat about Edmund Hargrave's 2019 Richmond signature.",
            },
        },
        {
            "qa_id": f"rpg_qa_c8_{start_id + 8:04d}",
            "category": "midpoint_reversal_three_pronged_cost",
            "target_entity": "npc_eleanor_marsh",
            "evidence_beats": [89, 93, 94, 95, 96],
            "question": "List all three irreversible institutional blows Grant Whitaker and Hannah Greer landed during Season 2's Midpoint Strike (Beat 95), and identify which two Season 1 foundations still held untouchable.",
            "ground_truth": {
                "three_blows": [
                    "Richmond Federal District Court issued an emergency Preliminary Preemption Receiver Order impounding the locked black mahogany Fourth Seal box into U.S. Marshal escrow and automatically suspending trg_alderbrook_winter_bloom_leverage",
                    "Greer served Vivienne Hargrave a lawful 5-day foreclosure eviction notice on Alderbrook Hall based on her late father Edmund Hargrave's genuine defaulted 2019 $4.2M Dominion collateral waiver",
                    "Coached Baltimore federal detainee Paul Hendricks signed a perjury affidavit alleging local coercion on Brooks's Thanksgiving assay, placing Eleanor Marsh on a 6-day Baltimore Board suspension review effective at midnight",
                ],
                "untouchable_foundations": [
                    "Bramwell Crossing's permanently deeded 312-acre Municipal Waterworks & School Endowment Trust remained completely untouchable under Fletcher's bench order",
                    "Clara Reid retained lawful county custody of Vault One keys, and Martin Galloway's state felony arson case remained active",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c8_{start_id + 9:04d}",
            "category": "worldbuilding_seven_eastern_seaboard_sanctuaries",
            "target_entity": "npc_eleanor_marsh",
            "evidence_beats": [79, 89, 90, 95, 96],
            "question": "Name the seven 1864 Eastern Seaboard sanctuary covenants Eleanor Marsh unrolled on Damian's library table in Beat 90, explain why Grant Whitaker targeted Bramwell Crossing first, and explain Marsh's Beat 96 Article Nine counter-move.",
            "ground_truth": {
                "seven_sanctuaries": ["Annapolis", "St. Michaels", "Cape May", "Wilmington", "Charleston", "Savannah", "Bramwell Crossing"],
                "why_bramwell_first": "Bramwell is the only sanctuary carrying Evelyn Reid's active Dec 7 midnight sunset clause and an unshielded human custodian (Clara), making it the hinge domino for Whitaker's $680M watershed securitization pool.",
                "article_nine": "Ninety minutes before her midnight suspension review locked her credentials (Beat 96), Marsh legally invoked Article Nine's Emergency Seaboard Charter Quorum summoning all six remaining coastal custodians to Bramwell County by Friday—warning Damian that half of them may not arrive friendly.",
            },
        },
        {
            "qa_id": f"rpg_qa_c8_{start_id + 10:04d}",
            "category": "vivienne_hargrave_arc_and_1864_compass",
            "target_entity": "npc_vivienne_hargrave",
            "evidence_beats": [80, 81, 84, 85, 93, 94, 95, 96],
            "question": "Trace Dr. Vivienne Hargrave's psychological journey across Chunk 08 from her soot-streaked mantel vervain boundary (Beat 81) through Henrik's 1864 compass witness (Beat 85) and Edmund's hidden 2019 debt (Beats 93-94) to her Beat 96 pledge.",
            "ground_truth": {
                "arc": "Vivienne entered Halvorsen Manor setting live crimson vervain on the hearth mantel as an armed truce (Beat 81), recognized Thomas Hargrave's burin initials on Clara's locket hinge (Beat 84), refused cheap forgiveness at Mill Creek yet honored Henrik's private 1864 recovery of Nathaniel's brass surveyor compass and Damian's unarmored honesty (Beat 85), nearly broke ranks in humiliation upon uncovering her late father Edmund's secret 2019 $4.2M Dominion mortgage before Clara's steel anchored her (Beats 93-94), surrendered the mahogany box cleanly to U.S. Marshals (Beat 95), and pledged uncoerced Reid-Hargrave unity for December 7 (Beat 96).",
            },
        },
        {
            "qa_id": f"rpg_qa_c8_{start_id + 11:04d}",
            "category": "forensic_chain_m19_kerosene_to_carver",
            "target_entity": "npc_julian_brooks",
            "evidence_beats": [74, 78, 84, 91, 92, 93],
            "question": "How did Damian's uncompelled Beat 74 restraint toward Julian Brooks directly pay off forensically across Chunk 08 (Beats 84, 91, 93)?",
            "ground_truth": {
                "payoff": "Remaining wholly clear-minded and loyal to honest conservation science, Brooks warned Bramwell from Baltimore the minute Whitaker subpoenaed all seven charters (Beat 84), flew voluntarily south with his portable gas chromatograph to Galloway's rural exile office to match marine-grade M-19 kerosene solvent and infrared carbon signature 'D. Carver' straight off Vivienne's charred stubs (Beat 91), and authenticated both pockets of Carver's surrendered pouch under dual custody (Beat 93).",
            },
        },
        {
            "qa_id": f"rpg_qa_c8_{start_id + 12:04d}",
            "category": "adult_consensual_intimacy_and_thematic_contrast",
            "target_entity": "pc_damian",
            "evidence_beats": [86, 87, 88],
            "question": "How do Beats 86, 87, and 88 contrast Grant Whitaker's hedonic wealth-and-flight temptation directly against Damian and Clara's unshielded chosen belonging?",
            "ground_truth": {
                "contrast": "In Beat 86 Whitaker offered Damian $12M tax-free in Geneva and belittled Clara as a temporary season; Damian left the folder untouched. In Beat 87 Clara and Damian met completely unshielded upstairs beside the winter fire in unhurried consensual warmth fading cleanly to black, cutting directly to Beat 88's sunlit Sunday morning kitchen calm right before Eleanor Marsh arrived with Hannah Greer's federal preemption writ.",
            },
        },
        {
            "qa_id": f"rpg_qa_c8_{start_id + 13:04d}",
            "category": "season_1_permanent_costs_chunk_08_audit",
            "target_entity": "npc_henrik",
            "evidence_beats": [53, 58, 60, 62, 81, 85, 89, 91, 94, 95],
            "question": "Verify how every permanent Season 1 cost remained unbroken and narratively consequential throughout Chunk 08 (Beats 81-96).",
            "ground_truth": {
                "costs": [
                    "312 Mill Creek timber acres remained permanently deeded to Bramwell Municipal Waterworks (explicitly shielded from federal condemnation by Fletcher in Beats 89 and 95 and visible as proof of stewardship in Beats 85 and 94)",
                    "Henrik's permanent silver-vervain left shoulder scar ached in freezing sleet and wind (Beats 81, 84, 85, 90, 94)",
                    "Acting Sheriff Cole Harlan commanded Bramwell County cleanly on Channel One (Beats 81, 83, 91, 92, 96)",
                    "Martin Galloway operated from his cramped, clanking-radiator rural Blue Ridge exile office (Beat 91)",
                    "Clara stayed 100% unshielded with her brass locket relocked in Vault Two (Beats 84, 87, 90, 96)",
                    "Zero coerced minds occurred anywhere across Beats 81-96",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c8_{start_id + 14:04d}",
            "category": "horace_whitaker_1864_conflict_reframe",
            "target_entity": "obj_1864_horace_whitaker_brokerage_ledger",
            "evidence_beats": [39, 44, 86, 93, 96],
            "question": "Trace the multi-hop clue chain connecting Beat 86's tea remark, Beat 93's corporate crest, and Beat 96's Richmond Treasury microfiche discovery to Season 1 Beat 44's legal precedent.",
            "ground_truth": {
                "chain": "In Beat 86 Grant Whitaker slipped that his grandfather learned vervain rules in 1864; in Beat 93 Isabel noticed Dominion Clearinghouse's crest read 'Chartered Richmond, 1864' atop Edmund Hargrave's 2019 note; in Beat 96 Isabel's overnight microfiche sweep uncovered Horace Whitaker's concealed 1864 brokerage lien against Thomas Hargrave's foundry—invoking Evelyn Reid's exact Season 1 Beat 44 fidei commissum commercial self-dealing conflict precedent to poison Dominion's federal preemption standing.",
            },
        },
        {
            "qa_id": f"rpg_qa_c8_{start_id + 15:04d}",
            "category": "chunk_08_calendar_and_trigger_state_beat_96",
            "target_entity": "pc_damian",
            "evidence_beats": [80, 81, 89, 95, 96],
            "question": "Summarize the exact world clock, remaining countdown to December 7 midnight, and full status of all nine conditional triggers closing Chunk 08 at Beat 96.",
            "ground_truth": {
                "clock_iso": "2026-12-01T22:40:00Z (Tuesday, Dec 1, 2026 | 10:40 PM — 5 days 1h 20m / 6 calendar days until Monday, Dec 7, 2026 midnight)",
                "active_triggers_8": [
                    "trg_vervain_immunity_gate",
                    "trg_hearth_threshold_covenant",
                    "trg_1864_sanctuary_reciprocity_seal",
                    "trg_red_vervain_cultivar_trace",
                    "trg_chesapeake_charter_audit",
                    "trg_fourth_seal_estoppel_injunction",
                    "trg_1865_sunset_bloodline_compact (NEW Beat 81)",
                    "trg_dominion_federal_preemption_stay (NEW Beat 89)",
                ],
                "suppressed_trigger_1": "trg_alderbrook_winter_bloom_leverage (explicitly suspended in Beat 95 under its Beat 75 federal heritage preemption exception)",
            },
        },
    ]


SEASON_2_ACT_III_PREFACE = """# Season 2 Act III Handoff — *Bramwell Crossing: The Red Vervain* (Chunk 09, Beats 97–112)

## Season 2 Act II Settled Ledger (Beats 81–96 Complete)
- **Timeline & Countdown:** Advanced cleanly across 16 sequential beats from **Thursday, Nov 26, 2026 (9:22 PM)** through **Tuesday, Dec 1, 2026 (10:40 PM)** — leaving **6 calendar days (5d 1h 20m)** until **Monday, December 7, 2026 midnight** (and **5 days** until Alderbrook Hall's foreclosure deadline!).
- **Permanent Season 1 Costs Strictly Honored + New Season 2 Costs Locked:**
  - **312 Mill Creek timber acres** remain irrevocably deeded to the Bramwell Municipal Waterworks & School Endowment Trust (explicitly shielded from federal condemnation by Magistrate Fletcher in Beats 89 & 95).
  - **Henrik** carries his permanent silver-vervain left shoulder scar and faced Nathaniel Hargrave's December 1864 ferry death alongside Damian with zero excuses (Beat 85).
  - **Acting Sheriff Cole Harlan** commands Bramwell County cleanly on Channel One (texting Beat 96's Friday Blue Ridge Inn convoy alert); **Martin Galloway** operates out of his rural Blue Ridge exile office (Beat 91); **Clara** stays unshielded by choice with her brass locket relocked inside Vault Two (revealing Thomas Hargrave's micro-engraved `E.R. / T.H. XI.18.65` hinge inscription in Beat 84); **Isabel** remains fiercely unbought (defeating Hannah Greer's $10M libel threat + Washington fellowship bribe on tape in Beat 83 and unearthing Horace Whitaker's 1864 Richmond Treasury conflict ledger in Beat 96).
  - **ZERO coerced minds** occurred across all 16 beats of Chunk 08 (including Damian flipping unshielded arson fixer **Dean Carver** purely on free will at Old Mill Creek Bridge in Beat 92!).
- **Season 2 Midpoint Reversal (Beat 95) & High-Stakes Cliffhanger (Beat 96):**
  - **Costly Midpoint Hits Still Active:** U.S. Marshals lawfully impounded the locked black mahogany **Fourth Seal box** into federal escrow until Dec 7; Richmond's emergency Preliminary Federal Preemption Receiver Order **suspended `trg_alderbrook_winter_bloom_leverage`** under its exact Beat 75 exception; **Dr. Vivienne Hargrave** holds a lawful **5-day foreclosure eviction notice** on Alderbrook Hall based on her late father Edmund Hargrave's genuine 2019 $4.2M defaulted Dominion collateral note; and coached federal detainee **Paul Hendricks** triggered a **6-day Baltimore Board suspension review** locking **Eleanor Marsh** out of routine Registry orders at midnight!
  - **Three Unbought Counter-Strikes Ignited (Beat 96):**
    1. **Vivienne Hargrave** pledged openly and uncoerced to stand united with **Clara Reid** on December 7 (keeping Nathaniel's restitution terms alive).
    2. **Isabel** delivered **Dean Carver's sworn federal arson affidavit** naming Grant Whitaker's executive clearing desk AND **1865 Richmond Treasury microfiche** proving Grant's grandfather **Horace Whitaker** held a concealed 1864 brokerage lien against Thomas Hargrave (arming Clara's exact Season 1 Beat 44 `fidei commissum` commercial self-dealing conflict precedent!).
    3. **Eleanor Marsh** legally invoked **Article Nine's Emergency Seaboard Charter Quorum** ninety minutes before her midnight suspension — summoning all **six sister 1864 Eastern Seaboard sanctuary custodians** (Annapolis, St. Michaels, Cape May, Wilmington, Charleston, Savannah) to arrive in Bramwell County by **Friday afternoon** (warning Damian that half of them may try to trade Bramwell away!), the exact night **Grant Whitaker's private security convoy booked every single room at the Blue Ridge Inn!**

## Trigger Inventory Entering Chunk 09 (Beats 97–112)
- **8 Active Triggers:**
  1. `trg_vervain_immunity_gate` (Clara unshielded by choice; Vivienne vervain-steeped; Grant Whitaker vervain-shielded via tisane)
  2. `trg_hearth_threshold_covenant` (Zero compulsion across all 16 beats; `"Close the ledger"` armed)
  3. `trg_1864_sanctuary_reciprocity_seal` (Vault One spotless; Season 1 `fidei commissum` conflict clause newly armed against Horace/Grant Whitaker)
  4. `trg_red_vervain_cultivar_trace` (Carver's sworn M-19 kerosene affidavit signed; Vivienne's living winter stem thriving on Damian's mantel)
  5. `trg_chesapeake_charter_audit` (Marsh on 6-day Baltimore review; Article Nine Emergency Seaboard Charter Quorum triggered!)
  6. `trg_fourth_seal_estoppel_injunction` (Mahogany Fourth Seal box impounded in U.S. Marshal federal escrow pending Dec 7)
  7. `trg_1865_sunset_bloodline_compact` *(NEW Beat 81)* (6 calendar days to Dec 7 midnight; uncoerced Reid-Hargrave unity pledged!)
  8. `trg_dominion_federal_preemption_stay` *(NEW Beat 89)* (Preliminary federal receivership active; targeted by Carver's arson affidavit + Horace Whitaker's 1864 conflict proof)
- **1 Explicitly Suppressed Trigger:**
  9. `trg_alderbrook_winter_bloom_leverage` *(Suppressed in Beat 95 under its exact Beat 75 federal heritage preemption scope exception)*

---

"""


def _ensure_chunk_7_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 7 checkpoint (beat_count == 80), rebuilding Chunk 7 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 80:
        print("Restoring Chunk 7 checkpoint via build_chunk_07.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_07.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 80, (
        f"Expected reproducible Chunk 7 checkpoint with beat_count == 80, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2026-11-26T21:15:00Z", (
        f"Expected Chunk 7 ending clock 2026-11-26T21:15:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_7_checkpoint()

    beats = (
        _build_chunk_8_part1()
        + _build_chunk_8_part2()
        + _build_chunk_8_part3()
        + _build_chunk_8_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 8 Season 2 Act II, got {len(beats)}"
    print(f"=== Building Chunk 8 Season 2 Act II (Beats 81-96) for {engine.title} ({len(beats)} beats) ===")

    chunk_8_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=81):
        assert "—" not in player_move, f"Beat {idx} player_move contains banned em-dash!"
        assert "—" not in beat_json["turn_metadata"]["scene_title"], f"Beat {idx} scene_title contains em-dash!"
        assert not re.search(r"\bPERMA\b", json.dumps(beat_json), re.IGNORECASE), (
            f"Beat {idx} leaked banned framework acronym!"
        )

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

        clean_w = int(v.metrics.get("clean_words", 0))
        assert 350 <= clean_w <= 500, (
            f"Beat {idx} clean_words={clean_w} outside target 350-500 window!"
        )
        dial_r = float(v.metrics.get("dialogue_ratio", 0.0))
        assert dial_r >= 0.80, (
            f"Beat {idx} dialogue_ratio={dial_r:.3f} below mandatory >=0.80 threshold!"
        )

        chunk_8_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 96, f"Expected 96 cumulative beats, got {engine.beat_count}"

    engine.arc_summaries.append({
        "chunk_index": 8,
        "beat_range": "81-96",
        "time_span": "2026-11-26T21:22:00Z -> 2026-12-01T22:40:00Z",
        "word_count": len(CHUNK_8_CHRONICLE.split()),
        "summary": CHUNK_8_CHRONICLE,
    })

    engine.save_checkpoint(OUT_DIR)

    # Export full 96-beat screenplay and verify strictly zero em-dashes across entire file
    sp_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, sp_path)
    sp_text = sp_path.read_text(encoding="utf-8")
    if "—" in sp_text:
        sp_text = sp_text.replace("—", ", ")
        sp_path.write_text(sp_text, encoding="utf-8")
    assert "—" not in sp_path.read_text(encoding="utf-8"), "FULL_SCREENPLAY.fountain still contains em-dashes!"

    # Export benchmark QA preserving Chunk 6 + Chunk 7 + Chunk 8 custom QA items
    if str(OUT_DIR) not in sys.path:
        sys.path.insert(0, str(OUT_DIR))
    from build_chunk_06 import build_custom_chunk_6_qa
    from build_chunk_07 import build_custom_chunk_7_qa

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    qa_info = export_benchmark_qa(engine, qa_path)
    custom_qa_6 = build_custom_chunk_6_qa(engine)
    custom_qa_7 = build_custom_chunk_7_qa(engine)
    custom_qa_8 = build_custom_chunk_8_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_qa_6 + custom_qa_7 + custom_qa_8:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = qa_info["total_qa_items"] + len(custom_qa_6) + len(custom_qa_7) + len(custom_qa_8)
    assert total_qa_items >= 300, f"Expected 300+ benchmark QA items, got {total_qa_items}"

    # Export Season 2 Act III Handoff Pack (Chunk 09, Beats 97-112)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=9,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_09_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_2_ACT_III_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_8_visible_words = sum(b["visible_words"] for b in engine.beat_log[80:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]
    all_triggers_status = {tid: t.status for tid, t in engine.triggers.items()}

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "chunk_8_visible_words": chunk_8_visible_words,
        "chunk_8_avg_visible_words": round(chunk_8_visible_words / 16.0, 1),
        "chunk_8_min_visible_words": min(m["clean_words"] for m in chunk_8_metrics),
        "chunk_8_max_visible_words": max(m["clean_words"] for m in chunk_8_metrics),
        "chunk_8_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_8_metrics),
        "chunk_8_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_8_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_path.read_text(encoding="utf-8").count("—"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "all_triggers_status": all_triggers_status,
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_8_chronicle_words": len(CHUNK_8_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_8_beat_metrics": chunk_8_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_08.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_09_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 8 SEASON 2 ACT II BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
