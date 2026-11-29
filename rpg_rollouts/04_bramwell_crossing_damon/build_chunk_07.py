"""Build Chunk 7 -- Season 2 Act I: The James River Glasshouse & Fourth Seal (Beats 65-80)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 6 Season 1 Finale checkpoint
(`beat_count == 64` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 6 if needed), advances 16 sequential beats
(Beats 65-80) from Monday, Nov 23, 2026 through Thursday, Nov 26, 2026,
validates every beat with zero errors, zero warnings, 350-500 visible
screenplay words, and >=0.80 dialogue ratio, folds world/mind/narrative state
deterministically, appends a ~140-word Chunk 7 chronicle summary to
`engine.arc_summaries`, and exports:
  - world_state.json (80 cumulative beats)
  - beats.jsonl (80 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 80 beats, zero em-dashes)
  - benchmark_qa.jsonl (cumulative auto + Season 1->2 distant-callback & trigger QA items)
  - chunk_08_handoff.md (Season 2 Act II handoff brief for Beats 81-96)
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


def _build_chunk_7_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 65-68 (Season 2 Opening: Tidewater Trace, Isabel's Report, 1864 Cracks, Early Baltimore Arrival)."""

    # =========================================================================
    # BEAT 65: White Oak and Tidewater Clay (Monday, Nov 23, 2026 | 8:10 AM)
    # =========================================================================
    move_65 = (
        "Two weeks after our rainy Sunday night on the Archive steps, I fast-forward to "
        "eight-ten Monday morning on Halvorsen Manor's frost-silvered west portico, holding "
        "a mortised white-oak beam steady so Henrik does not have to lift past his scarred "
        "left shoulder while fresh municipal boundary markers gleam along the three hundred "
        "and twelve ceded Mill Creek timber acres below us. Taking a warm mug of black coffee "
        "from unshielded Clara as Acting Sheriff Cole Harlan's clean county cruiser crunches "
        "up the gravel drive, I lower my wooden mallet onto the sawhorse and ask Harlan dryly "
        "whether Baltimore sent a fruit basket or whether Martin Galloway finally traced that "
        "frost-hardy red vervain sixty miles east."
    )
    beat_65 = {
        "turn_metadata": {
            "beat_id": 65,
            "scene_title": "White Oak and Tidewater Clay",
            "location_id": "loc_halvorsen_manor_west_portico",
            "in_world_timestamp": "2026-11-23T08:10:00Z",
            "in_world_day_label": "Monday, Nov 23, 2026 | 8:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "14 days 9 hours 25 minutes",
            "calendar_check": "SEASON 2 OPENING TIME-SKIP: Advances monotonically +14d 9h 25m from Sunday 2026-11-08T22:45:00Z (Beat 64) to Monday 2026-11-23T08:10:00Z (two weeks before Eleanor Marsh's Dec 7 statutory deadline); grounded at Halvorsen Manor's rebuilt west portico.",
            "why_cut_here": "Re-anchors every permanent Season 1 cost visually in crisp November daylight (ceded 312-acre municipal boundary markers, Henrik's scarred stiff shoulder on white-oak carpentry, Clara unshielded by choice, Harlan as Acting Sheriff), launches both Season 2 threads via Harlan's delivery of Galloway's lab trace and Isabel's Goochland voice memo, and cuts right when Henrik goes conspicuously rigid at the surname Hargrave.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Acting Sheriff Cole Harlan wants Damian, Clara, and Henrik briefed cleanly on Galloway's Tidewater soil trace and Isabel's independent Goochland trip before trouble crosses county lines; Clara wants to know why Henrik just went dead quiet at the name Alderbrook Hall.",
                    "what_if_they_fail": "If the Halvorsens hide an old 1864 Tidewater history from Clara again, they fracture the exact transparency covenant holding Bramwell Crossing together.",
                    "why_now": "Fourteen days remain until Eleanor Marsh's December 7 interstate audit, and Isabel just drove sixty miles east into Alderbrook Hall's gates alone.",
                },
                "value_charge_flip": "autumn_peace: settled_craft -> first_tidewater_faultline",
                "active_opposition_and_clock": "14 days to Eleanor Marsh's December 7 Chesapeake Preservation Registry audit; Isabel entering Dr. Vivienne Hargrave's Goochland botanical estate at noon.",
                "someone_behaves_badly": "Henrik freezes at the surname Hargrave and abruptly changes the subject back to oak mortise joints rather than answering Clara's direct look, testing trg_hearth_threshold_covenant's 1864 transparency clause.",
            },
            "core_problem": "Two weeks of honest carpentry and ordinary quiet made Halvorsen Manor feel finally settled, yet a single Tidewater estate name just exposed a December 1864 ledger neither brother ever laid before Clara.",
            "pressure_and_dilemma": "Admitting why they know Alderbrook Hall forces Henrik and Damian to unearth a dark December 1864 blood debt; stalling risks breaking Clara's explicit covenant right before Baltimore arrives.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's brass vervain locket remains locked inside Vault Two by free choice; her blood is completely clear on the sunny porch.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "First subtle Season 2 strain: the covenant mandates full transparency on 1864 records, yet Henrik instinctively deflects when Harlan names Alderbrook Hall.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Zero coerced minds exist in Bramwell Crossing; Harlan runs his county office entirely on clean lawful procedure.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "ACTIVE SEASON 2 LAUNCH: Galloway's state geological isotope assay pins the frost-hardy red-vervain clay directly to Alderbrook Hall in Goochland County, where Isabel secured a noon press gate pass with botanist Dr. Vivienne Hargrave.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "14 days remaining until Eleanor Marsh's December 7 interstate audit; zero Halvorsen compulsion permitted during the entire 30-day window.",
                },
            ],
            "who_knows_what": {
                "npc_deputy_harlan": {
                    "knows": [
                        "Bramwell County hired two clean deputies last week and municipal waterworks revenue is rock solid thanks to the 312-acre timber endowment",
                        "Martin Galloway matched the November red-vervain clay minerals to Alderbrook Hall along the James River, and Isabel drove east alone to interview estate botanist Dr. Vivienne Hargrave at noon",
                    ],
                    "falsely_believes": [
                        "Alderbrook Hall is strictly a wealthy private agrarian estate suspected of unlicensed chemical-irritant sales to Richmond contractors"
                    ],
                    "hides": [
                        "Quiet concern that Isabel drove into Goochland without county backup after refusing Damian's name on her phone memo"
                    ],
                    "must_not_know": [
                        "The 1864 supernatural history binding Damian and Henrik to the Hargrave family"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "His scarred left shoulder still pulls tight in November frost even out of the canvas sling, reminding him daily of Beat 53's red-vervain shot",
                        "Alderbrook Hall belongs to Thomas Hargrave's descendants, who held the Tidewater counterpart to the missing December 1864 fourth seal",
                    ],
                    "falsely_believes": [
                        "He can wait until evening to brief Damian privately before telling Clara about December 1864"
                    ],
                    "hides": [
                        "Sudden cold dread realizing Catherine Caldwell's red vervain came directly from the one Tidewater family with an unsettled 1864 blood grievance against Damian"
                    ],
                    "must_not_know": [
                        "Eleanor Marsh is already boarding an early train south from Baltimore tonight rather than waiting for December 7"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Two weeks of ordinary mornings without vervain or town crises proved Damian and Henrik meant their Season 1 choices",
                        "Henrik's chisel stopped dead on the oak beam the exact second Harlan spoke the words Alderbrook Hall and Hargrave",
                    ],
                    "falsely_believes": [
                        "Henrik's hesitation might simply be an old land-deed dispute over Virginia timber rather than a fatal 1864 compulsion confession"
                    ],
                    "hides": [
                        "Sharp archival alertness clocking Henrik's silence without ambushing him in front of Acting Sheriff Harlan"
                    ],
                    "must_not_know": [
                        "That Damian compelled Nathaniel Hargrave onto an iced James River ferry in December 1864"
                    ],
                },
            },
            "cause_and_effect": "Beat 64 (Season 1 closed with Isabel preparing to trace the James River cultivar and 29 days to Marsh's audit) -> Because two weeks of calm carpentry end when Acting Sheriff Harlan delivers Galloway's Goochland clay match and Isabel's noon appointment with Dr. Vivienne Hargrave at Alderbrook Hall -> Both Season 2 threads ignite and Clara spots Henrik's involuntary silence at the Hargrave name.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_deputy_harlan",
                    "obvious_cliche_reaction": "Act awe-struck around Halvorsen Manor or whisper ominously about dark forces.",
                    "original_chosen_reaction": "Admire the white-oak mortise work like a practical rural Virginian, hand Clara the state isotope brief with crisp Acting Sheriff poise, and relay Isabel's blunt refusal of Damian's assistance verbatim with a faint wry grin.",
                    "new_light_reframe": "Grounds Season 2 immediately in authentic small-town Virginia civic authority.",
                    "voice_fingerprint_check": "Dry, unhurried Piedmont law-enforcement cadence.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Blurts out the entire 1864 backstory on the front porch in front of the sheriff.",
                    "original_chosen_reaction": "Keep his chisel blade steady against white oak after a half-second stillness, flex his scarred left shoulder subtly, and try to deflect with practical porch measurements, accidentally tipping off Clara's sharp archival eye.",
                    "new_light_reframe": "Creates real character-driven friction over secrecy without villainizing Henrik.",
                    "voice_fingerprint_check": "Spare, measured nineteenth-century craftsmanship.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unexpected real satisfaction from two weeks of solid white-oak joinery colliding sharply with an old 1864 reflex at the name Alderbrook Hall.",
                    "whole_life_pressure": "Sawdust on his wool sleeves, winter frost nipping the newly deeded timber boundary markers, and fourteen days left before Baltimore arrives.",
                    "sensory_perceptions": {
                        "sight": "Fresh brass municipal signs gleaming along the ceded Mill Creek pine line, steam rising from Clara's stoneware mug, and Henrik's knuckles going still on his chisel handle.",
                        "hearing": "Gravel crunching beneath Acting Sheriff Harlan's tires and blue jays scolding across the frosted lawn.",
                        "touch_and_kinesthetics": "Rough cedar grain under his palms and warm porcelain against his fingers.",
                        "smell": "Fresh-planed white oak, dark roast coffee, woodsmoke, and crisp morning frost.",
                        "taste": "Rich black coffee and cold mountain air.",
                    },
                    "triggered_memories": [
                        "Winter fog over a Tidewater ferry landing in December 1864 and the snap of a hemp hawser in the dark."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, anchored morning poise",
                        "hidden_underlying_emotion": "Cold recognition realizing the surname Hargrave just stepped out of 1864 straight onto Clara's county desk",
                    },
                    "needs": [
                        "Hear every word of Galloway's trace and decide how soon to lay December 1864 bare before Clara"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 162-year protective reflex flaring to shield Damian's darkest December 1864 error until they can speak without witnesses.",
                    "whole_life_pressure": "His healed silver-vervain shoulder scar pulls stiff whenever temperatures drop below thirty-five degrees.",
                    "sensory_perceptions": {
                        "sight": "Acting Sheriff Harlan holding a crisp state lab envelope and Clara watching his own stillness over the rim of her coffee mug.",
                        "hearing": "Harlan pronouncing 'Alderbrook Hall' and 'Dr. Vivienne Hargrave' in bright mountain air.",
                        "touch_and_kinesthetics": "A dull ache radiating across his left deltoid scar beneath heavy gray flannel.",
                        "smell": "White-oak shavings and wet frost thawing on cedar steps.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Signing Thomas Hargrave's December 19, 1864 shipping receipt in cold lamplight so Evelyn Reid would never be dragged into a Tidewater inquest."
                    ],
                    "emotions": {
                        "surface_emotion": "Measured craftsman calm",
                        "hidden_underlying_emotion": "Tight alarm knowing Alderbrook Hall's red vervain means the fourth seal is already moving",
                    },
                    "needs": ["Get Harlan back down the drive cleanly before Clara asks the wrong question in front of county law"],
                    "intentions": "Deflect politely toward carpentry and county business until Harlan leaves, then confront Damian.",
                    "internal_monologue": "Alderbrook Hall. Thomas Hargrave's conservatory is still standing sixty miles east, and his heir bred winter vervain straight for Catherine Caldwell. Keep your hands steady on the chisel until Harlan pulls off the gravel; Clara already noticed.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Two weeks of unshielded peace have sharpened, not dulled, her archival instinct for a missing page in a family story.",
                    "whole_life_pressure": "She has a 1:00 PM municipal archive preservation inspection with Clerk Hollis and needs to print Vault Two's 1864 freight logs.",
                    "sensory_perceptions": {
                        "sight": "Henrik pausing half a beat too long over his chisel and Damian's posture turning subtly quiet beside the sawhorse.",
                        "hearing": "Harlan's steady baritone quoting Isabel's blunt voice memo from Route 6.",
                        "touch_and_kinesthetics": "Warm stoneware mug cradled in both ungloved hands, zero brass locket at her collarbone.",
                        "smell": "Roast coffee, oak sawdust, and cold pine resin.",
                        "taste": "Clean morning espresso.",
                    },
                    "triggered_memories": [
                        "Standing on the rainy Archive steps two weeks ago thinking every 1864 secret had finally been put on the table."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, observant hospitality",
                        "hidden_underlying_emotion": "Quiet steel noticing both brothers just recognized a Goochland surname they never mentioned once",
                    },
                    "needs": ["Take Galloway's lab packet, thank Harlan properly, and pin down what the Halvorsens know about Alderbrook Hall"],
                    "intentions": "Receive Harlan's briefing gracefully while dropping one calm, unmistakable archival nudge straight into Henrik's silence.",
                    "internal_monologue": "Neither of them blinked at Baltimore last week, yet 'Vivienne Hargrave' just stopped Henrik's chisel dead on white oak. Wait until Cole's cruiser clears the gate, Clara. Then we open the December ledger.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded satisfaction wearing the Acting Sheriff star cleanly without a single off-book order hanging over his desk.",
                    "whole_life_pressure": "Two newly sworn young county deputies need their morning patrol rosters signed back at the Courthouse by nine.",
                    "sensory_perceptions": {
                        "sight": "New green-and-brass Bramwell Municipal Endowment posts gleaming down the timber ridge and two neat white-oak porch posts framing the manor.",
                        "hearing": "Sawdust rustling in the breeze and the distant crunch of a school bus turning off Mill Creek Road.",
                        "touch_and_kinesthetics": "Cold leather steering-wheel chill still on his knuckles as he hands Clara the folded lab envelope.",
                        "smell": "Cedar wood, coffee, and crisp late-November frost.",
                        "taste": "Peppermint gum.",
                    },
                    "triggered_memories": [
                        "Shaking Clerk Walter Hollis's hand on the courthouse granite two weeks ago when Bramwell's payroll finally cleared."
                    ],
                    "emotions": {
                        "surface_emotion": "Easy, competent rural authority",
                        "hidden_underlying_emotion": "Protective wariness for Isabel driving alone into Tidewater estate territory",
                    },
                    "needs": ["Hand off Galloway's soil trace cleanly and confirm Clara will meet Galloway at the Archive after noon"],
                    "intentions": "Deliver Galloway's lab update, quote Isabel's fiercely independent message accurately, and head back to town patrol.",
                    "internal_monologue": "Nice oak joinery, honest timber signs on the ridge, and still something heavy just moved across Henrik's face when I said Hargrave. Not my jurisdiction until somebody breaks Virginia law, so give Clara the file and let Martin run point.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Pulitzer-grade investigative sharpness fueled by permanent refusal to owe Halvorsen Manor a favor.",
                    "whole_life_pressure": "Running on gas-station coffee and the Chronicle's modest mileage reimbursement along Route 6 east.",
                    "sensory_perceptions": {
                        "sight": "James River fog lifting off brick gateposts stamped 'ALDERBROOK 1859'.",
                        "hearing": "Gravel spitting beneath her compact sedan tires.",
                        "touch_and_kinesthetics": "Cold steering wheel and digital press recorder tucked cleanly in her coat pocket.",
                        "smell": "River silt and damp magnolia leaves.",
                        "taste": "Bitter diner coffee.",
                    },
                    "triggered_memories": ["Swearing on the courthouse steps two weeks ago that she answers to nobody's gate."],
                    "emotions": {
                        "surface_emotion": "Crisp press focus",
                        "hidden_underlying_emotion": "Keen anticipation walking straight into Catherine Caldwell's real botanical supplier",
                    },
                    "needs": ["Photograph Alderbrook Hall's winter glasshouse and test Dr. Vivienne Hargrave on the record"],
                    "intentions": "Check in at Alderbrook's iron gatehouse for her noon interview.",
                    "internal_monologue": "Sixty miles east and frost-hardy vervain is blooming behind cast iron. Let us see how poised Dr. Hargrave stays when I bring up Piedmont Heritage.",
                    "offscreen_activity": "Isabel pulls up to Alderbrook Hall's wrought-iron river gate in Goochland County with her press credentials and camera bag.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Unbendable statutory vigilance from his punitive rural Blue Ridge circuit desk.",
                    "whole_life_pressure": "Three regional sheriff caseloads piled beside a rattling space heater in his tiny mountain field office.",
                    "sensory_perceptions": {
                        "sight": "Virginia Geological Survey isotope spectra pinned over a Goochland County plat map.",
                        "hearing": "A desk printer spitting out 1864 Tidewater estate transfer abstracts.",
                        "touch_and_kinesthetics": "Warm stainless thermos of vervain-mint tea beside his right elbow.",
                        "smell": "Printer toner and dry wool.",
                        "taste": "Sharp herbal tea.",
                    },
                    "triggered_memories": ["Filing his Inspector-General report two weeks ago knowing Richmond would stick him in the hills."],
                    "emotions": {
                        "surface_emotion": "Dry methodical grit",
                        "hidden_underlying_emotion": "Grim satisfaction that exile put him right beside the case Richmond wants buried",
                    },
                    "needs": ["Prepare the Goochland botanical maps before meeting Clara and Damian at the Archive at 1:15 PM"],
                    "intentions": "Cross-check Alderbrook Hall's historic shipping receipts before Isabel calls in from the river.",
                    "internal_monologue": "No fruit basket from Baltimore yet, but the Goochland clay isotope match is ninety-nine percent. Let us see what Isabel pulls out of that glasshouse at noon.",
                    "offscreen_activity": "Galloway compiles Goochland plat maps and state botanical forensics for his 1:15 PM Archive briefing with Clara.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR WEST PORTICO - MORNING\n\n"
                "Frost glints on new brass Bramwell Municipal Endowment markers lining the ceded Mill Creek pine ridge. HENRIK steadies a fresh white-oak joist, favoring his stiff scarred left shoulder, as ACTING SHERIFF COLE HARLAN steps onto the cedar stairs with a state envelope.\n\n"
                "ACTING SHERIFF HARLAN\n"
                "No fruit basket from Baltimore yet, Damian, though two weeks of honest timber revenue just paid off Bramwell Elementary's winter roof repairs. Martin Galloway asked me to drop his overnight state geology trace by before I sign morning rosters for my two new deputies. Virginia forensics matched the red-vervain clay off Ray Dillard's trip-wire to a single Tidewater river bottom sixty miles east: Alderbrook Hall in Goochland County. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_red_vervain_cultivar_trace",
                    50,
                    {
                        "activation_status": "active",
                        "intensity_level": "alderbrook_hall_goochland_isotope_confirmed",
                    },
                    "Virginia geological forensics confirms the frost-hardy red-vervain clay originates from Alderbrook Hall sixty miles east along the James River",
                    trigger_id="trg_red_vervain_cultivar_trace",
                )
                + "\n\n"
                "Henrik's broad chisel stops dead against white oak. CLARA rests her warm mug against her palms, tracking his sudden stillness.\n\n"
                "ACTING SHERIFF HARLAN\n"
                "Estate belongs to a Cambridge-trained botanist named Dr. Vivienne Hargrave, forty-one, seventh generation on the James River. Also got a brisk voice memo from Isabel out on Route Six ten minutes ago. She says she booked a noon press pass inside Alderbrook's glasshouse on the Chronicle's mileage budget, told me specifically to tell Damian she neither needs a ride nor an escort, and will call Clara's Archive line at one-fifteen sharp. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_deputy_harlan",
                    25,
                    {
                        "location": "halvorsen_manor_west_portico",
                        "knowledge_gained": "alderbrook_hall_hargrave_goochland_match",
                    },
                    "Acting Sheriff Harlan delivers Galloway's Alderbrook Hall isotope match and Isabel's fiercely independent Goochland check-in",
                )
                + "\n\n"
                "HENRIK\n"
                "(rolling his stiff left shoulder subtly under gray flannel)\n"
                "Thank you for driving up, Sheriff. Cold morning pulls right through fresh stitches. Damian, if we finish setting that west sill beam before eleven, we can run down to the Archive before Galloway unpacks his maps. No need to keep Cole from his new deputies.\n\n"
                "ACTING SHERIFF HARLAN\n"
                "Fair enough, Henrik. Good joinery on those corner posts, by the way. Clara, Martin says he is brewing fresh coffee in his little exile office and meeting you at the Archive at one-fifteen. Call county dispatch if anything smells sideways.\n\n"
                "Harlan's cruiser crunches back down the gravel toward the municipal signs. CLARA sets her mug cleanly on the fresh oak rail, unshielded throat clear above her dark knit collar, studying both brothers. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "halvorsen_manor_west_portico",
                        "emotional": "luminous_settled_stewardship -> alert_archival_scrutiny",
                        "knowledge_gained": "henrik_froze_at_alderbrook_hargrave_name",
                    },
                    "Clara notices Henrik's involuntary stillness at the Hargrave surname and quietly clocks an undisclosed 1864 history",
                )
                + "\n\n"
                "CLARA\n"
                "Two quiet weeks, three hundred and twelve acres posted for the town, and neither of you flinched once at Baltimore's audit letter. Yet the second Cole said 'Vivienne Hargrave,' Henrik stopped mid-stroke on white oak like someone walked over a grave. Before Isabel calls from that glasshouse at one-fifteen, gentlemen, which page of eighteen sixty-four did you forget to hand the town archivist?"
            )
        },
        "player_handoff": {
            "active_dilemma": "Galloway's forensics pinned the frost-hardy red vervain to Dr. Vivienne Hargrave's Alderbrook Hall sixty miles east, Isabel is walking into the glasshouse alone at noon, and Clara just caught Henrik freezing dead at the Hargrave name.",
            "prompt": "Fast-forward five hours and fifteen minutes to 1:25 PM inside the Founders' Archive reading room as Martin Galloway spreads Tidewater maps over the oak table and Isabel calls on speakerphone directly from outside Alderbrook Hall's iron gates: how do you handle Clara's sharp gaze while listening to what Vivienne Hargrave just sent back for Bramwell Crossing?",
        },
    }

    # =========================================================================
    # BEAT 66: The Uninvited Watchdog (Monday, Nov 23, 2026 | 1:25 PM)
    # =========================================================================
    move_66 = (
        "Fast-forwarding five hours and fifteen minutes to one-twenty-five Monday afternoon "
        "inside the Founders' Archive reading room, I tell Clara honestly on the drive down "
        "that Henrik and I will give her every December eighteen sixty-four ledger page tonight "
        "without holding a line back, then step beside Martin Galloway's spread Goochland plat "
        "maps as Isabel's phone lights up on speaker across the oak table. Keeping my hands "
        "quietly folded in plain sight and respecting Isabel's blunt press boundary without "
        "a single sarcastic quip, I listen closely as she describes Alderbrook Hall's cast-iron "
        "conservatory and the exact message Dr. Vivienne Hargrave sent north for Clara."
    )
    beat_66 = {
        "turn_metadata": {
            "beat_id": 66,
            "scene_title": "The Uninvited Watchdog",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2026-11-23T13:25:00Z",
            "in_world_day_label": "Monday, Nov 23, 2026 | 1:25 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 15 minutes",
            "calendar_check": "Advances monotonically +5h 15m from Monday 2026-11-23T08:10:00Z to 2026-11-23T13:25:00Z; relocates cleanly to Founders' Archive reading room.",
            "why_cut_here": "Pays off Isabel's fierce Season 1 independence (Beat 4 Creek Tavern callback) alongside Beat 15's forged brass locket callback: Vivienne Hargrave's casual parting message reveals she knows Clara's Vault Two locket came from her great-grandfather's James River foundry AND ties Alderbrook Hall straight to the missing December 1864 Baltimore ledger.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel wants Galloway's state badge and Clara's archival verification on Alderbrook Hall's red vervain without giving Damian an inch of editorial control; Clara wants to know how a Goochland botanist knows her grandmother's brass locket sits in Vault Two.",
                    "what_if_they_fail": "Vivienne Hargrave controls both the botanical weapon and the 1864 legal narrative before Bramwell Crossing even enters the room.",
                    "why_now": "Isabel just walked out of Alderbrook Hall's glasshouse ten minutes ago carrying live photographs and a chilling personal message for Clara.",
                },
                "value_charge_flip": "investigation_scope: isolated_supplier -> entangled_1864_foundry_and_december_ledger",
                "active_opposition_and_clock": "Dr. Vivienne Hargrave openly flaunting her 1864 foundry link and red-vervain glasshouse sixty miles east; 14 days to Eleanor Marsh's December 7 audit.",
                "someone_behaves_badly": "Isabel cuts cleanly across Damian's quiet presence on speakerphone, reminding him of Beat 4 Creek Tavern so everyone in the room remembers she is calling Clara and Galloway, never running errands for Halvorsen Manor.",
            },
            "core_problem": "Clara thought her grandmother's brass locket was merely Henrik's private 1864 gift to Evelyn Reid, yet Dr. Vivienne Hargrave just identified its James River foundry origin and tied it directly to the missing December ledger.",
            "pressure_and_dilemma": "Galloway sees a live felony supply trail to Catherine Caldwell's midnight attack, while Clara realizes the Halvorsen brothers' missing December 1864 story is already sitting in an enemy's hands.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's brass locket sits safely inside Vault Two thirty feet away; Vivienne Hargrave's message proves she knows the locket is off Clara's throat and stamped with Hargrave foundry brass.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian promised full 1864 transparency tonight, yet every fresh detail coming from Vivienne instead of Henrik tightens the covenant's deadline.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Zero compulsion exercised; Galloway operates strictly under Virginia evidence rules from his rural circuit assignment.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Isabel visually confirms heated cast-iron beds of winter-blooming red vervain at Alderbrook Hall and hears Vivienne calmly acknowledge supplying Richmond legal clients.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Vivienne's reference to 'the December ledger' links the James River cultivar directly to Baltimore's fourth 1864 seal.",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Alderbrook Hall's 1859 cast-iron glasshouse holds three raised heated beds of crimson-veined frost-hardy vervain blooming in thirty-four-degree mist",
                        "Dr. Vivienne Hargrave calmly admitted selling botanical extracts to a Richmond proxy and sent a pointed message to Clara mentioning a Hargrave-foundry brass locket and a December ledger",
                    ],
                    "falsely_believes": [
                        "Hargrave's grudge is primarily an aristocratic Virginia heritage-law vendetta tied to Caldwell's syndicate rather than supernatural blood history"
                    ],
                    "hides": [
                        "Fierce investigative adrenaline planning to stay overnight in Goochland to trace Alderbrook's courier receipts independently"
                    ],
                    "must_not_know": [
                        "Why frost-hardy red vervain specifically scorches immortal skin or what Damian did to Nathaniel Hargrave in 1864"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Vivienne Hargrave practically admitted on a press line that her estate supplied botanical resin to Richmond proxies, though she kept her wording slick enough to avoid an instant felony warrant",
                        "Clara's Vault Two locket and Baltimore's missing December 1864 seal are somehow linked straight back to Goochland County",
                    ],
                    "falsely_believes": [
                        "Vivienne Hargrave is strictly a brilliant agrarian aristocrat using botanical chemistry and estate law against Bramwell Crossing"
                    ],
                    "hides": [
                        "Dry professional pleasure that Richmond's rural exile left him holding the hottest interstate case in Virginia"
                    ],
                    "must_not_know": [
                        "The supernatural compulsion confession sealed inside the December 19, 1864 fourth seal"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Dr. Vivienne Hargrave knows her grandmother's forged brass locket rests in Vault Two and claims its brass came from the Hargrave foundry",
                        "Alderbrook Hall's red vervain and Eleanor Marsh's missing fourth seal are two halves of the exact same December 1864 puzzle",
                    ],
                    "falsely_believes": [
                        "Henrik's foundry purchase might explain the connection without suspecting Damian's personal blood debt to Nathaniel Hargrave"
                    ],
                    "hides": [
                        "Icy resolve to inspect the brass locket's maker stamp inside Vault Two and hear every word of December 1864 tonight"
                    ],
                    "must_not_know": [
                        "That Eleanor Marsh arrives in Bramwell Crossing fourteen days early tomorrow morning"
                    ],
                },
            },
            "cause_and_effect": "Beat 65 (Harlan delivered the Goochland clay trace and Clara caught Henrik freezing at the Hargrave name) -> Because Isabel calls from Alderbrook Hall's gates confirming winter red vervain and delivering Vivienne Hargrave's pointed message about the Hargrave-foundry brass locket and December ledger -> Both Season 2 hooks fuse into one unified Tidewater-Baltimore threat and Clara demands the full December 1864 truth tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Panic over the phone and beg Damian to rush east and rescue her.",
                    "original_chosen_reaction": "Deliver razor-sharp botanical and legal reporting from her muddy sedan overlooking the James River, remind Damian bluntly of Beat 4 Creek Tavern so nobody mistakes her professionalism for forgiveness, and announce she is staying in Goochland overnight on the Chronicle's budget.",
                    "new_light_reframe": "Reinforces Isabel as an unbought fourth-estate force rather than a damsel.",
                    "voice_fingerprint_check": "Fast, caustic Virginia investigative-reporter cadence.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Demand an immediate illegal raid on Alderbrook Hall.",
                    "original_chosen_reaction": "Sip cold tea from his thermos, point out calmly that Vivienne phrased her admission too cleanly for a Goochland search warrant without a courier receipt, and ask Clara dryly why an 1859 Tidewater foundry hallmark is sitting inside her county vault.",
                    "new_light_reframe": "Keeps institutional Virginia law grounded and realistic.",
                    "voice_fingerprint_check": "Bone-dry, methodical state-investigator realism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old predatory urge to drive sixty miles east alone and settle Vivienne Hargrave in the dark checked deliberately by his covenant promise to Clara.",
                    "whole_life_pressure": "Galloway's cool state eyes watching every flick of his expression while Isabel's voice cuts across the speakerphone.",
                    "sensory_perceptions": {
                        "sight": "Galloway's red grease-pencil circle around Alderbrook Hall on the James River map and Clara's fingers resting still beside the Vault Two key ring.",
                        "hearing": "Static crackle of river wind behind Isabel's clipped voice and radiators knocking softly along the Archive baseboard.",
                        "touch_and_kinesthetics": "Polished oak table cool beneath his folded wrists.",
                        "smell": "Old rag paper, leather bindings, and Galloway's faint vervain-mint thermos.",
                        "taste": "Dry cedar dust.",
                    },
                    "triggered_memories": [
                        "Henrik returning from Tidewater in November 1864 holding a small warm brass casting stamped with an alder leaf."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, attentive stillness",
                        "hidden_underlying_emotion": "Sharp respect for Isabel's grit mixed with dread over tonight's library reckoning with Henrik and Clara",
                    },
                    "needs": [
                        "Keep Galloway focused on legal courier proof and tell Clara the full December 1864 truth before Vivienne or Baltimore tells it first"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp archival precision locking onto the exact discrepancy between Beat 15's brass locket story and Vivienne's foundry taunt.",
                    "whole_life_pressure": "Clerk Walter Hollis expects her quarterly Vault One preservation sign-off by four o'clock.",
                    "sensory_perceptions": {
                        "sight": "Galloway's yellow legal pad filling with Goochland courier dates and Damian's steady folded hands across the oak table.",
                        "hearing": "Isabel repeating Vivienne Hargrave's exact Tidewater phrasing word for word.",
                        "touch_and_kinesthetics": "Cool brass Vault Two key resting solidly under her thumb.",
                        "smell": "Archive linen dust, printer ink, and cold November air off Main Street.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": [
                        "Beat 15 in the vestibule when Henrik admitted he forged Evelyn's brass locket in 1864, leaving out where the brass casting came from."
                    ],
                    "emotions": {
                        "surface_emotion": "Composed archival clarity",
                        "hidden_underlying_emotion": "Rising determination not to walk blind into a 162-year Tidewater feud",
                    },
                    "needs": ["Keep Isabel safe on solid journalistic footing, verify the locket's foundry stamp, and hold Damian and Henrik to full candor tonight"],
                    "intentions": "Thank Isabel cleanly, answer Galloway without compromising Halvorsen Manor's privacy unnecessarily, and set tonight's library deadline firmly with Damian.",
                    "internal_monologue": "A Hargrave foundry stamp on my grandmother's locket, and a 'December ledger' nobody put in Vault One. Isabel just handed us the link between Goochland and Baltimore on a silver tray. Tonight at five-forty, Damian, no more partial pages.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty years of state case-building discipline recognizing when two separate dockets just merged into one conspiracy.",
                    "whole_life_pressure": "His rural circuit mileage budget barely covers gas to Roanoke, let alone Goochland, unless he documents probable cause first.",
                    "sensory_perceptions": {
                        "sight": "Red marker rings linking Mill Creek Bridge to Alderbrook Hall and Baltimore's Chesapeake Registry seal.",
                        "hearing": "Isabel's crisp phone audio and the soft scrape of Clara's pen.",
                        "touch_and_kinesthetics": "Warm steel thermos resting steady against his knee.",
                        "smell": "Herbal vervain tea and dry buckram bookcloth.",
                        "taste": "Crisp mint and vervain.",
                    },
                    "triggered_memories": [
                        "Bagging Henrik's scorched silver-vervain pellet in Halvorsen Manor's kitchen two weeks ago."
                    ],
                    "emotions": {
                        "surface_emotion": "Bone-dry investigative poise",
                        "hidden_underlying_emotion": "Cold relish watching Richmond's punitive exile blow straight back in his bureau director's face",
                    },
                    "needs": ["Get Isabel's courier receipts before applying for a Goochland subpoena and understand how the brass locket ties into 1864"],
                    "intentions": "Advise Isabel on statutory evidence chains, verify Clara's Vault Two locket provenance, and leave Damian with a crisp reminder of the Dec 7 clock.",
                    "internal_monologue": "Dr. Vivienne Hargrave is too polished to hand out a confession over tea, which means she wanted Bramwell Crossing to hear that message. And judging by Clara's posture, the Halvorsen brothers still have one drawer they have not opened.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Heavy 162-year guilt resurfacing as he pulls an iron-bound 1864 cedar lockbox out from beneath Halvorsen Manor's attic eaves.",
                    "whole_life_pressure": "His left shoulder aches sharply lifting the old walnut crate down the narrow attic ladder.",
                    "sensory_perceptions": {
                        "sight": "Faded December 1864 Baltimore shipping receipts bound in cracked black ribbon.",
                        "hearing": "Wind whistling through the unfinished west portico eaves.",
                        "touch_and_kinesthetics": "Dry attic dust coating his knuckles.",
                        "smell": "Old cedar, beeswax, and tarnished iron.",
                        "taste": "Dry dust.",
                    },
                    "triggered_memories": ["Sealing the fourth parchment in December 1864 while Damian stared silently into the river frost."],
                    "emotions": {
                        "surface_emotion": "Grim resolve",
                        "hidden_underlying_emotion": "Deep reluctance to reopen Damian's worst 1864 memory in front of Clara",
                    },
                    "needs": ["Verify what copy of the December 1864 freight receipt remains at the manor before tonight"],
                    "intentions": "Bring the cedar lockbox down to the library table before Damian and Clara return.",
                    "internal_monologue": "We promised her open books. Even if it hurts, I cannot let Vivienne Hargrave be the one who tells Clara where that brass casting came from.",
                    "offscreen_activity": "Henrik retrieves an 1864 cedar lockbox containing old Tidewater foundry receipts from Halvorsen Manor's attic.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "Goochland plat maps spread across Clara's oak table beside INVESTIGATOR GALLOWAY's stainless thermos. ISABEL's crisp voice cuts cleanly from the speakerphone over James River wind.\n\n"
                "ISABEL (V.O.)\n"
                "Before your quiet houseguest speaks up, Clara, tell Damian I am calling the county archivist and a state investigator, not running favors for Halvorsen Manor. Creek Tavern still sits right where I left it. That said, Alderbrook Hall's eighteen fifty-nine cast-iron glasshouse is running steam pipes at thirty-four degrees outside, and three raised slate beds are packed wall to wall with crimson-veined red vervain blooming clean through winter frost. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {
                        "location": "goochland_alderbrook_overlook",
                        "knowledge_gained": "photographed_alderbrook_heated_red_vervain_glasshouse",
                    },
                    "Isabel photographs Alderbrook Hall's heated winter red-vervain beds and reasserts her fierce Beat 4 journalistic independence",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "(tapping his red grease pencil cleanly beside Alderbrook on the map)\n"
                "Easy, Isabel, nobody here is buying your ink. Did Dr. Vivienne Hargrave deny supplying Richmond proxies?\n\n"
                "ISABEL (V.O.)\n"
                "Better. Forty-one, Cambridge botany doctorate, mud under neat fingernails, calm as winter glass. She poured me herbal tea, acknowledged selling 'archival agrarian specimens' to licensed Virginia clients, and walked me straight to the iron gate with a verbatim message for Clara. Quote: 'Tell Bramwell's archivist that brass lockets from my great-grandfather's foundry should never sit in a mountain vault without the December ledger.' Unquote. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "founders_archive_reading_room",
                        "knowledge_gained": "vervain_locket_cast_at_hargrave_foundry_linked_to_december_ledger",
                        "emotional": "alert_archival_scrutiny -> razor_cool_demand",
                    },
                    "Clara learns Vivienne Hargrave knows her Vault Two brass locket came from the Hargrave foundry and is tied to the December 1864 ledger",
                )
                + "\n\n"
                "CLARA\n"
                "(cool, steady precision as she eyes the Vault Two key ring)\n"
                "She knows my grandmother's brass locket is locked in Vault Two, Isabel, and she knows where Henrik sourced the brass in eighteen sixty-four. Stay off Alderbrook's grounds after dark, please. If you pull a courier receipt in Goochland courthouse records, send Martin the docket number.\n\n"
                "ISABEL (V.O.)\n"
                "Already booked a motel room near Goochland Courthouse on the Chronicle's card. Keep your doors bolted until Baltimore shows up, Clara. Click.\n\n"
                "The speakerphone drops silent. INVESTIGATOR GALLOWAY caps his grease pencil slowly, sliding his gaze from Clara to Damian's still hands. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    25,
                    {
                        "location": "founders_archive_reading_room",
                        "knowledge_gained": "hargrave_foundry_linked_to_clara_locket_and_december_ledger",
                    },
                    "Galloway connects Vivienne Hargrave's foundry message directly to Vault Two and Baltimore's missing December 1864 seal",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Too polished for a Goochland search warrant without a bill of lading, which means Dr. Hargrave wanted that exact sentence delivered straight to this table. Rural exile keeps me ten minutes away, Clara, and fourteen days remain until Eleanor Marsh audits Vault One. Whatever foundry debt sits in that December ledger, you had better read every page before Baltimore reads it for you.\n\n"
                "CLARA\n"
                "Thank you, Martin. Damian, we are going straight up to Halvorsen Manor after Clerk Hollis signs my four o'clock log. And tonight, neither you nor Henrik leaves a single December page turned face down."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel confirmed Alderbrook Hall's winter red-vervain glasshouse, reaffirmed her unbought Beat 4 press boundary, and delivered Dr. Vivienne Hargrave's chilling proof that Clara's Vault Two locket was cast at the Hargrave foundry and tied directly to the missing December 1864 ledger.",
            "prompt": "Fast-forward four hours and fifteen minutes to 5:40 PM dusk inside Halvorsen Manor's library where Henrik has laid an old 1864 cedar lockbox on the oak table beside Clara: how do you confront the December 1864 Hargrave truth with Henrik before the outside world crashes through the door?",
        },
    }

    # =========================================================================
    # BEAT 67: The Missing December Page (Monday, Nov 23, 2026 | 5:40 PM)
    # =========================================================================
    move_67 = (
        "Four hours and fifteen minutes later at five-forty Monday dusk inside Halvorsen "
        "Manor's firelit library, I set my coat across the leather armchair and walk straight "
        "to the oak reading table where Henrik has opened an iron-bound eighteen sixty-four "
        "cedar lockbox in front of Clara. Keeping my promise under our covenant without hiding "
        "behind charm, I tell Henrik flatly to lay Thomas Hargrave's brass foundry bill and the "
        "December nineteenth Baltimore freight receipt face up for Clara right now, though I pause "
        "a grim second over the torn red-wax bottom corner of the shipping sheet before speaking "
        "Nathaniel Hargrave's name aloud."
    )
    beat_67 = {
        "turn_metadata": {
            "beat_id": 67,
            "scene_title": "The Missing December Page",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-11-23T17:40:00Z",
            "in_world_day_label": "Monday, Nov 23, 2026 | 5:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h 15m from Monday 2026-11-23T13:25:00Z to 2026-11-23T17:40:00Z; relocates cleanly to Halvorsen Manor library at dusk.",
            "why_cut_here": "Delivers genuine character friction: Henrik lays down half the December 1864 truth (Hargrave's brass locket foundry & shipping the Fourth Seal north to Baltimore's Chesapeake Registry) while instinctively shielding Damian's fatal 1864 compulsion of Nathaniel Hargrave, Damian hesitates three seconds too long on the torn red-wax corner, and Clerk Walter Hollis's panicked evening phone call detonates the clock: Eleanor Marsh just arrived in Bramwell Crossing fourteen days early!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants the complete, unedited truth of December 19, 1864 before Baltimore arrives; Henrik wants to honor the covenant while protecting Damian from being judged for a 162-year-old fatal mistake; Clerk Hollis urgently needs Clara to know Eleanor Marsh just checked into the Blue Ridge Inn fourteen days early.",
                    "what_if_they_fail": "If Eleanor Marsh reveals the torn red-wax truth in front of Clara tomorrow morning before Damian finishes speaking it, trg_hearth_threshold_covenant suffers a devastating trust fracture.",
                    "why_now": "5:40 PM dusk: Eleanor Marsh's Baltimore SUV just pulled onto Main Street with a live Virginia interstate preservation subpoena for 8:30 AM tomorrow.",
                },
                "value_charge_flip": "audit_timeline: fourteen_days_to_prepare -> fifteen_hours_until_ambush",
                "active_opposition_and_clock": "Eleanor Marsh and forensic examiner Julian Brooks already in town at Blue Ridge Inn; emergency 8:30 AM Vault One & Vault Two inspection order tomorrow morning (14h 50m away).",
                "someone_behaves_badly": "Henrik deliberately trims the December 19 shipping story to 'a Tidewater river dispute' to shield Damian's pride, and Damian hesitates three fatal seconds over the torn red-wax stub until Hollis's phone call steals the room.",
            },
            "core_problem": "Partial candor feels safer in the moment than confessing an ugly 1864 compulsion death, yet Eleanor Marsh's early arrival just stripped away every day Damian thought he had left to speak cleanly.",
            "pressure_and_dilemma": "Tomorrow at 8:30 AM Eleanor Marsh walks onto the Founders' Archive steps holding Baltimore's intact copy of the exact red-wax receipt Damian just hesitated over.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's brass locket rests in Vault Two; Henrik confirms Thomas Hargrave's 1859 Alderbrook foundry cast the brass housing before Henrik assembled Evelyn's locket in Beat 15's backstory.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "STRAINED: Henrik gives Clara the foundry invoice and Baltimore freight slip, yet omits Nathaniel Hargrave's drowning, leaving an unspoken fault line right as Marsh's early arrival cuts off the conversation.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Vault One holds the county Charter lawfully under Clara, yet Marsh's early interstate warrant targets the fourth seal outside county records.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Alderbrook Hall's brass foundry link confirms Thomas Hargrave's estate is both the botanical supplier and the 1864 fourth-seal co-signatory.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "TIME COMPRESSION: Eleanor Marsh bypassed the quiet wait until Dec 7 by serving an emergency interstate preservation inspection notice through Magistrate Fletcher's clerk for 8:30 AM Tuesday, Nov 24.",
                },
            ],
            "who_knows_what": {
                "npc_henrik": {
                    "knows": [
                        "In November 1864 he commissioned the brass locket shell from Thomas Hargrave's James River foundry for Evelyn Reid",
                        "On December 19, 1864 he shipped the fourth Halvorsen seal north to Baltimore's Chesapeake Preservation Registry to bind a peace settlement after Damian's reckless ferry compulsion cost Nathaniel Hargrave's life",
                        "Eleanor Marsh just checked into the Blue Ridge Inn fourteen days early with a morning subpoena",
                    ],
                    "falsely_believes": [
                        "Leaving Nathaniel Hargrave's exact drowning off the table for one more night protects Damian while they fight Marsh's warrant"
                    ],
                    "hides": [
                        "That the torn bottom corner of the December 19 freight receipt originally held Damian's red-wax admission of reckless compulsion"
                    ],
                    "must_not_know": [
                        "That Eleanor Marsh's forensic appraiser Julian Brooks will also demand to inspect Halvorsen Manor's freshly patched northeast cornerstone mortar tomorrow"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Henrik bought her locket's brass shell from Thomas Hargrave's Alderbrook foundry and shipped a fourth 1864 seal north to Baltimore on December 19, 1864",
                        "The bottom corner of the December 19 freight slip was cleanly torn away where a red-wax seal once sat, and Damian hesitated right over that tear",
                        "Eleanor Marsh and a Baltimore forensic examiner just served an emergency 8:30 AM inspection notice through Clerk Hollis",
                    ],
                    "falsely_believes": [
                        "The torn wax stub might be an awkward financial indemnity rather than a compelled fatal accident"
                    ],
                    "hides": [
                        "Sharp unease seeing a torn corner on an archival receipt right before Baltimore's Chief Registrar walks into her Vault"
                    ],
                    "must_not_know": [
                        "Nathaniel Hargrave's name or how he drowned in December 1864"
                    ],
                },
                "npc_clerk_hollis": {
                    "knows": [
                        "Eleanor Marsh of Baltimore's Chesapeake Preservation Registry arrived in Bramwell Crossing fourteen days early with Virginia judicial paperwork demanding Vault One and Vault Two inspection at 8:30 AM Tuesday",
                        "She specifically asked for the 1864 Sanctuary Charter, Clara's brass locket in Vault Two, and certified inspection access to Halvorsen Manor's exterior masonry",
                    ],
                    "falsely_believes": [
                        "Marsh is simply an unusually aggressive historic-preservation auditor checking paperwork after Catherine Caldwell's arrest"
                    ],
                    "hides": [
                        "Genuine flustered worry that his peaceful post-Caldwell autumn just vanished before Thanksgiving"
                    ],
                    "must_not_know": [
                        "Any supernatural element behind the 1864 Charter or brass locket"
                    ],
                },
            },
            "cause_and_effect": "Beat 66 (Vivienne Hargrave tied Clara's Vault Two locket to the Hargrave foundry and December ledger) -> Because Henrik produces the 1864 foundry bill and December 19 Baltimore receipt while trimming the fatal ferry confession off the torn red-wax corner just as Clerk Hollis calls announcing Eleanor Marsh's surprise 8:30 AM arrival -> The 14-day clock collapses overnight to 15 hours with a dangerous undisclosed gap still sitting between Damian and Clara.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Break down weeping or snap defensively at Clara for questioning him.",
                    "original_chosen_reaction": "Lay the 1864 foundry bill and freight stub neatly onto the oak desk like a solemn bookkeeper, own his own 1864 foundry errand cleanly, and carefully phrase the December 19 border dispute to give Damian space to confess his own sin, before freezing at Hollis's urgent call.",
                    "new_light_reframe": "Shows fraternal loyalty colliding realistically with covenant transparency.",
                    "voice_fingerprint_check": "Steady, quiet nineteenth-century cadence weighted with old restraint.",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "obvious_cliche_reaction": "Panic incoherently or hang up dramatically.",
                    "original_chosen_reaction": "Read Eleanor Marsh's statutory warrant docket number aloud from his courthouse desk like a furious county clerk whose dinner roast just went cold, warning Clara cleanly that Marsh even knows about the Vault Two locket.",
                    "new_light_reframe": "Makes Marsh's early arrival feel genuinely institutional and sharp.",
                    "voice_fingerprint_check": "Brisk, pension-proud Virginia clerk practicality.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "An unfamiliar sting of real shame staring at the torn red-wax corner where his 1864 arrogance still sits waiting to be named.",
                    "whole_life_pressure": "Three seconds of silence cost him the chance to say Nathaniel Hargrave's name before Hollis's ringtone shattered the library quiet.",
                    "sensory_perceptions": {
                        "sight": "Faded brown iron-gall script on the December 19, 1864 Baltimore shipping receipt, a clean jagged tear across its lower right wax corner, and Clara's phone flashing 'CLERK WALTER HOLLIS'.",
                        "hearing": "Firewood popping softly on the grate and Walter Hollis's clipped, rattled voice echoing off the speaker.",
                        "touch_and_kinesthetics": "Warm brass lid of the cedar lockbox cool beneath his thumb.",
                        "smell": "Old cedar shavings, parchment dust, and hearth smoke.",
                        "taste": "Dry winter ash.",
                    },
                    "triggered_memories": [
                        "Pouring dark red wax onto Thomas Hargrave's Tidewater parchment in December 1864 while swearing he would never look back."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, guarded focus",
                        "hidden_underlying_emotion": "Cold kick of self-reproach for pausing three seconds too long right before Baltimore hit town",
                    },
                    "needs": [
                        "Prepare for Eleanor Marsh's 8:30 AM inspection cleanly without a single compulsion violation"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective older-brother habit making him hesitate to expose Damian's worst sin unless Damian speaks it himself.",
                    "whole_life_pressure": "His stitched shoulder throbs quietly from lifting the cedar lockbox down the attic stairs.",
                    "sensory_perceptions": {
                        "sight": "Clara's slender index finger resting right beside the jagged torn corner of the December 19 shipping sheet.",
                        "hearing": "Walter Hollis reading Eleanor Marsh's interstate warrant number aloud over the phone.",
                        "touch_and_kinesthetics": "Dry parchment curling faintly under lamplight.",
                        "smell": "Beeswax, old paper, and cedar hearth fire.",
                        "taste": "Bitter quiet.",
                    },
                    "triggered_memories": [
                        "Handing Thomas Hargrave the Baltic-wax seal in 1864 and praying Baltimore's vaults stayed shut for two centuries."
                    ],
                    "emotions": {
                        "surface_emotion": "Austere, solemn steadiness",
                        "hidden_underlying_emotion": "Grim alarm realizing Marsh came fourteen days early specifically because Vivienne Hargrave already filed her claim",
                    },
                    "needs": ["Keep Clara protected lawfully at 8:30 AM and make sure Damian faces Marsh with zero compulsion"],
                    "intentions": "Confirm the 1864 foundry link plainly and pivot sharply to tomorrow morning's 8:30 AM courthouse and Archive defense.",
                    "internal_monologue": "Fourteen days early. Eleanor Marsh did not wait for December seventh because Vivienne Hargrave already sent Baltimore her Tidewater counter-seal. Damian, you waited three seconds too long to tell Clara what sat on that torn corner.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp archivist instinct smelling a deliberate omission the instant her eyes hit a torn wax corner.",
                    "whole_life_pressure": "She now has less than fifteen hours before a Baltimore Chief Registrar walks straight into her municipal vault.",
                    "sensory_perceptions": {
                        "sight": "The jagged lower-right tear on the December 19 receipt, Thomas Hargrave's neat 1864 foundry invoice for a single brass locket shell, and Damian's brief flicker of silence.",
                        "hearing": "Walter Hollis's indignant voice detailing Marsh's Blue Ridge Inn check-in and morning subpoena.",
                        "touch_and_kinesthetics": "Cool paper edges under her fingers as she steadies her phone on the oak table.",
                        "smell": "Cedar wood, iron-gall paper, and autumn hearth smoke.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "Unsealing Evelyn Reid's third diary page from the northeast cornerstone in Beat 41 and swearing never to be kept in the dark again."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, formidable composure",
                        "hidden_underlying_emotion": "Quiet sting noticing Damian hesitated over that torn wax stub just as Hollis called",
                    },
                    "needs": ["Coordinate with Hollis, Galloway, and Harlan for 8:30 AM while keeping her eye squarely on what sits behind that torn corner"],
                    "intentions": "Answer Hollis calmly, establish Vault One's legal boundary, and pin Damian with one unmistakable warning before morning.",
                    "internal_monologue": "A clean tear right through a red-wax footer, and Damian stopped breathing for two seconds before Walter rang. Fine. First we meet Eleanor Marsh on my steps at eight-thirty sharp. Then we finish this exact sentence.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - DUSK\n\n"
                "Firelight plays across an open cedar lockbox on the oak table. HENRIK sets two yellowed eighteen sixty-four sheets cleanly in front of CLARA: a brass foundry invoice stamped 'ALDERBROOK' and a December nineteenth Baltimore freight receipt missing its lower right red-wax corner.\n\n"
                "HENRIK\n"
                "That is the brass housing bill from November eighteen sixty-four, Clara. When Evelyn Reid asked me to forge a protective locket, Thomas Hargrave ran the finest small-scale brass foundry on the James River. Three weeks later, on December nineteenth, a Tidewater border dispute escalated ugly between our estate and Hargrave's family. To stop a blood feud and keep Evelyn off Virginia treason dockets, I signed a fourth sanctuary covenant with Thomas Hargrave and shipped the Registry counterpart north to Baltimore. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "halvorsen_manor_library",
                        "knowledge_gained": "henrik_shipped_fourth_1864_seal_to_baltimore_on_dec_19",
                    },
                    "Henrik discloses the Hargrave foundry bill and December 19, 1864 Baltimore shipping receipt while omitting the fatal ferry compulsion behind the torn wax stub",
                )
                + "\n\n"
                "CLARA taps one slender finger cleanly against the jagged tear along the receipt's lower edge, lifting her clear gaze straight to Damian's sudden stillness.\n\n"
                "CLARA\n"
                "I spent seven years grading archival damage, Henrik. Paper does not rot in a straight diagonal line through red sealing wax. Someone tore a footnote off this sheet, and Damian just went stone quiet looking at it. What did a Tidewater border dispute actually cost Thomas Hargrave?\n\n"
                "Before Damian speaks, Clara's phone buzzes sharp across the oak table: 'CLERK WALTER HOLLIS'. She taps speaker.\n\n"
                "CLERK HOLLIS (V.O.)\n"
                "(flustered, rapid Virginia urgency)\n"
                "Clara, thank heaven you picked up! Eleanor Marsh did not wait for December seventh! Her Baltimore SUV checked into the Blue Ridge Inn twenty minutes ago with a forensic wax specialist named Julian Brooks and an emergency interstate preservation notice signed in Richmond! She served my desk at five-thirty demanding physical inspection of Vault One's Charter, your Vault Two brass locket, and Halvorsen Manor's exterior masonry at eight-thirty sharp tomorrow morning! "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_chesapeake_charter_audit",
                    75,
                    {
                        "activation_status": "active",
                        "intensity_level": "accelerated_early_arrival_nov_24_emergency_inspection",
                    },
                    "Eleanor Marsh arrives in Bramwell Crossing fourteen days ahead of December 7 with an emergency interstate inspection notice for 8:30 AM Tuesday",
                    trigger_id="trg_chesapeake_charter_audit",
                )
                + "\n\n"
                "CLARA\n"
                "Breathe, Walter. She has zero authority to remove a single sheet from Vault One without Magistrate Fletcher's Virginia bench order. Call Acting Sheriff Harlan and Martin Galloway so both stand on my steps at eight-fifteen. I will bring the key ring.\n\n"
                "Clara ends the call, setting the phone beside the torn December receipt with cool, unhurried steadiness.\n\n"
                "HENRIK\n"
                "Fourteen days early means Vivienne Hargrave already wired Baltimore her Tidewater counterpart. And Marsh asking for Halvorsen Manor's exterior masonry means somebody told her we opened the northeast cornerstone three weeks ago.\n\n"
                "CLARA\n"
                "Then eight-thirty tomorrow morning is going to be very educational, gentlemen. And whatever was torn off that red-wax corner, Damian, pray Eleanor Marsh does not read it aloud on my Archive steps before you do."
            )
        },
        "player_handoff": {
            "active_dilemma": "Eleanor Marsh and forensic examiner Julian Brooks just arrived in Bramwell Crossing fourteen days early with an emergency interstate inspection notice targeting Vault One, Vault Two's Hargrave-foundry brass locket, and Halvorsen Manor's freshly patched northeast cornerstone, while Damian's torn December 19 red-wax secret still sits unspoken.",
            "prompt": "Fast-forward fourteen hours and fifty minutes to 8:30 AM Tuesday morning on the cold limestone steps of the Founders' Archive as Eleanor Marsh and Julian Brooks step forward with Baltimore's interstate audit dossier in front of Clara, Henrik, Harlan, Hollis, and Galloway: how do you meet Marsh's opening strike without violating a single zero-compulsion clause?",
        },
    }

    # =========================================================================
    # BEAT 68: Two Weeks Early from Baltimore (Tuesday, Nov 24, 2026 | 8:30 AM)
    # =========================================================================
    move_68 = (
        "Fourteen hours and fifty minutes later at eight-thirty Tuesday morning on the cold "
        "limestone steps of the Founders' Archive, I stand quietly beside Clara and Henrik "
        "with both hands open at my coat pockets while Acting Sheriff Cole Harlan, Clerk "
        "Walter Hollis, and Martin Galloway frame the brass doorway behind us. Meeting "
        "Eleanor Marsh's immaculate Baltimore gaze without a flicker of parlor swagger or a "
        "single supernatural shortcut as she and forensic appraiser Julian Brooks climb the "
        "exact steps where I first met Clara three weeks ago, I listen calmly as Marsh serves "
        "her interstate estoppel order and lifts a certified December nineteenth receipt out "
        "of her leather portfolio."
    )
    beat_68 = {
        "turn_metadata": {
            "beat_id": 68,
            "scene_title": "Two Weeks Early from Baltimore",
            "location_id": "loc_founders_archive_vault",
            "in_world_timestamp": "2026-11-24T08:30:00Z",
            "in_world_day_label": "Tuesday, Nov 24, 2026 | 8:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "14 hours 50 minutes",
            "calendar_check": "Advances monotonically +14h 50m from Monday 2026-11-23T17:40:00Z to Tuesday 2026-11-24T08:30:00Z; grounded on the Founders' Archive steps and Vault vestibule (mirroring Beat 1's limestone steps).",
            "why_cut_here": "Introduces Season 2's institutional titans on screen (Eleanor Marsh 52, Chief Registrar, and Julian Brooks 36, Forensic Wax-Seal Examiner), plants NEW TRIGGER 1 (`trg_fourth_seal_estoppel_injunction`) with intricate conditions, scope exceptions, and hard invariants, echoes Beat 1 & Beat 41 callbacks cleanly, and drops Marsh's bomb: Baltimore's intact December 19, 1864 receiving slip bearing Damian's red-wax signet beside Thomas Hargrave's seal!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh wants to serve her interstate estoppel order, inspect Vault One, Vault Two's Hargrave-foundry locket, and Halvorsen Manor's patched northeast cornerstone before anyone conceals 1864 records; Clara and Galloway want to hold county sovereignty intact without obstructing a valid interstate preservation subpoena.",
                    "what_if_they_fail": "Refusing lawful inspection triggers immediate federal-interstate contempt; granting it exposes the fresh cornerstone mortar and the Hargrave brass hallmark.",
                    "why_now": "8:30 AM sharp Tuesday morning, fourteen days ahead of the December 7 formal hearing.",
                },
                "value_charge_flip": "local_stewardship: secure_under_vault_one -> frozen_under_interstate_estoppel",
                "active_opposition_and_clock": "Eleanor Marsh's newly planted trg_fourth_seal_estoppel_injunction (14-day freeze through December 7, 2026) backed by forensic chemist Julian Brooks and Vivienne Hargrave's formal fourth-seal petition.",
                "someone_behaves_badly": "Eleanor Marsh deliberately holds up the certified December 19, 1864 Baltimore receiving slip bearing Damian's intact red-wax signet right in front of Clara and Galloway, coolly noting that 'Damian Halvorsen's own Tidewater transit confession' was never entered into Bramwell's county docket.",
            },
            "core_problem": "Eleanor Marsh is no cartoonish villain; her statutory paperwork is razor-sharp, she respects the 312-acre municipal endowment deed completely, and she holds the exact intact December 19 receipt whose torn corner Damian hesitated over last night.",
            "pressure_and_dilemma": "Marsh cannot seize Vault One without Virginia bench countersignature, yet her lawful exterior masonry and brass-locket inspection at 11:15 AM puts Halvorsen Manor's Beat 41 cornerstone directly under Julian Brooks's microscope.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded on the cold steps while her brass locket sits locked inside Vault Two awaiting Marsh's legal visual inspection.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "CRITICAL FRICTION: Marsh's open mention of Damian's December 19, 1864 red-wax Tidewater signet exposes Damian's omission straight across Clara's bow.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Direct jurisdictional collision: Marsh honors county Clause Four yet invokes Baltimore's December 19 fourth seal as a superior interstate instrument.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Marsh announces Dr. Vivienne Hargrave formally filed standing as living fourth-seal co-signatory, visibly linking Goochland to Baltimore.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero Halvorsen compulsion permitted during the entire audit window; Marsh's early arrival escalates the 30-day audit into an active on-site freeze.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "NEW TRIGGER 1 PLANTED: Freezes all 1864 Halvorsen/Reid holdings until Dec 7, requires sworn access to primary records, exempts Bramwell's 312-acre municipal endowment deed, and keeps Clara in Vault One custody unless concealment or compulsion is proven.",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Dr. Vivienne Hargrave formally filed fourth-seal standing with Baltimore's Chesapeake Preservation Registry citing the December 19, 1864 Tidewater Transit Covenant",
                        "Catherine Caldwell's Richmond arrest tipped her office that someone patched Halvorsen Manor's northeast cornerstone mortar on November 4 and stored a Hargrave-foundry brass locket in Vault Two",
                        "Bramwell's 312-acre municipal timber endowment deed is legally untouchable under Virginia trust law, and she has zero desire to harm Bramwell's waterworks",
                    ],
                    "falsely_believes": [
                        "Damian and Henrik may have quietly altered Vault One's charter or hidden a cornerstone record to dodge Hargrave's fourth-seal claim"
                    ],
                    "hides": [
                        "Cold suspicion that an unnamed Richmond banking faction tried to accelerate Caldwell's seizure before Baltimore could audit the 1864 precedent properly"
                    ],
                    "must_not_know": [
                        "That her own Baltimore deputy quietly took money to have Julian Brooks carry an altered wax comparison vial"
                    ],
                },
                "npc_julian_brooks": {
                    "knows": [
                        "He is here to run XRF alloy and wax-spectroscopy checks on the Vault One Charter, the Vault Two brass locket, and Halvorsen Manor's cornerstone mortar",
                        "Marsh's deputy registrar in Baltimore handed him a sealed 'calibration control vial' and told him quietly to meet an Alderbrook courier at Goochland Ferry tonight for a supplemental baseline",
                    ],
                    "falsely_believes": [
                        "The supplemental baseline from Alderbrook is merely an aggressive Registry shortcut to speed up Marsh's audit, not outright criminal evidence tampering"
                    ],
                    "hides": [
                        "Quiet professional admiration for Clara Reid's spotless archival climate controls mixed with nervous career ambition"
                    ],
                    "must_not_know": [
                        "Anything supernatural about the Halvorsens, vervain biology, or compulsion"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Eleanor Marsh just froze all 1864 holdings under an interstate estoppel order while explicitly sparing Bramwell's 312-acre municipal endowment",
                        "Baltimore's intact December 19 receipt carries Damian Halvorsen's own red-wax signet beside Thomas Hargrave's seal, matching the exact corner torn off Henrik's copy last night",
                    ],
                    "falsely_believes": [
                        "Julian Brooks is an ordinary neutral forensic chemist working strictly by Marsh's book"
                    ],
                    "hides": [
                        "Ice-cold fury toward Damian for letting Eleanor Marsh drop his red-wax signet onto her Archive steps before he told her himself"
                    ],
                    "must_not_know": [
                        "The exact drowning of Nathaniel Hargrave on the winter ferry"
                    ],
                },
            },
            "cause_and_effect": "Beat 67 (Clerk Hollis warned Marsh arrived early while Damian hesitated over the torn December 19 corner) -> Because Eleanor Marsh serves trg_fourth_seal_estoppel_injunction on the Archive steps and produces Baltimore's intact December 19 receipt bearing Damian's red-wax signet and Vivienne Hargrave's formal fourth-seal claim -> All 1864 holdings enter a strict interstate freeze and Marsh sets a lawful 11:15 AM inspection at Halvorsen Manor's patched northeast cornerstone.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Sneer like a corrupt comic-book bureaucrat and threaten to burn Bramwell Crossing down.",
                    "original_chosen_reaction": "Praise Clerk Hollis's Vault One humidity log with crisp Maryland polish, explicitly confirm Bramwell's 312-acre municipal timber endowment is untouchable, and serve her interstate estoppel order with chilling constitutional poise while letting Damian's intact red-wax signet speak for itself.",
                    "new_light_reframe": "Establishes Eleanor Marsh as an adult, principled-yet-formidable institutional adversary worthy of HBO prestige drama.",
                    "voice_fingerprint_check": "Crisp Baltimore appellate-counsel precision; zero wasted syllables.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "obvious_cliche_reaction": "Act shifty and mustache-twirling on the steps.",
                    "original_chosen_reaction": "Compliment Clara's acid-free archival sleeves like a genuine parchment nerd while calmly requesting a daylight lime-mortar reading off Halvorsen Manor's northeast cornerstone.",
                    "new_light_reframe": "Makes Brooks feel real, smart, and grounded so his later Goochland compromise hits harder.",
                    "voice_fingerprint_check": "Dry, collegial museum-chemist technical precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total physical restraint under pressure as Marsh drops the exact December 19 red-wax signet he hesitated over last night right in front of Clara.",
                    "whole_life_pressure": "Zero compulsion allowed anywhere during the audit window, and Clara's gaze beside his shoulder just dropped ten degrees.",
                    "sensory_perceptions": {
                        "sight": "Eleanor Marsh's silver-threaded charcoal coat on Beat 1's exact wet limestone steps, a laminated photostat of his own 1864 red-wax signet, and Julian Brooks's brushed-aluminum XRF spectrometer case.",
                        "hearing": "Marsh's crisp Baltimore consonants echoing cleanly across the brick square and Clerk Hollis clearing his throat sharply.",
                        "touch_and_kinesthetics": "Cold morning wind slicing across his knuckles tucked flat against his wool coat.",
                        "smell": "Fresh leather portfolio, cold granite, winter pine, and crisp newsprint.",
                        "taste": "Bitter frost.",
                    },
                    "triggered_memories": [
                        "Beat 1 on these exact limestone steps three weeks ago, when he thought a forged calendar joke made him the sharpest player on Main Street."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, motionless composure",
                        "hidden_underlying_emotion": "Sharp personal sting knowing he broke Clara's expectation of first candor by twelve hours",
                    },
                    "needs": [
                        "Survive the 11:15 AM cornerstone inspection lawfully and give Clara the complete, unvarnished 1864 confession the minute Marsh steps off the property"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty years of interstate appellate discipline treating every 1864 Virginia sanctuary charter as sovereign law above local sentiment.",
                    "whole_life_pressure": "Her Baltimore board chair expects a preliminary interstate compliance memo before Thanksgiving dusk tomorrow.",
                    "sensory_perceptions": {
                        "sight": "An unshielded twenty-five-year-old archivist holding her ground cleanly on granite stairs beside two remarkably still Halvorsen men and a rural-exiled Virginia investigator.",
                        "hearing": "The quiet click of Clara's brass padlock and the distant town clock striking eight-thirty.",
                        "touch_and_kinesthetics": "Crisp parchment estoppel folder resting steady against her leather-gloved palm.",
                        "smell": "Cold mountain cedar, brass polish, and dry limestone.",
                        "taste": "Black Earl Grey from the Blue Ridge Inn.",
                    },
                    "triggered_memories": [
                        "Reading Thomas Hargrave's December 19, 1864 Baltimore receiving docket in a basement vault ten years ago and wondering if the Virginia branch would ever surface."
                    ],
                    "emotions": {
                        "surface_emotion": "Immaculate institutional courtesy",
                        "hidden_underlying_emotion": "Sharp professional intrigue watching Clara refuse to flinch at Damian's red-wax signet",
                    },
                    "needs": ["Serve the estoppel freeze cleanly, verify Vault One and Vault Two custody, and inspect Halvorsen Manor's patched cornerstone at 11:15 AM"],
                    "intentions": "Deliver the statutory freeze clearly, reassure Bramwell's town officers their 312-acre endowment is safe, and drop Damian's December 19 signet squarely onto the record.",
                    "internal_monologue": "Clara Reid keeps a spotless vault, and Martin Galloway is clearly not Richmond's lapdog. Good. Now watch Damian Halvorsen's stillness when I lay Thomas Hargrave's December nineteenth signet beside his archivist's sleeve.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine museum-scientist fascination warring quietly with pressure from Marsh's deputy registrar to deliver an airtight anomaly report.",
                    "whole_life_pressure": "His Baltimore lab's annual accreditation review lands next Monday and Marsh's deputy hinted a smooth Virginia audit secures his directorship.",
                    "sensory_perceptions": {
                        "sight": "Clean brass climate gauges inside the Archive vestibule and the crisp edge of Clara's ungloved fingers accepting the statutory receipt.",
                        "hearing": "Marsh's crisp legal recitation and the hum of the Archive's dehumidifier.",
                        "touch_and_kinesthetics": "Heavy aluminum handle of his portable XRF spectrometer tugging at his right fingers.",
                        "smell": "Clean archival silica gel, espresso on his own breath, and cold stone.",
                        "taste": "Double espresso.",
                    },
                    "triggered_memories": [
                        "Cataloguing nineteenth-century Maryland wax seals at Johns Hopkins before joining the Chesapeake Registry."
                    ],
                    "emotions": {
                        "surface_emotion": "Collegial, understated scholarly poise",
                        "hidden_underlying_emotion": "Faint prickle of discomfort thinking about tonight's off-book Goochland courier drop",
                    },
                    "needs": ["Keep his technical scope strictly professional on the steps and schedule the 11:15 AM masonry and locket readings"],
                    "intentions": "Introduce his non-destructive assay protocol politely to Clara and confirm the 11:15 AM Halvorsen Manor cornerstone inspection.",
                    "internal_monologue": "Miss Reid actually maintains forty-five percent relative humidity in a mountain county archive. Impressive. Keep it strictly technical here, Julian, and do not think about that sealed vial in your briefcase until Goochland.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Every ounce of archival dignity locking into armor so Eleanor Marsh never sees the bruise Damian's silence just left.",
                    "whole_life_pressure": "She must guard Vault One lawfully without giving Marsh a single procedural pretext to suspend her keys.",
                    "sensory_perceptions": {
                        "sight": "Damian Halvorsen's intact red-wax signet gleaming on Marsh's certified photostat right where Henrik's copy had a jagged tear.",
                        "hearing": "Marsh explicitly excluding Bramwell's 312-acre municipal endowment from the freeze.",
                        "touch_and_kinesthetics": "Heavy stamped estoppel paper resting cold in her palm.",
                        "smell": "Cold November limestone and crisp ink.",
                        "taste": "Sharp mountain air.",
                    },
                    "triggered_memories": [
                        "Last night at five-forty when Damian stared silently at that exact torn corner instead of telling her the truth."
                    ],
                    "emotions": {
                        "surface_emotion": "Ice-clear civic composure",
                        "hidden_underlying_emotion": "Deep, quiet anger at Damian held strictly behind closed doors until Marsh leaves",
                    },
                    "needs": ["Log Marsh's estoppel order properly with Clerk Hollis, protect Vault One's chain of custody, and hold Damian accountable at two-thirty"],
                    "intentions": "Accept the statutory freeze cleanly in front of Harlan and Galloway while putting Marsh on notice that Virginia law still rules Vault One.",
                    "internal_monologue": "Damian's own red-wax signet on December nineteenth. She brought the exact corner he tore off. Smile politely, Clara, log the docket with Walter, and at two-thirty this afternoon Damian Halvorsen tells me every single word or we are done.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp statutory skepticism clocking how fast Baltimore learned about Halvorsen Manor's November 4 cornerstone opening.",
                    "whole_life_pressure": "Making sure Marsh's interstate warrant stays strictly inside Virginia Magistrate boundaries.",
                    "sensory_perceptions": {
                        "sight": "Marsh's spotless Virginia reciprocity stamp and Brooks's sleek aluminum XRF case.",
                        "hearing": "Acting Sheriff Harlan shifting calmly beside the brass handrail.",
                        "touch_and_kinesthetics": "Wool coat collar turned up against the brisk Main Street draft.",
                        "smell": "Cold stone and mint tea.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": [
                        "Standing on these courthouse blocks three weeks ago when Catherine Caldwell tried to weaponize state paperwork."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, watchful courtesy",
                        "hidden_underlying_emotion": "Alert suspicion wondering who leaked the November 4 cornerstone detail to Baltimore",
                    },
                    "needs": ["Attend the 11:15 AM Halvorsen Manor exterior inspection as sworn Virginia witness"],
                    "intentions": "Verify Marsh's warrant boundaries aloud and announce he and Harlan will witness every minute of the 11:15 AM assay.",
                    "internal_monologue": "Marsh knows her statutory boundaries better than Caldwell ever did. She left Bramwell's timber trust alone and went straight for the December fourth seal and that cornerstone. I will stand right beside Brooks's little silver box at eleven-fifteen.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. FOUNDERS' ARCHIVE STEPS - MORNING\n\n"
                "Cold gray light washes Beat One's limestone stairs. ELEANOR MARSH, fifty-two, immaculate in a silver-threaded charcoal coat, ascends calmly beside forensic examiner JULIAN BROOKS, thirty-six, carrying an aluminum XRF case. Marsh hands CLARA a stamped blue interstate folio.\n\n"
                "ELEANOR MARSH\n"
                "Good morning, Miss Reid. Eleanor Marsh, Chief Registrar, Chesapeake Preservation Registry. First, put Clerk Hollis and Acting Sheriff Harlan at ease: Bramwell Crossing's three-hundred-and-twelve-acre municipal waterworks endowment is permanently outside our reach and stays untouched. Second, under the December nineteenth, eighteen sixty-four Interstate Registry Protocol, I am serving a fourteen-day Fourth-Seal Estoppel Order freezing every Halvorsen and Reid eighteen sixty-four instrument through December seventh. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_fourth_seal_estoppel_injunction",
                    75,
                    {
                        "name": "The Fourth-Seal Interstate Estoppel Order",
                        "activation_status": "active",
                        "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                        "condition": "Invoked under Baltimore's December 19, 1864 Chesapeake Interstate Registry Protocol; freezes all 1864 Halvorsen and Reid holdings through December 7, 2026 and triggers automatic sanctuary revocation review if (1) any primary 1864 record is concealed after sworn demand, (2) any Halvorsen exercises supernatural compulsion anywhere during the 30-day audit window, or (3) Tidewater heir Dr. Vivienne Hargrave presents an authenticated unbroken fourth-seal counterpart.",
                        "exceptions": [
                            "Cannot touch Bramwell Crossing's permanently recorded 312-acre Municipal Waterworks & School Endowment Trust deed",
                            "Requires Virginia Magistrate countersignature or sworn proof of concealment before physical Vault One seizure",
                            "Narrows to formal mediation if the 1864 Tidewater blood-debt restitution ledger is produced intact",
                        ],
                        "hard_invariants": [
                            "Zero Halvorsen compulsion permitted anywhere during the audit window",
                            "Clara Reid retains lawful Vault One keys unless proven personally complicit in concealing primary 1864 records",
                        ],
                        "intensity_driver": "fourteen_day_interstate_estoppel_freeze_active",
                        "cooldown_or_timer_hours": 336.0,
                    },
                    "Eleanor Marsh serves the formal 14-day Fourth-Seal Interstate Estoppel Order on the Founders' Archive steps",
                    trigger_id="trg_fourth_seal_estoppel_injunction",
                )
                + "\n\n"
                "Marsh lifts one laminated photostat calmly from her leather portfolio, displaying an intact December nineteenth, eighteen sixty-four receiving slip stamped with Thomas Hargrave's alder leaf beside Damian Halvorsen's own crimson wax signet. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_eleanor_marsh",
                    50,
                    {
                        "location": "founders_archive_steps",
                        "age": 52,
                        "role": "chief_registrar_chesapeake_preservation_registry",
                        "emotional": "immaculate_institutional_poise",
                    },
                    "Eleanor Marsh arrives fourteen days early and unveils Baltimore's intact December 19, 1864 receipt bearing Damian's red-wax signet",
                )
                + "\n\n"
                "ELEANOR MARSH\n"
                "Dr. Vivienne Hargrave petitioned Baltimore Monday morning as living co-signatory to the Fourth Seal. You retain your Vault One keys today, Miss Reid, provided zero primary records are concealed and zero unlawful coercion touches this audit. Naturally, I assume Mr. Damian Halvorsen already shared his own red-wax Tidewater transit signet with his town archivist.\n\n"
                "CLARA's posture stays glass-still beside Damian. JULIAN BROOKS lifts his aluminum spectrometer politely.\n\n"
                "JULIAN BROOKS\n"
                "Forgive the early morning, Miss Reid; your Vault climate logs are genuinely first-rate. Non-destructive XRF alloy and wax readings only. I will examine the Vault One parchment and your Vault Two brass locket here under Clerk Hollis's eye, then inspect the November fourth lime-mortar repair on Halvorsen Manor's northeast cornerstone at eleven-fifteen. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_julian_brooks",
                    25,
                    {
                        "location": "founders_archive_steps",
                        "age": 36,
                        "role": "forensic_wax_and_parchment_examiner",
                        "emotional": "collegial_scholarly_precision",
                    },
                    "Forensic examiner Julian Brooks requests non-destructive XRF assays on Vault One, the Vault Two Hargrave brass locket, and Halvorsen Manor's Beat 41 cornerstone",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Acting Sheriff Harlan and I will witness every reading on the manor lawn, Registrar Marsh, strictly under Virginia Magistrate boundaries. Curious, though: how did Baltimore learn about fresh mortar on a private rural cornerstone before Thanksgiving?\n\n"
                "CLARA\n"
                "Let us keep the record spotless from minute one, Registrar. Clerk Hollis will log your estoppel folio into Vault One's receipt ledger before you touch a single sleeve, and Acting Sheriff Harlan will escort my brass locket back into county custody the instant Mr. Brooks completes his alloy reading. You are welcome to inspect every line of eighteen sixty-four ink we hold, strictly inside Virginia law.\n\n"
                "ELEANOR MARSH\n"
                "Good preservationists read county arrest transcripts closely, Investigator, and wise county custodians never obstruct an interstate docket, Miss Reid. Eleven-fifteen sharp at the northeast stone, gentlemen. And Miss Reid, do bring that Hargrave-foundry brass locket along."
            )
        },
        "player_handoff": {
            "active_dilemma": "Eleanor Marsh just served trg_fourth_seal_estoppel_injunction, displayed Damian's intact December 19 red-wax signet right in front of an ice-calm Clara, and ordered Julian Brooks to inspect the Vault Two brass locket and Halvorsen Manor's freshly patched northeast cornerstone at 11:15 AM.",
            "prompt": "Fast-forward two hours and forty-five minutes to 11:15 AM at Halvorsen Manor's northeast cornerstone (direct Beat 41 callback) as Julian Brooks runs his XRF alloy scan on Clara's brass locket and scrapes a trace of fresh November mortar while Marsh probes the December 19 Tidewater ferry dossier: what do you observe Brooks quietly slipping into his sample kit?",
        },
    }

    return [
        (move_65, beat_65),
        (move_66, beat_66),
        (move_67, beat_67),
        (move_68, beat_68),
    ]


def _build_chunk_7_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 69-72 (Cornerstone Audit, Full 1864 Confession, Goochland River Tavern, Alderbrook Glasshouse)."""

    # =========================================================================
    # BEAT 69: Fresh Mortar on Old Stone (Tuesday, Nov 24, 2026 | 11:15 AM)
    # =========================================================================
    move_69 = (
        "Two hours and forty-five minutes later at eleven-fifteen Tuesday morning beside "
        "Halvorsen Manor's northeast granite cornerstone, I stand motionless near the dry "
        "hemlocks with Henrik, Clara, Acting Sheriff Harlan, and Martin Galloway while "
        "Julian Brooks kneels to sample the fresh November lime mortar and run his handheld "
        "XRF alloy probe over Clara's Vault Two brass locket. Keeping my gaze steady on "
        "Brooks's gloved left hand as he subtly slips a second unnumbered glass wax vial "
        "into his aluminum case beside the genuine cornerstone scraping, I meet Eleanor "
        "Marsh's probing mention of the December nineteenth Tidewater ferry without a single "
        "defensive quip or supernatural shortcut."
    )
    beat_69 = {
        "turn_metadata": {
            "beat_id": 69,
            "scene_title": "Fresh Mortar on Old Stone",
            "location_id": "loc_halvorsen_manor_cornerstone",
            "in_world_timestamp": "2026-11-24T11:15:00Z",
            "in_world_day_label": "Tuesday, Nov 24, 2026 | 11:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h 45m from Tuesday 2026-11-24T08:30:00Z to 2026-11-24T11:15:00Z; relocates cleanly to Halvorsen Manor's northeast granite cornerstone (direct Beat 41 callback).",
            "why_cut_here": "Pays off BOTH Beat 41's cornerstone mortar and Beat 15's forged brass locket under forensic XRF scrutiny: Brooks confirms the Alderbrook 1859 foundry alloy stamp aloud while quietly pocketing an unnumbered secondary wax tube Damian spots cleanly, and Marsh's dry question about the December 19 Tidewater ferry pushes Clara past polite waiting toward a private 2:30 PM reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh wants physical forensic proof linking Halvorsen Manor's cornerstone, Vault Two's locket, and the missing December 19 ferry covenant; Julian Brooks wants his off-book sample vial tucked unseen into his case; Clara wants to know why Marsh just used the words 'Tidewater ferry' while Damian went rigid.",
                    "what_if_they_fail": "If Brooks enters a doctored wax assay into Marsh's Baltimore docket, Marsh gains legal pretext to suspend Clara's Vault One custody before December 7.",
                    "why_now": "11:15 AM lawful exterior inspection on the manor lawn under Galloway's and Harlan's live observation.",
                },
                "value_charge_flip": "forensic_cleanliness: transparent_inspection -> compromised_sample_spotted",
                "active_opposition_and_clock": "Eleanor Marsh's 14-day trg_fourth_seal_estoppel_injunction; Brooks driving east toward Goochland this evening for his supplemental baseline drop; 2:30 PM reckoning looming with Clara.",
                "someone_behaves_badly": "Eleanor Marsh glances openly at Henrik's scarred shoulder and the newly posted 312-acre municipal endowment boundary signs, dryly characterizing Halvorsen Manor's Season 1 restitution as 'a very expensive fire sale by men hiding a fourth instrument.'",
            },
            "core_problem": "Damian spots Brooks quietly pocketing an unnumbered glass vial during a lawful inspection, yet challenging him without proof looks like panic while Clara is already boiling silently over Marsh's 'Tidewater ferry' drop.",
            "pressure_and_dilemma": "Marsh's forensic trail is real, Brooks's chain of custody just looked subtly dirty, and Damian can no longer delay telling Clara the complete, ugly truth about Nathaniel Hargrave.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara holds her Vault Two brass locket briefly in gloved cotton hands for Brooks's XRF scan before locking it back inside its archival box, keeping her own throat completely clear of vervain.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "BREAKING POINT REACHED: Hearing Marsh drop the words 'Tidewater ferry fatality' right beside the cornerstone pushes Clara to demand a locked-door accounting at 2:30 PM.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Zero compulsion used on Brooks or Marsh despite Damian catching Brooks's subtle vial sleight of hand.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Brooks's XRF copper-zinc-tin alloy reading confirms Clara's brass locket came from Thomas Hargrave's 1859 Alderbrook Hall iron-and-brass foundry.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero Halvorsen compulsion permitted during the 30-day audit window; Marsh prepares her formal pre-hearing report.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Marsh exercises her lawful exterior inspection clause at Beat 41's cornerstone, confirming November 4 lime mortar matches the exact dawn before Magistrate Fletcher's Season 1 hearing.",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Halvorsen Manor's northeast cornerstone holds fresh November 4 lime mortar matching the exact morning Evelyn Reid's third diary page surfaced in court",
                        "Clara's Vault Two locket carries the exact copper-tin-antimony signature of Thomas Hargrave's 1859 Alderbrook foundry",
                        "Damian went completely motionless at the phrase 'December nineteenth Tidewater ferry'",
                    ],
                    "falsely_believes": [
                        "Julian Brooks's lab calibration vials are 100% standard Baltimore Registry controls"
                    ],
                    "hides": [
                        "Sharp intellectual respect for Clara's refusal to flinch, paired with determination to see Dr. Vivienne Hargrave's original fourth-seal counterpart before Thanksgiving"
                    ],
                    "must_not_know": [
                        "That Brooks slipped an unnumbered secondary wax vial into his spectrometer case right beside the cornerstone"
                    ],
                },
                "npc_julian_brooks": {
                    "knows": [
                        "The brass locket genuinely matches 1859 Tidewater brass and the fresh cornerstone mortar is ordinary modern lime putty",
                        "He quietly tucked the unnumbered wax-calibration vial from Marsh's deputy registrar beside his authentic Vault One swab, and thinks nobody noticed",
                    ],
                    "falsely_believes": [
                        "Damian Halvorsen was staring at Eleanor Marsh rather than watching his left glove slip the unnumbered vial into the aluminum case"
                    ],
                    "hides": [
                        "Sweating guilt at bending museum-grade chain of custody to appease Marsh's deputy registrar"
                    ],
                    "must_not_know": [
                        "That Damian saw the unnumbered vial cleanly and Isabel is already staked out near Goochland Courthouse"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Her grandmother's brass locket definitely came from Thomas Hargrave's 1859 Alderbrook foundry",
                        "Eleanor Marsh just linked December 19, 1864 to a 'Tidewater ferry fatality' and Damian froze cold on the lawn",
                    ],
                    "falsely_believes": [
                        "Brooks simply took standard forensic swabs from the cornerstone"
                    ],
                    "hides": [
                        "Cold, controlled anger waiting only until Marsh's SUV clears the gravel before shutting the Archive reading-room door on Damian"
                    ],
                    "must_not_know": [
                        "That Brooks quietly palmed a second unnumbered wax vial until Damian tells her"
                    ],
                },
            },
            "cause_and_effect": "Beat 68 (Marsh served the estoppel order and demanded cornerstone and locket inspection) -> Because Brooks confirms the 1859 Alderbrook foundry brass hallmark while secretly tucking an unnumbered wax vial Damian spots, and Marsh drops the phrase 'Tidewater ferry fatality' aloud -> Clara's patience with partial 1864 truths snaps cleanly and she sets a private 2:30 PM reckoning with Damian at the Archive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_brooks",
                    "obvious_cliche_reaction": "Fumble the vial loudly and look panicked like a bad sitcom spy.",
                    "original_chosen_reaction": "Recite exact copper-zinc-antimony percentages off his XRF tablet with genuine scholarly absorption while sliding the unnumbered glass vial smoothly into the foam cutout with trained laboratory economy.",
                    "new_light_reframe": "Makes Damian's sharp eye feel earned rather than Brooks looking incompetent.",
                    "voice_fingerprint_check": "Crisp, technical metallurgical conservationist cadence.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Accuse Clara directly of fraud on the lawn.",
                    "original_chosen_reaction": "Observe the municipal timber signs and Henrik's stiff shoulder with cool appellate irony, drop 'Tidewater ferry fatality' as a quiet factual parenthesis, and excuse herself briskly to draft her afternoon interstate memo.",
                    "new_light_reframe": "Turns polite institutional precision into razor-sharp psychological pressure.",
                    "voice_fingerprint_check": "Dry, measured Baltimore legal polish.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Predatory sharp-eyed tracking spotting Brooks's subtle left-hand vial swap while deliberately restraining every impulse to confront him prematurely.",
                    "whole_life_pressure": "Clara's quiet stance beside the granite wall tells him plainly that two-thirty is the reckoning he earned by hesitating last night.",
                    "sensory_perceptions": {
                        "sight": "The faint flash of an unlabeled glass wax tube disappearing behind gray foam inside Brooks's aluminum case and Clara's white cotton archival gloves locking her locket back inside its tin box.",
                        "hearing": "The low electronic beep of Brooks's handheld XRF reader and Marsh's heeled boots crunching dry gravel.",
                        "touch_and_kinesthetics": "Chilly mountain air against his palms kept deliberately loose at his sides.",
                        "smell": "Cold granite, wet pine needles, fresh lime mortar, and winter frost.",
                        "taste": "Dry mountain air.",
                    },
                    "triggered_memories": [
                        "Henrik prying this exact northeast cornerstone open in the dark three weeks ago (Beat 41) to rescue Evelyn Reid's third diary page."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, watchful poise",
                        "hidden_underlying_emotion": "Sharp tactical alertness over Brooks's dirty vial colliding with heavy accountability toward Clara",
                    },
                    "needs": [
                        "Tell Clara every single brutal fact of December 1864 at 2:30 PM AND track where Brooks takes that unnumbered vial tonight"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical legal instinct testing every seam between Henrik's silence, Damian's stillness, and Clara's composure.",
                    "whole_life_pressure": "She still needs to call Dr. Vivienne Hargrave before dusk to confirm when Alderbrook's original fourth-seal counterpart enters Registry custody.",
                    "sensory_perceptions": {
                        "sight": "Fresh pale-gray lime putty filling the northeast stone joint and new green municipal endowment posts gleaming past the hemlock treeline.",
                        "hearing": "Brooks reciting exact 1859 alloy percentages and Henrik's measured baritone holding steady.",
                        "touch_and_kinesthetics": "Cold wind brushing her silver-pinned hair.",
                        "smell": "Cedar woodsmoke from the portico lumber and cold damp moss.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": [
                        "Reading the margin note on Thomas Hargrave's December 19, 1864 Baltimore docket mentioning a drowned younger brother."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool appellate courtesy",
                        "hidden_underlying_emotion": "Sharp satisfaction seeing her quiet ferry remark crack the Halvorsens' composure without raising her voice",
                    },
                    "needs": ["Conclude the lawful exterior inspection cleanly and review Brooks's overnight XRF calibration report before Thanksgiving"],
                    "intentions": "Deliver one incisive parting observation tying the 312-acre transfer and the Tidewater ferry together, then withdraw cleanly to the Blue Ridge Inn.",
                    "internal_monologue": "November fourth lime putty, Alderbrook eighteen fifty-nine brass, and Damian Halvorsen went completely rigid at the word 'ferry.' Let Miss Reid ask him the rest behind closed doors; I have a Registry docket to prepare.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Lab-technician muscle memory hiding a guilty shortcut behind smooth scientific patter.",
                    "whole_life_pressure": "He has a two-hour drive east to Goochland Ferry by dusk to pick up the deputy registrar's promised 'supplemental baseline.'",
                    "sensory_perceptions": {
                        "sight": "A crisp XRF alloy histogram glowing blue on his handheld tablet and the neat copper hallmark stamped inside the locket hinge.",
                        "hearing": "Galloway's heavy boots shifting behind him on frozen grass.",
                        "touch_and_kinesthetics": "Thin nitrile gloves clicking shut the aluminum latches of his spectrometer case.",
                        "smell": "Cold stone dust and wet wool.",
                        "taste": "Stale espresso.",
                    },
                    "triggered_memories": [
                        "Marsh's deputy registrar in Baltimore patting his shoulder Monday morning and saying 'Do not overcomplicate the wax chemistry, Julian.'"
                    ],
                    "emotions": {
                        "surface_emotion": "Brisk scholarly neutrality",
                        "hidden_underlying_emotion": "Tight, uneasy itch wondering if the dark-haired Halvorsen brother was actually watching his left hand",
                    },
                    "needs": ["Snap the case shut cleanly, log his assay chain with Galloway, and get back to the inn"],
                    "intentions": "Read the locket alloy and mortar findings cleanly aloud and pack up fast.",
                    "internal_monologue": "Seventy-one percent copper, twenty-seven zinc, trace Tidewater antimony. Authentic eighteen fifty-nine Alderbrook brass. Now snap the lid shut cleanly and get back to the car before anyone asks why tube four has no barcode.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined self-command locking every flicker of betrayal beneath polished archival professionalism until Marsh's car clears the iron gate.",
                    "whole_life_pressure": "She still has to return the Vault Two locket under Clerk Hollis's dual-key log by one o'clock.",
                    "sensory_perceptions": {
                        "sight": "The tiny stamped alder-leaf hallmark inside her grandmother's brass hinge magnified on Brooks's screen and Damian's motionless profile against dark hemlocks.",
                        "hearing": "Eleanor Marsh calmly dropping the words 'Tidewater ferry fatality' into bright mountain air.",
                        "touch_and_kinesthetics": "Cold enamel lid of her archival specimen box gripped steadily in both hands.",
                        "smell": "Damp winter earth, pine needles, and lime dust.",
                        "taste": "Bitter frost.",
                    },
                    "triggered_memories": [
                        "Sitting beside the hearth six nights after Beat 18 promising Damian that an open book was the only rule she would never bend."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, unshakeable archival grace",
                        "hidden_underlying_emotion": "Sharp hurt and cold anger at being blindsided on the Halvorsen lawn over a fatal 1864 ferry secret",
                    },
                    "needs": ["Return the locket cleanly to Vault Two and confront Damian alone in the Archive reading room at 2:30 PM"],
                    "intentions": "Answer Marsh with crisp dignity, walk calmly back toward her Volvo, and leave Damian an unmistakable 2:30 PM summons.",
                    "internal_monologue": "A Tidewater ferry fatality. Not a land dispute, not a clerical bill of lading: a dead man on a winter ferry, and Eleanor Marsh just handed it to me in front of my sheriff. Two-thirty, Damian. Every single word.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Heavy fraternal regret watching Clara's shoulders go straight as granite at Marsh's ferry remark.",
                    "whole_life_pressure": "Cold air knifing across his scarred left shoulder as he stands motionless beside the patched cornerstone he cracked open in Beat 41.",
                    "sensory_perceptions": {
                        "sight": "Fresh mortar drying pale against weathered 1864 limestone and Clara's brisk walk back toward the gravel drive.",
                        "hearing": "Marsh's cool irony about the 312-acre municipal endowment.",
                        "touch_and_kinesthetics": "Stiff scarred tissue pulling beneath heavy dark wool.",
                        "smell": "Wet cedar, frost, and fresh lime.",
                        "taste": "Iron quiet.",
                    },
                    "triggered_memories": [
                        "Pulling his own chisel out of this exact mortar seam at 5:12 AM in Beat 41 while swearing no more buried secrets."
                    ],
                    "emotions": {
                        "surface_emotion": "Solemn, quiet dignity",
                        "hidden_underlying_emotion": "Deep remorse knowing his well-meant silence last night just handed Marsh a blade to use on Clara",
                    },
                    "needs": ["Tell Damian plainly to hold nothing back at 2:30 PM while watching Brooks's departure"],
                    "intentions": "Defend the 312-acre timber restitution calmly against Marsh's sneer and tell Damian quietly afterward that Clara deserves the whole truth today.",
                    "internal_monologue": "My mistake last night, trying to soften the blow for Damian. Marsh just threw the ferry onto the lawn anyway. Go down to that reading room at two-thirty, brother, and bleed the truth clean.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR NORTHEAST CORNERSTONE - LATE MORNING\n\n"
                "Cold sunlight glints off pale November lime mortar patching the granite seam. JULIAN BROOKS kneels in nitrile gloves, running his handheld XRF wand over CLARA's brass locket before snapping a glass tube smoothly into his aluminum case. Beside the authentic mortar swab, his left thumb tucks an unnumbered glass wax vial neatly behind gray foam. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_julian_brooks",
                    50,
                    {
                        "location": "halvorsen_manor_cornerstone",
                        "functional_or_digital_state": "concealed_unnumbered_wax_vial_in_xrf_case",
                    },
                    "Julian Brooks quietly slips an unnumbered wax-calibration vial beside his authentic swabs inside his XRF case while Damian watches",
                )
                + "\n\n"
                "JULIAN BROOKS\n"
                "Seventy-one percent copper, twenty-seven zinc, trace Tidewater antimony. That brass housing was unmistakably cast at Thomas Hargrave's eighteen fifty-nine Alderbrook foundry, Miss Reid. And this granite seam holds ordinary modern lime putty cured roughly three weeks ago. My portable XRF assay prints overnight once I run a standard baseline check.\n\n"
                "ELEANOR MARSH lifts her cool gaze from the cornerstone toward Henrik's stiff left shoulder and the newly planted municipal timber endowment signs gleaming down the pine ridge.\n\n"
                "ELEANOR MARSH\n"
                "Fascinating timing, gentlemen. Fresh mortar from November fourth, three hundred and twelve ancestral timber acres surrendered overnight into municipal trust, and a newly scarred shoulder from an engineered red-vervain ambush. From Baltimore's bench, it looks remarkably like a very expensive fire sale by men trying to outrun a fourth instrument. Tell me, Miss Reid: did either brother mention the December nineteenth, eighteen sixty-four Tidewater ferry fatality before signing your county charter? "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "halvorsen_manor_cornerstone",
                        "emotional": "razor_cool_demand -> ice_calm_betrayed_resolve",
                        "knowledge_gained": "december_19_1864_involved_tidewater_ferry_fatality",
                    },
                    "Eleanor Marsh drops the December 19, 1864 Tidewater ferry fatality aloud in front of Clara at the cornerstone",
                )
                + "\n\n"
                "HENRIK\n"
                "(steady, unhurried pride beneath gray wool)\n"
                "Bramwell Crossing owns those three hundred and twelve acres because Evelyn Reid's people earned them in eighteen sixty-four and Richmond bankers tried to starve the town's schools, Registrar Marsh. Call honest restitution a fire sale if it helps your Baltimore brief.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Your visual inspection is logged and signed, Registrar, and Miss Reid is returning her Vault Two locket under Acting Sheriff Harlan's escort. Unless your spectrometer found a felony in lime mortar, we are finished on private ground.\n\n"
                "Marsh inclines her silver head briskly and walks down the gravel beside Brooks's silver case. CLARA locks her brass locket cleanly into its archival box, turning once toward Damian with bone-dry composure.\n\n"
                "CLARA\n"
                "I will log Vault Two back in with Walter Hollis by one. Meet me alone in the Archive reading room at two-thirty sharp, Damian. Not Henrik, not Martin, and no torn corners left in the drawer. Either I hear every word about that December eighteen sixty-four ferry from your own mouth, or our open ledger closes today."
            )
        },
        "player_handoff": {
            "active_dilemma": "You spotted Julian Brooks slipping an unnumbered wax-calibration vial into his XRF case right beside the cornerstone swabs, while Eleanor Marsh's deliberate drop of 'the December 19, 1864 Tidewater ferry fatality' pushed Clara to demand a locked-door accounting alone at 2:30 PM.",
            "prompt": "Fast-forward three hours and fifteen minutes to 2:30 PM inside the quiet Founders' Archive reading room as Clara closes the oak door behind you unshielded and waits across the table: lay out the full, unvarnished December 1864 truth about Nathaniel Hargrave without dodging a single detail, and share what you caught Julian Brooks hiding in his silver case.",
        },
    }

    # =========================================================================
    # BEAT 70: What You Left Out of 1864 (Tuesday, Nov 24, 2026 | 2:30 PM)
    # =========================================================================
    move_70 = (
        "Three hours and fifteen minutes later at two-thirty Tuesday afternoon inside the "
        "quiet Founders' Archive reading room, I shut the heavy oak door behind me and sit "
        "across from unshielded Clara without a single sarcastic line, excuse, or dodge left "
        "in my pocket. Laying both palms flat on the scarred wood, I tell her the ugly, exact "
        "truth of December nineteenth, eighteen sixty-four: drunk on reckless immortal arrogance, "
        "I compelled Thomas Hargrave's twenty-nine-year-old younger brother Nathaniel to divert "
        "a border patrol onto an iced James River ferry whose hawser snapped in the dark, drowning "
        "him; Henrik signed the Fourth Seal carrying my red-wax admission of reckless compulsion "
        "to stop a blood feud and save Evelyn Reid. Before she even answers, I add quietly that "
        "I have no defense for hesitating last night, and that Julian Brooks just slipped an "
        "unnumbered wax vial into his spectrometer case beside our cornerstone."
    )
    beat_70 = {
        "turn_metadata": {
            "beat_id": 70,
            "scene_title": "What You Left Out of 1864",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2026-11-24T14:30:00Z",
            "in_world_day_label": "Tuesday, Nov 24, 2026 | 2:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 15 minutes",
            "calendar_check": "Advances monotonically +3h 15m from Tuesday 2026-11-24T11:15:00Z to 2026-11-24T14:30:00Z; grounded inside the closed Founders' Archive reading room.",
            "why_cut_here": "Delivers Season 2 Act I's rawest relational crucible: Damian finally confesses the full 1864 Nathaniel Hargrave compulsion drowning openly to Clara; Clara refuses cheap instant absolution, holding him strictly to trg_hearth_threshold_covenant's terms while recognizing the structural horror of reckless compulsion vs. who he is trying to become, AND pivots decisively to action: they drive east to Goochland tonight to meet Isabel and face Dr. Vivienne Hargrave's counterpart parchment directly!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants the unvarnished truth about Nathaniel Hargrave and proof Damian will never hide behind partial disclosure again; Damian wants to face her anger honestly without pleading for cheap forgiveness while flagging Brooks's compromised wax vial.",
                    "what_if_they_fail": "If Clara walks away from the covenant or loses trust in his candor, Marsh and Hargrave tear Halvorsen Manor's sanctuary apart effortlessly.",
                    "why_now": "2:30 PM Tuesday; Brooks is already packing for his evening Goochland trip and Isabel is waiting sixty miles east.",
                },
                "value_charge_flip": "covenant_trust: fractured_by_omission -> bruised_yet_reopened_on_hard_terms",
                "active_opposition_and_clock": "Eleanor Marsh's 14-day estoppel order; Julian Brooks carrying an unnumbered wax vial east toward Goochland tonight; Dr. Vivienne Hargrave holding Nathaniel's 1864 red-wax confession.",
                "someone_behaves_badly": "Clara refuses to soften the blow or grant Damian a warm embrace after his confession, telling him flatly that hiding a fatal compulsion confession behind a torn receipt corner almost cost him everything they built since Beat 1.",
            },
            "core_problem": "Damian's 1864 arrogance drowned an innocent twenty-nine-year-old man via reckless compulsion, and his twelve-hour hesitation last night bruised the exact candor covenant separating him from the monster he used to be.",
            "pressure_and_dilemma": "Clara cannot erase 1864 or pretend the omission did not sting, yet she also refuses to let a dirty forensic wax vial hand Baltimore a fraudulent seizure of Bramwell Crossing.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara sits completely unshielded across the oak table while hearing Damian confess a fatal 1864 compulsion—choosing clear-eyed adult agency over reaching back for her Vault Two locket.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "CRUCIBLE TEST: Damian fulfills the 1864 full-transparency clause completely at last; Clara does not sever the covenant yet puts Damian squarely on notice that earning back unarmored warmth happens on the road east, never through charm.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Zero compulsion exercised; the 1864 drowning explains WHY Evelyn Reid and Henrik insisted on Clause Four ('No Forced Mind Within the County Seal') in the first place!",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Clara realizes Vivienne Hargrave bred frost-hardy red vervain specifically to ensure no future Hargrave ever dies from an immortal's casual gaze.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero Halvorsen compulsion permitted during the entire audit window; Brooks's unnumbered wax vial suggests someone inside the audit is cheating.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "If Brooks submits a fraudulent XRF mismatch, Marsh's estoppel freeze becomes an immediate Vault One seizure petition.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "In December 1864 Damian recklessly compelled twenty-nine-year-old Nathaniel Hargrave to divert a border patrol onto an iced James River ferry where the hawser snapped and Nathaniel drowned",
                        "Henrik negotiated the December 19 Fourth Seal bearing Damian's red-wax admission with Thomas Hargrave to prevent a blood feud and keep Evelyn Reid safe",
                        "Julian Brooks quietly tucked an unnumbered secondary glass wax vial inside his aluminum XRF case beside the cornerstone swabs",
                    ],
                    "falsely_believes": [
                        "Eleanor Marsh personally orchestrated Brooks's dirty calibration vial rather than suspecting Marsh's Baltimore deputy"
                    ],
                    "hides": [
                        "Raw, conflicting ache: horror at what reckless 1864 Damian caused, anger at last night's pause, and reluctant respect that he laid every brutal syllable out now without begging"
                    ],
                    "must_not_know": [
                        "That Evelyn Reid herself secretly counter-signed an 1865 sunset addendum hidden inside Alderbrook's mahogany seal box"
                    ],
                },
            },
            "cause_and_effect": "Beat 69 (Marsh dropped the Tidewater ferry fatality aloud while Damian caught Brooks palming an unnumbered wax vial) -> Because Damian confesses Nathaniel Hargrave's 1864 drowning without excuses and alerts Clara to Brooks's dirty vial -> Clara withholds easy absolution yet refuses to surrender Bramwell Crossing to fraud, ordering them east to Goochland tonight to link up with Isabel and face Dr. Vivienne Hargrave at dawn.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Burst into melodramatic tears and either storm out forever or instantly kiss his guilt away.",
                    "original_chosen_reaction": "Sit completely still absorbing the exact human weight of a twenty-nine-year-old drowned by casual compulsion, connect it sharply to why Evelyn Reid wrote Clause Four and why Vivienne Hargrave bred winter vervain, refuse to hug or absolve him cheaply, and pivot straight into tactical partnership for tonight's drive east to Goochland.",
                    "new_light_reframe": "Elevates Clara into an unforgettable adult protagonist who separates moral clarity from theatrical meltdowns.",
                    "voice_fingerprint_check": "Incisive, unflinching Virginia archival intellect.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Stripped clean of 162 years of protective wit, taking Clara's honest anger without reaching for charm, deflection, or shortcuts.",
                    "whole_life_pressure": "Three hours until dusk, sixty miles east to Goochland Courthouse, and Brooks's unnumbered glass vial already in motion.",
                    "sensory_perceptions": {
                        "sight": "Late afternoon sun slanting across dust motes in the Archive reading room, Clara's unshielded throat steady above slate wool, and her dark eyes holding his without flinching once.",
                        "hearing": "The heavy brass pendulum of the Archive wall clock ticking cleanly across five seconds of charged silence.",
                        "touch_and_kinesthetics": "Cool scarred oak table under both flat palms.",
                        "smell": "Old rag linen, cedar oil, and faint rain mist outside the tall sash windows.",
                        "taste": "Bitter honesty.",
                    },
                    "triggered_memories": [
                        "Beat 50 at the County-Line Tavern when Clara saw how effortless a four-second compulsion looked on Leland Pruitt—now linked forever in her mind to Nathaniel Hargrave."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, unarmored accountability",
                        "hidden_underlying_emotion": "Quiet fear of losing her earned trust paired with fierce resolve to prove on this road east that 1864 Damian is dead",
                    },
                    "needs": [
                        "Accept Clara's terms completely, alert Henrik and Galloway, and drive sixty miles east to Goochland tonight"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Refusing to let either romantic softness or panic cloud her judgment after hearing the real cost of immortal compulsion.",
                    "whole_life_pressure": "She has to arrange Clerk Hollis to watch Vault One tomorrow morning while she drives east to Goochland County.",
                    "sensory_perceptions": {
                        "sight": "Damian sitting completely open-handed without a single rehearsed defense on his face, accepting every hard syllable she lays down.",
                        "hearing": "The muffled chime of the courthouse clock striking two-thirty down the block and her own calm, low voice filling the quiet room.",
                        "touch_and_kinesthetics": "Her knuckles steady against the spine of her leather notebook.",
                        "smell": "Buckram bindings, lemon furniture wax, and cold November air.",
                        "taste": "Dry quiet.",
                    },
                    "triggered_memories": [
                        "Reading Clause Four ('No Forced Mind Within the County Seal') in Beat 29 and finally understanding the blood that wrote it."
                    ],
                    "emotions": {
                        "surface_emotion": "Controlled, razor-sharp candor",
                        "hidden_underlying_emotion": "Deep grief for a drowned stranger colliding with steady insistence that Damian earn back her closeness by action, not apologies",
                    },
                    "needs": ["Hold Damian squarely to accountability for both 1864 and last night's silence, then intercept Brooks's dirty wax assay and face Vivienne Hargrave"],
                    "intentions": "Speak her exact moral verdict without blinking, refuse cheap comfort, and set tonight's 7:45 PM Goochland rendezvous with Isabel.",
                    "internal_monologue": "Twenty-nine years old, drowned on an iced river because an arrogant immortal wanted an easier shortcut. That is why Vivienne Hargrave grows winter vervain and why Evelyn wrote Clause Four. I am not reaching for my locket, and I am not letting you off easy, Damian. Prove who you are sixty miles east tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Anxious rationalization telling himself he is only picking up a reference standard along the James River.",
                    "whole_life_pressure": "Marsh expects preliminary XRF numbers before her Thanksgiving morning call to Baltimore.",
                    "sensory_perceptions": {
                        "sight": "Route 6 pine woods blurring east toward Goochland Ferry.",
                        "hearing": "Turn-signal clicking softly in his rental sedan.",
                        "touch_and_kinesthetics": "Warm heater vents blowing dry air over his wrists.",
                        "smell": "Rental-car vinyl and stale espresso.",
                        "taste": "Dry mouth.",
                    },
                    "triggered_memories": ["The dark-haired Halvorsen watching his left glove beside the cornerstone."],
                    "emotions": {
                        "surface_emotion": "Nervous hurry",
                        "hidden_underlying_emotion": "Growing dread that Baltimore's shortcut is much dirtier than he admitted",
                    },
                    "needs": ["Meet Alderbrook's estate steward at the Goochland ferry landing at dusk and get back to Bramwell before midnight"],
                    "intentions": "Complete the quiet ferry-dock handoff cleanly and run his assay overnight.",
                    "internal_monologue": "Just pick up the Tidewater control cylinder, get back up the mountain, and stay strictly inside protocol from there. Nobody saw tube four.",
                    "offscreen_activity": "Julian Brooks drives east along Route 6 toward Goochland Ferry to meet Alderbrook Hall's steward at dusk.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "Late sun cuts across tall bookshelves. CLARA sits completely still across the scarred oak table, unshielded throat clear above dark wool, holding Damian's unarmored gaze for five silent clock ticks.\n\n"
                "CLARA\n"
                "Twenty-nine years old. Nathaniel Hargrave was four years older than I am right now, Damian, and he drowned in December river ice because you looked in his eyes to save yourself an inconvenient border patrol. Now every piece clicks into place: why Evelyn Reid insisted on Clause Four, why Henrik forged a brass locket from Hargrave's own foundry, and why Dr. Vivienne Hargrave spent twenty years breeding red vervain that survives winter frost so nobody like you can ever push her family onto dark water again. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    75,
                    {
                        "location": "founders_archive_reading_room",
                        "emotional": "ice_calm_betrayed_resolve -> stern_clear_eyed_reckoning",
                        "knowledge_gained": "damian_1864_compulsion_drowned_nathaniel_hargrave",
                    },
                    "Clara absorbs Damian's full unvarnished confession of Nathaniel Hargrave's December 1864 drowning and connects it directly to Clause Four and Vivienne's frost-hardy vervain",
                )
                + "\n\n"
                "Clara folds her hands flat over her leather notebook without reaching across the wood.\n\n"
                "CLARA\n"
                "I am not putting my grandmother's brass locket back on, and I am not walking out on Bramwell Crossing. Yet do not ask me to sit beside the hearth tonight pretending last night's pause did not sting. Our covenant has one clean spine: zero hidden pages from eighteen sixty-four. You sat staring at a torn red-wax corner until Eleanor Marsh dropped a dead man's ferry onto my shoes in front of my sheriff. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_hearth_threshold_covenant",
                    50,
                    {
                        "activation_status": "active",
                        "intensity_level": "bruised_candor_tested_probation_on_road_east",
                    },
                    "Clara refuses cheap forgiveness while keeping trg_hearth_threshold_covenant intact on strict terms of demonstrated restraint",
                    trigger_id="trg_hearth_threshold_covenant",
                )
                + "\n\n"
                "She pauses half a beat, sharp archival focus locking cleanly onto the second half of Damian's warning.\n\n"
                "CLARA\n"
                "Now tell me again about Julian Brooks's aluminum case. An unnumbered glass wax vial tucked right beside our authentic cornerstone swab means somebody in Marsh's orbit is trying to rig the XRF match on Vault One's Charter before December seventh. I just texted Isabel; she spotted a Maryland rental plate pulling off Route Six toward Goochland Ferry twenty minutes ago.\n\n"
                "Clara stands briskly, slipping her woolen coat off the oak chair back with quiet command.\n\n"
                "CLARA\n"
                "Walter Hollis covers Vault One tomorrow morning, and Martin Galloway stays on our speaker line. Pack a bag and tell Henrik to meet us at the truck. We are driving sixty miles east tonight to see Isabel's photographs and look Dr. Vivienne Hargrave in the face at dawn. And Damian, sixty miles outside Bramwell County or not, you do not touch a single human mind on this trip. Earn back what you broke last night the hard way."
            )
        },
        "player_handoff": {
            "active_dilemma": "Damian confessed Nathaniel Hargrave's 1864 drowning cleanly without excuses; Clara refused cheap absolution yet held the covenant steady on strict zero-compulsion terms, ordering an immediate drive sixty miles east to Goochland to meet Isabel and confront Vivienne Hargrave at dawn.",
            "prompt": "Fast-forward five hours and fifteen minutes to 7:45 PM Tuesday night inside a fog-bound brick river tavern near Goochland Courthouse (60 miles east of Bramwell Crossing) where Isabel spreads three sharp photographs across a scarred mahogany booth for Clara, Henrik, and you: inspect what Isabel caught at dusk on the James River ferry dock.",
        },
    }

    # =========================================================================
    # BEAT 71: Sixty Miles East of the Seal (Tuesday, Nov 24, 2026 | 7:45 PM)
    # =========================================================================
    move_71 = (
        "Five hours and fifteen minutes later at seven-forty-five Tuesday evening inside a "
        "fog-bound brick river tavern sixty miles east near Goochland Courthouse, I leave "
        "Henrik watching the dark gravel lot from the cab of our truck while Clara and I slide "
        "into the corner mahogany booth across from Isabel. Ordering two black coffees and "
        "keeping both hands visible on the table without crossing Isabel's editorial boundary "
        "by an inch, I study the three crisp high-resolution photographs she slides across the "
        "wood toward Clara and ask coolly what time Julian Brooks took that waxed brass cylinder "
        "off Alderbrook's ferry dock."
    )
    beat_71 = {
        "turn_metadata": {
            "beat_id": 71,
            "scene_title": "Sixty Miles East of the Seal",
            "location_id": "loc_goochland_river_landing",
            "in_world_timestamp": "2026-11-24T19:45:00Z",
            "in_world_day_label": "Tuesday, Nov 24, 2026 | 7:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 15 minutes",
            "calendar_check": "Advances monotonically +5h 15m from Tuesday 2026-11-24T14:30:00Z to 2026-11-24T19:45:00Z; relocates 60 miles east along the James River to a Goochland riverside tavern.",
            "why_cut_here": "Pays off Isabel's independent Goochland surveillance with three concrete hard-evidence photographs (heated red-vervain glasshouse, Caldwell's Nov 3 courier bill of lading, and Julian Brooks accepting a waxed brass cylinder at dusk from Alderbrook's estate steward), delivers a razor Beat 4 Creek Tavern callback keeping Isabel fiercely unbought, and locks in tomorrow's 9:15 AM appointment inside Alderbrook Hall's conservatory.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel wants Clara's archival verification and Galloway's felony docket tie-in before publishing her front-page exposé without surrendering editorial control to Damian; Clara and Damian need 24 hours before print to confront Vivienne Hargrave and catch Brooks's dirty wax tube cleanly.",
                    "what_if_they_fail": "If Isabel publishes tonight before Brooks is caught with the tube, Brooks dumps the cylinder into the James River and Eleanor Marsh freezes Vault One unchallenged.",
                    "why_now": "7:45 PM Tuesday: Brooks took the brass cylinder at 6:30 PM at the ferry dock and booked a room two miles west at the Goochland Ferry Inn before driving back to Bramwell tomorrow afternoon.",
                },
                "value_charge_flip": "evidentiary_leverage: suspicion_about_brooks -> hard_photographic_proof_of_handoff",
                "active_opposition_and_clock": "Julian Brooks staying overnight at Goochland Ferry Inn holding the swapped brass wax cylinder; Dr. Vivienne Hargrave expecting Clara at Alderbrook's conservatory at 9:15 AM tomorrow; Isabel's 24-hour print embargo.",
                "someone_behaves_badly": "Isabel cuts coldly across Damian's quiet glance at her whiskey glass, reminding him bluntly of Beat 4 Creek Tavern and making crystal clear she is granting a 24-hour embargo solely to Clara Reid and Martin Galloway, never to a Halvorsen.",
            },
            "core_problem": "Isabel just captured hard photographic proof tying Alderbrook Hall both to Catherine Caldwell's Nov 3 courier AND to Julian Brooks's secret dusk handoff—yet Brooks is sleeping unshielded two miles away, presenting Damian with the exact tempting shortcut he swore off.",
            "pressure_and_dilemma": "Catching Brooks's tampered wax assay without violating zero-compulsion restraint means confronting Vivienne Hargrave first at 9:15 AM and outmaneuvering Brooks purely through human law and leverage tomorrow afternoon.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara sits unshielded in the Goochland booth while Isabel's glasshouse photo shows dense crimson winter vervain sixty miles east.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Clara watches quietly how Damian respects Isabel's sharp Beat 4 boundary without charm or anger; zero compulsion anywhere.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Even 60 miles outside Bramwell County, Damian respects the permanent zero-compulsion standard.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "HARD PROOF LOCKED: Isabel's second photograph captures a November 3 Goochland courier bill of lading shipping 'winter botanical resin' from Alderbrook Hall to Catherine Caldwell's Richmond courier LLC.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Isabel's third photograph proves Marsh's forensic examiner Julian Brooks accepted an off-book waxed brass cylinder at dusk at Goochland Ferry, jeopardizing Marsh's entire audit integrity.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "If Brooks tampers with the Vault One XRF comparison, Marsh's estoppel order becomes poisoned fruit under Virginia evidence law.",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "At 6:30 PM dusk she photographed Julian Brooks accepting a waxed brass specimen cylinder from Alderbrook Hall's gray-haired estate steward at the Goochland ferry dock",
                        "A November 3 Goochland courier receipt links Alderbrook Hall's glasshouse directly to Catherine Caldwell's Richmond shell courier",
                        "Dr. Vivienne Hargrave already invited Clara Reid and Isabel inside Alderbrook's conservatory at 9:15 AM tomorrow",
                    ],
                    "falsely_believes": [
                        "Vivienne Hargrave personally ordered the ferry-dock wax cylinder handoff to help Eleanor Marsh rig the audit"
                    ],
                    "hides": [
                        "Sharp professional pride that her independent shoe-leather reporting just outmaneuvered both Baltimore and Richmond"
                    ],
                    "must_not_know": [
                        "That Marsh's Baltimore deputy—not Vivienne or Marsh—paid Alderbrook's steward privately for that cylinder, nor Damian's supernatural compulsion history in 1864"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Isabel holds timestamped photographic proof of both Caldwell's Nov 3 red-vervain courier bill and Brooks's 6:30 PM ferry-dock handoff",
                        "Brooks is staying two miles west at the Goochland Ferry Inn overnight before driving back up the mountain tomorrow afternoon",
                    ],
                    "falsely_believes": [
                        "Vivienne Hargrave and Eleanor Marsh are actively colluding on Brooks's falsified wax assay"
                    ],
                    "hides": [
                        "Quiet steady admiration for how cleanly Damian absorbed Isabel's Creek Tavern jab without a shred of ego"
                    ],
                    "must_not_know": [
                        "What clause sits inside Thomas Hargrave's 1864 estate ledger or Evelyn Reid's hidden 1865 addendum"
                    ],
                },
            },
            "cause_and_effect": "Beat 70 (Clara demanded they drive east to Goochland after Damian's full 1864 confession) -> Because Isabel delivers timestamped photographic proof of Caldwell's Nov 3 vervain bill and Julian Brooks's dusk ferry-dock handoff while granting Clara and Galloway a strict 24-hour embargo -> They enter Dr. Vivienne Hargrave's conservatory at 9:15 AM armed with real felony leverage and Brooks's exact overnight location.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Chum up warmly with Damian over beers now that they are on the same road.",
                    "original_chosen_reaction": "Slide three razor-sharp glossies across the mahogany booth like an investigative editor who already has her Pulitzer lede drafted, call back Beat 4 Creek Tavern with surgical coolness when Damian sits across from her in a tavern booth, and grant a strict 24-hour embargo solely on Clara's and Galloway's word.",
                    "new_light_reframe": "Honors Season 1's permanent relational scars while making Isabel a genuine force multiplier.",
                    "voice_fingerprint_check": "Dry, cutting Virginia newsroom precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old tactical thrill flaring cleanly at Isabel's three photographs, balanced by quiet discipline absorbing her Creek Tavern needle without flinching.",
                    "whole_life_pressure": "Henrik sits out in the frosty pickup cab watching Route 6 with his stiff scarred shoulder resting against wool.",
                    "sensory_perceptions": {
                        "sight": "Three glossy 8x10 prints under warm brass booth lamps: glowing crimson glasshouse beds, a signed November 3 Goochland bill of lading, and Julian Brooks's startled half-profile taking a waxed brass cylinder beside river mist.",
                        "hearing": "Low bluegrass humming from a distant corner jukebox and river barges throbbing faintly outside the fogged brick windows.",
                        "touch_and_kinesthetics": "Warm ceramic coffee mug steady against his knuckles.",
                        "smell": "Roast coffee, fried catfish from the tavern kitchen, damp river fog, and wet wool.",
                        "taste": "Dark diner coffee.",
                    },
                    "triggered_memories": [
                        "Beat 4 at Creek Tavern three weeks ago—sitting in a corner booth just like this one before he learned how much cheaper compulsion is than earning respect."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, attentive stillness",
                        "hidden_underlying_emotion": "Quiet respect for Isabel's relentless edge paired with sharp strategic focus on Brooks's overnight inn",
                    },
                    "needs": [
                        "Meet Dr. Vivienne Hargrave cleanly at 9:15 AM and intercept Julian Brooks tomorrow afternoon without breaking zero-compulsion restraint"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Sitting across from Damian Halvorsen in a dark tavern booth automatically activates her Beat 4 Creek Tavern guard—keeping her spine crisp and her boundaries steel.",
                    "whole_life_pressure": "Her Chronicle editor wants a 1,800-word Thanksgiving Eve Sunday-early draft filed by Thursday evening.",
                    "sensory_perceptions": {
                        "sight": "Damian keeping both hands quietly on his coffee mug instead of playing parlor games, and Clara's bright archival focus scanning the November 3 courier receipt.",
                        "hearing": "Low tavern murmur and Clara's calm, appreciative voice.",
                        "touch_and_kinesthetics": "Glossy photo corners crisp beneath her fingertips.",
                        "smell": "River fog, hot coffee, and old varnished mahogany.",
                        "taste": "Ginger ale with lime—zero alcohol in a booth with Damian Halvorsen.",
                    },
                    "triggered_memories": [
                        "Walking out of Creek Tavern in Beat 4 with a hole in her memory until Clara's cufflink killswitch snapped it back."
                    ],
                    "emotions": {
                        "surface_emotion": "Flinty, razor-sharp press authority",
                        "hidden_underlying_emotion": "Grudging recognition that Damian actually listened when she set her boundary—still nowhere near forgiving him",
                    },
                    "needs": ["Get Clara's archival confirmation on the Nov 3 courier bill, lock a hard 24-hour embargo, and witness tomorrow's 9:15 AM glasshouse meeting"],
                    "intentions": "Present all three photographs cleanly, put Damian on notice over Creek Tavern, and set tomorrow's 9:15 AM Alderbrook protocol with Clara.",
                    "internal_monologue": "Ginger ale in a river tavern booth with Damian Halvorsen; no chance I touch cabernet near him again. Still, he kept his mouth shut and his hands flat. Twenty-four hours for Clara and Martin, then the presses roll.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp strategic focus lifting her above afternoon fatigue as the conspiracy's physical threads lock together under the booth lamp.",
                    "whole_life_pressure": "She still feels the quiet bruise of Beat 70's 1864 confession whenever she looks at Damian, keeping a deliberate few inches of bench space between them.",
                    "sensory_perceptions": {
                        "sight": "Julian Brooks's clear face in dusk telephoto lens accepting a brass cylinder beside the Goochland ferry pilings.",
                        "hearing": "Isabel's crisp timetable and Martin Galloway's confirming text buzzing once on her phone.",
                        "touch_and_kinesthetics": "Warm ceramic cup warming her cold fingers.",
                        "smell": "Coffee, damp cedar, and river mist.",
                        "taste": "Clean dark roast.",
                    },
                    "triggered_memories": [
                        "Sitting beside Isabel on the courthouse steps two weeks ago knowing an unbought journalist is the sharpest shield a small town has."
                    ],
                    "emotions": {
                        "surface_emotion": "Focused, lucid tactical poise",
                        "hidden_underlying_emotion": "Quiet relief seeing Damian take Isabel's Creek Tavern cut cleanly without a trace of old arrogance",
                    },
                    "needs": ["Verify Galloway has Isabel's docket numbers, honor the 24-hour embargo, and step into Alderbrook's glasshouse at 9:15 AM ready for Dr. Hargrave"],
                    "intentions": "Thank Isabel honestly, lock in tomorrow's two-step plan (Alderbrook at 9:15 AM, Brooks at Goochland Ferry Inn at 2:20 PM), and keep Damian strictly inside the zero-compulsion line.",
                    "internal_monologue": "Six-thirty PM at the ferry dock, photographed clean as daylight. Vivienne Hargrave thinks she holds every card in that glasshouse tomorrow morning. Let us see how cool she stays when we lay a felony courier receipt beside her eighteen sixty-four ledger.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet watchful patience sitting in the dark pickup cab sixty miles from Halvorsen Manor, honoring Isabel's space.",
                    "whole_life_pressure": "Damp river fog making his scarred left shoulder stiffen under his wool coat.",
                    "sensory_perceptions": {
                        "sight": "Fog drifting across Route 6 headlights and warm amber tavern windows ten yards away.",
                        "hearing": "Engine cooling tick and distant river water lapping pilings.",
                        "touch_and_kinesthetics": "Cold steering wheel leather under his good right hand.",
                        "smell": "Pine needles and James River mist.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Riding down this exact river corridor in December 1864 carrying brass castings and an impossible peace treaty."],
                    "emotions": {
                        "surface_emotion": "Calm vigilance",
                        "hidden_underlying_emotion": "Quiet hope that Damian earns back Clara's warmth on this trip without a single shortcut",
                    },
                    "needs": ["Keep watch on the road while Damian and Clara meet Isabel inside"],
                    "intentions": "Stay out of Isabel's press booth and drive them safely to their Goochland motel afterward.",
                    "internal_monologue": "Sixty miles east of Mill Creek and the river fog smells exactly the same as December eighteen sixty-four. Hold the line inside, Damian.",
                    "offscreen_activity": "Henrik watches the foggy Goochland tavern parking lot calmly from the pickup cab.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. GOOCHLAND RIVER TAVERN - NIGHT\n\n"
                "River fog presses against brick-framed windows. ISABEL slides three sharp eight-by-ten photographs across the scarred mahogany booth toward CLARA, sipping ginger ale with lime while keeping cool distance from Damian.\n\n"
                "ISABEL\n"
                "Relax, Damian, I ordered ginger ale; nobody pours cabernet across a tavern booth from you twice after Creek Tavern. These three prints are strictly for Clara and Martin Galloway's docket. Print one: Alderbrook Hall's heated glasshouse beds blooming crimson vervain in frost. Print two: a signed November third Goochland courier receipt shipping two sealed crates of 'winter botanical resin' from Alderbrook straight to Catherine Caldwell's Richmond shell company. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_red_vervain_cultivar_trace",
                    75,
                    {
                        "activation_status": "active",
                        "intensity_level": "nov_3_courier_bill_links_alderbrook_to_caldwell_llc",
                    },
                    "Isabel obtains a signed November 3 courier receipt directly connecting Alderbrook Hall's red vervain to Catherine Caldwell's Richmond shell LLC",
                    trigger_id="trg_red_vervain_cultivar_trace",
                )
                + "\n\n"
                "Isabel taps the third glossy print squarely beneath the brass booth lamp: JULIAN BROOKS standing beside foggy ferry pilings at dusk accepting a waxed brass specimen cylinder from a gray-haired estate steward. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {
                        "location": "goochland_river_landing",
                        "knowledge_gained": "photographed_brooks_ferry_dock_brass_cylinder_handoff",
                    },
                    "Isabel captures timestamped 6:30 PM dusk photographs of Julian Brooks receiving an off-book waxed brass cylinder at Goochland Ferry",
                )
                + "\n\n"
                "ISABEL\n"
                "Six-thirty PM sharp down at the old Goochland ferry dock. Your polite Baltimore chemist took a waxed brass cylinder off Alderbrook's estate steward in the mist, locked it inside his aluminum case, and checked into the Goochland Ferry Inn two miles west for the night. I am filing a front-page story before Thanksgiving, Clara, unless you and Martin give me one damn good reason to hold twenty-four hours.\n\n"
                "CLARA\n"
                "(steady, deliberate precision as she notes the timestamp on print three)\n"
                "Give Martin and me twenty-four hours, Isabel, on my word alone. If you print tonight, Julian Brooks drops that cylinder straight into the James River before breakfast and Eleanor Marsh freezes Vault One without a scratch. Dr. Vivienne Hargrave already invited both of us into her conservatory at nine-fifteen tomorrow morning. Let us look her in the eye first, then corner Brooks at the Ferry Inn at two-twenty before he drives back west.\n\n"
                "ISABEL\n"
                "Twenty-four hours for you and Galloway, Clara, ending Thursday at eight PM sharp. Not one minute past, and not as a favor to the quiet man nursing black coffee beside you. And Damian, if you pull a single tavern parlor trick on that chemist two miles down the road, I burn the embargo and print everything I saw at Courthouse Square.\n\n"
                "CLARA\n"
                "He will not touch Brooks's mind, Isabel. That is already settled between us. Nine-fifteen sharp at Alderbrook's iron gate."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel delivered hard photographic proof of Alderbrook Hall's November 3 shipment to Caldwell's shell courier AND Julian Brooks's secret 6:30 PM dusk handoff of a waxed brass cylinder at Goochland Ferry, granting a strict 24-hour embargo solely on Clara's word.",
            "prompt": "Fast-forward thirteen hours and thirty minutes to 9:15 AM Wednesday morning inside Alderbrook Hall's steam-warmed 1859 cast-iron conservatory overlooking the James River as Dr. Vivienne Hargrave welcomes Clara, Isabel, and you among frost-hardy crimson vervain beds beside the museum-cased 1864 Fourth Seal Counterpart: face the Tidewater heir on her own ground.",
        },
    }

    # =========================================================================
    # BEAT 72: The Red Vervain Conservatory (Wednesday, Nov 25, 2026 | 9:15 AM)
    # =========================================================================
    move_72 = (
        "Thirteen hours and thirty minutes later at nine-fifteen Wednesday morning, I step "
        "beside Clara and Isabel into Alderbrook Hall's soaring eighteen fifty-nine cast-iron "
        "conservatory overlooking the misty James River, breathing shallow against the sharp "
        "botanical bite of three heated slate benches blooming thick with frost-hardy crimson "
        "vervain. Keeping Henrik parked safely up the gravel road outside the iron gates and "
        "leaving my hands open in plain view without a trace of bravado, I meet Dr. Vivienne "
        "Hargrave's poised Tidewater gaze across her pruning shears as she gestures cleanly "
        "toward an iron-mounted glass display case holding the unbroken December nineteenth, "
        "eighteen sixty-four Fourth Seal Counterpart."
    )
    beat_72 = {
        "turn_metadata": {
            "beat_id": 72,
            "scene_title": "The Red Vervain Conservatory",
            "location_id": "loc_alderbrook_glasshouse",
            "in_world_timestamp": "2026-11-25T09:15:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 | 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 30 minutes",
            "calendar_check": "Advances monotonically +13h 30m from Tuesday 2026-11-24T19:45:00Z to Wednesday 2026-11-25T09:15:00Z; relocates cleanly to Alderbrook Hall's 1859 cast-iron conservatory overlooking the James River.",
            "why_cut_here": "Season 2 Act I midpoint debut of Dr. Vivienne Hargrave (41) in full Tidewater botanical majesty: zero cartoonish hunter clichés, pure aristocratic academic steel. She acknowledges breeding winter-hardy Verbena sanguinea specifically because Damian drowned Nathaniel Hargrave via compulsion in 1864, admits supplying Caldwell's proxy strictly to smoke the Halvorsens into daylight, and unveils the authenticated Fourth Seal Counterpart under museum glass.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dr. Vivienne Hargrave wants to face the immortal who drowned her great-great-uncle on her own vervain-steeped ground and test whether Damian Halvorsen is still the same arrogant predator behind Clara Reid's county seal; Damian and Clara want to examine the 1864 Fourth Seal Counterpart and gauge how deeply Vivienne is tied to Caldwell's syndicate and Marsh's audit.",
                    "what_if_they_fail": "If Damian loses his temper or shows predatory arrogance inside the glasshouse, Vivienne hands her unbroken Fourth Seal straight to Eleanor Marsh with zero hesitation.",
                    "why_now": "9:15 AM Wednesday inside Alderbrook's conservatory, five hours before Damian intercepts Julian Brooks at the Goochland Ferry Inn.",
                },
                "value_charge_flip": "moral_high_ground: clara_holding_leverage -> vivienne_reclaiming_1864_grievance",
                "active_opposition_and_clock": "Dr. Vivienne Hargrave steeped in frost-hardy Verbena sanguinea sap (100% compulsion-proof) holding the authenticated 1864 Fourth Seal Counterpart; 24-hour Isabel print embargo ticking down (11h 45m left until Thursday 8 PM).",
                "someone_behaves_badly": "Vivienne clips a fresh crimson vervain stem with silver shears and lays it cleanly beside Damian's sleeve as a quiet physiological test, welcoming him calmly as 'the gentleman who sent my great-great-uncle onto river ice without getting his own boots wet.'",
            },
            "core_problem": "Dr. Vivienne Hargrave is not a greedy corporate crook like Catherine Caldwell; she is a brilliant, fiercely principled Tidewater botanist carrying a 162-year-old family wound that Damian genuinely caused.",
            "pressure_and_dilemma": "Damian cannot compel her, cannot deny 1864, and must stand calmly inside stinging winter vervain mist while Vivienne invites them into Alderbrook's study to inspect the exact clauses of Thomas Hargrave's counter-ledger.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "firing",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "BOTANICAL AMPLIFICATION: Vivienne Hargrave's hands and daily estate tisane are steeped in frost-hardy hybridized red vervain, rendering her 100% immune to supernatural compulsion while stinging Damian's senses across the slate bench.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Clara stands beside Damian unshielded inside an enemy vervain glasshouse, watching how he handles being confronted face-to-face with the living heir of Nathaniel Hargrave.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Vivienne unveils the Tidewater counterpart parchment that interlocks directly with Bramwell Crossing's Vault One Charter.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Vivienne openly claims authorship of the winter-blooming hybrid Verbena sanguinea cultivar and explains why she engineered it to survive Appalachian frost.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Vivienne confirms she petitioned Eleanor Marsh under Baltimore's December 19 protocol, while keeping her distance from Marsh's day-to-day Virginia filings.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "The unbroken Fourth Seal Counterpart resting under museum glass is the exact trigger instrument capable of activating Marsh's December 7 reversion review.",
                },
            ],
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Damian Halvorsen's reckless December 1864 compulsion drowned her great-great-uncle Nathaniel Hargrave on an iced James River ferry",
                        "She spent fifteen years cross-breeding mountain vervain with Tidewater perennial stock to produce frost-hardy red vervain blooming cleanly in November",
                        "She sold two crates of dried botanical resin to a Richmond legal proxy on November 3 solely to force Halvorsen Manor back into Virginia daylight",
                        "Her family's authenticated Fourth Seal Counterpart sits unbroken under glass beside Thomas Hargrave's estate ledger",
                    ],
                    "falsely_believes": [
                        "Her November 3 shipment was used merely as a legal deterrent by Caldwell's attorneys rather than packed into silver-salted shotgun shells fired at unarmed county officials and Henrik",
                        "Her longtime estate steward is 100% loyal and has never met Baltimore's forensic chemist behind her back",
                    ],
                    "hides": [
                        "That the mahogany box holding her Fourth Seal Counterpart has a false velvet inner lining hiding an 1865 addendum signed by Evelyn Reid herself"
                    ],
                    "must_not_know": [
                        "That Isabel photographed her estate steward passing a waxed brass cylinder to Julian Brooks at Goochland Ferry last night"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Dr. Vivienne Hargrave is poised, brilliant, vervain-steeped, and driven by genuine 1864 generational grievance rather than Caldwell's greed",
                        "The unbroken December 19, 1864 Fourth Seal Counterpart sits right in front of them under glass",
                    ],
                    "falsely_believes": [
                        "Vivienne personally knew Caldwell's hired thugs fired silver-salted vervain buckshot at Henrik and Galloway"
                    ],
                    "hides": [
                        "Sharp alertness noticing Vivienne's subtle pride as an academic botanist—someone who actually cares about integrity rather than street thugs"
                    ],
                    "must_not_know": [
                        "About Evelyn Reid's 1865 addendum hidden beneath the mahogany lining"
                    ],
                },
            },
            "cause_and_effect": "Beat 71 (Isabel delivered her three photographs and locked a 24-hour embargo) -> Because Damian, Clara, and Isabel step face-to-face into Alderbrook Hall's 1859 conservatory where Dr. Vivienne Hargrave confronts Damian calmly with Nathaniel Hargrave's 1864 drowning and unveils the unbroken Fourth Seal Counterpart -> The antagonism elevates from cheap syndicate thugs into a genuine moral collision over 1864 blood debt, inviting them into Alderbrook's study to inspect the Tidewater counter-ledger.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Hiss like a melodramatic vampire hunter and pull a crossbow from under the potting bench.",
                    "original_chosen_reaction": "Trim a crimson vervain shoot cleanly with silver shears, discuss winter vernalization and Cambridge agronomy with icy Tidewater grace, lay one cut stem beside Damian's cuff as a dry physiological calling card, and invite Clara inside the walnut study like an equal scholar.",
                    "new_light_reframe": "Makes Vivienne Hargrave instantly iconic, aristocratic, intellectual, and deeply dangerous.",
                    "voice_fingerprint_check": "Crisp Tidewater Virginia agrarian elegance laced with Cambridge botanical precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp stinging heat in his sinuses from three heated benches of concentrated winter red vervain, matched by total deliberate stillness refusing to flinch or posture.",
                    "whole_life_pressure": "Facing the great-great-niece of a man his 1864 arrogance drowned while Clara watches every flick of his dignity.",
                    "sensory_perceptions": {
                        "sight": "Sunlight refracting through steamy 1859 ribbed glass panes onto rows of glossy deep-crimson leaves, Vivienne's soil-dusted tweed cuffs, and the intact red-wax fourth seal gleaming beneath museum glass.",
                        "hearing": "Steam radiators ticking rhythmically beneath slate benches and the sharp snip of silver pruning shears.",
                        "touch_and_kinesthetics": "Warm humid greenhouse mist prickling his collar and knuckles like nettle dust.",
                        "smell": "Intense peppery red-vervain sap, damp Tidewater clay, heated iron pipes, and crushed thyme.",
                        "taste": "Sharp herbal bitterness on the back of his tongue.",
                    },
                    "triggered_memories": [
                        "Henrik's smoking wool sleeve at Halvorsen Manor's front gate in Beat 53—the exact peppery scent of this cultivar."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, unruffled composure",
                        "hidden_underlying_emotion": "Sober, genuine respect realizing Vivienne Hargrave's anger is earned and cannot be charmed away",
                    },
                    "needs": [
                        "Hold steady inside the glasshouse, inspect Thomas Hargrave's counter-ledger inside the study, and probe whether Vivienne knows about Caldwell's thugs and Brooks's ferry swap"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Seven generations of Tidewater estate stewardship fused with cool scientific detachment studying a 162-year-old predator standing politely in her greenhouse.",
                    "whole_life_pressure": "Two rare winter propagation flats need soil pH logged before noon, and Eleanor Marsh wants her sworn deposition by Friday.",
                    "sensory_perceptions": {
                        "sight": "Damian Halvorsen refusing to blink or step back when she sets fresh crimson vervain inches from his sleeve, beside a poised young archivist wearing zero protective brass.",
                        "hearing": "Soft glasshouse condensation dripping onto brick herringbone walks and Isabel's camera shutter clicking once cleanly.",
                        "touch_and_kinesthetics": "Cool silver shear handles resting solidly in her gloved right hand.",
                        "smell": "Rich damp potting loam, sharp Verbena sanguinea oil, and warm winter condensation.",
                        "taste": "Bitter vervain tisane lingering faintly on her palate.",
                    },
                    "triggered_memories": [
                        "Her grandfather unlocking the walnut study safe when she turned twenty-five and reading Thomas Hargrave's 1864 account of Nathaniel's blue-lipped body pulled off the James River bend."
                    ],
                    "emotions": {
                        "surface_emotion": "Immaculate Tidewater hospitality",
                        "hidden_underlying_emotion": "Genuine surprise seeing Damian absorb her cut without swagger—and sharp curiosity about why Clara Reid walks unshielded beside him",
                    },
                    "needs": ["Show them the unbroken Fourth Seal Counterpart and invite them into the walnut study to read Clause Six aloud"],
                    "intentions": "Test Damian's composure with the cut vervain stem, confirm her authorship of the cultivar openly, and lead them inside the study to lay Thomas Hargrave's counter-ledger open.",
                    "internal_monologue": "He did not snarl, did not boast, and did not try to push my eyes—not that it would work through twenty years of sanguinea sap. And Miss Reid left our brass locket in her mountain vault. Fascinating. Step inside the study, both of you, and let us read Clause Six.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Archival awe at the intact 1859 glasshouse colliding with protective vigilance seeing Damian breathe sharp vervain steam without stepping back.",
                    "whole_life_pressure": "Keeping Isabel's camera strictly on record-safe angles while holding her own ground against a Cambridge botanist.",
                    "sensory_perceptions": {
                        "sight": "The authentic unbroken December 19, 1864 Fourth Seal resting cleanly on dark velvet inside a locked brass-and-glass museum box.",
                        "hearing": "Vivienne's crisp Tidewater cadence cutting cleanly over steaming iron pipes.",
                        "touch_and_kinesthetics": "Humid greenhouse air warming her wool coat collar.",
                        "smell": "Crushed crimson vervain, wet brick, and warm river soil.",
                        "taste": "Earthy herbal steam.",
                    },
                    "triggered_memories": [
                        "First opening Vault One's Sanctuary Charter in Beat 29—recognizing the identical hand-laid rag parchment beneath Vivienne's museum glass."
                    ],
                    "emotions": {
                        "surface_emotion": "Composed, equal scholarly poise",
                        "hidden_underlying_emotion": "Deep determination to test whether Vivienne Hargrave actually knew what Catherine Caldwell's thugs did with her plants",
                    },
                    "needs": ["Get inside Alderbrook's study to inspect the full Fourth Seal text and confront Vivienne with Caldwell's violent ambush"],
                    "intentions": "Meet Vivienne's academic elegance cleanly without bowing, acknowledge 1864 plainly, and accept the invitation into the walnut study.",
                    "internal_monologue": "Same rag paper, same iron-gall ink, same December hand. She is not Catherine Caldwell; she is much smarter and she actually believes she is the wronged party. Good. Let us see what happens in her study when I tell her who got shot with her plants.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Pure investigative hunter instinct watching two extraordinary women size each other up across a heated bench of illicit red vervain.",
                    "whole_life_pressure": "Her twenty-four-hour embargo clock is live, and she wants Vivienne's voice clean on digital audio.",
                    "sensory_perceptions": {
                        "sight": "Vivienne setting a fresh crimson sprig right beside Damian's cuff and Damian refusing to flinch an inch.",
                        "hearing": "Her own small silver recorder humming silently inside her coat pocket.",
                        "touch_and_kinesthetics": "Warm condensation speckling her camera strap.",
                        "smell": "Pungent vervain resin and wet limestone floor.",
                        "taste": "Warm humid air.",
                    },
                    "triggered_memories": [
                        "Watching Clara face down Catherine Caldwell in Bramwell Courthouse two weeks ago."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool press detachment",
                        "hidden_underlying_emotion": "Electric excitement knowing this conversation belongs straight on page one once the embargo lifts",
                    },
                    "needs": ["Keep recording cleanly and catch Vivienne's reaction when Caldwell's violence enters the room"],
                    "intentions": "Stay crisp, observant, and on-the-record as they move toward the study.",
                    "internal_monologue": "Look at Hargrave laying that red sprig down like a dueling glove, and look at Damian taking the sting without moving a muscle. Whatever eighteen sixty-four actually was, these people play chess in centuries.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. ALDERBROOK HALL CONSERVATORY - MORNING\n\n"
                "Morning light fractures through steamy eighteen fifty-nine ribbed glass above three heated slate benches thick with winter-blooming crimson vervain. DR. VIVIENNE HARGRAVE, forty-one, poised in dark tweed and sap-stained gardening gloves, clips one red stem with silver shears and sets it neatly beside Damian's wool sleeve. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_vivienne_hargrave",
                    50,
                    {
                        "location": "alderbrook_glasshouse",
                        "age": 41,
                        "role": "botanist_and_alderbrook_hall_heir",
                        "vervain_protected": True,
                        "emotional": "poised_tidewater_command",
                    },
                    "Dr. Vivienne Hargrave debuts face-to-face inside Alderbrook Hall's 1859 conservatory, permanently vervain-steeped and confronting Damian directly",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Good morning, Miss Reid, and welcome back from the Chronicle, Isabel. And welcome at last, Mr. Halvorsen. Verbena sanguinea hyemalis, fifteen winters of cold-frame selection in Cambridge and Goochland so wild Appalachian frost never leaves a Tidewater house unprotected again. Forgive the steam; my hands stay steeped in sap from March to January, so we may skip any eye-contact shortcuts and converse like educated adults.\n\n"
                "Vivienne gestures gracefully toward a locked brass-and-glass museum display case gleaming beside the iron pillars, revealing an unbroken December nineteenth, eighteen sixty-four parchment stamped in crimson wax and alder leaves. "
                + sc(
                    "W",
                    "object",
                    "obj_1864_fourth_seal_counterpart",
                    75,
                    {
                        "ownership_possession": "npc_vivienne_hargrave",
                        "spatial_location": "alderbrook_glasshouse_display_case",
                        "physical_condition": "authenticated_unbroken_dec_19_1864_counterpart",
                    },
                    "Dr. Vivienne Hargrave unveils the unbroken authenticated December 19, 1864 Tidewater Fourth Seal Counterpart",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Since the Chronicle already photographed my glass beds Monday, let us dispense with coyness. Yes, I sold two crates of dried winter extract on November third to a Richmond legal intermediary specifically to flush Halvorsen Manor out of hiding after a hundred and sixty-two years. My great-great-uncle Nathaniel Hargrave was twenty-nine when a charming stranger's eyes sent him onto December river ice without getting his own boots wet.\n\n"
                "CLARA\n"
                "(cool, steady dignity meeting Vivienne's gaze eye-for-eye)\n"
                "I know Nathaniel Hargrave's name, Dr. Hargrave, and I did not drive sixty miles east to excuse eighteen sixty-four. I drove east because I hold Vault One's county seal in Bramwell Crossing, your brass foundry stamped my grandmother's locket, and that unbroken parchment under glass just brought Eleanor Marsh to my steps fourteen days early.\n\n"
                "ISABEL\n"
                "On the record, Doctor: did your Richmond legal intermediary mention she was running forty-million-dollar municipal bond fraud and hiring armed thugs to ambush county officials?\n\n"
                "Vivienne's manicured fingers pause a fraction of a second on her silver shears, cool aristocratic poise flashing faintly sharp.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Armed thugs? Catherine Caldwell's proxy represented a routine heritage title injunction, Isabel. Step out of the steam and into my walnut study, all three of you. Let us place your county facts squarely beside Clause Six of Thomas Hargrave's eighteen sixty-four counter-ledger."
            )
        },
        "player_handoff": {
            "active_dilemma": "Dr. Vivienne Hargrave openly owned breeding frost-hardy red vervain and smoking Halvorsen Manor into daylight over Nathaniel Hargrave's 1864 drowning, unveiled the authentic Fourth Seal Counterpart, and showed a genuine flash of shock hearing Caldwell hired armed thugs—inviting all three of you into Alderbrook's walnut study to read Clause Six.",
            "prompt": "Fast-forward two hours and fifteen minutes to 11:30 AM inside Alderbrook Hall's walnut study where Vivienne opens Thomas Hargrave's 1864 counter-ledger beside the Fourth Seal: confront her with Clause Six's reversion stakes and the exact human cost of Caldwell's midnight shotgun ambush.",
        },
    }

    return [
        (move_69, beat_69),
        (move_70, beat_70),
        (move_71, beat_71),
        (move_72, beat_72),
    ]


def _build_chunk_7_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 73-76 (Clause Six Reveal, Uncompelled Chemist, Symmetric Glass Pact, Firelit Reconciliation + Fade-to-Black)."""

    # =========================================================================
    # BEAT 73: The Tidewater Counter-Ledger (Wednesday, Nov 25, 2026 | 11:30 AM)
    # =========================================================================
    move_73 = (
        "Two hours and fifteen minutes later at eleven-thirty Wednesday morning inside "
        "Alderbrook Hall's walnut study, I stand calmly behind Clara's oak chair as Dr. "
        "Vivienne Hargrave spreads Thomas Hargrave's leather-bound eighteen sixty-four "
        "counter-ledger beside her unbroken Fourth Seal under northern window light. "
        "Offering zero excuses when Vivienne reads Clause Six's blood-debt reversion aloud "
        "and questions why an unshielded archivist would leave a Hargrave brass locket locked "
        "in Vault Two beside me, I let Clara lay Galloway's midnight shooting report and "
        "Henrik's scarred shoulder straight onto the polished walnut."
    )
    beat_73 = {
        "turn_metadata": {
            "beat_id": 73,
            "scene_title": "The Tidewater Counter-Ledger",
            "location_id": "loc_alderbrook_estate_study",
            "in_world_timestamp": "2026-11-25T11:30:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 | 11:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h 15m from Wednesday 2026-11-25T09:15:00Z to 2026-11-25T11:30:00Z; moves inside Alderbrook Hall's walnut study.",
            "why_cut_here": "Reveals Clause Six (The Blood-Debt Reversion) inside Thomas Hargrave's 1864 counter-ledger, tests Clara's unshielded adult sovereignty directly against Vivienne's sharp Tidewater skepticism, and lands a genuine moral shock on Vivienne when Clara proves Caldwell's hired thugs packed Alderbrook's red vervain into silver-salted shotgun shells fired at Henrik and unarmed Investigator Galloway—cracking Vivienne's assumption that she only funded a clean title suit!",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne wants Clara to see Clause Six and admit she is risking her own mind standing unshielded beside Nathaniel Hargrave's killer; Clara wants Vivienne to own the real human blood spilled by her November 3 resin shipment and stop pretending Caldwell's syndicate was tidy Tidewater law.",
                    "what_if_they_fail": "If Vivienne doubles down out of wounded family pride, she hands Eleanor Marsh Clause Six intact and buries Bramwell Crossing before December 7.",
                    "why_now": "11:30 AM inside Alderbrook's study; Julian Brooks is still two hours away at the Goochland Ferry Inn preparing to drive west with the swapped wax cylinder.",
                },
                "value_charge_flip": "vivienne_certainty: righteous_moral_high_ground -> rattled_by_caldwells_bloodshed",
                "active_opposition_and_clock": "Clause Six blood-debt reversion hanging over Halvorsen Manor; Julian Brooks leaving Goochland Ferry Inn around mid-afternoon; Isabel's embargo ticking.",
                "someone_behaves_badly": "Vivienne sharply patronizes Clara's unshielded throat as 'romantic naivete toward a hundred-and-sixty-year-old predator,' provoking Clara to slide Galloway's felony shooting photographs straight across Thomas Hargrave's sacred 1864 ledger.",
            },
            "core_problem": "Both sides hold genuine moral ammunition: Damian's 1864 arrogance drowned Nathaniel Hargrave, yet Vivienne's 2026 proxy vengeance armed mercenaries who fired silver-salted red vervain at an unarmed state investigator and scarred Henrik for life.",
            "pressure_and_dilemma": "Vivienne refuses to take Isabel's word alone on Caldwell's violence—yet she visibly bristles when Clara mentions the Goochland ferry dock and gives them until four-forty-five this afternoon to prove anyone tampered with Baltimore's audit.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Vivienne directly challenges Clara's decision to lock her Hargrave-foundry brass locket in Vault Two, highlighting Clara's chosen unshielded agency.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Clara articulates 'Close the ledger' openly as equal sovereign deterrence rather than romantic gullibility, earning reluctant respect from Vivienne.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clause Six of Thomas Hargrave's counter-ledger interlocks directly with Clause Four: any proven return to non-consensual compulsion in Virginia triggers immediate Tidewater reversion to Baltimore.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Galloway's felony crime-scene shots prove Alderbrook's November 3 winter resin was weaponized into silver-salted shotgun pellets—shocking Vivienne.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero Halvorsen compulsion permitted during the 30-day audit window; Clause Six mirrors that exact red line statewide.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Vivienne confirms Eleanor Marsh did NOT ask her to rig any wax chemistry—hinting for the first time that Brooks's ferry-dock handoff was unauthorized by either woman!",
                },
            ],
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Clause Six of Thomas Hargrave's 1864 counter-ledger grants Alderbrook Hall immediate interstate reversion standing if Damian or Henrik ever uses non-consensual compulsion inside Virginia",
                        "Catherine Caldwell's paid thugs packed Alderbrook's November 3 winter resin into silver-salted shotgun shells and fired them at Henrik and unarmed State Investigator Martin Galloway at midnight",
                        "Clara Reid chose to lock her Hargrave brass locket in Vault Two and still stands sovereign, clear-headed, and fiercely unintimidated",
                    ],
                    "falsely_believes": [
                        "Nobody on her estate staff ever touched Julian Brooks's forensic samples at Goochland Ferry"
                    ],
                    "hides": [
                        "Deep, genuine revulsion discovering her botanical craft was handed to gunmen firing at an unarmed state investigator"
                    ],
                    "must_not_know": [
                        "That Isabel already holds a dusk telephoto print of Alderbrook's estate steward handing Brooks a brass cylinder"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Clause Six states that any proven return to non-consensual compulsion anywhere in Virginia transfers Halvorsen Manor's sanctuary title straight to Baltimore's Registry",
                        "Vivienne Hargrave genuinely did NOT know Caldwell's hired mercenaries used her red vervain in a midnight shooting—and looked genuinely startled when Marsh's wax assay was questioned",
                    ],
                    "falsely_believes": [
                        "Vivienne might still be bluffing about Brooks's ferry handoff until they corner Brooks directly at 2:20 PM"
                    ],
                    "hides": [
                        "Quiet tactical excitement realizing Vivienne Hargrave is a woman of real personal honor who can be reasoned with once Brooks's dirty cylinder is exposed"
                    ],
                    "must_not_know": [
                        "What Evelyn Reid wrote in the hidden 1865 addendum beneath the mahogany box lining"
                    ],
                },
            },
            "cause_and_effect": "Beat 72 (Vivienne led them inside Alderbrook's walnut study) -> Because Vivienne reveals Clause Six's statewide zero-compulsion reversion while Clara confronts her with Galloway's felony crime-scene report of Caldwell's red-vervain shotgun ambush -> Vivienne's aristocratic certainty cracks visibly, and she grants them until 4:45 PM to prove anyone tampered with Baltimore's forensic chain before she wires Clause Six to Marsh.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Laugh coldly and say she does not care who gets shot as long as Halvorsen Manor burns.",
                    "original_chosen_reaction": "Go genuinely still staring at Galloway's crime-scene photograph of Henrik's scorched wool and the state badge citation, refuse to apologize cheaply for 1864, yet state with crisp Tidewater honor that Hargraves fight through law and botany, never hired shotgun thugs.",
                    "new_light_reframe": "Separates Vivienne cleanly from Catherine Caldwell and makes her a deeply complex Season 2 power player.",
                    "voice_fingerprint_check": "Aristocratic Tidewater precision stiffened by real moral pride.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Defend Damian emotionally or beg Vivienne for mercy.",
                    "original_chosen_reaction": "Refuse to excuse Damian's 1864 guilt by a single millimeter while pointing out calmly that choosing unshielded vigilance over generational hatred is the only thing keeping both families from drowning in eighteen sixty-four.",
                    "new_light_reframe": "Places Clara squarely on intellectual and moral parity with a 41-year-old Cambridge botanist.",
                    "voice_fingerprint_check": "Crisp, clear-eyed Virginia archival poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet stillness watching Clara hold her own against a Cambridge Tidewater heir without asking him to rescue her once.",
                    "whole_life_pressure": "Clause Six makes any single compulsion anywhere in Virginia—even sixty miles east on Julian Brooks at 2:20 PM—instant sanctuary forfeiture!",
                    "sensory_perceptions": {
                        "sight": "Faded copperplate ink reading 'CLAUSE SIX: BLOOD-DEBT REVERSION' across Thomas Hargrave's open calfskin ledger and Vivienne's knuckles tightening subtly over Galloway's shooting photographs.",
                        "hearing": "A tall walnut mantel clock ticking steadily above river wind rattling leaded panes.",
                        "touch_and_kinesthetics": "Polished walnut chair rail cool beneath his quiet palms.",
                        "smell": "Old calfskin, beeswax polish, faint vervain tisane, and river woodsmoke.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Hearing Clara speak 'Close the ledger' live on television in Beat 58 and realizing restraint has sharper teeth than force."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, watchful calm",
                        "hidden_underlying_emotion": "Razor tactical clarity recognizing Clause Six just raised the stakes on Brooks at 2:20 PM to absolute zero-margin perfection",
                    },
                    "needs": [
                        "Intercept Julian Brooks at Goochland Ferry Inn at 2:20 PM with zero compulsion and bring the truth straight back to Vivienne by 4:45 PM"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Seven generations of Tidewater legal pride recoiling sharply from discovering her botanical craft armed hired felons shooting at county officials.",
                    "whole_life_pressure": "She personally vouched for the integrity of Alderbrook's 1864 filing when Eleanor Marsh telephoned Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Martin Galloway's Virginia State Police evidence tag beside a photograph of Henrik's silver-vervain shoulder burn and Ray Dillard's shotgun shells.",
                        "hearing": "Clara Reid's calm, unsentimental voice dismantling her patronizing assumptions without raising an octave.",
                        "touch_and_kinesthetics": "Cool smooth photo stock slipping slightly beneath her fingertips.",
                        "smell": "Leather bindings, walnut oil, and faint greenhouse earth on her tweed sleeves.",
                        "taste": "Bitter surprise.",
                    },
                    "triggered_memories": [
                        "Signing the November 3 agricultural transfer for Catherine Caldwell's sleek Richmond proxy thinking she was funding a dignified Virginia court challenge."
                    ],
                    "emotions": {
                        "surface_emotion": "Brisk, flinty Tidewater dignity",
                        "hidden_underlying_emotion": "Cold fury at Catherine Caldwell's deception mixed with reluctant admiration for Clara Reid's backbone",
                    },
                    "needs": ["Verify whether anyone really tampered with Baltimore's forensic chain before she submits Clause Six to Eleanor Marsh"],
                    "intentions": "Read Clause Six clearly, reject Caldwell's violence with crisp honor, and give them a hard 4:45 PM deadline to return with hard proof.",
                    "internal_monologue": "Silver-salted shotgun loads aimed at an unarmed state investigator? Catherine Caldwell's lawyer lied straight to my face. And if somebody used my own estate to pass a dirty wax vial to Eleanor Marsh's chemist, I want that proof on my table before five o'clock.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed adult steadiness recognizing the exact instant Vivienne Hargrave's honor became their best bridge.",
                    "whole_life_pressure": "Less than three hours to intercept Julian Brooks at the Goochland Ferry Inn before he drives west toward Bramwell.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's genuine start of shock over Galloway's felony evidence sheet and Thomas Hargrave's immaculate 1864 copperplate script.",
                        "hearing": "Isabel's quiet scratch of pen across her steno pad beside the window.",
                        "touch_and_kinesthetics": "Warm wool coat resting light across her shoulders, zero brass locket weighing on her neck.",
                        "smell": "Old calfskin, cedar, and faint river mist.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "Henrik stepping in front of Ray Dillard's scattergun in Beat 53 while she pressed her cashmere scarf over his smoking sleeve."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady, incisive dignity",
                        "hidden_underlying_emotion": "Quiet surge of hope seeing Vivienne respond to real integrity rather than threats",
                    },
                    "needs": ["Lock in Vivienne's 4:45 PM window and head straight to Goochland Ferry Inn to confront Julian Brooks"],
                    "intentions": "Answer Vivienne's challenge cleanly, leave Galloway's evidence summary on the walnut desk, and exit briskly for the 2:20 PM intercept.",
                    "internal_monologue": "She did not know about Dillard's shotgun, and she definitely did not know about Julian Brooks at the ferry dock. Four-forty-five sharp, Doctor. Now let us see if Damian keeps his eyes clean two miles down the river.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned reporter's radar clocking an authentic, unscripted reaction when Vivienne sees Galloway's evidence photo.",
                    "whole_life_pressure": "Keeping the Goochland ferry-dock photograph tucked safely in her press folder until 2:20 PM so Brooks does not get tipped off.",
                    "sensory_perceptions": {
                        "sight": "Vivienne Hargrave's manicured fingertips going completely still on Galloway's felony evidence tag.",
                        "hearing": "The crisp click of the mantel clock and Clara's calm, devastating clarity.",
                        "touch_and_kinesthetics": "Steno notebook solid against her knee.",
                        "smell": "Beeswax polish and old walnut.",
                        "taste": "Dry coffee.",
                    },
                    "triggered_memories": ["Watching Leland Pruitt realize on live television that Catherine Caldwell had used him as disposable cover."],
                    "emotions": {
                        "surface_emotion": "Sharp observational poise",
                        "hidden_underlying_emotion": "Cold certainty that a third player inside Baltimore or Richmond just double-crossed Vivienne Hargrave too",
                    },
                    "needs": ["Get Clara and Damian down to Goochland Ferry Inn before Brooks checks out"],
                    "intentions": "Confirm Galloway's felony citation cleanly on the record and escort them out before Vivienne asks one question too many about her estate steward.",
                    "internal_monologue": "Look at her face: Hargrave genuinely thought she funded a white-glove heritage suit. Somebody inside Baltimore's audit went dirty behind her back too. Let us go talk to Julian Brooks.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. ALDERBROOK HALL WALNUT STUDY - LATE MORNING\n\n"
                "Northern river light falls across Thomas Hargrave's calfskin eighteen sixty-four counter-ledger. VIVIENNE HARGRAVE turns a crisp rag-paper page toward CLARA, resting two sap-stained fingers squarely beneath Clause Six.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Clause Six, Miss Reid: Blood-Debt Reversion. Signed by Henrik Halvorsen and sealed in crimson wax by his brother right here on December nineteenth, eighteen sixty-four. Any proven return to non-consensual compulsion by either Halvorsen anywhere in Virginia vests Halvorsen Manor's sanctuary title straight into Baltimore's Chesapeake Registry on my petition. Forgive a botanist's bluntness, yet why on earth would a clever twenty-five-year-old lock our brass locket inside a mountain vault to stand clear-blooded beside the man whose eyes drowned Nathaniel Hargrave?\n\n"
                "CLARA\n"
                "(unflinching, setting Galloway's state evidence folder cleanly beside the ledger)\n"
                "Because I do not trade eighteen sixty-four ghosts for twenty-twenty-six cowardice, Dr. Hargrave. If Damian ever crosses Clause Four or our private covenant, I hold the keys to Vault One and three spoken words that end everything between us. Now read Investigator Martin Galloway's felony shooting report before you lecture me on honor. Your November third winter resin was packed into silver-salted shotgun loads by Catherine Caldwell's hired felons. Henrik Halvorsen took that blast across his shoulder shielding me and an unarmed Virginia state investigator at midnight. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_vivienne_hargrave",
                    50,
                    {
                        "location": "alderbrook_estate_study",
                        "emotional": "poised_tidewater_command -> shaken_aristocratic_reckoning",
                        "knowledge_gained": "caldwell_thugs_fired_alderbrook_vervain_at_henrik_and_galloway",
                    },
                    "Vivienne Hargrave learns with genuine shock that Caldwell's hired thugs weaponized her red vervain into shotgun shells fired at Henrik and unarmed State Investigator Galloway",
                )
                + "\n\n"
                "Vivienne's fingers go completely still over the evidence photograph of Henrik's scorched wool and Galloway's felony warrant citation.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Shotgun loads? Fired at an unarmed Virginia state investigator? Catherine Caldwell's Richmond counsel swore those two crates were archival botanical evidence for a statutory injunction. Hargraves answer blood debts through law and science, Miss Reid, never hired street guns. And what did you mean outside about someone tampering with Baltimore's forensic audit?\n\n"
                "ISABEL\n"
                "We will lay timestamped photographs on your conservatory table before dusk, Doctor, once we verify one loose link two miles west at the Goochland Ferry Inn. Until then, keep Eleanor Marsh's phone off speaker and ask yourself who else wants Bramwell Crossing's sanctuary broken before December seventh.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Four forty-five sharp back inside my glasshouse, all three of you. Bring verifiable proof that Baltimore's forensic chain was compromised, or Clause Six goes north to Eleanor Marsh at five o'clock."
            )
        },
        "player_handoff": {
            "active_dilemma": "Clause Six of Thomas Hargrave's 1864 counter-ledger makes any non-consensual compulsion ANYWHERE in Virginia instant sanctuary forfeiture; Vivienne Hargrave was genuinely shocked by Caldwell's violent misuse of her vervain and gave you until 4:45 PM to bring proof of forensic tampering.",
            "prompt": "Fast-forward two hours and fifty minutes to 2:20 PM at the quiet Goochland Ferry Inn (60 miles outside Bramwell County) where you catch unshielded, espresso-drinking Julian Brooks alone at a corner booth unpacking the swapped waxed brass cylinder from Alderbrook's steward: resist the four-second compulsion shortcut completely and flip Brooks purely on human intellect and statutory leverage.",
        },
    }

    # =========================================================================
    # BEAT 74: The Uncompelled Chemist (Wednesday, Nov 25, 2026 | 2:20 PM)
    # =========================================================================
    move_74 = (
        "Two hours and fifty minutes later at two-twenty Wednesday afternoon inside the quiet "
        "dining alcove of the Goochland Ferry Inn sixty miles outside Bramwell County, I slide "
        "into the wooden booth opposite Julian Brooks just as he unlatches his aluminum XRF "
        "case beside a half-finished espresso cup and lifts out the waxed brass specimen "
        "cylinder from last night's ferry dock. Looking straight into his wide-open, completely "
        "unshielded eyes knowing a single four-second compulsion would erase every hurdle in "
        "front of us, I consciously refuse the shortcut and drop my gaze calmly to the table, "
        "sliding Isabel's timestamped six-thirty PM ferry photograph and Martin Galloway's "
        "Virginia felony evidence-tampering statute across the oak as Clara and Isabel step "
        "quietly into view beside the doorway."
    )
    beat_74 = {
        "turn_metadata": {
            "beat_id": 74,
            "scene_title": "The Uncompelled Chemist",
            "location_id": "loc_goochland_ferry_inn",
            "in_world_timestamp": "2026-11-25T14:20:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 | 2:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 50 minutes",
            "calendar_check": "Advances monotonically +2h 50m from Wednesday 2026-11-25T11:30:00Z to 2026-11-25T14:20:00Z; relocates two miles west to the Goochland Ferry Inn.",
            "why_cut_here": "Pays off Season 2's core thematic crucible AND honors every single hard invariant (trg_chesapeake_charter_audit zero-compulsion window + Clause Six statewide zero-compulsion + trg_hearth_threshold_covenant): Damian faces an unshielded target holding their ruin in a glass cylinder 60 miles outside Bramwell County, refuses supernatural compulsion deliberately right under Clara's watching eye, and flips Brooks purely through razor human psychology and statutory leverage—exposing that Eleanor Marsh's Baltimore deputy registrar (NOT Marsh and NOT Vivienne!) paid Alderbrook's steward to plant a doctored wax baseline!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and Clara want Julian Brooks to voluntarily surrender the doctored cylinder, name who actually paid for the ferry-dock swap, and sign a Split-Custody Blind XRF Assay Protocol; Brooks wants to save his museum career and stay out of Virginia felony prison.",
                    "what_if_they_fail": "If Damian cheats with compulsion he triggers Clause Six and breaks Clara's trust permanently; if Brooks bolts or destroys the cylinder, Vivienne wires Clause Six to Marsh at 5:00 PM.",
                    "why_now": "2:20 PM Wednesday: Brooks's rental car is packed outside to drive back to Bramwell, and Vivienne's 4:45 PM conservatory deadline is two hours and twenty-five minutes away.",
                },
                "value_charge_flip": "audit_conspiracy: marsh_and_hargrave_colluding -> rogue_baltimore_deputy_exposed_uncompelled",
                "active_opposition_and_clock": "2h 25m to Vivienne Hargrave's 4:45 PM Alderbrook deadline; zero-compulsion invariant strictly binding under Clause Six and trg_chesapeake_charter_audit.",
                "someone_behaves_badly": "Cornered with Isabel's dusk photograph, Julian Brooks tries one desperate defensive bluff claiming the brass cylinder is 'authorized Registry calibration stock' before realizing Galloway's felony tampering statute and Isabel's press credentials leave him zero exit.",
            },
            "core_problem": "Damian has an effortless supernatural escape hatch sitting two feet across an espresso cup, yet taking it would prove Vivienne Hargrave right about him forever.",
            "pressure_and_dilemma": "Outmaneuvering an educated forensic chemist strictly through human pride, career preservation, and Virginia felony law demands sharper craft than any parlor trick—and uncovers a far deeper plot inside Baltimore's Registry.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Julian Brooks carries ZERO vervain (drinking espresso, oblivious to supernatural biology); Damian's refusal to compel him is 100% voluntary restraint, not forced by vervain.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "EARNED REDEMPTION: Clara witnesses Damian sit across from an unshielded target holding their destruction and deliberately drop his eyes to the table, healing Beat 70's bruise through concrete action rather than apologies.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Zero compulsion exercised anywhere in Virginia—honoring both Clause Four and Thomas Hargrave's Clause Six.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Brooks reveals Alderbrook's steward handed over the waxed brass cylinder for $15,000 wired privately from Baltimore Deputy Registrar Paul Hendricks behind both Marsh's and Vivienne's backs.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero Halvorsen compulsion invariant honored 100%; Brooks's voluntary disclosure reveals Eleanor Marsh herself is being sabotaged from inside her own Baltimore office by Deputy Registrar Paul Hendricks.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Signing the Split-Custody Blind XRF Assay Protocol ensures tomorrow's true wax chemistry clears Vault One cleanly and exposes Hendricks's fraudulent swap.",
                },
            ],
            "who_knows_what": {
                "npc_julian_brooks": {
                    "knows": [
                        "Isabel photographed him at 6:30 PM dusk taking the waxed brass cylinder from Alderbrook's estate steward at Goochland Ferry",
                        "Baltimore Deputy Registrar Paul Hendricks—NOT Eleanor Marsh—secretly instructed him to swap in a modern resin-cut wax control tube so Vault One's 1864 Charter would test 'anomalous' before December 7, promising Brooks the Johns Hopkins lab directorship",
                        "Signing Clara and Galloway's Split-Custody Blind XRF Assay Protocol and testifying cleanly to Vivienne Hargrave at 4:45 PM is his sole legal path out of felony evidence tampering",
                    ],
                    "falsely_believes": [
                        "Damian Halvorsen is simply an extraordinarily observant Virginia landowner with sharp political instincts rather than an immortal who just spared his free will"
                    ],
                    "hides": [
                        "Bitter humiliation at letting Paul Hendricks's career promise tempt him into staining his own scientific ethics"
                    ],
                    "must_not_know": [
                        "Anything supernatural about Damian or vervain"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Damian looked straight across an espresso cup at an unshielded man holding their ruin and deliberately dropped his eyes without a single supernatural trick",
                        "Baltimore Deputy Registrar Paul Hendricks—behind BOTH Eleanor Marsh's and Vivienne Hargrave's backs—paid Alderbrook's steward to rig Brooks's XRF wax control",
                        "Brooks just agreed voluntarily to sign the Split-Custody Blind XRF Assay Protocol and face Vivienne Hargrave at 4:45 PM",
                    ],
                    "falsely_believes": [
                        "Exposing Hendricks will fully pacify Marsh's audit once Vivienne sees the truth"
                    ],
                    "hides": [
                        "Deep, quiet warmth returning inside her chest watching Damian choose honest human intellect over a four-second shortcut"
                    ],
                    "must_not_know": [
                        "Who in Richmond's banking tier is actually funding Deputy Registrar Paul Hendricks"
                    ],
                },
            },
            "cause_and_effect": "Beat 73 (Vivienne set a 4:45 PM proof deadline and revealed Clause Six) -> Because Damian catches unshielded Julian Brooks with the swapped wax cylinder, consciously refuses compulsion, and flips him solely on Isabel's dusk photo and Galloway's felony statute -> Brooks confesses Deputy Registrar Paul Hendricks rigged the swap behind both Marsh's and Vivienne's backs, signs the Split-Custody Blind XRF Assay Protocol, and agrees to return with them to Alderbrook Hall at 4:45 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_brooks",
                    "obvious_cliche_reaction": "Flip instantly into a sniveling villain confession at the first frown.",
                    "original_chosen_reaction": "Test one crisp defensive bluff about 'authorized archival calibration stock,' inspect Isabel's timestamped photo with cold scientific clarity, realize his genuine career pride matters more than Paul Hendricks's dirty promise, and choose the blind XRF protocol on his own clear-minded adult judgment.",
                    "new_light_reframe": "Leaves Brooks's intelligence and professional pride intact—making his later courthouse testimony genuinely earned.",
                    "voice_fingerprint_check": "Crisp, nervous-turned-principled museum-chemist diction.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 162-year predatory reflex humming for half a heartbeat staring into unshielded human eyes, then folding away cleanly without effort because winning by real craft feels ten times sharper.",
                    "whole_life_pressure": "Two hours until Vivienne Hargrave's conservatory clock runs out, and Clara is watching from ten feet away.",
                    "sensory_perceptions": {
                        "sight": "Brooks's unshielded brown eyes blinking behind tortoiseshell glasses, the waxed brass cylinder gleaming beside an espresso saucer, and Clara's shoulders softening subtly beside the inn doorway.",
                        "hearing": "Silverware clinking softly in the empty inn kitchen and Brooks's careful exhale over Isabel's ferry photograph.",
                        "touch_and_kinesthetics": "Warm oak booth edge under his quiet fingers.",
                        "smell": "Fresh espresso, lemon furniture polish, and damp James River cedar.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "Sitting across a tavern booth from Leland Pruitt in Beat 50 and seeing the exact chill it put in Clara's eyes—never again."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, surgical poise",
                        "hidden_underlying_emotion": "Quiet exhilaration proving to Clara—and himself—that he no longer needs a single stolen mind to win a room",
                    },
                    "needs": [
                        "Escort Brooks cleanly back to Alderbrook Hall by 4:45 PM with Galloway live on audio to forge a symmetric pact with Vivienne Hargrave"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Relief colliding sharply with career terror once the bluff collapses—part of him hated tampering with genuine 1864 chemistry from the start.",
                    "whole_life_pressure": "His Baltimore lab accreditation and twelve years of spotless conservation scholarship are one signature away from ruin.",
                    "sensory_perceptions": {
                        "sight": "His own unmistakable profile on Isabel's glossy dusk print beside Goochland Ferry pilings, and Virginia Code 18.2-460 highlighted neatly in yellow ink.",
                        "hearing": "Clara's calm, non-vindictive voice offering him a clean blind-assay exit instead of handcuffs.",
                        "touch_and_kinesthetics": "Cold brass cylinder resting heavy beside his aluminum spectrometer latches.",
                        "smell": "Bitter espresso and warm radiator dust.",
                        "taste": "Sour coffee.",
                    },
                    "triggered_memories": [
                        "Swearing his museum conservation ethics pledge at Johns Hopkins twelve years ago—never imagining he would hold a doctored control vial."
                    ],
                    "emotions": {
                        "surface_emotion": "Stiff academic defensiveness giving way to sober clarity",
                        "hidden_underlying_emotion": "Genuine shame mixed with sudden determination to let real XRF chemistry speak tomorrow",
                    },
                    "needs": ["Save his conservation license, expose Deputy Registrar Paul Hendricks cleanly, and run an untainted blind XRF assay overnight"],
                    "intentions": "Drop the bluff once cornered, name Paul Hendricks clearly, sign Clara's Split-Custody Blind XRF Assay Protocol, and drive straight to Alderbrook Hall.",
                    "internal_monologue": "Six-thirty PM on a telephoto lens and a state investigator's statute highlighted in yellow. Paul Hendricks hung me out to dry for a directorship I did not need to steal. Sign Miss Reid's blind protocol, run the real numbers, and keep my name clean.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Damian deliberately drop his eyes away from an unshielded man in a roadside booth melts a deep knot she carried since yesterday afternoon.",
                    "whole_life_pressure": "She needs Martin Galloway on speakerphone to countersign Brooks's blind-assay custody seal before 4:45 PM.",
                    "sensory_perceptions": {
                        "sight": "Damian leaning back cleanly in the wooden booth with zero eye-contact pressure while Brooks reads Virginia's evidence-tampering statute for himself.",
                        "hearing": "Brooks's voice steadying as he names Baltimore Deputy Registrar Paul Hendricks.",
                        "touch_and_kinesthetics": "Warm fountain pen resting solidly in her palm ready for Brooks's blind-assay signature.",
                        "smell": "Roast espresso and autumn cedar.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": [
                        "Beat 50 at the County-Line Tavern—contrasted sharply with watching Damian choose honest human leverage in this exact kind of booth today."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, magnanimous archival command",
                        "hidden_underlying_emotion": "Warm, luminous pride realizing Damian actually lived out their covenant sixty miles outside county lines",
                    },
                    "needs": ["Lock Brooks's signed Split-Custody Blind XRF Assay Protocol and bring him directly into Alderbrook's conservatory by 4:45 PM"],
                    "intentions": "Offer Brooks a dignified, lawful path back to real science and confirm Paul Hendricks's identity with Isabel.",
                    "internal_monologue": "He had Brooks completely unshielded over an espresso cup sixty miles outside Bramwell County and never reached for his eyes once. That settles Beat seventy more than ten thousand apologies ever could. Now let us show Dr. Hargrave who really paid her steward.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp journalistic validation watching Damian pass her explicit tavern-booth test without a single sleight of hand.",
                    "whole_life_pressure": "A rogue Baltimore Deputy Registrar rigging a Virginia heritage audit just doubled the national scope of her story.",
                    "sensory_perceptions": {
                        "sight": "Brooks sliding the unnumbered waxed brass cylinder cleanly away from his genuine Vault One swabs.",
                        "hearing": "The name 'Paul Hendricks, Deputy Registrar' landing crisp on her pocket recorder.",
                        "touch_and_kinesthetics": "Coat pocket warm over her notebook.",
                        "smell": "Espresso and old pine paneling.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Listening to Arthur Penn's lies crumble under county lights two weeks ago."],
                    "emotions": {
                        "surface_emotion": "Cool press precision",
                        "hidden_underlying_emotion": "Fierce satisfaction watching an honest scientist turn straight back toward the truth without coercion",
                    },
                    "needs": ["Document Brooks's signed blind-assay chain and watch Vivienne Hargrave's face at 4:45 PM"],
                    "intentions": "Keep the embargo disciplined while confirming Paul Hendricks's Baltimore wire details.",
                    "internal_monologue": "Paul Hendricks out of Baltimore paid Alderbrook's steward behind BOTH Eleanor Marsh and Vivienne Hargrave. Somebody higher up in Richmond is pulling strings across state lines. Good thing I stayed in Goochland.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. GOOCHLAND FERRY INN DINING ALCOVE - AFTERNOON\n\n"
                "Quiet river light falls across a corner mahogany booth. JULIAN BROOKS freezes mid-reach over an unnumbered waxed brass cylinder beside his half-finished espresso as Damian drops his eyes cleanly to Isabel's glossy ferry-dock photograph and Martin Galloway's highlighted Virginia statute. CLARA and ISABEL step smoothly to the booth edge.\n\n"
                "JULIAN BROOKS\n"
                "Hold on, Mr. Halvorsen. That cylinder is authorized Baltimore Registry baseline stock, nothing more. You cannot walk into a private dining room waving telephoto snapshots and quoting felony statutes.\n\n"
                "ISABEL\n"
                "Six-thirty PM sharp at the Goochland ferry pilings, Mr. Brooks, handed over by Alderbrook Hall's steward without a single Registry receipt. Virginia Code eighteen-point-two dash four-sixty covers tampering with state evidentiary custody, and my Chronicle front page goes to press Thursday evening unless you run clean science.\n\n"
                "Brooks studies the glossy print for three quiet seconds, shoulders settling cleanly as his defensive polish drops away.\n\n"
                "JULIAN BROOKS\n"
                "Eleanor Marsh does not know about this cylinder, Miss Reid. Neither does Dr. Hargrave. Monday morning in Baltimore, Deputy Registrar Paul Hendricks pulled me aside after my accreditation review and told me to swap a modern pine-resin control vial into the Vault One XRF comparison so Bramwell's eighteen sixty-four Charter would read chemically anomalous before December seventh. He wired fifteen thousand dollars privately to Alderbrook's estate steward to pass me this Tidewater baseline last night. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_julian_brooks",
                    75,
                    {
                        "location": "goochland_ferry_inn",
                        "emotional": "collegial_scholarly_precision -> sober_principled_candor",
                        "knowledge_gained": "exposed_deputy_registrar_paul_hendricks_tampering_scheme",
                    },
                    "Completely uncompelled, Julian Brooks voluntarily exposes Baltimore Deputy Registrar Paul Hendricks's plot to rig the Vault One XRF wax assay",
                )
                + "\n\n"
                "CLARA\n"
                "(warm, crisp steadiness sliding a clean two-page sheet and pen across the oak)\n"
                "Thank you for telling the truth with a clear head, Mr. Brooks. Nobody here wants your conservation license ruined for Paul Hendricks's corruption. Sign this Split-Custody Blind XRF Assay Protocol with Investigator Galloway witnessing by phone: seal Hendricks's dirty cylinder into state evidence, run the authentic Vault One and cornerstone swabs blind tonight, and stand beside us inside Alderbrook's glasshouse at four forty-five.\n\n"
                "Brooks clicks Clara's fountain pen calmly and signs both pages without hesitation, sliding Hendricks's waxed cylinder neatly into Clara's evidence pouch. "
                + sc(
                    "W",
                    "object",
                    "obj_brooks_blind_assay_protocol",
                    75,
                    {
                        "ownership_possession": "npc_clara",
                        "spatial_location": "goochland_ferry_inn",
                        "physical_condition": "signed_split_custody_blind_xrf_protocol_with_sealed_hendricks_cylinder",
                    },
                    "Julian Brooks signs the Split-Custody Blind XRF Assay Protocol voluntarily and surrenders Paul Hendricks's rigged wax cylinder into dual custody",
                )
                + "\n\n"
                "JULIAN BROOKS\n"
                "Done. Twelve years in museum conservation, and I almost let one ambitious deputy turn me into a hack. Let us drive back to Alderbrook Hall before five, Miss Reid. Dr. Hargrave deserves to hear who bought her steward."
            )
        },
        "player_handoff": {
            "active_dilemma": "You passed the ultimate test 60 miles outside Bramwell County—refusing compulsion completely on an unshielded Julian Brooks and flipping him purely on human leverage, exposing Baltimore Deputy Registrar Paul Hendricks's scheme to rig Vault One's XRF assay behind BOTH Marsh's and Vivienne's backs.",
            "prompt": "Fast-forward two hours and twenty-five minutes to 4:45 PM amber dusk back inside Alderbrook Hall's conservatory with Clara, Isabel, clear-minded Julian Brooks, and Martin Galloway live on speakerphone: confront Dr. Vivienne Hargrave with Hendricks's dirty brass cylinder and forge a symmetric mutual-deterrence pact without forcing a single mind.",
        },
    }

    # =========================================================================
    # BEAT 75: Symmetric Glass (Wednesday, Nov 25, 2026 | 4:45 PM)
    # =========================================================================
    move_75 = (
        "Two hours and twenty-five minutes later at four-forty-five Wednesday dusk inside "
        "Alderbrook Hall's amber-lit conservatory, I step calmly back beside the crimson "
        "vervain beds with Clara, Isabel, and a clear-minded Julian Brooks as Martin Galloway "
        "listens live on speakerphone from his Blue Ridge field office. Setting Paul "
        "Hendricks's sealed brass cylinder and Brooks's signed Split-Custody Blind XRF Assay "
        "Protocol squarely onto Dr. Vivienne Hargrave's slate bench, I offer neither excuses "
        "for eighteen sixty-four nor threats today, proposing instead a clean symmetric "
        "mutual-exposure pact: zero red vervain leaves Alderbrook west of the James River "
        "and tomorrow's blind XRF assay runs untouched, balanced openly against Isabel's "
        "embargoed isotope proof and Vivienne's unbroken Fourth Seal Counterpart."
    )
    beat_75 = {
        "turn_metadata": {
            "beat_id": 75,
            "scene_title": "Symmetric Glass",
            "location_id": "loc_alderbrook_glasshouse",
            "in_world_timestamp": "2026-11-25T16:45:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 | 4:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances monotonically +2h 25m from Wednesday 2026-11-25T14:20:00Z to 2026-11-25T16:45:00Z; returns cleanly to Alderbrook Hall's conservatory at 4:45 PM sharp.",
            "why_cut_here": "Plants NEW TRIGGER 2 (`trg_alderbrook_winter_bloom_leverage` -- The Alderbrook Glasshouse Mutual-Exposure Pact) with intricate multi-party activation conditions, explicit scope exceptions, and zero-compulsion hard invariants! Vivienne Hargrave reacts with cold Tidewater wrath toward her bribed steward and Paul Hendricks, respects Damian's uncompelled proof, and countersigns symmetric mutual deterrence—proving Season 2's adult players operate on chess-grade leverage, never crude mind puppets!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and Clara want Vivienne Hargrave to halt all red-vervain shipments west of the James River, protect Brooks's blind XRF assay, and hold Clause Six off Eleanor Marsh's desk until the rogue Baltimore tampering is exposed; Vivienne wants guaranteed zero-compulsion restraint and retention of her unbroken 1864 Fourth Seal leverage until Nathaniel Hargrave's blood debt is lawfully settled.",
                    "what_if_they_fail": "If Vivienne rejects the pact, Isabel publishes the Nov 3 Caldwell courier bill tomorrow night and federal investigators descend on Alderbrook Hall while Marsh freezes Bramwell Crossing.",
                    "why_now": "4:45 PM sharp: fifteen minutes before Vivienne's 5:00 PM ultimatum to wire Clause Six north to Eleanor Marsh.",
                },
                "value_charge_flip": "alderbrook_front: hostile_vervain_adversary -> symmetric_armed_truce",
                "active_opposition_and_clock": "Paul Hendricks's unseen Richmond backers still active off-screen; Brooks must run the overnight blind XRF assay before Eleanor Marsh's Thanksgiving morning docket; 11 days until Dec 7.",
                "someone_behaves_badly": "Vivienne Hargrave does not soften into an instant ally; she fires her bribed steward on the spot in ice-cold silence, countersigns the symmetric pact with sharp pride, and reminds Damian acidly that a truce is not absolution for Nathaniel Hargrave.",
            },
            "core_problem": "Both Halvorsen Manor and Alderbrook Hall just discovered an unseen third faction inside Baltimore and Richmond is trying to play them off each other—forcing two wary 162-year rivals into a blade-sharp mutual-deterrence pact.",
            "pressure_and_dilemma": "Neither side trusts the other's sentiment, so only an airtight, self-enforcing conditional pact with real teeth on both sides can hold through tomorrow's courthouse XRF hearing.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Vivienne remains permanently steeped in Verbena sanguinea sap while Clara stands unshielded beside Damian; zero compulsion touches any party.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian's uncompelled flip of Brooks and transparent negotiation here visibly restore Clara's quiet confidence ahead of their return to Halvorsen Manor tonight.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Permanent zero-compulsion county law remains spotless; Brooks drives west under Galloway's escort to run the true blind XRF assay.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Vivienne voluntarily locks down all outbound red-vervain transfers west of the James River under the new symmetric pact.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero Halvorsen compulsion window remains 100% unbroken; Galloway logs Hendricks's $15,000 bribery wire onto his state investigative docket.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Vivienne agrees to hold Clause Six off Marsh's emergency seizure desk until Brooks's untainted blind XRF assay enters Magistrate Fletcher's court tomorrow.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "NEW TRIGGER 2 PLANTED: Symmetric mutual-deterrence pact locking Alderbrook's red-vervain embargo and Brooks's blind XRF integrity directly against Isabel's embargoed isotope proof and Vivienne's unbroken Fourth Seal Counterpart, with zero coerced minds.",
                },
            ],
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Baltimore Deputy Registrar Paul Hendricks wired $15,000 to her estate steward behind her back to pass Julian Brooks a rigged wax cylinder",
                        "Damian Halvorsen flipped an unshielded Julian Brooks without using a trace of compulsion and proposed a symmetric mutual-exposure pact leaving her full dignity and Fourth Seal intact",
                        "Galloway logged Hendricks's bribery wire onto a Virginia state investigative docket",
                    ],
                    "falsely_believes": [
                        "Firing her steward cleanly tonight secures Alderbrook Hall's eastern propagation house from outside retaliation"
                    ],
                    "hides": [
                        "Sharp unease wondering which Richmond banking patron had enough reach to bribe BOTH Catherine Caldwell AND Baltimore's Deputy Registrar—and quiet awareness of Evelyn Reid's 1865 addendum still hidden inside her mahogany seal box"
                    ],
                    "must_not_know": [
                        "That unknown arsonists will torch Alderbrook's eastern propagation house tomorrow evening to destroy her 1864-2026 botanical sales ledgers"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Julian Brooks voluntarily surrendered Paul Hendricks's rigged wax cylinder and signed a split-custody blind XRF assay protocol",
                        "Dr. Vivienne Hargrave halted all red-vervain exports west of the James River and is cooperating on tracing who actually funded Paul Hendricks",
                    ],
                    "falsely_believes": [
                        "Eleanor Marsh will immediately drop her aggressive posture once Brooks presents the clean XRF printout tomorrow"
                    ],
                    "hides": [
                        "Grim pride from his rural exile office watching honest procedure beat a two-state fix cleanly"
                    ],
                    "must_not_know": [
                        "The supernatural reality behind Clause Six or Damian's 1864 eyes"
                    ],
                },
            },
            "cause_and_effect": "Beat 74 (Damian flipped unshielded Julian Brooks cleanly and exposed Deputy Registrar Paul Hendricks) -> Because they return at 4:45 PM with Brooks's voluntary testimony and Galloway on speakerphone -> Dr. Vivienne Hargrave countersigns trg_alderbrook_winter_bloom_leverage (locking zero outbound red vervain and clean blind XRF chemistry against Isabel's embargoed proof and the unbroken Fourth Seal), sending Brooks west to run the overnight assay while Damian and Clara drive home to Halvorsen Manor.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Melt into warm friendship and hand over her family's 1864 Fourth Seal on the spot.",
                    "original_chosen_reaction": "Hold her Tidewater steel completely intact, recognize an adult peer who just respected her intelligence without compulsion, countersign the symmetric pact cleanly with her silver fountain pen, and warn Damian coolly that Nathaniel Hargrave's December 1864 balance still stands due before December seventh.",
                    "new_light_reframe": "Preserves real Season 2 tension and mutual respect between formidable adults.",
                    "voice_fingerprint_check": "Crisp, aristocratic Tidewater clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet satisfaction seeing an airtight non-coercive pact lock cleanly into place across a bench of blooming red vervain.",
                    "whole_life_pressure": "Three hours on dark highway back west to Halvorsen Manor—and a long quiet evening beside the library fire waiting for Clara's verdict.",
                    "sensory_perceptions": {
                        "sight": "Late amber sunset pouring across steamy ribbed glass onto Vivienne's crisp signature beside his own, crimson vervain leaves glowing dark copper, and Clara's quiet steady gaze beside his sleeve.",
                        "hearing": "The scratch of Vivienne's silver fountain pen and Martin Galloway's dry Virginia baritone logging receipt numbers over speakerphone.",
                        "touch_and_kinesthetics": "Warm humid glasshouse air easing off as dusk cools the cast iron.",
                        "smell": "Sharp Verbena sanguinea resin, damp river loam, and fountain-pen ink.",
                        "taste": "Clean winter spice.",
                    },
                    "triggered_memories": [
                        "Realizing a pact between equals who keep their teeth holds ten times firmer than any compelled promise he ever made in a century."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, grounded command",
                        "hidden_underlying_emotion": "Quiet relief knowing Clara saw every clean step he took sixty miles outside county lines",
                    },
                    "needs": [
                        "Get Brooks safely west to run the overnight blind XRF assay and drive home to Halvorsen Manor with Clara and Henrik"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Aristocratic wrath at her estate steward's betrayal sharpened into cool strategic respect for Damian's clean non-coercive move.",
                    "whole_life_pressure": "She must dismiss her estate steward immediately after sunset and audit every botanical shipping ledger back to October.",
                    "sensory_perceptions": {
                        "sight": "Paul Hendricks's sealed brass cylinder lying beside Brooks's signed blind-assay protocol and Isabel's sharp dusk print.",
                        "hearing": "Julian Brooks admitting his error calmly without a tremor of forced speech, and Galloway reading state evidence tags aloud.",
                        "touch_and_kinesthetics": "Heavy silver pen resting cool against her sap-stained fingers.",
                        "smell": "Crushed crimson vervain and dusk river mist.",
                        "taste": "Dry iron resolve.",
                    },
                    "triggered_memories": [
                        "Her grandfather teaching her never to break a sworn Virginia boundary pact once signed in daylight."
                    ],
                    "emotions": {
                        "surface_emotion": "Icy, regal precision",
                        "hidden_underlying_emotion": "Startled respect recognizing Damian Halvorsen did NOT compel Julian Brooks when he easily could have",
                    },
                    "needs": ["Sign the symmetric mutual-exposure pact, purge her compromised steward tonight, and audit who paid Hendricks"],
                    "intentions": "Countersign the mutual-exposure pact cleanly, keep her Fourth Seal in reserve until December 7, and dismiss them before dusk settles fully.",
                    "internal_monologue": "He had Julian Brooks completely unshielded over coffee and never touched his mind. Fascinating. Sign the symmetric glass pact, Vivienne, fire Thomas the steward before dinner, and find out who in Richmond dared buy a deputy registrar on my dock.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, earned warmth settling solidly back over Beat 70's chill as she watches two 162-year rivals lock an honest adult truce without a single mind forced.",
                    "whole_life_pressure": "Tomorrow is Thanksgiving Thursday, and Eleanor Marsh will definitely react hard once Brooks drops clean XRF numbers onto Bramwell's bench.",
                    "sensory_perceptions": {
                        "sight": "Amber light catching Damian's calm profile beside the glass display case and Vivienne's neat signature drying dark on cream rag stationery.",
                        "hearing": "Martin Galloway confirming his state seal on the blind assay and Isabel snapping her notebook shut cleanly.",
                        "touch_and_kinesthetics": "Cool folded pact copy tucked safely inside her leather satchel.",
                        "smell": "Warm greenhouse earth, vervain, and fading autumn sun.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "Sitting across the Archive reading room yesterday afternoon refusing cheap apologies and demanding proof on the road east."
                    ],
                    "emotions": {
                        "surface_emotion": "Composed archival grace",
                        "hidden_underlying_emotion": "Deep, quiet tenderness waiting for the quiet hearth back at Halvorsen Manor tonight",
                    },
                    "needs": ["Get Henrik, Damian, and Brooks safely back west to Bramwell Crossing before freezing rain hits"],
                    "intentions": "Witness the signed pact cleanly, thank Dr. Hargrave with equal poise, and head straight home up Mill Creek Road.",
                    "internal_monologue": "Not a single mind bent, not a single bluff left standing, and Vivienne Hargrave just put her own silver pen to a clean truce. Let us get back to Halvorsen Manor tonight, Damian. You earned the fire.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-headed relief standing upright inside Alderbrook's conservatory with his scientific integrity reclaimed.",
                    "whole_life_pressure": "He needs four uninterrupted hours at Bramwell Courthouse's annex lab tonight to run the blind XRF wax spectra properly.",
                    "sensory_perceptions": {
                        "sight": "Vivienne Hargrave's icy nod acknowledging his candor without humiliating him.",
                        "hearing": "Galloway confirming Deputy Harlan will unlock the Courthouse annex lab at nine tonight.",
                        "touch_and_kinesthetics": "Aluminum spectrometer handle feeling lighter in his palm now that Hendricks's dirty tube is sealed in state custody.",
                        "smell": "Vervain steam and cool brick.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["His graduate advisor telling him an honest baseline never fears a second pair of eyes."],
                    "emotions": {
                        "surface_emotion": "Steady, humbled professionalism",
                        "hidden_underlying_emotion": "Quiet determination to hand Eleanor Marsh an airtight scientific report tomorrow",
                    },
                    "needs": ["Drive straight west to Bramwell Courthouse annex and run the blind XRF wax assay cleanly overnight"],
                    "intentions": "Confirm his midnight lab timetable on Galloway's speakerphone and head immediately to his sedan.",
                    "internal_monologue": "Dr. Hargrave did not blink, Investigator Galloway logged the bribe cleanly, and Miss Reid gave me my self-respect back. Time to run real chemistry tonight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. ALDERBROOK HALL CONSERVATORY - DUSK\n\n"
                "Low amber sun turns the ribbed glass walls copper above crimson vervain beds. VIVIENNE HARGRAVE inspects Paul Hendricks's sealed brass cylinder and JULIAN BROOKS's signed blind-assay sheet while INVESTIGATOR GALLOWAY speaks crisp over CLARA's phone.\n\n"
                "INVESTIGATOR GALLOWAY (V.O.)\n"
                "State evidence tag forty-four logged, Dr. Hargrave. Fifteen thousand wired from Baltimore Deputy Registrar Paul Hendricks straight to your estate steward Monday night. Acting Sheriff Harlan unlocks our Courthouse annex lab at nine tonight so Mr. Brooks can run every Vault One and cornerstone wax spectrum blind under dual custody.\n\n"
                "JULIAN BROOKS\n"
                "My own lapse in judgment, Dr. Hargrave, and wholly mine to correct tonight. Eleanor Marsh knew nothing about Hendricks's swap, and neither did you. Tomorrow morning my authentic XRF printout goes straight onto Magistrate Fletcher's bench.\n\n"
                "Vivienne rests her cool Tidewater gaze on Damian across the slate bench for three measured seconds, then lifts a heavy silver fountain pen.\n\n"
                "VIVIENNE HARGRAVE\n"
                "You sat across a roadside booth from an unshielded man carrying your ruin in a brass cylinder, Mr. Halvorsen, and never once reached for his eyes. Credit where credit is due: perhaps eighteen sixty-four is not the whole story after all. Very well. I will sign your symmetric mutual-exposure pact right now, dismiss my bribed steward before supper, and lock every winter vervain bed strictly east of the James River. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_alderbrook_winter_bloom_leverage",
                    75,
                    {
                        "name": "The Alderbrook Glasshouse Mutual-Exposure Pact",
                        "activation_status": "active",
                        "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                        "condition": "Self-enforcing botanical and forensic deterrence pact signed at Alderbrook Hall: if Dr. Vivienne Hargrave ships a single gram of hybridized red vervain west of the James River or interferes with Julian Brooks's blind XRF assay, Isabel's embargoed isotope proof and Galloway's felony accessory trace to Caldwell's Nov 3 courier release immediately; if Damian breaches zero-compulsion restraint or tampers with Alderbrook's 1864 counterpart parchment, Vivienne files Nathaniel Hargrave's red-wax confession and Clause Six immediately with Eleanor Marsh.",
                        "exceptions": [
                            "Does not restrict Vivienne's lawful private botanical cultivation strictly inside Alderbrook Hall's Goochland conservatory",
                            "Does not bind Isabel's independent Chronicle editorial timeline past her voluntary 24-hour embargo unless new felony supply evidence surfaces",
                            "Suspends immediately if federal heritage preemption supersedes Virginia interstate registry jurisdiction",
                        ],
                        "hard_invariants": [
                            "Zero supernatural compulsion exercised on any party; Vivienne remains permanently vervain-steeped and Julian Brooks remains wholly uncompelled and clear-minded",
                            "Every signatory retains full adult agency, pride, and symmetric deterrence teeth",
                        ],
                        "intensity_driver": "symmetric_armed_truce_holding_through_blind_assay",
                    },
                    "Damian and Dr. Vivienne Hargrave countersign the self-enforcing Alderbrook Glasshouse Mutual-Exposure Pact with zero compulsion",
                    trigger_id="trg_alderbrook_winter_bloom_leverage",
                )
                + "\n\n"
                "Her silver nib glides crisply across the cream rag sheet beside Damian's signature. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_vivienne_hargrave",
                    50,
                    {
                        "location": "alderbrook_glasshouse",
                        "emotional": "shaken_aristocratic_reckoning -> wary_peer_respect",
                    },
                    "Vivienne countersigns the symmetric mutual-exposure pact after witnessing Damian's uncompelled restraint",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Do not mistake symmetric glass for forgiveness, Damian. Nathaniel Hargrave's December balance still comes due before December seventh, and my Fourth Seal stays locked right here under my roof until Eleanor Marsh explains why her own deputy tried to rig a Virginia audit. Safe drive west, Miss Reid. Keep your brass locket where you please; you clearly know how to guard your own mind.\n\n"
                "ISABEL\n"
                "My twenty-four-hour embargo stays live through Thursday eight PM strictly on Clara's and Galloway's word, Doctor. If a single leaf of winter vervain crosses Route Six west before then, or if anybody touches Mr. Brooks's lab chain overnight, both your November third bill and Hendricks's ferry wire hit Friday's front page.\n\n"
                "CLARA\n"
                "Fair terms on every side of the glass, Dr. Hargrave. Until tomorrow's chemistry speaks for itself. Come on, Damian; Henrik has the truck warm outside the gate, and it is a long road home."
            )
        },
        "player_handoff": {
            "active_dilemma": "You and Dr. Vivienne Hargrave just locked trg_alderbrook_winter_bloom_leverage without forcing a single mind, sending Julian Brooks west to run the clean overnight XRF assay while you, Clara, and Henrik drive home up Mill Creek Road.",
            "prompt": "Fast-forward five hours and thirty-five minutes to 10:20 PM Wednesday night inside Halvorsen Manor's quiet firelit library after Henrik turns in upstairs: meet Clara beside the stone hearth as she settles the bruise of Beat 70's 1864 confession openly and closes the distance in unhurried, consensual gothic intimacy.",
        },
    }

    # =========================================================================
    # BEAT 76: The Fire After the Confession (Wednesday, Nov 25, 2026 | 10:20 PM)
    # Consensual Adult Gothic Sensual Sequence (50% Soft-Erotic / 50% Fade-to-Black)
    # =========================================================================
    move_76 = (
        "Five hours and thirty-five minutes later at ten-twenty Wednesday night back inside "
        "Halvorsen Manor's quiet firelit library, Henrik has already turned in upstairs after "
        "soaking his stiff scarred shoulder in hot cedar water, leaving two neat glasses of "
        "bourbon resting beside the stone hearth. Setting the signed Alderbrook pact neatly "
        "beside Henrik's open eighteen sixty-four cedar lockbox without a single rehearsed "
        "apology or parlor line, I step calmly within arm's reach of unshielded Clara and "
        "tell her quietly that sitting across from Julian Brooks today felt cleaner than a "
        "hundred years of clever tricks, and that I will wait as long as she needs for "
        "eighteen sixty-four's dust to settle."
    )
    beat_76 = {
        "turn_metadata": {
            "beat_id": 76,
            "scene_title": "The Fire After the Confession",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-11-25T22:20:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 | 10:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 35 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances monotonically +5h 35m from Wednesday 2026-11-25T16:45:00Z to 2026-11-25T22:20:00Z (late Thanksgiving Eve); returns cleanly to Halvorsen Manor's firelit library.",
            "why_cut_here": "Pays off Beat 70's honest relational bruise with mature adult reconciliation—Clara neither ignores Nathaniel Hargrave's drowning nor punishes Damian once his uncompelled Goochland restraint proves who he actually is—flowing organically into Season 2's consensual adult gothic sensual sequence honoring 50% non-graphic soft-erotic literary prose (kissing, caressing, skin warmth, neck/collarbone/lips, steady breath, restraint and chosen vulnerability) paired with 50% crisp HBO fade-to-black cutting straight into Thanksgiving dawn reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants to honor both the real moral weight of 1864 and the unmistakable proof Damian just gave her in Goochland by choosing him fully on equal adult ground; Damian wants to meet her closeness with complete unhurried restraint and zero defensive armor.",
                    "what_if_they_fail": "Unsettled distance between them would leave both vulnerable when Eleanor Marsh calls tomorrow's emergency courthouse hearing.",
                    "why_now": "10:20 PM Thanksgiving Eve: Brooks is running the clean XRF assay downtown, Henrik is asleep upstairs, and the firelit library holds nothing but honest quiet.",
                },
                "value_charge_flip": "relational_trust: bruised_on_probation -> deepened_beyond_1864_ghosts",
                "active_opposition_and_clock": "Julian Brooks running overnight blind XRF spectra at Bramwell Courthouse annex; Eleanor Marsh still in town ahead of Dec 7; Paul Hendricks's unseen Richmond backers still unmasked.",
                "someone_behaves_badly": "None; Clara teases Damian gently for almost looking nervous beside his own fireplace before stepping straight into his reach with clear-eyed adult warmth.",
            },
            "core_problem": "Earning forgiveness after hiding an ugly 1864 sin cannot come from speeches—it had to come from watching Damian walk away from an easy supernatural shortcut sixty miles outside the county seal.",
            "pressure_and_dilemma": "Tomorrow morning Thanksgiving brings Eleanor Marsh's counterstrike; tonight belongs to two sovereign adults choosing presence, skin warmth, and honest closeness without a single shield between them.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's Hargrave-foundry brass locket stays locked peacefully inside Vault Two downtown; her blood and throat are completely clear by choice.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "HEALED AND DEEPENED: Damian passed the Goochland test without compulsion, sealing Beat 70's breach cleanly and affirming permanent mutual sovereignty.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Zero compulsion exercised anywhere in Virginia; Clause Four stands pristine.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Alderbrook's winter red vervain stands locked east of the James River under Vivienne's signature.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero Halvorsen compulsion window stands 100% honored as Brooks completes the blind XRF assay downtown.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Tomorrow's clean XRF printout prepares to break Marsh's summary seizure pretext.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Symmetric armed truce holds overnight across both counties.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian stood sixty miles outside Bramwell County across from an unshielded Julian Brooks and deliberately dropped his eyes, choosing honest human craft over a four-second shortcut",
                        "She is twenty-five, clear-blooded, completely sovereign, and choosing unhurried firelit intimacy with a man who earned back every inch of her trust today",
                    ],
                    "falsely_believes": [
                        "Tomorrow morning will be a quiet Thanksgiving breakfast before Marsh reviews Brooks's clean lab report"
                    ],
                    "hides": [
                        "Warm, unhurried adult desire softening her pulse as his palms settle gently along her waist and his lips trace the warm line below her ear"
                    ],
                    "must_not_know": [
                        "That Eleanor Marsh will summon an emergency 1:00 PM Thanksgiving conference tomorrow"
                    ],
                },
            },
            "cause_and_effect": "Beat 75 (Damian's uncompelled Goochland restraint sealed the Alderbrook pact) -> Because Clara names openly why today's Goochland restraint healed Beat 70's breach and steps freely inside his reach beside the fire -> Both meet in unhurried, consensual gothic sensuality before a crisp HBO fade-to-black cuts cleanly toward Thanksgiving morning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Pretend Nathaniel Hargrave never existed and swoon passively.",
                    "original_chosen_reaction": "Acknowledge honestly that 1864 still carries real weight, name the exact Goochland moment Damian dropped his eyes from Brooks's espresso cup as the proof that mattered, and initiate unhurried, tactile, deeply adult warmth beside the fire with amused tenderness and clear choice before fading to black.",
                    "new_light_reframe": "Balances non-graphic soft-erotic gothic warmth with authentic prestige-TV emotional maturity.",
                    "voice_fingerprint_check": "Warm, direct Virginia poise hushed into unhurried intimacy.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, steady warmth replacing every lingering echo of 1864's ferry ice as Clara's warm palms lift to frame his jaw completely unforced.",
                    "whole_life_pressure": "Tomorrow brings Eleanor Marsh and Thanksgiving frost; tonight holds only cedar logs settling low and Clara's calm pulse beneath his lips.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight warming the curve of Clara's cheek and collarbone as soft wool slips smoothly off her shoulder, dark hair falling loose against warm firelit skin.",
                        "hearing": "Crackling white oak in the stone hearth, the hushed draw of her steady breath against his throat, and her low warm murmur right beside his ear.",
                        "touch_and_kinesthetics": "Warm fingers tracing smoothly along his jaw and nape, soft skin beneath his careful lips along her neck and collarbone, and her waist steady and warm inside his palms.",
                        "smell": "Cedar woodsmoke, neat bourbon oak, clean lavender soap, and warm fire-lit skin.",
                        "taste": "Soft warmth on her lips and a whisper of single-barrel bourbon.",
                    },
                    "triggered_memories": [
                        "Beat 1's rainy steps three weeks ago, when he could never have imagined holding an unshielded woman this gently without wanting to rule a single thought in her head."
                    ],
                    "emotions": {
                        "surface_emotion": "Unhurried, restrained devotion",
                        "hidden_underlying_emotion": "Deep, grounded peace knowing she chose him with every ugly page of 1864 open on the table",
                    },
                    "needs": [
                        "Meet her closeness with total unhurried tenderness and presence through the night"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete sovereign ease flowering warmly once she watches Damian pass the hardest test without asking for praise.",
                    "whole_life_pressure": "Bramwell Archive is closed tomorrow for Thanksgiving, giving them at least one clean dawn before Baltimore calls.",
                    "sensory_perceptions": {
                        "sight": "Hearthlight gleaming across Damian's dark eyes, unguarded and steady, and the signed Alderbrook pact resting quietly beside Henrik's closed lockbox.",
                        "hearing": "The low sigh of cedar flames and the slow, careful hush of his breath grazing her collarbone.",
                        "touch_and_kinesthetics": "His warm palms sliding unhurriedly up the small of her back, his lips lingering gently from her mouth along the curve of her jaw and throat, and her own fingers curling softly into his collar.",
                        "smell": "Woodsmoke, bourbon, winter wool, and warm skin.",
                        "taste": "Smooth bourbon warmth and quiet lips.",
                    },
                    "triggered_memories": [
                        "Watching him drop his eyes away from Julian Brooks's espresso cup in Goochland five hours ago."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, clear-eyed candor",
                        "hidden_underlying_emotion": "Unhurried adult longing choosing closeness completely unarmored beside the fire",
                    },
                    "needs": ["Speak her healed trust plainly and draw him close in amber firelight"],
                    "intentions": "Name what Goochland proved cleanly, take his face gently between her warm hands, and let the night unfold slowly before cutting cleanly to black.",
                    "internal_monologue": "He did not ask for absolution, did not dodge Nathaniel Hargrave's name, and did not bend a single mind when Brooks sat wide open across a cup of coffee. Enough eighteen sixty-four ghosts for one night. Come here, Damian.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "White-oak logs burn low in the stone hearth. CLARA sets her untouched bourbon glass beside the signed Alderbrook pact, stepping cleanly within arm's reach of Damian with warm, clear eyes.\n\n"
                "CLARA\n"
                "Eighteen sixty-four does not vanish overnight, Damian, and Nathaniel Hargrave still deserves an honest settlement before December seventh. Still, I stood by that inn doorway in Goochland watching you look across an espresso cup at an unshielded chemist holding our ruin in his hands. Four seconds would have solved everything. You dropped your eyes to the table and beat Paul Hendricks on straight human craft instead. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_hearth_threshold_covenant",
                    75,
                    {
                        "activation_status": "active",
                        "intensity_level": "healed_through_uncompelled_goochland_proof",
                    },
                    "Damian's uncompelled Goochland restraint heals Beat 70's breach cleanly, deepening trg_hearth_threshold_covenant",
                    trigger_id="trg_hearth_threshold_covenant",
                )
                + "\n\n"
                "She lifts both warm palms slowly to frame his jaw, her thumb brushing gently along his cheek before her mouth meets his in an unhurried, lingering kiss. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    75,
                    {
                        "location": "halvorsen_manor_library",
                        "emotional": "stern_clear_eyed_reckoning -> luminous_reconciled_intimacy",
                    },
                    "Clara reconciles cleanly on equal adult footing and initiates unhurried, consensual gothic intimacy beside the hearth",
                )
                + "\n\n"
                "CLARA\n"
                "(murmuring softly against his lips as his hands settle warm and steady at her waist)\n"
                "That was the only apology I needed, Damian. Not clever words, not polished charm, just watching you leave the shortcuts behind when nobody in Bramwell County could have stopped you. You stood in that Goochland booth with every old instinct wide awake and chose to beat Paul Hendricks clean instead. Come closer.\n\n"
                "Amber firelight glides across dark wool slipping softly off her shoulder. Damian's mouth moves slowly from her lips along the warm line of her jaw down to the curve of her neck and collarbone, every caress patient and held in tender restraint while her breath warms his throat and her fingers curl gently into the dark hair at his nape. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    75,
                    {
                        "location": "halvorsen_manor_library",
                        "emotional": "settled_stewardship_and_purpose -> deeply_anchored_chosen_intimacy",
                    },
                    "Damian meets Clara's unshielded closeness with unhurried restraint and complete emotional presence after confessing 1864",
                )
                + "\n\n"
                "CLARA\n"
                "(warm, quiet hush against his ear as he draws her slowly down onto the firelit velvet sofa)\n"
                "Stay right here tonight. Slow. Let your hands stay right where they are along my ribs and throat. Tomorrow belongs to Thanksgiving frost, Baltimore's registrar, and whatever chemistry Julian Brooks pulls out of that silver box. Tonight belongs to warm skin, steady breath, and two stubborn people who finally have zero hidden corners left between them.\n\n"
                "Her lips find his again, unhurried and warm, hearthlight softening the curve of her shoulder and throat as his palm curves gently along her cheek and holds her close.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "After healing Beat 70's breach through uncompelled Goochland restraint, Clara and Damian met in unhurried, consensual firelit intimacy before a crisp HBO fade-to-black.",
            "prompt": "Fast-forward nine hours and twenty-five minutes across the fade-to-black to 7:45 AM Thanksgiving Thursday dawn inside Halvorsen Manor's sunlit kitchen where Henrik sharpens a white-oak chisel with his good hand and unshielded Clara pours hot coffee before Acting Sheriff Cole Harlan rings with Eleanor Marsh's surprise 1:00 PM courthouse summons.",
        },
    }

    return [
        (move_73, beat_73),
        (move_74, beat_74),
        (move_75, beat_75),
        (move_76, beat_76),
    ]


def _build_chunk_7_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 77-80 (Thanksgiving Dawn Reckoning, The Blind Assay, Registrar's Real Ledger, Season 2 Act I Cliffhanger)."""

    # =========================================================================
    # BEAT 77: Coffee Before the Storm (Thursday, Nov 26, 2026 | 7:45 AM)
    # =========================================================================
    move_77 = (
        "Nine hours and twenty-five minutes across the fade-to-black to seven-forty-five "
        "Thanksgiving Thursday morning inside Halvorsen Manor's sunlit kitchen, I pour two "
        "steaming stoneware mugs of dark roast coffee beside unshielded Clara in her soft "
        "dark knit sweater while Henrik sits at the oak island whetting a white-oak chisel "
        "with his good right hand and flexing his stiff scarred shoulder against the window "
        "frost. Setting a third mug gently beside Henrik's whetstone without a single trace "
        "of yesterday's tension, I nod calmly when Acting Sheriff Cole Harlan's name lights "
        "up Clara's phone on the counter."
    )
    beat_77 = {
        "turn_metadata": {
            "beat_id": 77,
            "scene_title": "Coffee Before the Storm",
            "location_id": "loc_halvorsen_manor_kitchen",
            "in_world_timestamp": "2026-11-26T07:45:00Z",
            "in_world_day_label": "Thursday, Nov 26, 2026 | 7:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 25 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances monotonically +9h 25m across Beat 76's fade-to-black from Wednesday 2026-11-25T22:20:00Z to Thursday 2026-11-26T07:45:00Z (Thanksgiving morning); relocates to Halvorsen Manor's sunlit kitchen.",
            "why_cut_here": "Delivers the crisp HBO dawn reckoning straight out of Beat 76's fade-to-black: grounds Clara and Damian in warm, unshielded morning ease, settles Henrik's Monday omission cleanly with quiet fraternal honesty, and snaps the Thanksgiving quiet straight back into institutional thriller stakes via Acting Sheriff Harlan's call announcing Julian Brooks's 3:15 AM blind XRF completion and Eleanor Marsh's emergency 1:00 PM pre-audit conference.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian, Clara, and Henrik want one honest Thanksgiving morning closing the last fraternal seam over 1864; Acting Sheriff Harlan wants them at Bramwell Courthouse by 1:00 PM because Eleanor Marsh just summoned Magistrate Fletcher and Julian Brooks for an emergency holiday pre-audit hearing.",
                    "what_if_they_fail": "If Eleanor Marsh catches Brooks's report before Galloway enters Hendricks's bribery cylinder into court, she could still suspend Clara's Vault One custody today.",
                    "why_now": "7:45 AM Thanksgiving Thursday: five hours and fifteen minutes before Marsh's emergency 1:00 PM courthouse conference.",
                },
                "value_charge_flip": "morning_peace: warm_reconciled_breakfast -> holiday_courthouse_summons",
                "active_opposition_and_clock": "Eleanor Marsh calling an emergency 1:00 PM Thanksgiving courthouse conference (5h 15m away); 11 days until Dec 7; Isabel's 24-hour Goochland print embargo expires tonight at 8:00 PM.",
                "someone_behaves_badly": "None; Henrik delivers dry, unsparing self-accountability for trimming December 1864 on Monday night while reminding Damian plainly that Eleanor Marsh does not schedule holiday hearings unless she thinks she holds a winning hand.",
            },
            "core_problem": "Eleanor Marsh is convening Magistrate Fletcher on Thanksgiving Day at 1:00 PM because she still assumes Julian Brooks's overnight XRF report will flag Vault One—having no idea Brooks signed a clean blind-assay protocol and sealed Paul Hendricks's bribe into state custody.",
            "pressure_and_dilemma": "Walking into Fletcher's courtroom at 1:00 PM puts Paul Hendricks's betrayal straight into Eleanor Marsh's lap in public—forcing them to discover whether Marsh herself is corrupt or far more formidable than anyone guessed.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara moves through Thanksgiving dawn completely unshielded by free choice, brass locket resting peacefully downtown in Vault Two.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Fully restored and reinforced by Henrik's direct morning candor over Monday night's omission.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Zero coerced minds anywhere in Virginia; Vault One's authentic 1864 Charter faces live XRF verification at 1:00 PM.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Alderbrook's winter cultivar remains east of the James River while Isabel drives west to sit in the back press row at 1:00 PM.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero Halvorsen compulsion window stands 100% spotless heading into Marsh's emergency 1:00 PM conference.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Marsh intends to argue immediate Vault One suspension under her estoppel order at 1:00 PM before realizing Hendricks sabotaged her lab chain.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Julian Brooks honored the signed split-custody blind assay protocol completely overnight at 3:15 AM under Acting Sheriff Harlan's watch.",
                },
            ],
            "who_knows_what": {
                "npc_henrik": {
                    "knows": [
                        "Damian and Clara settled Beat 70 cleanly without compulsion in Goochland and woke on solid ground this morning",
                        "His own Monday hesitation to name Nathaniel Hargrave nearly damaged Clara's trust and he owes her a plain, unvarnished apology",
                        "Eleanor Marsh just called an emergency 1:00 PM Thanksgiving pre-audit hearing at Bramwell Courthouse",
                    ],
                    "falsely_believes": [
                        "Eleanor Marsh will simply fold and return north to Baltimore once Brooks clears Vault One at 1:00 PM"
                    ],
                    "hides": [
                        "Quiet fraternal relief watching Damian pour coffee easily beside an unshielded woman who loves him with her eyes wide open"
                    ],
                    "must_not_know": [
                        "That Brooks's authentic XRF spectrum also detected an unregistered 1865 iron-gall binding stitch inside Baltimore's own Registry jacket"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Last night beside the fire felt entirely earned after watching Damian beat Paul Hendricks without a single supernatural shortcut",
                        "Acting Sheriff Harlan confirmed Brooks finished the blind XRF assay at 3:15 AM and Eleanor Marsh requested Magistrate Fletcher for a 1:00 PM holiday hearing",
                    ],
                    "falsely_believes": [
                        "Today's 1:00 PM hearing will expose Marsh herself as complicit or force her to retreat to Baltimore"
                    ],
                    "hides": [
                        "Warm, grounded contentment carrying directly into crisp courtroom focus"
                    ],
                    "must_not_know": [
                        "That unknown arsonists are already watching Alderbrook Hall's eastern propagation house sixty miles east"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "Julian Brooks stayed locked inside the Courthouse annex lab until 3:15 AM under strict dual chain of custody with Martin Galloway and produced a sealed authentic XRF printout",
                        "Eleanor Marsh petitioned Magistrate Fletcher at 7:00 AM for an emergency 1:00 PM Thanksgiving pre-audit conference",
                    ],
                    "falsely_believes": [
                        "Today's clean lab printout will wrap up Baltimore's interference before turkey dinner"
                    ],
                    "hides": [
                        "Mild holiday grumpiness over missing half of his sister's Thanksgiving roast to guard a granite courtroom"
                    ],
                    "must_not_know": [
                        "Supernatural history behind the 1864 seals"
                    ],
                },
            },
            "cause_and_effect": "Beat 76 (Clara and Damian reconciled cleanly beside the hearth before fading to black) -> Because Henrik settles his Monday omission honestly over Thanksgiving dawn coffee right as Acting Sheriff Harlan calls announcing Brooks's 3:15 AM blind XRF completion and Marsh's emergency 1:00 PM holiday hearing -> All three head straight downtown to see what real chemistry does to Eleanor Marsh's estoppel order.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Make an awkward joke about last night or launch into a sentimental speech.",
                    "original_chosen_reaction": "Keep his whetstone moving smoothly down a white-oak chisel with his good right hand, own his Monday silence toward Clara in two spare nineteenth-century sentences without self-pity, and pivot straight to reading Eleanor Marsh's Thanksgiving timing like an old strategist.",
                    "new_light_reframe": "Honors Henrik's dignity, physical scar, and earned craft.",
                    "voice_fingerprint_check": "Spare, resonant nineteenth-century steadiness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unfamiliar, deeply grounded morning ease pouring hot coffee beside an unshielded woman with zero secrets left between them and his brother.",
                    "whole_life_pressure": "Five hours until Eleanor Marsh faces Magistrate Fletcher on Thanksgiving Day, and Isabel's 24-hour print embargo expires at eight tonight.",
                    "sensory_perceptions": {
                        "sight": "Bright pale Thanksgiving sunlight pouring across oak floorboards, Clara's dark knit sweater warm against the window light, and silver whetstone oil glistening on Henrik's chisel.",
                        "hearing": "The smooth rhythmic rasp of steel on oilstone, coffee pouring dark into stoneware, and Acting Sheriff Harlan's crisp drawl on speakerphone.",
                        "touch_and_kinesthetics": "Warm stoneware handle against his fingers and the brief, easy brush of Clara's hip beside his elbow at the counter.",
                        "smell": "Fresh dark roast coffee, honed oak oil, cedar hearth ash, and crisp winter frost.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": [
                        "Beat 62's Saturday dawn porch coffee three weeks ago—realizing ordinary mornings like this are the real sanctuary worth guarding."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, amused warmth",
                        "hidden_underlying_emotion": "Sharp strategic readiness curious to see how Eleanor Marsh reacts when she realizes Paul Hendricks betrayed her",
                    },
                    "needs": [
                        "Stand steady beside Clara and Henrik at 1:00 PM and let Julian Brooks's authentic blind XRF assay speak for itself"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Luminous morning ease blending seamlessly into crisp county-custodian poise as Harlan's phone call rings in.",
                    "whole_life_pressure": "She promised Clerk Walter Hollis he would be back at his wife's Thanksgiving table by three o'clock.",
                    "sensory_perceptions": {
                        "sight": "Frost ferns on the kitchen glass, Damian's easy hand resting lightly near her mug, and Henrik's quiet nod of apology across the oak island.",
                        "hearing": "Acting Sheriff Harlan announcing Brooks's 3:15 AM dual-custody printout and Marsh's 1:00 PM summons.",
                        "touch_and_kinesthetics": "Warm wool sleeves rolled lightly to her wrists and hot ceramic warming both palms.",
                        "smell": "Fresh coffee, toasted sourdough, and honing oil.",
                        "taste": "Warm dark roast.",
                    },
                    "triggered_memories": [
                        "Last night's quiet firelight before dawn—clear-eyed, chosen, and completely unhurried."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, crisp composure",
                        "hidden_underlying_emotion": "Quiet gratitude for both brothers settling cleanly into honest alignment right before Marsh's strike",
                    },
                    "needs": ["Accept Henrik's apology gracefully, confirm Isabel and Galloway will be in the room at 1:00 PM, and prepare Vault One's original log"],
                    "intentions": "Thank Harlan cleanly, reassure Henrik without awkwardness, and lay out their exact calm posture for 1:00 PM.",
                    "internal_monologue": "Look at us: honest coffee, zero hidden receipts, and Henrik owning Monday night in two clean sentences. Now let Eleanor Marsh call her holiday hearing at one o'clock. She has no idea what Julian Brooks actually printed at three-fifteen.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, settled fraternal peace replacing 162 years of protective secrecy now that the last December 1864 truth sits openly on the table.",
                    "whole_life_pressure": "Cold Thanksgiving frost making his scarred left shoulder stiffen every time he shifts his elbow on the island.",
                    "sensory_perceptions": {
                        "sight": "Damian setting a hot mug neatly beside his oilstone and Clara looking completely at ease across the kitchen counter.",
                        "hearing": "Harlan's voice over the phone speaker and frost cracking off the porch eaves.",
                        "touch_and_kinesthetics": "Smooth steel chisel edge sharpening cleanly beneath his right thumb.",
                        "smell": "Dark coffee, cedar shavings, and cold glass.",
                        "taste": "Clean morning roast.",
                    },
                    "triggered_memories": [
                        "Standing beside the open cedar lockbox Monday evening thinking silence could protect his brother."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, warm steadiness",
                        "hidden_underlying_emotion": "Quiet pride seeing Damian finally win a fight sixty miles east without touching a single mind",
                    },
                    "needs": ["Apologize plainly to Clara for Monday's omission and stand beside both of them inside Bramwell Courthouse at 1:00 PM"],
                    "intentions": "Speak his brief honest apology cleanly, sip his coffee, and note dryly why Eleanor Marsh chose Thanksgiving afternoon.",
                    "internal_monologue": "Damian kept his hands clean in Goochland and Clara woke up glowing without a locket on her neck. Apologize cleanly for Monday night, Henrik, and put on your good coat; Baltimore wants a holiday fight at one o'clock.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR KITCHEN - MORNING\n\n"
                "Bright Thanksgiving sunlight slants through frosted panes. CLARA, unshielded in a soft dark knit sweater, sets steaming sourdough beside Damian's coffee mug while HENRIK whets a white-oak chisel smoothly with his good right hand, favoring his stiff scarred shoulder.\n\n"
                "HENRIK\n"
                "Thank you for the coffee, Damian. And Clara, before the day gets noisy: Monday night I trimmed Nathaniel Hargrave off that December receipt because old protective habits die hard after a hundred and sixty years. It was unfair to both of you, and I will not keep another ledger drawer shut in this house again. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {
                        "location": "halvorsen_manor_kitchen",
                        "emotional": "serene_fraternal_trust -> humbled_transparent_kinship",
                    },
                    "Henrik explicitly settles his Monday omission with Clara over Thanksgiving coffee, reinforcing full 1864 candor",
                )
                + "\n\n"
                "CLARA\n"
                "(warm, easy smile resting lightly against Damian's elbow)\n"
                "Accepted cleanly, Henrik. Though if you keep whetting that chisel at seven-forty-five on Thanksgiving morning, Bramwell's waterworks board is going to think we are rebuilding the whole west wing by hand.\n\n"
                "Clara's phone buzzes sharp across the oak island: 'ACTING SHERIFF COLE HARLAN'. She taps speaker.\n\n"
                "ACTING SHERIFF HARLAN (V.O.)\n"
                "Happy Thanksgiving, folks, and sorry to interrupt breakfast. Julian Brooks stayed locked inside our Courthouse annex lab until three-fifteen AM with Martin Galloway witnessing every swab under dual custody. His blind XRF printout is stamped and sealed. Only hitch: Eleanor Marsh petitioned Magistrate Fletcher at seven sharp for an emergency one o'clock holiday pre-audit conference in Hearing Room One. "
                + sc(
                    "W",
                    "object",
                    "obj_brooks_blind_assay_protocol",
                    50,
                    {
                        "spatial_location": "bramwell_courthouse_annex_lab",
                        "physical_condition": "completed_315am_dual_custody_blind_xrf_printout_sealed",
                    },
                    "Julian Brooks completes the dual-custody blind XRF wax and parchment assay cleanly at 3:15 AM",
                )
                + "\n\n"
                "CLARA\n"
                "One o'clock on Thanksgiving Day? She still thinks Paul Hendricks's rigged wax cylinder went into the spectrometer overnight, Cole. Tell Walter Hollis he will make his wife's three o'clock roast with an hour to spare, and confirm Isabel is driving in from Goochland for the back row.\n\n"
                "ACTING SHERIFF HARLAN (V.O.)\n"
                "Isabel already grabbed coffee at the diner two blocks over, and Martin is holding Hendricks's sealed brass cylinder in his state evidence bag. See you three at twelve-fifty sharp.\n\n"
                "Clara hangs up cleanly, meeting Damian's dry gaze with luminous morning calm.\n\n"
                "HENRIK\n"
                "A registrar from Baltimore does not haul a Virginia magistrate out on Thanksgiving afternoon unless she believes she is locking Vault One shut before dinner. Let us go watch what honest chemistry does to Eleanor Marsh's timetable."
            )
        },
        "player_handoff": {
            "active_dilemma": "Over warm Thanksgiving morning coffee, Henrik settled his Monday silence cleanly just before Acting Sheriff Harlan called: Brooks finished the untainted 3:15 AM blind XRF assay, and Eleanor Marsh summoned an emergency 1:00 PM holiday conference expecting Vault One to fail chemistry.",
            "prompt": "Fast-forward five hours and twenty minutes to 1:05 PM inside Bramwell Courthouse Hearing Room before Magistrate Fletcher as Eleanor Marsh moves to suspend Clara's Vault One custody under trg_fourth_seal_estoppel_injunction—only for clear-minded, uncompelled Julian Brooks to step forward with his authentic XRF printout and Paul Hendricks's sealed bribe.",
        },
    }

    # =========================================================================
    # BEAT 78: The Blind Assay (Thursday, Nov 26, 2026 | 1:05 PM)
    # =========================================================================
    move_78 = (
        "Five hours and twenty minutes later at one-oh-five Thanksgiving afternoon inside "
        "Bramwell Courthouse Hearing Room, I sit quietly beside Henrik behind the oak "
        "spectator rail with Isabel watching from the back press bench while Clara stands "
        "composed at the custodian table flanked by Clerk Walter Hollis, Acting Sheriff Cole "
        "Harlan, and Martin Galloway. Keeping my hands open and zero compulsion anywhere in "
        "the room as Eleanor Marsh invokes her Fourth-Seal Estoppel Order before Magistrate "
        "Fletcher to demand immediate custody of Vault One, I watch clear-minded Julian Brooks "
        "step straight up to the mahogany bench holding his authentic overnight XRF printout "
        "and Paul Hendricks's sealed brass cylinder."
    )
    beat_78 = {
        "turn_metadata": {
            "beat_id": 78,
            "scene_title": "The Blind Assay",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2026-11-26T13:05:00Z",
            "in_world_day_label": "Thursday, Nov 26, 2026 | 1:05 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 20 minutes",
            "calendar_check": "Advances monotonically +5h 20m from Thursday 2026-11-26T07:45:00Z to 2026-11-26T13:05:00Z; relocates cleanly to Bramwell Courthouse Hearing Room.",
            "why_cut_here": "Act I institutional climax! Fires both newly planted Season 2 triggers cleanly (trg_fourth_seal_estoppel_injunction meets trg_alderbrook_winter_bloom_leverage's blind XRF protocol): completely uncompelled Julian Brooks authenticates Vault One's 1864 Sanctuary Charter 100%, exposes Baltimore Deputy Registrar Paul Hendricks's $15,000 rigged wax swap in front of Magistrate Fletcher, AND drops a genuine scientific bombshell—authentic wax spectroscopy proves an UNREGISTERED 1865 addendum stitch sits inside Baltimore's own Registry jacket! Eleanor Marsh does NOT panic or collapse like a cartoon villain: she freezes one icy heartbeat, orders Hendricks suspended immediately, concedes Vault One today with chilling dignity, and requests five private minutes on the Archive steps at dusk!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh wants immediate bench authority to place Vault One in interstate receivership before December 7; Clara, Galloway, and clear-minded Brooks want Magistrate Fletcher to enter the authentic XRF chemistry clearing Vault One and exposing Deputy Registrar Paul Hendricks's sabotage.",
                    "what_if_they_fail": "If Brooks wavers under Marsh's icy authority, Clara loses Vault One custody on Thanksgiving Day.",
                    "why_now": "1:05 PM Thanksgiving emergency bench conference; Isabel sits ten feet behind the bar with her 8:00 PM print embargo ticking.",
                },
                "value_charge_flip": "marsh_seizure_petition: confident_interstate_takeover -> shattered_by_clean_chemistry_and_internal_betrayal",
                "active_opposition_and_clock": "Eleanor Marsh instantly pivoting from shock to steel after learning her own Baltimore deputy took a bribe; December 7 statutory hearing still live (11 days away).",
                "someone_behaves_badly": "Eleanor Marsh cuts straight through Fletcher's polite holiday adjournment to pin Damian and Clara with an ice-cold glance, announcing on the record that suspending her corrupt deputy does NOT erase Nathaniel Hargrave's December 19, 1864 Fourth Seal.",
            },
            "core_problem": "Exposing Paul Hendricks's rigged wax swap destroys Marsh's summary seizure petition completely—yet proves Eleanor Marsh herself is incorruptible, fiercely intelligent, and now hunting whoever inside Richmond bribed her own Baltimore office!",
            "pressure_and_dilemma": "Vault One stands vindicated cleanly without a single mind compelled, yet Brooks's authentic chemistry revealed an unregistered 1865 stitch inside Baltimore's Registry jacket AND Marsh just demanded a private 4:50 PM dusk conversation on the Archive steps.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Zero vervain shields needed or tested; every human in the courtroom acts with 100% clear, sovereign judgment.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised; Clara watches Brooks stand upright on pure integrity.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Vault One's 1864 Sanctuary Charter is scientifically authenticated 100% unaltered before Magistrate Fletcher.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Galloway links Hendricks's $15,000 Goochland steward bribe straight to the wider unseen Richmond banking patron behind Catherine Caldwell.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero Halvorsen compulsion window stands 100% honored; Marsh keeps the December 7 formal interstate hearing on docket while purging Hendricks.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "SCOPE EXCEPTION FIRED: Because Brooks proves zero concealment or tampering in Vault One, Magistrate Fletcher denies Marsh's summary Vault One seizure while keeping the Dec 7 estoppel docket intact.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "PAYOFF: Brooks's untainted split-custody blind XRF printout enters the public bench record cleanly, vindicating Vault One and exposing Hendricks's cylinder.",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Vault One's 1864 Sanctuary Charter is 100% chemically authentic and unaltered",
                        "Her own Baltimore Deputy Registrar Paul Hendricks secretly wired $15,000 to Alderbrook's steward to pass Julian Brooks a rigged modern pine-resin wax cylinder",
                        "Authentic red-wax XRF comparison also flagged an unregistered 1865 iron-gall binding stitch inside Baltimore's own Registry jacket—something she never knew existed",
                    ],
                    "falsely_believes": [
                        "Dr. Vivienne Hargrave is safely holding the Tidewater Fourth Seal Counterpart intact at Alderbrook Hall awaiting her formal December 7 subpoena"
                    ],
                    "hides": [
                        "Ice-cold fury at Paul Hendricks's corruption colliding with sharp realization that an outside Richmond banking tier is trying to weaponize her Registry"
                    ],
                    "must_not_know": [
                        "That Evelyn Reid's 1865 sunset addendum is hidden inside Vivienne Hargrave's mahogany box lining"
                    ],
                },
                "npc_julian_brooks": {
                    "knows": [
                        "His authentic overnight blind XRF report cleared Clara's Vault One Charter completely, exposed Paul Hendricks's tampered brass cylinder, and caught an authentic 1865 secondary ink-and-wax trace stitched into Baltimore's master copy",
                        "Eleanor Marsh spared his career on the spot because he brought the clean chemistry straight to the bench instead of burying it",
                    ],
                    "falsely_believes": [
                        "His part in the Virginia mystery is safely finished once he flies back to Baltimore"
                    ],
                    "hides": [
                        "Enormous quiet relief standing tall as an honest conservation scientist again"
                    ],
                    "must_not_know": [
                        "Any supernatural history behind the Halvorsen brothers"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Magistrate Fletcher just rejected Marsh's summary Vault One seizure cleanly, keeping her municipal keys intact",
                        "Brooks's authentic XRF spectrum detected an unregistered 1865 secondary ink-and-wax trace on Baltimore's Fourth Seal jacket",
                        "Eleanor Marsh just fired Paul Hendricks without blinking and requested five private minutes on the Founders' Archive steps at 4:50 PM",
                    ],
                    "falsely_believes": [
                        "The 1865 trace might simply be a minor Baltimore clerk annotation rather than a sunset clause written by Evelyn Reid"
                    ],
                    "hides": [
                        "Wary respect watching Eleanor Marsh turn a catastrophic courtroom ambush into cold appellate command in ten seconds flat"
                    ],
                    "must_not_know": [
                        "That Alderbrook Hall's eastern propagation house is about to be torched this evening"
                    ],
                },
            },
            "cause_and_effect": "Beat 77 (Marsh summoned an emergency 1:00 PM Thanksgiving conference expecting Vault One to fail chemistry) -> Because clear-minded Julian Brooks lays his authentic blind XRF printout and Paul Hendricks's rigged brass cylinder straight onto Magistrate Fletcher's bench -> Fletcher denies Marsh's summary seizure, Marsh instantly suspends Hendricks without losing a shred of poise, Brooks reveals an unregistered 1865 trace stitched into Baltimore's jacket, and Marsh requests a private 4:50 PM dusk meeting on the Archive steps.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Scream at Brooks in court, accuse everyone of conspiracy, and storm out humiliated.",
                    "original_chosen_reaction": "Absorb Paul Hendricks's betrayal in three seconds of glacial stillness, place Hendricks under immediate administrative suspension straight onto Fletcher's record, commend Brooks coldly for choosing clean science over career bribery, and withdraw her summary seizure motion while locking eyes with Clara and Damian for a private 4:50 PM reckoning on the Archive steps.",
                    "new_light_reframe": "Elevates Eleanor Marsh into an extraordinary HBO institutional titan—incorruptible, razor-smart, and ten times more compelling than a dirty villain.",
                    "voice_fingerprint_check": "Crisp, unflinching Baltimore appellate authority.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Genuine admiration watching an uncompelled forensic chemist reclaim his own spine in front of a federal-caliber Baltimore registrar.",
                    "whole_life_pressure": "That 'unregistered 1865 ink-and-wax trace' Brooks just mentioned on Baltimore's Fourth Seal jacket made Henrik's knuckles go very still beside him.",
                    "sensory_perceptions": {
                        "sight": "Brooks's crisp XRF spectral graph spread flat beneath Magistrate Fletcher's reading lamp, Marsh's silver composure turning razor-cold at Paul Hendricks's name, and Isabel scribbling fast in the rear press row.",
                        "hearing": "Fletcher's wooden gavel tapping once cleanly and Marsh's clipped Baltimore dictation suspending her own deputy on the court record.",
                        "touch_and_kinesthetics": "Warm oak spectator rail solid under his loose hands.",
                        "smell": "Polished courtroom oak, wool coats, and faint November rain mist outside.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "December 1864 when Henrik sealed the fourth parchment—neither brother ever heard of an 1865 addendum!"
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, attentive calm",
                        "hidden_underlying_emotion": "Sharp intrigue over both Eleanor Marsh's incorruptibility and that mysterious 1865 stitch",
                    },
                    "needs": [
                        "Hear what Eleanor Marsh actually came to Bramwell Crossing for at 4:50 PM on the Archive steps"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty years of institutional integrity burning clean and cold at discovering her own Baltimore deputy took a bribe to poison her Virginia audit.",
                    "whole_life_pressure": "She needs to phone Baltimore's Registry Inspector before four o'clock to freeze Paul Hendricks's office and bank servers.",
                    "sensory_perceptions": {
                        "sight": "Galloway's state evidence pouch holding the sealed brass cylinder beside Brooks's spotless blind XRF graph and Magistrate Fletcher's raised silver eyebrows.",
                        "hearing": "Julian Brooks reading out the exact $15,000 Goochland wire from Paul Hendricks without a single stutter.",
                        "touch_and_kinesthetics": "Cold leather portfolio snapped cleanly shut between her gloved palms.",
                        "smell": "Old courtroom varnish and crisp paper.",
                        "taste": "Bitter iron.",
                    },
                    "triggered_memories": [
                        "Approving Paul Hendricks's promotion to Deputy Registrar three years ago—never again."
                    ],
                    "emotions": {
                        "surface_emotion": "Glacial appellate command",
                        "hidden_underlying_emotion": "White-hot fury at Hendricks's treason mixed with keen reappraisal of Damian Halvorsen and Clara Reid",
                    },
                    "needs": ["Withdraw the tainted summary motion cleanly, suspend Hendricks on record, preserve the December 7 docket, and speak frankly with Clara and Damian at 4:50 PM"],
                    "intentions": "Accept Fletcher's ruling cleanly, put Hendricks's suspension on court record, and set the 4:50 PM Archive steps meeting.",
                    "internal_monologue": "Paul Hendricks wired fifteen thousand dollars behind my back to rig my own forensic chain, and Damian Halvorsen beat him without forcing a single mind. Fine. Suspend Hendricks immediately, keep December seventh locked, and talk to these three without clerks listening at four-fifty.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Steadfast relief speaking clean, verifiable chemistry under oath without a single shortcut left in his aluminum case.",
                    "whole_life_pressure": "Standing three feet from his boss while exposing her deputy registrar takes every ounce of backbone he owns.",
                    "sensory_perceptions": {
                        "sight": "Eleanor Marsh listening without interrupting once as his authentic XRF peaks clear Vault One 100 percent.",
                        "hearing": "Magistrate Fletcher thanking him dryly for saving Bramwell's Thanksgiving afternoon.",
                        "touch_and_kinesthetics": "Crisp laminated spectroscopy charts steady between his fingers.",
                        "smell": "Laser-printer paper and clean courtroom oak.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Signing Clara's blind protocol yesterday afternoon in Goochland and finally feeling like a real scientist again."],
                    "emotions": {
                        "surface_emotion": "Clear, steady scholarly authority",
                        "hidden_underlying_emotion": "Profound relief realizing Marsh respects his candor rather than scapegoating him",
                    },
                    "needs": ["Enter the authentic XRF findings completely, including the curious 1865 Baltimore binding trace, and hand his formal copy to Fletcher"],
                    "intentions": "Deliver the full authentic XRF testimony cleanly and note the unregistered 1865 secondary wax-and-ink stitch on Baltimore's master copy.",
                    "internal_monologue": "Vault One is pure eighteen sixty-four iron-gall and authentic wax. Hendricks's cylinder is modern pine resin. And that faint eighteen sixty-five secondary stitch inside Baltimore's jacket is real too—put it all on the record cleanly.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, fierce pride watching honest science and zero compulsion defeat an interstate seizure on Thanksgiving Day.",
                    "whole_life_pressure": "Wait—an unregistered 1865 trace on Baltimore's jacket means there is still ONE more nineteenth-century piece nobody in Bramwell Crossing has read yet!",
                    "sensory_perceptions": {
                        "sight": "Magistrate Fletcher sliding her Vault One custodial confirmation smoothly across the oak table and Marsh nodding once with razor-sharp dignity.",
                        "hearing": "Brooks's precise mention of an 'eighteen sixty-five secondary iron-gall stitch' catching Henrik's breath faintly behind the bar.",
                        "touch_and_kinesthetics": "Cool brass Vault One key ring resting securely inside her coat pocket.",
                        "smell": "Old courtroom cedar and winter rain.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing at this exact custodian table three weeks ago under Catherine Caldwell's ambush—how far they have come."],
                    "emotions": {
                        "surface_emotion": "Composed civic triumph",
                        "hidden_underlying_emotion": "Sharp archival curiosity firing straight toward Brooks's 1865 clue and Marsh's 4:50 PM request",
                    },
                    "needs": ["Accept Fletcher's order cleanly, protect Isabel's embargo, and meet Eleanor Marsh on the Archive steps at 4:50 PM"],
                    "intentions": "Confirm Vault One stays locked under local custody and agree crisply to Marsh's 4:50 PM steps meeting.",
                    "internal_monologue": "Vault One cleared one hundred percent, Paul Hendricks suspended on record, and Eleanor Marsh did not even blink. She is not corrupt—she is hunting whoever bought her deputy. Four-fifty on my steps, Registrar. Let us hear the truth.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - EARLY AFTERNOON\n\n"
                "Quiet Thanksgiving light washes the empty spectator rows behind ISABEL's press bench. JULIAN BROOKS lays two crisp XRF spectral charts beside Paul Hendricks's sealed brass cylinder directly under MAGISTRATE FLETCHER's brass lamp as ELEANOR MARSH listens in glacial stillness.\n\n"
                "JULIAN BROOKS\n"
                "Your Honor, under split-custody blind assay witnessed by Investigator Galloway and Acting Sheriff Harlan at three-fifteen AM, Bramwell Crossing's Vault One Sanctuary Charter is one hundred percent authentic eighteen sixty-four iron-gall ink and rag parchment, completely unaltered. This sealed brass cylinder contains modern pine-resin wax handed to me off-book at Goochland Ferry on private orders from Baltimore Deputy Registrar Paul Hendricks for fifteen thousand dollars, without Registrar Marsh's knowledge. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_alderbrook_winter_bloom_leverage",
                    75,
                    {
                        "activation_status": "active",
                        "intensity_level": "blind_xrf_authenticated_vault_one_and_exposed_hendricks",
                    },
                    "Julian Brooks's uncompelled blind XRF report enters the Virginia court record cleanly, clearing Vault One and exposing Deputy Registrar Paul Hendricks",
                    trigger_id="trg_alderbrook_winter_bloom_leverage",
                )
                + "\n\n"
                "Brooks pauses one crisp scholarly beat, tapping a faint secondary wavelength spike on chart two.\n\n"
                "JULIAN BROOKS\n"
                "One unexpected authentic finding, Registrar: the genuine crimson wax on Baltimore's December nineteenth master jacket carries a micro-trace of secondary iron-gall ink dated eighteen sixty-five along an uncatalogued inner binding stitch. Nothing altered in Bramwell, yet something was sewn into the northern counterpart a year later.\n\n"
                "ELEANOR MARSH absorbs Paul Hendricks's betrayal without raising her voice half a decibel, lifting her chin cleanly toward the bench. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_eleanor_marsh",
                    75,
                    {
                        "location": "courthouse_hearing_room",
                        "emotional": "immaculate_institutional_poise -> ice_cold_incorruptible_resolve",
                        "knowledge_gained": "deputy_paul_hendricks_bribed_alderbrook_steward_and_1865_stitch_exists",
                    },
                    "Eleanor Marsh suspends corrupt Deputy Registrar Paul Hendricks immediately on the record and withdraws her tainted summary seizure motion",
                )
                + "\n\n"
                "ELEANOR MARSH\n"
                "Thank you for choosing honest chemistry over career bribery, Mr. Brooks; your Baltimore lab credentials remain intact. Your Honor, I am entering Deputy Registrar Paul Hendricks's immediate administrative suspension onto the interstate record and referring his Goochland wire to federal prosecutors. The Chesapeake Registry withdraws today's summary Vault One seizure motion. Miss Reid retains lawful county keys. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_fourth_seal_estoppel_injunction",
                    50,
                    {
                        "activation_status": "active",
                        "intensity_level": "summary_seizure_withdrawn_dec_7_docket_preserved",
                    },
                    "Eleanor Marsh withdraws summary Vault One seizure under the estoppel exception while preserving the December 7 formal interstate hearing",
                    trigger_id="trg_fourth_seal_estoppel_injunction",
                )
                + "\n\n"
                "MAGISTRATE FLETCHER\n"
                "Motion withdrawn, Vault One stays sealed under Clara Reid, and Clerk Hollis makes his wife's Thanksgiving roast on time. Court adjourned until December seventh.\n\n"
                "Marsh snaps her leather portfolio cleanly, pausing half a second beside CLARA and Damian at the oak rail.\n\n"
                "ELEANOR MARSH\n"
                "Do not mistake withdrawing a tainted motion for closing the December seventh docket, Mr. Halvorsen. Someone paid both Catherine Caldwell and my own deputy to shatter Bramwell Crossing's sanctuary before winter. Meet me alone on the Founders' Archive steps at four-fifty once I finish firing Paul Hendricks."
            )
        },
        "player_handoff": {
            "active_dilemma": "Julian Brooks's uncompelled blind XRF report vindicated Vault One 100%, exposed Paul Hendricks's $15,000 sabotage, and uncovered an unexplained 1865 stitch on Baltimore's Fourth Seal jacket; Eleanor Marsh suspended Hendricks without flinching, preserved December 7, and asked to meet Clara, Henrik, and you alone on the Archive steps at 4:50 PM.",
            "prompt": "Fast-forward three hours and forty-five minutes to 4:50 PM Thanksgiving dusk on the cold Founders' Archive steps beneath evergreen wreaths as Eleanor Marsh walks up alone after firing Paul Hendricks: discover what Baltimore's Registry really guards and what subpoena she just signed for Dr. Vivienne Hargrave.",
        },
    }

    # =========================================================================
    # BEAT 79: The Registrar's Real Ledger (Thursday, Nov 26, 2026 | 4:50 PM)
    # =========================================================================
    move_79 = (
        "Three hours and forty-five minutes later at four-fifty Thanksgiving dusk on the cold "
        "limestone steps of the Founders' Archive beneath pine holiday wreaths, I stand calmly "
        "between Clara and Henrik under the amber brass carriage lamp with both hands resting "
        "easy in my wool coat pockets. Watching Eleanor Marsh walk briskly across the quiet "
        "brick square alone after finishing her Baltimore termination call with zero security "
        "detail and zero bureaucratic bluster, I meet her cool appellate gaze cleanly and ask "
        "without irony who inside Richmond's banking tier she thinks paid both Catherine "
        "Caldwell and Paul Hendricks to crack Bramwell Crossing before December seventh."
    )
    beat_79 = {
        "turn_metadata": {
            "beat_id": 79,
            "scene_title": "The Registrar's Real Ledger",
            "location_id": "loc_founders_archive_steps",
            "in_world_timestamp": "2026-11-26T16:50:00Z",
            "in_world_day_label": "Thursday, Nov 26, 2026 | 4:50 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h 45m from Thursday 2026-11-26T13:05:00Z to 2026-11-26T16:50:00Z; returns to Beat 1's iconic Founders' Archive limestone steps at Thanksgiving dusk.",
            "why_cut_here": "Deepens Season 2's institutional stakes massively without cartoonish conspiracy escalation: Eleanor Marsh reveals her Registry tracks the Eastern Seaboard's surviving 1864 sanctuary covenants precisely to prevent private financial syndicates from seizing historic municipal land trusts, warns that an unnamed Richmond federal-banking consortium backed BOTH Caldwell and Paul Hendricks, yet holds firm on the law—confirming she just served Dr. Vivienne Hargrave a formal interstate subpoena for December 7 so Nathaniel Hargrave's blood debt must be settled openly in daylight!",
            "dramaturgy_pulse": {
                "beat_function": "expanding_scope" if False else "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh wants Damian, Clara, and Henrik to understand the real interstate stakes behind Paul Hendricks's bribe AND respect that December 7 cannot be swept under a rug; Clara and Damian want to know whether Marsh is an enemy or a strict constitutional referee before Vivienne Hargrave takes the witness stand.",
                    "what_if_they_fail": "If they cannot settle Nathaniel Hargrave's 1864 blood debt cleanly with Vivienne before December 7, Marsh's strict adherence to treaty law still strips Halvorsen Manor's sanctuary automatically.",
                    "why_now": "4:50 PM Thanksgiving dusk: 11 days until December 7, and Paul Hendricks's unseen Richmond backers are about to realize their Goochland bribe just blew up in open court.",
                },
                "value_charge_flip": "marsh_role: hostile_northern_auditor -> strict_constitutional_referee_exposing_richmond_tier",
                "active_opposition_and_clock": "Unnamed Richmond banking tier that financed both Catherine Caldwell and Paul Hendricks; formal interstate subpoena just issued for Dr. Vivienne Hargrave ahead of Dec 7 (11 days left).",
                "someone_behaves_badly": "Eleanor Marsh refuses to offer warm camaraderie on the holiday steps, telling Damian bluntly that she does not care how charming his reformation looks to Miss Reid—if Dr. Vivienne Hargrave invokes Clause Six on December 7, Baltimore will enforce it down to the last comma.",
            },
            "core_problem": "Eleanor Marsh is not corrupt and does not hate Bramwell Crossing—which actually makes her harder to outmaneuver, because she enforces 1864 treaty law literally while a ruthless Richmond banking tier tries to burn down the evidence behind her back.",
            "pressure_and_dilemma": "With Paul Hendricks fired and exposed, whoever funded Caldwell and Hendricks now knows Dr. Vivienne Hargrave cut an armed truce with Bramwell Crossing—putting Alderbrook Hall directly in the crosshairs tonight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands completely unshielded on Beat 1's exact granite steps beneath pine wreaths while Marsh studies her calm poise.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised; Marsh explicitly notes that Damian's uncompelled handling of Julian Brooks is the sole reason she stepped onto these stairs alone to warn them.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Marsh confirms Bramwell's 1864 Sanctuary Charter is one of seven surviving Eastern Seaboard covenants tracked by Baltimore.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Marsh confirms her office just sent a formal interstate subpoena to Dr. Vivienne Hargrave—unaware Alderbrook's propagation house is about to be hit tonight.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "11 days remain until the Dec 7 formal hearing; zero Halvorsen compulsion remains strictly enforced.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Marsh affirms the estoppel stays strictly on the books until December 7 while federal auditors trace Hendricks's Richmond wire origin.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Marsh warns that Paul Hendricks's firing means his Richmond financiers now know Vivienne Hargrave cooperated with Bramwell Crossing.",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Paul Hendricks is terminated and federal banking investigators are tracing the Richmond consortium that routed his $15,000 wire—the exact institutional tier that underwrote Catherine Caldwell's Piedmont Heritage syndicate",
                        "Her Chesapeake Registry monitors seven surviving 1864 Eastern Seaboard sanctuary charters to prevent private commercial land grabs while holding signatory families strictly to treaty reciprocity",
                        "She formally subpoenaed Dr. Vivienne Hargrave to testify in Bramwell Courthouse on December 7 as living Fourth-Seal signatory",
                    ],
                    "falsely_believes": [
                        "Dr. Vivienne Hargrave is safely behind Alderbrook's iron gates preparing her legal brief tonight"
                    ],
                    "hides": [
                        "Quiet, formidable awareness of far more nineteenth-century history than she ever puts into public court briefs"
                    ],
                    "must_not_know": [
                        "That Evelyn Reid's 1865 sunset clause sits inside Vivienne Hargrave's mahogany box"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Eleanor Marsh is an incorruptible treaty referee protecting seven surviving 1864 Eastern Seaboard covenants, NOT a syndicate stooge",
                        "An unnamed Richmond federal-banking consortium backed both Catherine Caldwell and Paul Hendricks to shatter Bramwell's precedent",
                        "Marsh subpoenaed Dr. Vivienne Hargrave for December 7, meaning Nathaniel Hargrave's blood debt must be settled cleanly in eleven days",
                    ],
                    "falsely_believes": [
                        "They have a quiet Thanksgiving evening ahead at Halvorsen Manor before contacting Vivienne tomorrow morning"
                    ],
                    "hides": [
                        "Chill of sudden unease realizing Paul Hendricks's Richmond backers just learned Vivienne Hargrave cut a deal with Bramwell Crossing"
                    ],
                    "must_not_know": [
                        "That Alderbrook Hall's eastern propagation house is burning sixty miles east right now"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Seven surviving 1864 Eastern Seaboard charters exist under Baltimore's watch, and an 1865 stitch sits inside Baltimore's Fourth Seal jacket",
                        "December 7 still decides Halvorsen Manor's future unless Vivienne Hargrave stands down on Clause Six",
                    ],
                    "falsely_believes": [
                        "Evelyn Reid never touched the Fourth Seal after December 1864"
                    ],
                    "hides": [
                        "Deep troubled curiosity trying to remember what happened in November 1865 when Evelyn Reid traveled east toward Richmond for three days"
                    ],
                    "must_not_know": [
                        "That Evelyn Reid secretly met Thomas Hargrave in 1865 and co-signed a hidden December 7, 2026 sunset clause"
                    ],
                },
            },
            "cause_and_effect": "Beat 78 (Brooks cleared Vault One and Marsh suspended Paul Hendricks on record) -> Because Eleanor Marsh steps onto Beat 1's Archive steps alone to expose the wider Richmond banking tier behind Caldwell and Hendricks while confirming Vivienne Hargrave's December 7 subpoena -> Season 2 expands from a local audit into an Eastern Seaboard treaty battle, leaving Damian, Clara, and Henrik heading home into sleet unaware Alderbrook Hall is already under arson attack.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Reveal she is secretly a vampire elder or instantly become their warm ally.",
                    "original_chosen_reaction": "Keep her strictly grounded as an extraordinary, incorruptible human constitutional registrar who has read every nineteenth-century file in Baltimore without blinking, give Damian cold respect for leaving Julian Brooks's mind untouched, name the Richmond banking tier clinically, and walk calmly back into Thanksgiving dusk leaving the December 7 subpoena standing like granite.",
                    "new_light_reframe": "Maintains prestige-TV institutional realism while elevating Season 2's geopolitical scale.",
                    "voice_fingerprint_check": "Spare, exact Baltimore constitutional-lawyer steel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp strategic respect recognizing Eleanor Marsh as the rarest opponent he has met in a century: somebody who cannot be bribed, rattled, or flattered.",
                    "whole_life_pressure": "Freezing sleet starting to mist Main Street's brass carriage lamps while eleven days tick toward December 7.",
                    "sensory_perceptions": {
                        "sight": "Pine Thanksgiving wreaths hung neatly on Beat 1's limestone Archive pillars, Marsh's silver hair bright under the warm brass lamp, and Henrik's brow creasing faintly over Brooks's 1865 ink trace.",
                        "hearing": "Marsh's crisp heels ringing across cold brick and distant Thanksgiving church bells down Main Street.",
                        "touch_and_kinesthetics": "Freezing dusk breeze stinging his cheekbones.",
                        "smell": "Fresh pine boughs, wet granite, and chimney woodsmoke drifting off Bramwell's roofs.",
                        "taste": "Cold winter mist.",
                    },
                    "triggered_memories": [
                        "Beat 1 on these exact granite steps—thinking Bramwell Crossing was a sleepy mountain backwater with small-town stakes."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, attentive poise",
                        "hidden_underlying_emotion": "Alert tactical unease realizing Hendricks's firing just put Dr. Vivienne Hargrave directly in the Richmond consortium's sights",
                    },
                    "needs": [
                        "Get Clara and Henrik back up Mill Creek Road before sleet freezes the ridge and check in on Galloway and Isabel's Goochland wire"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Cold institutional satisfaction having purged Paul Hendricks cleanly, tempered by wary realism about the Richmond financial powers circling Virginia's historic land trusts.",
                    "whole_life_pressure": "She drives north to Baltimore at dawn tomorrow to oversee federal seizure of Hendricks's registry terminals personally.",
                    "sensory_perceptions": {
                        "sight": "Three remarkably composed figures under the brass lamp—two ageless brothers with fresh scars and an unshielded twenty-five-year-old archivist who never once asked for pity.",
                        "hearing": "Quiet dusk wind rattling evergreen wreaths against the Archive doorway.",
                        "touch_and_kinesthetics": "Cold leather gloves folded calmly at her waist.",
                        "smell": "Pine needles, wet stone, and cold woodsmoke.",
                        "taste": "Crisp November air.",
                    },
                    "triggered_memories": [
                        "Reading the first of the seven Eastern Seaboard 1864 charters thirty years ago and swearing never to let private syndicates buy historic law."
                    ],
                    "emotions": {
                        "surface_emotion": "Icy, clear-eyed professionalism",
                        "hidden_underlying_emotion": "Grudging respect for how cleanly Damian handled Julian Brooks without breaking a single covenant",
                    },
                    "needs": ["Deliver her exact warning about the Richmond banking tier, confirm Vivienne Hargrave's December 7 subpoena, and depart cleanly for the inn"],
                    "intentions": "Lay out the Registry's true mandate without melodrama and put Damian on notice that December 7 still belongs to Clause Six.",
                    "internal_monologue": "Damian Halvorsen played Goochland completely clean, which means Bramwell's sanctuary actually works when nobody cheats. Still, law is law: if Vivienne Hargrave invokes Clause Six on December seventh, I will sign the transfer myself.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp archival pulse quickening at the phrase 'seven surviving 1864 Eastern Seaboard covenants'—their town's Charter sits inside a far larger history than anyone guessed.",
                    "whole_life_pressure": "Sleet is starting to glaze the granite steps and Isabel's 8:00 PM embargo deadline is three hours away.",
                    "sensory_perceptions": {
                        "sight": "Eleanor Marsh's silver-threaded coat silhouetted cleanly against Main Street's brass lamps and Henrik going deeply pensive beside Damian.",
                        "hearing": "Marsh's crisp warning about the Richmond consortium and Vivienne Hargrave's formal subpoena.",
                        "touch_and_kinesthetics": "Warm wool gloves tucked cleanly into her coat pockets.",
                        "smell": "Wet pine wreaths and woodsmoke.",
                        "taste": "Cold mist.",
                    },
                    "triggered_memories": [
                        "Beat 64 on these exact wet steps two weeks ago thinking winter would simply be an ordinary paperwork audit."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady, dignified attention",
                        "hidden_underlying_emotion": "Sharp protective worry for Vivienne Hargrave sitting alone sixty miles east after Hendricks's arrest",
                    },
                    "needs": ["Hold Marsh's respect cleanly, check Isabel's press wire, and ask Henrik what happened in 1865 on the drive home"],
                    "intentions": "Answer Marsh with sovereign civic poise and head straight back up Mill Creek Road before sleet closes the ridge.",
                    "internal_monologue": "Seven surviving charters up the Eastern Seaboard, an unnamed Richmond banking tier paying off both Caldwell and Baltimore's deputy, and Vivienne Hargrave subpoenaed for December seventh. Henrik knows something about eighteen sixty-five—look at his eyes.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 1865 memory clicking uneasily into place at Brooks's mention of a secondary iron-gall stitch on Baltimore's jacket.",
                    "whole_life_pressure": "Freezing sleet biting right through his wool coat into his scarred left shoulder.",
                    "sensory_perceptions": {
                        "sight": "Cold sleet pellets bouncing off the granite curb where he stood in Beat 1 and Beat 64.",
                        "hearing": "Marsh's crisp parting words fading down Main Street.",
                        "touch_and_kinesthetics": "Dull ache radiating from his healed left shoulder.",
                        "smell": "Wet stone, pine wreaths, and winter sleet.",
                        "taste": "Cold iron air.",
                    },
                    "triggered_memories": [
                        "November 1865, when Evelyn Reid rode east toward the James River for three days without telling either brother why."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, solemn focus",
                        "hidden_underlying_emotion": "Growing certainty that Evelyn Reid left one final 1865 safeguard neither Halvorsen brother ever read",
                    },
                    "needs": ["Share his 1865 memory openly with Clara and Damian back at Halvorsen Manor tonight"],
                    "intentions": "Acknowledge Marsh's strict neutrality politely and guide Damian and Clara home before sleet turns the hill road to glass.",
                    "internal_monologue": "Evelyn rode east to Richmond for three days in November eighteen sixty-five and came back wearing a quiet smile she never explained. If she met Thomas Hargrave and stitched something into that fourth seal, we are about to find out.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. FOUNDERS' ARCHIVE STEPS - DUSK\n\n"
                "Early sleet ticks against pine Thanksgiving wreaths framing Beat One's limestone pillars. ELEANOR MARSH steps calmly beneath the amber carriage lamp alone, snapping her silver phone shut in front of Damian, CLARA, and HENRIK.\n\n"
                "ELEANOR MARSH\n"
                "Paul Hendricks is terminated, his Baltimore terminals are frozen under federal seal, and your Investigator Galloway has the preliminary routing trace. Now hear me plainly without court reporters listening, Mr. Halvorsen. The Chesapeake Registry does not covet your mountain manor. We administer seven surviving eighteen sixty-four Eastern Seaboard sanctuary covenants specifically to keep private financial syndicates from carving up historic municipal land trusts. Someone inside Richmond's senior federal-banking tier financed both Catherine Caldwell's Piedmont Heritage raid and my deputy's Goochland bribe to shatter Bramwell Crossing's precedent before winter. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "founders_archive_steps",
                        "knowledge_gained": "marsh_guards_seven_1864_charters_and_richmond_banking_tier_funded_caldwell_and_hendricks",
                    },
                    "Eleanor Marsh reveals the Chesapeake Registry guards seven 1864 Eastern Seaboard covenants and a senior Richmond banking tier funded both Caldwell and Paul Hendricks",
                )
                + "\n\n"
                "CLARA\n"
                "(steady, sharp gratitude beneath the brass lamp)\n"
                "Thank you for telling us plainly, Registrar. Which also means whoever paid Paul Hendricks in Richmond just found out twenty minutes ago that Dr. Vivienne Hargrave cooperated with our blind assay instead of letting them rig your court.\n\n"
                "ELEANOR MARSH\n"
                "Precisely why I drove north to warn you before I fly back to Baltimore at dawn. Still, do not confuse shared enemies with clemency, Damian. The only reason I stepped onto these stairs alone is that you had an unshielded chemist across a coffee table yesterday and honored the zero-compulsion statute down to the letter. Yet December seventh stands untouched. Ten minutes ago I served Dr. Vivienne Hargrave a formal interstate subpoena to appear in Bramwell Courthouse as living Fourth-Seal signatory. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_chesapeake_charter_audit",
                    50,
                    {
                        "activation_status": "active",
                        "intensity_level": "vivienne_hargrave_subpoenaed_for_dec_7_hearing",
                    },
                    "Eleanor Marsh formally subpoenas Dr. Vivienne Hargrave to testify in Bramwell Courthouse on December 7 while preserving the zero-compulsion audit window",
                    trigger_id="trg_chesapeake_charter_audit",
                )
                + "\n\n"
                "HENRIK\n"
                "And if Nathaniel Hargrave's December eighteen sixty-four balance is not settled lawfully with her before December seventh, you enforce Clause Six to the last comma.\n\n"
                "ELEANOR MARSH\n"
                "To the last comma, Mr. Halvorsen. Seven historic sanctuaries survived a hundred and sixty-two years up this seaboard solely because Baltimore never bends a treaty for money, sentiment, or threats. If you two brothers truly changed your stripes since eighteen sixty-four, prove it to Dr. Vivienne Hargrave before eleven days run out.\n\n"
                "CLARA\n"
                "We will be ready on December seventh, Registrar, with every primary page open on the bench. Safe flight back north tomorrow morning.\n\n"
                "ELEANOR MARSH\n"
                "Keep your Vault locked, Miss Reid, and find out what was stitched into Baltimore's jacket in eighteen sixty-five before December seventh arrives. Good evening."
            )
        },
        "player_handoff": {
            "active_dilemma": "Eleanor Marsh revealed Baltimore's Registry guards seven surviving 1864 Eastern Seaboard covenants against a ruthless Richmond banking tier that financed BOTH Catherine Caldwell and Paul Hendricks—yet confirmed December 7 stands untouched and she just formally subpoenaed Dr. Vivienne Hargrave to testify on Clause Six.",
            "prompt": "Fast-forward four hours and twenty-five minutes to 9:15 PM Thanksgiving night on Halvorsen Manor's sleet-lashed newly milled white-oak west portico as headlights climb past the municipal timber signs—bringing Martin Galloway, Isabel, and a soot-streaked Dr. Vivienne Hargrave carrying a black mahogany seal box and a living sprig of crimson vervain straight onto your gravel for Chunk 07's Act I cliffhanger.",
        },
    }

    # =========================================================================
    # BEAT 80: The Fourth Seal Arrives (Thursday, Nov 26, 2026 | 9:15 PM)
    # SEASON 2 ACT I CLIFFHANGER -> CHUNK 08 LAUNCHPAD
    # =========================================================================
    move_80 = (
        "Four hours and twenty-five minutes later at nine-fifteen Thanksgiving night out on "
        "Halvorsen Manor's newly milled white-oak west portico as freezing sleet ticks across "
        "the cedar eaves, I step calmly to the top stair beside Clara and Henrik while two "
        "pairs of headlights climb Mill Creek Road past our municipal endowment signs and brake "
        "cleanly on the wet gravel. Recognizing Martin Galloway's state SUV with Isabel stepping "
        "out behind him, I go completely still as a dark Tidewater estate sedan opens behind "
        "them and Dr. Vivienne Hargrave walks straight into the yellow porch light wearing "
        "soot-streaked wool, carrying a locked black mahogany document box and a single living "
        "sprig of crimson red vervain."
    )
    beat_80 = {
        "turn_metadata": {
            "beat_id": 80,
            "scene_title": "The Fourth Seal Arrives",
            "location_id": "loc_halvorsen_manor_west_portico",
            "in_world_timestamp": "2026-11-26T21:15:00Z",
            "in_world_day_label": "Thursday, Nov 26, 2026 | 9:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 25 minutes",
            "calendar_check": "Advances monotonically +4h 25m from Thursday 2026-11-26T16:50:00Z to 2026-11-26T21:15:00Z (Thanksgiving night, 11 days until Monday, Dec 7, 2026); closes Season 2 Act I on Halvorsen Manor's newly rebuilt west portico.",
            "why_cut_here": "Delivers a taut, prestige-HBO Season 2 Act I cliffhanger launching Chunk 08 (Beats 81-96): (1) Arsonists linked to the unnamed Richmond federal-banking patron torched Alderbrook Hall's eastern propagation house three hours ago to destroy Vivienne's botanical sales ledgers—proving the unseen syndicate just went hot after Paul Hendricks's firing; AND (2) Vivienne hands Clara a certified 1865 photostat pulled from the hidden velvet inner lining of the Fourth Seal mahogany box—revealing Evelyn Reid's own 1865 counter-signature and a hidden December 7, 2026 midnight sunset clause requiring BOTH bloodlines (Reid and Hargrave) to stand united before Eleanor Marsh or Halvorsen Manor's sanctuary expires forever!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dr. Vivienne Hargrave wants safe sanctuary for the unbroken Fourth Seal and surviving red-vervain rootstock while forcing Clara and Damian to confront Evelyn Reid's hidden 1865 sunset clause; Galloway and Isabel want the surviving sales ledger copies to unmask the Richmond banking tier before December 7.",
                    "what_if_they_fail": "At midnight on December 7, 2026—eleven days from tonight—Halvorsen Manor's sanctuary expires automatically AND the Richmond banking tier burns every remaining witness to the ground.",
                    "why_now": "9:15 PM Thanksgiving night: Alderbrook's eastern glasshouse is still smoldering sixty miles east, Isabel's 24-hour embargo just opened onto a massive live felony arson story, and the Fourth Seal itself just crossed Halvorsen Manor's threshold.",
                },
                "value_charge_flip": "season_2_act_1_state: rival_house_60_miles_east -> burned_heir_arrives_at_portico_with_1865_sunset_bomb",
                "active_opposition_and_clock": "Unmasked Richmond federal-banking patron resorting to live arson against Alderbrook Hall; 11 days (266h 45m) until Monday, December 7, 2026 midnight sunset clause AND Eleanor Marsh's formal interstate hearing.",
                "someone_behaves_badly": "Even with soot across her tweed coat and her eastern propagation house burned to ash, Dr. Vivienne Hargrave refuses to beg for shelter, holding up her living crimson vervain sprig like a cold boundary line and announcing flatly that she came to Halvorsen Manor solely because Evelyn Reid's 1865 sunset clause chained both houses to the same December seventh midnight clock.",
            },
            "core_problem": "The Richmond banking patron behind Catherine Caldwell and Paul Hendricks just torched Alderbrook Hall to erase the paper trail, forcing sworn 162-year rivals under one mountain roof while Evelyn Reid's hidden 1865 sunset clause demands Clara Reid and Vivienne Hargrave stand together before Eleanor Marsh in eleven days.",
            "pressure_and_dilemma": "Inviting a vervain-steeped Tidewater heir holding Nathaniel Hargrave's confession inside Halvorsen Manor's newly rebuilt portico is dangerous, proud, and combustible—yet turning her away guarantees both houses fall on December 7.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded on the frost-slick portico while soot-streaked Vivienne Hargrave arrives carrying living winter red vervain and zero vulnerability to compulsion.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Permanent unshielded sovereignty holds steady between Damian, Clara, and Henrik as Evelyn Reid's own 1865 hand re-enters the board.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "CLIFFHANGER REVEAL: Evelyn Reid's hidden 1865 addendum ties the 1864 Sanctuary Charter directly to a December 7, 2026 midnight sunset clause requiring Reid and Hargrave bloodline unity.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "ESCALATION: Arsonists torched Alderbrook Hall's eastern propagation house three hours ago to destroy Vivienne's botanical sales ledgers, leaving Vivienne carrying one living winter cultivar cutting and fire-rescued ledger pages.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "11 days remain until Monday, Dec 7, 2026; zero Halvorsen compulsion remains strictly enforced as Marsh's formal subpoena converges with Evelyn's 1865 sunset clause.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "The physical Fourth Seal mahogany box just arrived on Halvorsen Manor's front porch under Galloway's escort, awaiting December 7 adjudication.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "TESTED BY FIRE: Because Paul Hendricks's Richmond backers retaliated against Alderbrook Hall for Vivienne signing this symmetric pact, Isabel's embargo lifts cleanly onto felony arson and Vivienne brings the Fourth Seal west to hold the pact alive.",
                },
            ],
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Three hours ago professional arsonists torched Alderbrook Hall's eastern propagation house to destroy her botanical sales ledgers after Paul Hendricks's suspension hit Richmond",
                        "She rescued the locked mahogany Fourth Seal box, one living frost-hardy crimson vervain cutting, and her grandfather's hidden 1865 inner-lining addendum signed by Evelyn Reid herself",
                        "Evelyn Reid's 1865 addendum sets a strict December 7, 2026 midnight sunset clause voiding Halvorsen Manor's sanctuary forever unless Reid and Hargrave bloodlines stand united before Baltimore's Registry",
                    ],
                    "falsely_believes": [
                        "Halvorsen Manor is merely an uneasy temporary fortress until December 7 rather than a home capable of genuinely healing 1864"
                    ],
                    "hides": [
                        "Raw grief smelling smoke from her burned 1859 eastern propagation wing—buried completely beneath razor Tidewater steel"
                    ],
                    "must_not_know": [
                        "The exact name of the senior Richmond federal-banking chair who authorized tonight's arson"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Goochland fire marshals confirmed accelerant arson at Alderbrook Hall's eastern glasshouse three hours after Eleanor Marsh fired Paul Hendricks on the record",
                        "Dr. Vivienne Hargrave handed him fire-singed shipping stubs linking Hendricks's Richmond banking backers straight to Catherine Caldwell's Piedmont Heritage syndicate",
                    ],
                    "falsely_believes": [
                        "Evelyn Reid's 1865 sunset clause is strictly a brilliant nineteenth-century real-estate trust mechanism"
                    ],
                    "hides": [
                        "Grim satisfaction escorting Vivienne Hargrave safely into Bramwell County right under Richmond's nose"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind the crimson vervain cutting in Vivienne's gloved hand"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Her 24-hour embargo expired at 8:00 PM tonight just as Alderbrook Hall's eastern glasshouse went up in accelerant flames, handing her the biggest interstate corruption and arson story of her career",
                        "She is printing the full Goochland-Baltimore-Richmond syndicate tie-in on the Chronicle's Friday morning front page—completely on her own editorial authority",
                    ],
                    "falsely_believes": [
                        "Vivienne Hargrave and Clara Reid are bound purely by historic property treaties rather than immortal blood oaths"
                    ],
                    "hides": [
                        "Razor-bright journalistic adrenaline watching Clara read Evelyn Reid's 1865 signature under the porch lamp"
                    ],
                    "must_not_know": [
                        "What Damian really is beneath the sleet"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Arsonists torched Alderbrook's eastern glasshouse tonight in direct retaliation for Vivienne signing yesterday's pact and exposing Paul Hendricks",
                        "Her own ancestor Evelyn Reid secretly met Thomas Hargrave in 1865, knew about Nathaniel Hargrave's drowning, and co-signed a hidden December 7, 2026 midnight sunset clause requiring Reid and Hargrave unity before Eleanor Marsh",
                    ],
                    "falsely_believes": [
                        "None; her eyes are completely wide open to the eleven-day crucible ahead"
                    ],
                    "hides": [
                        "Stunned awe recognizing Evelyn Reid's unmistakable cursive script on the 1865 photostat under falling sleet"
                    ],
                    "must_not_know": [
                        "Who in Richmond's banking tier ordered tonight's arson"
                    ],
                },
            },
            "cause_and_effect": "Beat 79 (Eleanor Marsh exposed the Richmond banking tier, fired Paul Hendricks, and subpoenaed Dr. Vivienne Hargrave for Dec 7) -> Because Hendricks's Richmond backers torch Alderbrook Hall's eastern propagation house three hours later and Galloway escorts soot-streaked Vivienne and Isabel straight onto Halvorsen Manor's newly milled west portico carrying the Fourth Seal box and Evelyn Reid's hidden 1865 sunset addendum -> Season 2 Act I closes on an electric gothic-institutional cliffhanger launching Chunk 08's eleven-day countdown to December 7, 2026.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Collapse weeping into their doorway begging Damian to avenge her burned glasshouse.",
                    "original_chosen_reaction": "Step onto Halvorsen gravel in soot-smudged tweed with absolute Tidewater poise, lift her living sprig of red vervain like an unbowed flag, hand Clara the 1865 Evelyn Reid photostat cleanly, and state the December 7 midnight sunset clause with chilling aristocratic clarity.",
                    "new_light_reframe": "Turns an act of brutal syndicate arson into a razor-sharp prestige-TV cliffhanger preserving Vivienne's fierce sovereignty.",
                    "voice_fingerprint_check": "Ice-clear Tidewater Virginia grandeur stained with real woodsmoke.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant sharp alertness smelling kerosene smoke on Vivienne's wool coat blended with the peppery bite of a single living sprig of red vervain.",
                    "whole_life_pressure": "Eleven days to December 7, a soot-stained Tidewater rival standing on his newly rebuilt white-oak steps, and Evelyn Reid reaching straight out of 1865 with a midnight sunset fuse.",
                    "sensory_perceptions": {
                        "sight": "Freezing sleet glinting across freshly milled white-oak porch rails, soot streaked across Vivienne Hargrave's dark tweed sleeve, a locked black mahogany seal box gleaming under amber porchlight, and Evelyn Reid's unmistakable 1865 cursive resting in Clara's fingers.",
                        "hearing": "Sleet ticking steadily off copper eaves, Galloway's SUV idling low on the wet gravel, and Vivienne's clear Tidewater voice dropping the December 7 midnight deadline.",
                        "touch_and_kinesthetics": "Cold wet oak railing beneath his knuckles and the crisp sting of living red vervain six feet away.",
                        "smell": "Woodsmoke, kerosene accelerant, wet sleet, crushed crimson vervain, and pine resin.",
                        "taste": "Cold winter ash.",
                    },
                    "triggered_memories": [
                        "Henrik's puzzled look three hours ago remembering Evelyn Reid riding east for three days in November 1865—now answered in black iron-gall ink."
                    ],
                    "emotions": {
                        "surface_emotion": "Razor-still gothic poise",
                        "hidden_underlying_emotion": "Fierce, grounded readiness knowing the real Season 2 war just stepped directly onto his porch",
                    },
                    "needs": [
                        "Invite Vivienne Hargrave cleanly across Halvorsen Manor's threshold on equal terms and prepare for Chunk 08's eleven-day race against December 7"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Unbroken seven-generation Tidewater pride holding back grief over her torched 1859 eastern propagation wing.",
                    "whole_life_pressure": "Goochland fire marshals are still hosing down her eastern rafters while her surviving winter rootstock sits wrapped in wet linen in her sedan trunk.",
                    "sensory_perceptions": {
                        "sight": "Freshly rebuilt white-oak porch posts framing an austere stone manor, Henrik standing steady with his scarred shoulder under dark wool, and Clara Reid going breathless reading Evelyn's 1865 handwriting.",
                        "hearing": "Freezing sleet ticking against her black mahogany box and Isabel's crisp press voice beside Galloway's headlights.",
                        "touch_and_kinesthetics": "Warm leather glove gripping the single living stem of frost-hardy crimson vervain.",
                        "smell": "Charred cedar smoke clinging to her coat, cold mountain pine, and sharp red vervain.",
                        "taste": "Bitter woodsmoke.",
                    },
                    "triggered_memories": [
                        "Unlocking the hidden velvet base of the mahogany seal box twenty minutes before pulling out of Alderbrook's smoky drive."
                    ],
                    "emotions": {
                        "surface_emotion": "Unbowed, razor-sharp Tidewater command",
                        "hidden_underlying_emotion": "Cold fury at the unseen Richmond arsonists colliding with reluctant acknowledgment that only standing beside Clara Reid can beat them before December 7",
                    },
                    "needs": ["Hand Clara Evelyn Reid's 1865 sunset addendum, secure the mahogany Fourth Seal box safely under Galloway's witness, and confront the eleven-day clock"],
                    "intentions": "Deliver both bombshells cleanly on Halvorsen Manor's steps without asking for charity and leave the final decision hanging sharp in the sleet.",
                    "internal_monologue": "They torched my eastern glasshouse three hours after Paul Hendricks lost his badge. Somebody in Richmond wants every eighteen sixty-four ledger turned to ash before December seventh. Read Evelyn Reid's eighteen sixty-five sunset clause aloud, Miss Reid, and let us see whether Halvorsen Manor's open gate is actually wide enough for a Hargrave.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Total archival lucidity electrifying the cold porch air as her eyes lock onto Evelyn Reid's unmistakable 1865 signature beside Thomas Hargrave's seal.",
                    "whole_life_pressure": "Eleven days remain until midnight on Monday, December 7, 2026.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Reid's familiar upright 1865 iron-gall cursive photographed clean beneath the amber carriage lamp, soot smudged across Vivienne's wool lapel, and Henrik stepping quietly closer in stunned recognition.",
                        "hearing": "Sleet drumming on fresh oak steps and Galloway reciting the Goochland fire marshal's accelerant report.",
                        "touch_and_kinesthetics": "Cold glossy photostat crisp between her ungloved fingers.",
                        "smell": "Smoke off Vivienne's tweed, cold mountain sleet, and sharp crimson vervain.",
                        "taste": "Cold winter air.",
                    },
                    "triggered_memories": [
                        "Unsealing Evelyn Reid's third diary page from the northeast cornerstone in Beat 41—now discovering Evelyn wrote one final 1865 chapter nobody in Bramwell ever saw."
                    ],
                    "emotions": {
                        "surface_emotion": "Steely, wide-eyed composure",
                        "hidden_underlying_emotion": "Fierce determination realizing Evelyn Reid deliberately built a bridge between Reid and Hargrave a hundred and sixty-one years ago",
                    },
                    "needs": ["Read Evelyn's 1865 sunset clause aloud clearly and face the eleven-day countdown beside Damian, Henrik, and Vivienne"],
                    "intentions": "Verify Evelyn Reid's 1865 signature aloud on the porch and lock eyes with Vivienne Hargrave across the mahogany box.",
                    "internal_monologue": "Evelyn Reid knew about Nathaniel Hargrave in eighteen sixty-five, rode east to Alderbrook without telling either brother, and wrote a midnight December seventh sunset clause forcing Reid and Hargrave to stand together before Baltimore. Eleven days left, Damian. Open the door.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Unbendable statutory grit stepping straight into live interstate felony arson without blinking.",
                    "whole_life_pressure": "Richmond's bureau director is going to explode tomorrow morning when Goochland's arson report links directly to Paul Hendricks's banking wire.",
                    "sensory_perceptions": {
                        "sight": "Amber porchlight catching sleet off the newly rebuilt white-oak steps and soot staining Vivienne's luggage.",
                        "hearing": "Isabel dictating her Friday front-page arson lede into her pocket recorder ten feet behind him.",
                        "touch_and_kinesthetics": "Warm steel evidence case holding Vivienne's fire-rescued botanical shipping stubs.",
                        "smell": "Diesel exhaust, soot, and freezing mountain rain.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Standing unarmed in red-vervain smoke at this exact driveway three weeks ago."],
                    "emotions": {
                        "surface_emotion": "Bone-dry prosecutorial calm",
                        "hidden_underlying_emotion": "Cold relish knowing whoever torched Alderbrook just handed him a federal felony arson predicate",
                    },
                    "needs": ["Confirm Goochland's accelerant finding clearly and coordinate county security with Acting Sheriff Harlan overnight"],
                    "intentions": "Deliver the fire marshal's report cleanly and confirm Isabel's embargo just lifted onto Friday's front page.",
                    "internal_monologue": "Accelerant arson sixty miles east three hours after Marsh fired Paul Hendricks. Whoever sits atop Richmond's banking tier just lost their patience—and just drove Vivienne Hargrave straight onto Halvorsen Manor's front porch.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR WEST PORTICO - NIGHT\n\n"
                "Freezing sleet ticks against the newly milled white-oak porch rails. INVESTIGATOR GALLOWAY and ISABEL step out of the lead SUV past the municipal endowment signs as soot-streaked VIVIENNE HARGRAVE climbs the cedar stairs carrying a locked black mahogany seal box and one living sprig of winter crimson vervain. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_vivienne_hargrave",
                    75,
                    {
                        "location": "halvorsen_manor_west_portico",
                        "emotional": "wary_peer_respect -> soot_stained_unbowed_alliance_threshold",
                        "knowledge_gained": "alderbrook_eastern_glasshouse_torched_by_richmond_arsonists",
                    },
                    "Soot-streaked Dr. Vivienne Hargrave arrives at Halvorsen Manor's west portico after arsonists torch Alderbrook Hall's eastern glasshouse",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Three hours after Eleanor Marsh fired Paul Hendricks on the record, professional arsonists hit Alderbrook Hall's eastern propagation house with kerosene accelerant trying to incinerate Dr. Hargrave's botanical sales ledgers. Goochland fire marshals saved the main house, and I brought Dr. Hargrave and her fire-rescued shipping stubs west into Acting Sheriff Harlan's jurisdiction.\n\n"
                "ISABEL\n"
                "My twenty-four-hour embargo expired at eight o'clock sharp, Clara. Tomorrow morning's Chronicle front page names Paul Hendricks, the Goochland ferry swap, and tonight's arson together, strictly on my own authority, Damian, before anybody gets cute.\n\n"
                "Vivienne lifts her living sprig of red vervain cleanly like a boundary flag, sliding a crisp certified photostat from the mahogany box's hidden inner lining straight into CLARA's fingers. "
                + sc(
                    "W",
                    "object",
                    "obj_1865_evelyn_hargrave_sunset_addendum",
                    100,
                    {
                        "ownership_possession": "npc_vivienne_hargrave",
                        "spatial_location": "halvorsen_manor_west_portico",
                        "physical_condition": "authenticated_1865_velvet_lining_sunset_clause_signed_by_evelyn_reid",
                    },
                    "Vivienne reveals Evelyn Reid's hidden 1865 counter-signature and December 7, 2026 midnight sunset clause stitched inside the mahogany Fourth Seal box",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Do not mistake woodsmoke on my coat for surrender, Mr. Halvorsen. Someone in Richmond just proved they will burn my family's glass to stop our pact. Still, I did not drive sixty miles through sleet looking for charity. Read the uncatalogued eighteen sixty-five ink trace Mr. Brooks detected on Baltimore's jacket, Miss Reid, pulled straight from the hidden velvet lining of my Fourth Seal box.\n\n"
                "CLARA lifts the photostat beneath the amber porch lamp, HENRIK going completely still beside her shoulder as both recognize Evelyn Reid's unmistakable upright cursive. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    75,
                    {
                        "location": "halvorsen_manor_west_portico",
                        "emotional": "luminous_reconciled_intimacy -> electrified_eleven_day_crucible",
                        "knowledge_gained": "evelyn_reid_signed_1865_dec_7_2026_midnight_sunset_clause",
                    },
                    "Clara reads Evelyn Reid's hidden 1865 counter-signature binding Reid and Hargrave bloodlines to a December 7, 2026 midnight sunset clause",
                )
                + "\n\n"
                "CLARA\n"
                "That is Evelyn Reid's own hand, Henrik, dated November eighteenth, eighteen sixty-five. She rode east to Alderbrook without telling either of you, knew every word about Nathaniel Hargrave's drowning, and co-signed a hidden sunset clause with Thomas Hargrave: at midnight on December seventh, twenty-twenty-six, Halvorsen Manor's sanctuary charter expires permanently unless both living bloodlines, Reid and Hargrave, stand united before Baltimore's Registry.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Eleven days until midnight, Mr. Halvorsen. My glasshouse is smoking, the men who bought Catherine Caldwell and Paul Hendricks just went hot, and Evelyn Reid chained both our houses to the exact same lock. So tell me cleanly on your rebuilt porch: is Halvorsen Manor's open gate wide enough to let a Hargrave cross the threshold?"
            )
        },
        "player_handoff": {
            "active_dilemma": "SEASON 2 ACT I CLIFFHANGER (Beat 80): Arsonists backing Catherine Caldwell and Paul Hendricks just torched Alderbrook Hall's eastern glasshouse three hours after Marsh fired Hendricks; soot-streaked Dr. Vivienne Hargrave stands on Halvorsen Manor's newly rebuilt west portico beside Galloway and Isabel holding the locked black mahogany Fourth Seal box, a living sprig of crimson vervain, and Evelyn Reid's hidden 1865 sunset clause expiring Halvorsen Manor's sanctuary at midnight on Monday, December 7, 2026 (11 days away) unless Reid and Hargrave bloodlines stand united before Eleanor Marsh.",
            "prompt": "Season 2 Act II Launchpad (Chunk 08, Beats 81-96): Answer Vivienne Hargrave's challenge on the sleet-lashed west portico, bring the Fourth Seal box inside under strict zero-compulsion terms, dissect the fire-rescued shipping stubs with Galloway and Isabel to unmask the senior Richmond federal-banking chair behind the arson, and confront Nathaniel Hargrave's 1864 blood debt head-on as the eleven-day countdown to December 7 accelerates.",
        },
    }

    return [
        (move_77, beat_77),
        (move_78, beat_78),
        (move_79, beat_79),
        (move_80, beat_80),
    ]


CHUNK_7_CHRONICLE = (
    "From Monday, Nov 23 at 8:10 AM to Thursday, Nov 26 at 9:15 PM (Beats 65-80), Season 2 Act I "
    "fused Bramwell Crossing's two winter threads beside the ceded 312 timber acres and Henrik's "
    "rebuilt west portico. Galloway traced frost-hardy red vervain sixty miles east to botanist "
    "Dr. Vivienne Hargrave at Alderbrook Hall, where Isabel verified Caldwell's Nov 3 courier bill "
    "and photographed Baltimore chemist Julian Brooks taking a rigged wax cylinder at Goochland Ferry. "
    "Arriving fourteen days early, Chief Registrar Eleanor Marsh served the Fourth-Seal Estoppel Order "
    "over Beat 41's cornerstone and Beat 15's Hargrave-foundry locket. Damian confessed his fatal "
    "1864 ferry compulsion of Nathaniel Hargrave to Clara, refused to compel unshielded Brooks to "
    "expose corrupt Deputy Paul Hendricks, signed the symmetric Alderbrook Pact, and cleared Vault One "
    "via blind XRF assay. After Marsh fired Hendricks and subpoenaed Vivienne for December 7, Richmond "
    "arsonists torched Alderbrook's glasshouse, bringing soot-streaked Vivienne to Halvorsen Manor "
    "with the Fourth Seal and Evelyn Reid's hidden 1865 December 7 midnight sunset clause."
)


def build_custom_chunk_7_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 16 rich Season 2 Act I & Season 1->2 distant-callback, trigger, and causal QA items."""
    start_id = 3001
    return [
        {
            "qa_id": f"rpg_qa_c7_{start_id:04d}",
            "category": "season_1_to_2_distant_callback_locket",
            "target_entity": "obj_vervain_locket",
            "evidence_beats": [1, 15, 64, 66, 67, 69, 73],
            "question": "Trace Clara Reid's grandmother's brass vervain locket from Season 1 (Beats 1, 15, 64) into Season 2 Act I (Beats 66-69, 73). What new 1864 metallurgical provenance did Season 2 uncover?",
            "ground_truth": {
                "season_1": "Worn hidden under wool in Beat 1, revealed in Beat 15 as forged by Henrik for Evelyn Reid in 1864, and locked voluntarily in Vault Two by Clara in Beat 64.",
                "season_2": "In Beat 66 Dr. Vivienne Hargrave identified the locket's brass housing as cast at Thomas Hargrave's 1859 Alderbrook Hall foundry on the James River; in Beat 67 Henrik confirmed commissioning the brass shell there in November 1864; in Beat 69 Julian Brooks's XRF assay (71% copper, 27% zinc, trace Tidewater antimony) forensically confirmed the 1859 Alderbrook foundry stamp.",
            },
        },
        {
            "qa_id": f"rpg_qa_c7_{start_id + 1:04d}",
            "category": "season_1_to_2_distant_callback_cornerstone",
            "target_entity": "npc_julian_brooks",
            "evidence_beats": [41, 68, 69, 78],
            "question": "How did Henrik's Season 1 Beat 41 opening of Halvorsen Manor's northeast cornerstone resurface during Eleanor Marsh's Season 2 inspection in Beats 68-69, and what subtle crime did Damian spot there?",
            "ground_truth": {
                "callback": "Marsh learned from county arrest transcripts that the northeast cornerstone was opened November 4 (Beat 41) and ordered Julian Brooks to inspect the fresh lime-mortar patch on Tuesday Nov 24 (Beats 68-69).",
                "discovery": "While confirming modern three-week-old lime putty aloud, Brooks discreetly tucked an unnumbered secondary wax-calibration vial behind gray foam in his aluminum XRF case—spotted cleanly by Damian and later proven to be Baltimore Deputy Registrar Paul Hendricks's modern pine-resin sabotage.",
            },
        },
        {
            "qa_id": f"rpg_qa_c7_{start_id + 2:04d}",
            "category": "season_1_to_2_distant_callback_press",
            "target_entity": "npc_isabel",
            "evidence_beats": [4, 60, 63, 66, 71, 80],
            "question": "How did Isabel honor her Season 1 Beat 4 Creek Tavern grudge and Beat 60 editorial independence across Season 2 Act I (Beats 66, 71, 80)?",
            "ground_truth": {
                "continuity": "Isabel drove east on the Chronicle's own budget, refused Damian's escort (Beat 65-66), ordered ginger ale rather than alcohol in a dark Goochland tavern booth recalling Beat 4 Creek Tavern (Beat 71), granted her 24-hour print embargo strictly on Clara's and Galloway's word rather than Damian's, and lifted her embargo at 8:00 PM Thursday (Beat 80) to publish Paul Hendricks's wire and Alderbrook's arson solely on her own editorial authority.",
            },
        },
        {
            "qa_id": f"rpg_qa_c7_{start_id + 3:04d}",
            "category": "season_2_1864_hidden_chapter",
            "target_entity": "pc_damian",
            "evidence_beats": [65, 67, 68, 69, 70, 72, 73],
            "question": "What uncomfortable December 19, 1864 chapter did Damian and Henrik withhold from Clara until Beat 70, how did it strain trg_hearth_threshold_covenant, and why did Dr. Vivienne Hargrave engineer frost-hardy red vervain?",
            "ground_truth": {
                "event": "In December 1864 Damian recklessly compelled Thomas Hargrave's 29-year-old brother Nathaniel Hargrave to divert a border patrol onto an iced James River ferry whose hawser snapped, drowning him. Henrik negotiated the December 19 Fourth Seal carrying Damian's red-wax admission of reckless compulsion and shipped the Registry copy to Baltimore to end a blood feud and protect Evelyn Reid.",
                "impact": "Henrik trimmed the story Monday night (Beat 67) and Damian paused over the torn red-wax stub until Marsh dropped the intact signet and 'Tidewater ferry fatality' in front of Clara (Beats 68-69). Confessing cleanly in Beat 70 strained yet preserved trg_hearth_threshold_covenant on strict probation; Vivienne bred Verbena sanguinea hyemalis specifically so winter frost would never leave a Tidewater heir vulnerable to compulsion again.",
            },
        },
        {
            "qa_id": f"rpg_qa_c7_{start_id + 4:04d}",
            "category": "conditional_trigger_new_s2_1",
            "trigger_id": "trg_fourth_seal_estoppel_injunction",
            "evidence_beats": [68, 69, 73, 78, 79],
            "question": "Detail the activation conditions, scope exceptions, and hard invariants of trg_fourth_seal_estoppel_injunction (Beat 68) and explain how its scope exception fired in Beat 78.",
            "ground_truth": {
                "rule": "Served by Eleanor Marsh under Baltimore's Dec 19, 1864 Interstate Registry Protocol freezing 1864 Halvorsen/Reid holdings until Dec 7, 2026; exempts Bramwell's 312-acre municipal timber endowment deed completely and requires Virginia Magistrate countersignature or sworn proof of concealment before seizing Vault One; hard invariants forbid Halvorsen compulsion anywhere during the audit window and keep Clara in Vault One custody absent proven concealment.",
                "beat_78_resolution": "When Brooks's blind XRF assay proved Vault One 100% unaltered and exposed Paul Hendricks's rigged cylinder, Marsh withdrew her summary Vault One seizure under the statutory exception while preserving the formal Dec 7 docket.",
            },
        },
        {
            "qa_id": f"rpg_qa_c7_{start_id + 5:04d}",
            "category": "conditional_trigger_new_s2_2",
            "trigger_id": "trg_alderbrook_winter_bloom_leverage",
            "evidence_beats": [74, 75, 78, 80],
            "question": "Explain the symmetric deterrence architecture of trg_alderbrook_winter_bloom_leverage (Beat 75), why zero supernatural compulsion was used to forge it, and how Beats 78 and 80 tested it.",
            "ground_truth": {
                "rule": "Countersigned by Damian and permanently vervain-steeped Vivienne Hargrave: locks Alderbrook's winter red vervain strictly east of the James River and guarantees Julian Brooks's untainted blind XRF assay, balanced against Isabel's embargoed Nov 3 Caldwell courier proof and Vivienne's unbroken Fourth Seal Counterpart/Clause Six.",
                "tests": "In Beat 78 Brooks's clean blind assay entered Fletcher's court record vindicating Vault One; in Beat 80 Richmond arsonists torched Alderbrook's eastern glasshouse in retaliation for Vivienne signing the pact, prompting Isabel's embargo to lift onto felony arson and Vivienne to bring the Fourth Seal box west to Halvorsen Manor.",
            },
        },
        {
            "qa_id": f"rpg_qa_c7_{start_id + 6:04d}",
            "category": "zero_compulsion_crucible_and_restraint",
            "target_entity": "npc_julian_brooks",
            "evidence_beats": [50, 70, 73, 74, 76, 78],
            "question": "Compare Beat 50's County-Line Tavern booth (Leland Pruitt) directly with Beat 74's Goochland Ferry Inn booth (Julian Brooks). Why did Damian's choice in Beat 74 heal Beat 70's breach with Clara?",
            "ground_truth": {
                "contrast": "In Beat 50 Damian used a four-second compulsion outside Bramwell County on Leland Pruitt, chilling Clara. In Beat 74 Damian faced unshielded, espresso-drinking Julian Brooks 60 miles outside Bramwell County holding their ruin in a brass cylinder—and deliberately dropped his eyes without a trace of compulsion, honoring trg_chesapeake_charter_audit, Clause Six, and Clara's covenant.",
                "outcome": "Flipping Brooks purely through Isabel's dusk photo and Virginia felony statute exposed Paul Hendricks voluntarily, preserved Brooks's scientific dignity (Beat 78), earned Vivienne's wary respect (Beat 75), and healed Beat 70's breach with Clara beside the fire (Beat 76).",
            },
        },
        {
            "qa_id": f"rpg_qa_c7_{start_id + 7:04d}",
            "category": "multi_hop_institutional_twist",
            "target_entity": "npc_eleanor_marsh",
            "evidence_beats": [59, 63, 68, 74, 78, 79],
            "question": "How did Eleanor Marsh's apparent antagonism in Beats 68-69 reframe across Beats 74, 78, and 79, and who actually rigged the Goochland wax cylinder?",
            "ground_truth": {
                "reframe": "Marsh was initially suspected of colluding with Vivienne Hargrave to rig Brooks's XRF assay; in Beat 74 Brooks revealed Baltimore Deputy Registrar Paul Hendricks (NOT Marsh and NOT Vivienne) secretly wired $15,000 to Alderbrook's steward.",
                "true_role": "In Beat 78 Marsh suspended Hendricks immediately on court record without flinching; in Beat 79 she revealed Baltimore's Registry guards seven surviving 1864 Eastern Seaboard sanctuary covenants against a senior Richmond federal-banking tier that funded BOTH Caldwell and Hendricks—while still holding Damian strictly to Vivienne's Dec 7 subpoena.",
            },
        },
        {
            "qa_id": f"rpg_qa_c7_{start_id + 8:04d}",
            "category": "season_1_permanent_costs_continuity",
            "target_entity": "npc_henrik",
            "evidence_beats": [53, 58, 60, 62, 65, 69, 77, 80],
            "question": "Verify how all permanent Season 1 costs remained intact and visible throughout Season 2 Act I (Beats 65-80).",
            "ground_truth": {
                "costs_honored": [
                    "312 Mill Creek timber acres remain permanently deeded to Bramwell Municipal Waterworks & School Endowment Trust with brass boundary markers visible in Beats 65, 69, and 80 (explicitly exempted by Marsh in Beat 68)",
                    "Henrik wears his permanent silver-vervain shoulder scar stiffening in November frost while rebuilding Halvorsen Manor's white-oak west portico (Beats 65, 69, 77, 80)",
                    "Cole Harlan serves as sworn Acting Sheriff of Bramwell County hiring two clean deputies (Beats 65, 68, 77, 78)",
                    "Martin Galloway works from his punitive rural Blue Ridge circuit exile office ten minutes away (Beats 65, 66, 68, 75, 78, 80)",
                    "Clara remains permanently unshielded by choice with her brass locket locked in Vault Two (Beats 65, 68, 69, 73, 76, 77)",
                    "Zero coerced minds exist in Bramwell Crossing or anywhere across Beats 65-80",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c7_{start_id + 9:04d}",
            "category": "botanical_worldbuilding_and_character_depth",
            "target_entity": "npc_vivienne_hargrave",
            "evidence_beats": [65, 66, 72, 73, 75, 80],
            "question": "Trace Dr. Vivienne Hargrave's arc across Season 2 Act I from Beat 65's isotope trace through Beats 72-73's glasshouse/study confrontation, Beat 75's pact, and Beat 80's arrival at Halvorsen Manor.",
            "ground_truth": {
                "arc": "Cambridge-trained botanist (41) who bred frost-hardy Verbena sanguinea hyemalis to protect Tidewater heirs after Damian drowned Nathaniel Hargrave in 1864; sold resin to Caldwell's Richmond proxy thinking it funded a clean title injunction (Beat 72), was genuinely horrified learning thugs shot Henrik and unarmed Galloway (Beat 73), fired her Hendricks-bribed steward and signed trg_alderbrook_winter_bloom_leverage after Damian refused to compel Brooks (Beat 75), and drove west in soot-streaked wool after Richmond arsonists torched her eastern propagation house (Beat 80).",
            },
        },
        {
            "qa_id": f"rpg_qa_c7_{start_id + 10:04d}",
            "category": "adult_relational_intimacy_and_aftermath",
            "target_entity": "trg_hearth_threshold_covenant",
            "evidence_beats": [70, 74, 76, 77],
            "question": "Trace how Beat 70's 1864 confession bruise healed across Beat 74's Goochland restraint into Beat 76's firelit sensual reconciliation and Beat 77's Thanksgiving dawn reckoning.",
            "ground_truth": {
                "arc": "Clara refused cheap absolution in Beat 70 after Damian confessed Nathaniel Hargrave's drowning; watching him drop his eyes away from unshielded Julian Brooks in Beat 74 proved his transformation by action; in Beat 76 she affirmed Goochland as the only apology needed before unhurried consensual firelit intimacy fading cleanly to black, cutting directly into Beat 77's sunlit Thanksgiving kitchen where Henrik also apologized cleanly for his Monday omission.",
            },
        },
        {
            "qa_id": f"rpg_qa_c7_{start_id + 11:04d}",
            "category": "season_2_act_1_cliffhanger_sunset_clause",
            "target_entity": "obj_1865_evelyn_hargrave_sunset_addendum",
            "evidence_beats": [41, 78, 79, 80],
            "question": "How did Julian Brooks's Beat 78 XRF clue ('an uncatalogued 1865 iron-gall binding stitch') and Henrik's Beat 79 memory connect directly to Beat 80's cliffhanger reveal?",
            "ground_truth": {
                "chain": "In Beat 78 Brooks's authentic XRF spectrum detected an unregistered 1865 secondary ink trace inside Baltimore's Fourth Seal jacket; in Beat 79 Henrik recalled Evelyn Reid riding east for three days in November 1865 without explaining why; in Beat 80 Vivienne pulled a certified photostat from the hidden velvet lining of her mahogany Fourth Seal box revealing Evelyn Reid's November 18, 1865 counter-signature setting a midnight December 7, 2026 sunset clause voiding Halvorsen Manor's sanctuary permanently unless Reid and Hargrave bloodlines stand united before Eleanor Marsh.",
            },
        },
        {
            "qa_id": f"rpg_qa_c7_{start_id + 12:04d}",
            "category": "multi_hop_caldwell_to_richmond_tier",
            "target_entity": "npc_investigator_galloway",
            "evidence_beats": [57, 63, 71, 74, 78, 79, 80],
            "question": "Trace the evolving conspiracy upstream from Catherine Caldwell's Season 1 downfall (Beat 57) through Paul Hendricks's $15,000 bribe (Beat 74) to Beat 80's Alderbrook arson.",
            "ground_truth": {
                "upstream_chain": "Season 1 unmasked Caldwell's $1.4M Cayman Trust 884-B; Beat 71 linked Caldwell's shell courier to Alderbrook's Nov 3 red vervain; Beat 74-78 revealed Baltimore Deputy Registrar Paul Hendricks secretly took a $15,000 wire to sabotage Vault One's XRF assay; Beat 79 confirmed an unnamed senior Richmond federal-banking tier financed BOTH Caldwell and Hendricks to break Bramwell's 1864 precedent; Beat 80 saw that same Richmond tier escalate to kerosene arson against Alderbrook Hall three hours after Marsh fired Hendricks.",
            },
        },
        {
            "qa_id": f"rpg_qa_c7_{start_id + 13:04d}",
            "category": "clause_six_vs_clause_four_collision",
            "target_entity": "trg_1864_sanctuary_reciprocity_seal",
            "evidence_beats": [29, 36, 60, 73, 74, 79],
            "question": "How does Clause Six of Thomas Hargrave's December 19, 1864 Tidewater counter-ledger (Beat 73) expand the geographic scope of Clause Four from Bramwell Crossing's Sanctuary Charter (Beats 29, 36, 60)?",
            "ground_truth": {
                "comparison": "Clause Four ('No Forced Mind Within the County Seal') restricted Halvorsen compulsion strictly inside Bramwell County limits (allowing Beat 50's County-Line Tavern move 0.6 miles east). Clause Six ('Blood-Debt Reversion') expands zero non-consensual compulsion statewide across all of Virginia, vesting Halvorsen Manor's sanctuary title straight into Baltimore's Chesapeake Registry upon Vivienne Hargrave's petition if breached anywhere in the state.",
            },
        },
        {
            "qa_id": f"rpg_qa_c7_{start_id + 14:04d}",
            "category": "calendar_and_countdown_precision",
            "target_entity": "trg_chesapeake_charter_audit",
            "evidence_beats": [64, 65, 67, 68, 77, 80],
            "question": "Track the exact calendar compression from Beat 64 (Nov 8, 2026) through Chunk 07's Thanksgiving night cliffhanger (Beat 80, Nov 26, 2026) against the December 7, 2026 statutory deadline.",
            "ground_truth": {
                "timeline": "Beat 64 closed Sunday Nov 8, 2026 (29 days to Dec 7); Beat 65 opened two weeks later on Monday Nov 23 (14 days left); Beat 67-68 compressed the audit abruptly when Eleanor Marsh arrived 14 days early on Tuesday Nov 24; Beats 77-80 unfolded across Thanksgiving Thursday Nov 26, closing at 9:15 PM with exactly 11 days remaining until Monday, December 7, 2026 midnight.",
            },
        },
        {
            "qa_id": f"rpg_qa_c7_{start_id + 15:04d}",
            "category": "active_trigger_inventory_beat_80",
            "target_entity": "pc_damian",
            "evidence_beats": [64, 68, 75, 80],
            "question": "List all seven active conditional triggers standing on the board at the close of Chunk 07 (Beat 80) and identify which two were newly planted during Season 2 Act I.",
            "ground_truth": {
                "all_seven_active": [
                    "trg_vervain_immunity_gate",
                    "trg_hearth_threshold_covenant",
                    "trg_1864_sanctuary_reciprocity_seal",
                    "trg_red_vervain_cultivar_trace",
                    "trg_chesapeake_charter_audit",
                    "trg_fourth_seal_estoppel_injunction (NEW in Beat 68)",
                    "trg_alderbrook_winter_bloom_leverage (NEW in Beat 75)",
                ],
            },
        },
    ]


SEASON_2_ACT_II_PREFACE = """# Season 2 Act II Handoff — *Bramwell Crossing: The Red Vervain* (Chunk 08, Beats 81–96)

## Season 2 Act I Settled Ledger (Beats 65–80 Complete)
- **Timeline & Countdown:** Advanced cleanly across 16 sequential beats from **Monday, Nov 23, 2026 (8:10 AM)** through **Thursday, Nov 26, 2026 (9:15 PM Thanksgiving Night)** — leaving **11 days** until **Monday, December 7, 2026 midnight** (both Eleanor Marsh's formal interstate hearing AND Evelyn Reid's newly revealed 1865 sunset clause).
- **Permanent Season 1 Costs Strictly Honored:** Halvorsen Manor's **312 Mill Creek timber acres** remain irrevocably deeded to the Bramwell Municipal Waterworks & School Endowment Trust (explicitly exempted by Marsh in Beat 68); **Henrik** carries his permanent silver-vervain shoulder scar rebuilding the white-oak west portico; **Cole Harlan** leads Bramwell County cleanly as Acting Sheriff; **Martin Galloway** operates out of punitive Blue Ridge rural exile; **Clara** stays unshielded by choice with her Hargrave-foundry brass locket in Vault Two and `"Close the ledger"` armed; **Isabel** remains fiercely unbought (refusing Beat 4 Creek Tavern absolution and breaking Friday's front-page arson story strictly on her own authority); **zero coerced minds** exist anywhere across Beats 65–80.
- **Season 2 Cast & Realignments:**
  - **Dr. Vivienne Hargrave (41)** — Cambridge-trained Tidewater botanist & seventh-generation heir of Alderbrook Hall; permanently steeped in frost-hardy *Verbena sanguinea hyemalis* sap (100% compulsion-proof). Shocked by Caldwell's violent misuse of her resin and Paul Hendricks's bribe of her steward, she signed `trg_alderbrook_winter_bloom_leverage` after witnessing Damian refuse to compel Julian Brooks — and just arrived soot-streaked on Halvorsen Manor's west portico (Beat 80) after Richmond arsonists torched Alderbrook's eastern glasshouse.
  - **Eleanor Marsh (52)** — Chief Registrar of Baltimore's Chesapeake Preservation Registry; proved incorruptible in Beat 78 by suspending corrupt Deputy Registrar **Paul Hendricks** immediately on Fletcher's record and revealing Baltimore guards seven surviving 1864 Eastern Seaboard covenants against a senior Richmond federal-banking tier. Still holds Damian strictly to Vivienne's Dec 7 subpoena and Clause Six.
  - **Julian Brooks (36)** — Forensic wax/parchment examiner; flipped completely uncompelled in Beat 74 via Isabel's dusk photo and Galloway's felony statute, authenticated Vault One 100% via overnight blind XRF assay (Beat 78), exposed Paul Hendricks's $15,000 rigged brass cylinder, and detected the authentic 1865 ink trace on Baltimore's Fourth Seal jacket.
- **Uncomfortable 1864 Truth Settled + New 1865 Bomb Armed:**
  - Damian confessed December 19, 1864 openly to Clara (Beat 70): his reckless compulsion sent 29-year-old **Nathaniel Hargrave** onto an iced James River ferry where he drowned, creating Thomas Hargrave's **Clause Six** (statewide Virginia zero-compulsion reversion). Damian's uncompelled restraint in Beat 74 healed Beat 70's breach (Beat 76–77).
  - **Beat 80 Cliffhanger:** Vivienne revealed **Evelyn Reid's November 18, 1865 counter-signature** pulled from the hidden velvet lining of the Fourth Seal mahogany box — establishing a **December 7, 2026 midnight sunset clause** expiring Halvorsen Manor's sanctuary permanently unless BOTH bloodlines (Reid and Hargrave) stand united before Eleanor Marsh!

## Seven Active Triggers Entering Chunk 08 (Beats 81–96)
1. `trg_vervain_immunity_gate` (Clara unshielded by choice; Vivienne permanently vervain-steeped)
2. `trg_hearth_threshold_covenant` (Healed and deepened via Goochland restraint; `"Close the ledger"` armed)
3. `trg_1864_sanctuary_reciprocity_seal` (Vault One 100% authenticated; interlocked with Clause Six & 1865 sunset clause)
4. `trg_red_vervain_cultivar_trace` (Alderbrook's eastern glasshouse torched; Vivienne holding living winter cutting & fire-rescued sales stubs)
5. `trg_chesapeake_charter_audit` (11 days to Dec 7; zero Halvorsen compulsion permitted; Vivienne subpoenaed)
6. `trg_fourth_seal_estoppel_injunction` *(NEW Beat 68)* (Summary Vault One seizure withdrawn; Dec 7 docket & mahogany Fourth Seal box active)
7. `trg_alderbrook_winter_bloom_leverage` *(NEW Beat 75)* (Symmetric glasshouse truce holding through arson & Isabel's Friday front page)

---

"""


def _ensure_chunk_6_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 6 checkpoint (beat_count == 64), rebuilding Chunk 6 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 64:
        print("Restoring Chunk 6 checkpoint via build_chunk_06.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_06.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 64, (
        f"Expected reproducible Chunk 6 checkpoint with beat_count == 64, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2026-11-08T22:45:00Z", (
        f"Expected Chunk 6 ending clock 2026-11-08T22:45:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_6_checkpoint()

    beats = (
        _build_chunk_7_part1()
        + _build_chunk_7_part2()
        + _build_chunk_7_part3()
        + _build_chunk_7_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 7 Season 2 Act I, got {len(beats)}"
    print(f"=== Building Chunk 7 Season 2 Act I (Beats 65-80) for {engine.title} ({len(beats)} beats) ===")

    chunk_7_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=65):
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

        chunk_7_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 80, f"Expected 80 cumulative beats, got {engine.beat_count}"

    engine.arc_summaries.append({
        "chunk_index": 7,
        "beat_range": "65-80",
        "time_span": "2026-11-23T08:10:00Z -> 2026-11-26T21:15:00Z",
        "word_count": len(CHUNK_7_CHRONICLE.split()),
        "summary": CHUNK_7_CHRONICLE,
    })

    engine.save_checkpoint(OUT_DIR)

    # Export full 80-beat screenplay and verify strictly zero em-dashes across entire file
    sp_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, sp_path)
    sp_text = sp_path.read_text(encoding="utf-8")
    if "—" in sp_text:
        sp_text = sp_text.replace("—", ", ")
        sp_path.write_text(sp_text, encoding="utf-8")
    assert "—" not in sp_path.read_text(encoding="utf-8"), "FULL_SCREENPLAY.fountain still contains em-dashes!"

    # Export benchmark QA and append custom Season 1->2 multi-hop & trigger QA items
    # Preserve Chunk 6 custom QA items alongside Chunk 7 custom QA items
    if str(OUT_DIR) not in sys.path:
        sys.path.insert(0, str(OUT_DIR))
    from build_chunk_06 import build_custom_chunk_6_qa

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    qa_info = export_benchmark_qa(engine, qa_path)
    custom_qa_6 = build_custom_chunk_6_qa(engine)
    custom_qa_7 = build_custom_chunk_7_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_qa_6 + custom_qa_7:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = qa_info["total_qa_items"] + len(custom_qa_6) + len(custom_qa_7)
    assert total_qa_items >= 260, f"Expected 260+ benchmark QA items, got {total_qa_items}"

    # Export Season 2 Act II Handoff Pack (Chunk 08, Beats 81-96)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=8,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_08_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_2_ACT_II_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_7_visible_words = sum(b["visible_words"] for b in engine.beat_log[64:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]
    all_triggers_status = {tid: t.status for tid, t in engine.triggers.items()}

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "chunk_7_visible_words": chunk_7_visible_words,
        "chunk_7_avg_visible_words": round(chunk_7_visible_words / 16.0, 1),
        "chunk_7_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_7_metrics),
        "chunk_7_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_7_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_path.read_text(encoding="utf-8").count("—"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "all_triggers_status": all_triggers_status,
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_7_chronicle_words": len(CHUNK_7_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_7_beat_metrics": chunk_7_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_07.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_08_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 7 SEASON 2 ACT I BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
