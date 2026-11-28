"""Build Chunk 5 (Beats 41-52) for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 4 checkpoint (`beat_count == 40` via
`RPGStateEngine.load_checkpoint(OUT_DIR)` -- automatically rebuilding Chunk 4
if needed), validates every new beat (Beats 41-52) with zero errors, zero
warnings, 350-500 visible screenplay words, and >=0.80 dialogue ratio, folds
world/mind/narrative state deterministically, appends a ~120-word Chunk 5
chronicle summary to `engine.arc_summaries`, and exports:
  - world_state.json (52 cumulative beats)
  - beats.jsonl (52 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 52 beats, zero em-dashes)
  - benchmark_qa.jsonl (165+ cumulative multi-hop, trigger-collision & Beat 1-16 callback QA items)
  - chunk_06_handoff.md (Season 1 Finale handoff pack for Beats 53-64)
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


def build_chunk_5_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return the 12 sequential (player_move, beat_json) pairs for Chunk 5 (Beats 41-52)."""

    # =========================================================================
    # BEAT 41: Mortar of Sixty-Four (Wednesday 5:12 AM)
    # =========================================================================
    move_41 = (
        "Driving fast through the freezing pre-dawn fog back to Halvorsen Manor, I set a brass "
        "storm lantern squarely beside the northeast limestone foundation at five-twelve Wednesday "
        "morning with two hours and three minutes left until seven-fifteen court. Handing Henrik "
        "an iron masonry chisel without a flicker of old fraternal mockery, I step back beside "
        "Clara while she holds Sheriff Martha's tarnished eighteen sixty-four brass portrait tin "
        "and tell Henrik calmly that the Unshielded Threshold Covenant covers both of us, so "
        "whatever Evelyn Reid sealed behind that stone in November sixty-four comes out into "
        "clean light right now."
    )
    beat_41 = {
        "turn_metadata": {
            "beat_id": 41,
            "scene_title": "Mortar of Sixty-Four",
            "location_id": "loc_halvorsen_manor_cornerstone",
            "in_world_timestamp": "2026-11-04T05:12:00Z",
            "in_world_day_label": "Wednesday, Nov 04, 2026 | 5:12 AM",
        },
        "author_simulation": {
            "time_step_duration": "27 minutes",
            "calendar_check": "Advances monotonically +27m from 2026-11-04T04:45:00Z to 2026-11-04T05:12:00Z (Wednesday pre-dawn, 2h 03m before 7:15 AM adjudication); relocates Damian, Clara, and Henrik from Bramwell Courthouse steps to Halvorsen Manor's northeast cornerstone.",
            "why_cut_here": "Pays off Beat 40's cliffhanger immediately by opening the 1864 cornerstone mortar, revealing Evelyn Reid's third diary page and Beat 15's true origin of Clara's forged brass vervain locket, planting trg_evelyn_cornerstone_reid_veto, and delivering sharp emotional friction as Clara refuses to let Henrik's protective secrecy pass unchallenged.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants the unedited truth of Evelyn Reid's 1864 sacrifice from Henrik before staking her name in court; Henrik wants both Clara and Damian to see Evelyn's exact ink without tearing their fragile alliance apart; Damian wants every hidden 1864 clause out in daylight before 7:15 AM.",
                    "what_if_they_fail": "Walking into 7:15 AM court blind to the cornerstone rider leaves Catherine Caldwell room to ambush their legal standing even if fidei commissum lands.",
                    "why_now": "123 minutes remain until Arthur Penn swears formal courtroom oath at 7:15 AM and armed State Marshals cross the county line at 7:00 AM.",
                },
                "value_charge_flip": "fraternal_secrecy: concealed -> cracked_open_under_oath",
                "active_opposition_and_clock": "2h 03m to Wednesday 7:15 AM Final Forfeiture Adjudication; State Marshals Roy Bledsoe and Nadine Kowalski approaching Bramwell County line for 7:00 AM.",
                "someone_behaves_badly": "Clara cuts straight through Henrik's solemn apology, calling out his 160-year protective silence as polite control wearing a nicer wool coat than Damian's old tricks.",
            },
            "core_problem": "Henrik believed shielding Damian and Clara from the price Evelyn Reid paid in 1864 was noble stewardship; Clara insists that withholding a family sacrifice strips the living heir of informed consent.",
            "pressure_and_dilemma": "Unsealing Evelyn's third diary page gives Clara an unstoppable Reid-bloodline mandate against Catherine Caldwell, yet it binds both Halvorsen brothers permanently to full timber-acre restitution and absolute county-seal restraint.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded in pre-dawn frost while learning why Evelyn explicitly asked Henrik to forge her brass vervain locket in Beat 15's distant backstory.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan is off-screen preparing Courthouse morning security ahead of the 7:00 AM State Marshals arrival.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Henrik fulfills the challenged 1864 transparency clause by breaking the mortar himself, colliding directly with Evelyn's newly unsealed cornerstone mandate.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Arthur Penn is off-screen rehearsing his sworn courtroom testimony with Catherine Caldwell, poised to bypass this trigger at 7:15 AM via its courtroom-oath exception.",
                },
                {
                    "trigger_id": "trg_hollis_chain_of_custody_tell",
                    "status": "active_latent",
                    "targets": ["npc_clerk_hollis"],
                    "interaction_or_collision": "Two hours and three minutes remain until scheduled automatic expiry at Wednesday 7:15 AM adjudication.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "COLLISION ARMED: Evelyn's newly unsealed third diary page activates trg_evelyn_cornerstone_reid_veto directly atop the 1864 Sanctuary Charter.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "NEW TRIGGER PLANTED: Unsealing Evelyn Reid's third 1864 diary page activates her sworn cornerstone bloodline mandate, vesting exclusive sanctuary custody in Clara Reid upon proven Caldwell self-dealing provided both Halvorsens honor zero county-seal compulsion and timber restitution.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Evelyn Reid voluntarily ceded her family's 312 Mill Creek timber acres to Judge Thomas Caldwell in November 1864 to save both Halvorsen brothers from the gallows after the cellar fire",
                        "Evelyn personally asked Henrik to forge the brass vervain locket (Beat 15) so her descendants would always face immortals with clear, uncompelled minds",
                        "Presenting the brass portrait tin and Evelyn's third diary page beside the original Charter vests exclusive Reid-line sanctuary stewardship in Clara once Caldwell's $40M profit conflict is proven",
                    ],
                    "falsely_believes": [
                        "Caldwell has no further leverage once her Caldwell-line standing is stripped at 7:15 AM"
                    ],
                    "hides": [
                        "Deep ache realizing Evelyn traded three hundred acres of Reid land for two strangers who still kept secrets from her descendant"
                    ],
                    "must_not_know": [
                        "Catherine Caldwell already briefed Richmond banker Leland Pruitt to threaten Bramwell Crossing's municipal waterworks bond if the Charter survives"
                    ],
                    "nested_tom": [
                        "Clara sees Henrik expects anger and gives him clean, unforgiving clarity instead so he never hides behind noble silence again"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "The last 1864 secret he carried for 160 years is finally laid bare in Evelyn Reid's own iron-gall ink",
                        "Clara just drew a permanent line against protective paternalism from either brother",
                    ],
                    "falsely_believes": [
                        "Winning at 7:15 AM will give them breathing room before Richmond reacts"
                    ],
                    "hides": [
                        "Quiet relief that Damian stood beside him without sarcasm as the mortar broke"
                    ],
                    "must_not_know": [
                        "Marshal Roy Bledsoe and Marshal Nadine Kowalski carry an unnotarized seizure order aimed at Clara's brass portrait tin"
                    ],
                },
                "npc_catherine_caldwell": {
                    "knows": [
                        "Arthur Penn is dressed, sober, and briefed to testify smoothly under sworn courtroom oath at 7:15 AM",
                        "Two armed Virginia State Heritage Marshals arrive at Bramwell Courthouse at 7:00 AM sharp",
                    ],
                    "falsely_believes": [
                        "Halvorsen Manor's cornerstone held nothing but sentimental family letters"
                    ],
                    "hides": [
                        "A contingency phone call scheduled with Richmond banker Leland Pruitt if Magistrate Fletcher hesitates"
                    ],
                    "must_not_know": [
                        "Clara Reid now holds Evelyn Reid's third 1864 diary page and Martin Galloway holds a photograph of her 9:30 PM meeting with Pruitt"
                    ],
                },
            },
            "cause_and_effect": "Beat 40 (Martha's jail note exposed Evelyn Reid's third diary page in Halvorsen Manor's northeast cornerstone) -> Because Henrik breaks the 1864 mortar under the Unshielded Threshold Covenant, Clara reads Evelyn's exact sacrifice of the 312 Reid timber acres and the true origin of her forged brass locket -> trg_evelyn_cornerstone_reid_veto activates live, arming Clara with sole bloodline stewardship for 7:15 AM court while stripping away Henrik's last excuse for secrecy.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Weep dramatically over her ancestor's romance and instantly hug Henrik in forgiveness.",
                    "original_chosen_reaction": "Read Evelyn's tight nineteenth-century prose with brisk archivist accuracy, note that Elias Penn's stolen 312 acres were actually Evelyn's sacrifice, and sharply rebuke Henrik for equating secrecy with protection before pocketing the oilcloth cleanly for court.",
                    "new_light_reframe": "Connects Beat 15's forged brass locket and Beat 22's 312 forged timber acres into one devastating historical spine.",
                    "voice_fingerprint_check": "Exact archival phrasing, zero melodrama, cool moral spine.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Deliver a self-pitying speech begging Clara for mercy.",
                    "original_chosen_reaction": "Break the lime mortar cleanly in three measured blows, hand over the waxed packet untouched, and absorb Clara's rebuke straight-backed without offering a single excuse.",
                    "new_light_reframe": "Shows earned growth in Henrik: real accountability instead of solemn martyrdom.",
                    "voice_fingerprint_check": "Spare, exact nineteenth-century gravity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unexpected stillness replacing old fraternal resentment as he realizes Evelyn Reid did not merely rescue Henrik; she bought both brothers' lives with her own family's timberland.",
                    "whole_life_pressure": "Freezing pre-dawn mist is turning to white rime on the manor gravel, and the courthouse sits twelve minutes down Mill Creek Road.",
                    "sensory_perceptions": {
                        "sight": "Amber lantern light across chipped 1864 limestone mortar, a yellowed oilcloth packet resting in Clara's fingers beside the tarnished brass portrait tin.",
                        "hearing": "Three clean rings of iron chisel against lime mortar and the dry crackle of waxed linen unfolding.",
                        "touch_and_kinesthetics": "Cold fog along his wool cuffs and smooth healing skin beneath his left sleeve.",
                        "smell": "Crushed lime dust, beeswax, frost-rimed boxwood, and old cedar oil.",
                        "taste": "Sharp winter air.",
                    },
                    "triggered_memories": [
                        "Standing sullenly on the Mill Creek road in November 1864 assuming Henrik had simply out-argued Judge Caldwell, never guessing Evelyn Reid signed away her own birthright to keep them breathing."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, attentive gravity",
                        "hidden_underlying_emotion": "Sober gratitude colliding with fierce resolve to repay Evelyn's ledger in daylight",
                    },
                    "needs": [
                        "Get Clara, Henrik, and Evelyn's third diary page safely onto Galloway's exhibit table before 7:15 AM",
                        "Respect Clara's newly claimed Reid-line stewardship without trying to steer her",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A century and a half of guarded guilt lifting painfully as the stone cracks open.",
                    "whole_life_pressure": "His car engine is still ticking warm in the gravel drive; every minute spent talking trims their margin before the 7:00 AM marshals arrive.",
                    "sensory_perceptions": {
                        "sight": "Dust falling off the hollow niche behind the northeast ashlar block and Evelyn's clean copperplate script catching lantern light.",
                        "hearing": "Clara's crisp, unforgiving voice slicing through the dawn silence.",
                        "touch_and_kinesthetics": "Chalky lime powder dusting his palms and the cold steel chisel shaft.",
                        "smell": "Old beeswax, wet limestone, and frost.",
                        "taste": "Dry iron.",
                    },
                    "triggered_memories": [
                        "Hammering the thin brass bezel of Evelyn's locket in a cramped forge behind the carriage house while she packed crushed vervain leaf into the recess."
                    ],
                    "emotions": {
                        "surface_emotion": "Austere, unblinking accountability",
                        "hidden_underlying_emotion": "Raw sting at hearing Clara compare his protective silence to Damian's old games, because he knows she is right",
                    },
                    "needs": [
                        "Let Clara read every word unedited",
                        "Commit openly to returning the 312 timber acres and honoring Reid-line stewardship",
                    ],
                    "intentions": "Crack the mortar cleanly, hand Clara the oilcloth packet, explain Evelyn's exact request regarding the locket without self-defense, and drive straight to Bramwell Courthouse.",
                    "internal_monologue": "She is right. Hiding a debt to keep someone comfortable is still choosing for them. Evelyn paid three hundred and twelve acres so both of us would live past sixty-four, and she asked for that brass locket so her bloodline would never kneel to either brother.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp genealogical clarity turning shock straight into tactical steel.",
                    "whole_life_pressure": "Her hands are nearly numb without gloves in the pre-dawn freeze, and she still needs to brief Isabel before Magistrate Fletcher bangs his gavel.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Reid's neat iron-gall margin signature matching the torn strip from Box 14 and the bottom hem of the Charter.",
                        "hearing": "Dry waxed linen crackling in the stillness and a rooster crowing far across Mill Creek.",
                        "touch_and_kinesthetics": "Stiff rag paper and cold oxidized brass tin balanced against her palm.",
                        "smell": "Beeswax seal, damp limestone, and freezing autumn pine.",
                        "taste": "Clean morning frost.",
                    },
                    "triggered_memories": [
                        "Sitting in her grandmother's parlor at fourteen holding that same brass locket, being told never to trade an acre of paper for a handsome man's promise."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, razor-sharp indignation",
                        "hidden_underlying_emotion": "Fierce pride discovering her great-great-grandmother out-lawyered Judge Thomas Caldwell in 1864",
                    },
                    "needs": [
                        "Establish complete honesty with Henrik before walking into court",
                        "Use Evelyn's cornerstone rider to take lawful control of the Sanctuary Charter at 7:15 AM",
                    ],
                    "intentions": "Read Evelyn's third diary page aloud, confront Henrik squarely on his secrecy, and lock the new Reid-bloodline mandate into their courtroom plan.",
                    "internal_monologue": "Three hundred and twelve timber acres. Elias Penn did not just forge a deed off a dead man; he stole the exact land Evelyn gave Judge Caldwell to buy these brothers a roof. And she asked Henrik to make my locket so no Reid would ever walk into this house blind.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_catherine_caldwell",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp prosecutorial anticipation checking her watch as sunrise approaches.",
                    "whole_life_pressure": "Leland Pruitt texted twice from Richmond confirming the $40M bond syndicate expects forfeiture ink by noon.",
                    "sensory_perceptions": {
                        "sight": "Two state marshal SUVs idling outside Bramwell Inn's brick porte-cochere.",
                        "hearing": "Diesel engines rumbling softly in the frost.",
                        "touch_and_kinesthetics": "Cold leather handle of her courtroom folio.",
                        "smell": "Diesel exhaust and steeped green vervain.",
                        "taste": "Bitter herbal tea.",
                    },
                    "triggered_memories": [
                        "Her grandfather reminding her that small-town clerks fold the second state badges walk through the door."
                    ],
                    "emotions": {
                        "surface_emotion": "Polished, wintry control",
                        "hidden_underlying_emotion": "Tight impatience to finish Penn's testimony and clear the $40M lien",
                    },
                    "needs": ["Brief Marshals Roy Bledsoe and Nadine Kowalski before entering the courthouse at 6:45 AM"],
                    "intentions": "Direct the marshals to secure the courtroom doors and block Clara Reid from placing any unverified family items onto the exhibit rail.",
                    "internal_monologue": "Arthur Penn has his sworn script cold, the marshals are wearing fresh vervain sprigs, and Martin Galloway cannot ignore sworn perjury testimony from a council chairman. By eight o'clock Halvorsen Manor belongs to Piedmont Heritage.",
                    "offscreen_activity": "At Bramwell Inn, Catherine Caldwell greets State Heritage Marshals Roy Bledsoe and Nadine Kowalski, hands Bledsoe an unnotarized evidence-containment memo targeting Clara's brass tin, and departs for Bramwell Courthouse.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR NORTHEAST CORNERSTONE - PRE-DAWN\n\n"
                "Lantern light pools over frost-rimed stone. HENRIK strikes the iron chisel three clean blows, lifts a hollow limestone wedge, and hands an untouched beeswax-sealed linen packet to CLARA. "
                + sc(
                    "W",
                    "object",
                    "obj_evelyn_third_diary_page",
                    75,
                    {
                        "ownership_possession": "npc_clara",
                        "spatial_location": "halvorsen_manor_cornerstone",
                        "physical_condition": "intact_1864_iron_gall_cornerstone_rider",
                    },
                    "Henrik breaks the 1864 northeast cornerstone mortar and hands Clara Evelyn Reid's sealed third diary page",
                )
                + "\n\n"
                "HENRIK\n"
                "November fourth, eighteen sixty-four. Exactly one hundred and sixty-two years ago today. Read her hand yourself, Clara. I will not paraphrase a single line.\n\n"
                "Clara breaks the brittle wax cleanly, tilts the rag sheet toward the brass lantern, and reads aloud without flinching.\n\n"
                "CLARA\n"
                "'Judge Thomas Caldwell demanded hanging for both Halvorsen brothers after the cellar fire. To purchase the Mill Creek Sanctuary Charter, I have this day surrendered title to my father's three hundred and twelve timber acres to the Caldwell escrow, asking only two things in return: that Henrik forge a brass vervain locket so no Reid daughter ever faces an immortal mind unguarded, and that should any Caldwell heir break faith for private gain, sole stewardship of this sanctuary passes irrevocably to my living blood upon presentation of my portrait tin, provided both brothers keep clean hands inside the county seal.' "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_evelyn_cornerstone_reid_veto",
                    75,
                    {
                        "name": "Evelyn's Cornerstone Bloodline Mandate",
                        "activation_status": "active",
                        "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                        "condition": "Unsealing Evelyn Reid's third 1864 diary page activates her sworn cornerstone rider: upon proving Caldwell commercial self-dealing and presenting Evelyn's brass portrait tin beside the Charter on the public record, lawful sanctuary custody transfers exclusively to Clara Reid, provided both Halvorsens commit to timber restitution and zero non-consensual compulsion inside Bramwell County limits.",
                        "exceptions": [
                            "Does not shield Halvorsen Manor from lawful criminal warrants for physical violence",
                            "Pauses only if Clara Reid formally revokes sanctuary in writing before a Virginia magistrate",
                        ],
                        "hard_invariants": [
                            "Any proven non-consensual compulsion by Damian or Henrik inside Bramwell County limits collapses sanctuary instantly",
                            "Establishes Clara Reid as sovereign living custodian rather than passive ward",
                        ],
                        "intensity_driver": "Unsealed at 5:12 AM Wednesday directly atop trg_1864_sanctuary_reciprocity_seal",
                        "cooldown_or_timer_hours": 48.0,
                    },
                    "Clara unseals Evelyn Reid's third 1864 diary page, activating the Cornerstone Bloodline Mandate",
                    trigger_id="trg_evelyn_cornerstone_reid_veto",
                    targets=["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                )
                + "\n\n"
                "Clara lowers the yellowed sheet slowly, turning her steady gaze straight onto Henrik. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "halvorsen_manor_cornerstone",
                        "emotional": "razor_bright_breakthrough -> fierce_unforgiving_clarity",
                        "knowledge_gained": "evelyn_ceded_312_acres_and_requested_forged_locket",
                    },
                    "Clara learns Evelyn ceded the 312 Reid timber acres and asked Henrik to forge the brass locket",
                )
                + "\n\n"
                "CLARA\n"
                "Those three hundred and twelve acres Elias Penn forged into his own pocket were my family's land, Henrik. Evelyn paid for your roof with her father's timber, asked you to forge my locket so her line could stand equal to yours, and you buried her words in lime mortar for a century.\n\n"
                "HENRIK\n"
                "She made me swear Damian would never carry that weight, Clara. He already hated himself for sixty-four. I thought keeping it silent spared both of you.\n\n"
                "CLARA\n"
                "Choosing what another adult is allowed to bear is not mercy, Henrik. It is just polite control wearing a nicer coat than Damian's old tricks. Look at me: no more vaulted kindness. From this minute forward, Evelyn's portrait tin and every 1864 ledger go onto Martin Galloway's courtroom rail under my name.\n\n"
                "HENRIK\n"
                "(meeting her gaze cleanly, bowing his head once)\n"
                "You are right, Clara. Every word of it. And if we keep this roof past sunrise, the three hundred and twelve acres go straight back onto the Reid deed where Elias Penn stole them. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {
                        "location": "halvorsen_manor_cornerstone",
                        "emotional": "stricken_cornerstone_reckoning -> humbled_open_stewardship",
                    },
                    "Henrik accepts Clara's rebuke without excuses and commits to full timber restitution",
                )
                + "\n\n"
                "CLARA\n"
                "Good. Now get the car keys, both of you. Two hours until sunrise, and Catherine Caldwell is about to learn who actually owns the signature at the bottom of that charter."
            )
        },
        "player_handoff": {
            "active_dilemma": "Evelyn's third diary page is unsealed, activating trg_evelyn_cornerstone_reid_veto and exposing the exact 1864 debt behind both the stolen 312 timber acres and Clara's forged brass locket; now you have less than two hours to reach Bramwell Courthouse before State Marshals arrive at 7:00 AM.",
            "prompt": "Fast-forward ninety-six minutes to 6:48 AM inside the Courthouse east corridor as two armed State Heritage Marshals step through the brass doors alongside Catherine Caldwell, Deputy Cole Harlan, and Isabel. How do you walk Clara cleanly past Caldwell's hallway ambush without crossing Clause Four?",
        },
    }

    # =========================================================================
    # BEAT 42: Seven O'Clock Iron (Wednesday 6:48 AM)
    # =========================================================================
    move_42 = (
        "I fast-forward ninety-six minutes to six-forty-eight Wednesday morning inside the sunlit "
        "east corridor of Bramwell Courthouse, walking calmly half a pace behind Clara and Henrik "
        "with both hands open at my sides as two armed Virginia State Heritage Marshals wearing "
        "fresh green vervain lapel pins flank Catherine Caldwell beside the oak Hearing Room doors. "
        "Spotting Deputy Cole Harlan standing stiffly by the brass rail and Isabel watching from the "
        "press alcove with her silver recorder resting visibly on her palm, I keep my voice dry and "
        "mild and ask Deputy Harlan whether Richmond marshals routinely confiscate an archivist's "
        "personal heirloom portrait tin in a public hallway without a circuit judge's warrant."
    )
    beat_42 = {
        "turn_metadata": {
            "beat_id": 42,
            "scene_title": "Seven O'Clock Iron",
            "location_id": "loc_courthouse_east_corridor",
            "in_world_timestamp": "2026-11-04T06:48:00Z",
            "in_world_day_label": "Wednesday, Nov 04, 2026 | 6:48 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 36 minutes",
            "calendar_check": "Advances monotonically +1h 36m from 2026-11-04T05:12:00Z to 2026-11-04T06:48:00Z (Wednesday morning, 27 minutes before 7:15 AM Final Forfeiture Adjudication); relocates party to Bramwell Courthouse east corridor.",
            "why_cut_here": "Collides trg_vervain_immunity_gate (marshals wearing live vervain pins blocking supernatural shortcuts) directly with trg_deputy_vervain_blindspot (firing live on open Channel One county dispatch!) while showcasing Isabel's fierce editorial independence right before the 7:15 AM courtroom doors swing open.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Catherine Caldwell wants vervain-shielded State Marshals Roy Bledsoe and Nadine Kowalski to confiscate Clara's 1864 brass portrait tin and bar her from the exhibit rail before 7:15 AM; Damian and Clara want lawful entry with Evelyn's cornerstone proof intact; Deputy Harlan wants clean Virginia procedure.",
                    "what_if_they_fail": "If Marshal Bledsoe impounds Clara's brass tin and third diary page under Caldwell's unnotarized hallway memo, Clara cannot trigger trg_evelyn_cornerstone_reid_veto on the courtroom record.",
                    "why_now": "Twenty-seven minutes remain until Magistrate Fletcher bangs the gavel at 7:15 AM.",
                },
                "value_charge_flip": "hallway_ambush: caldwell_control -> shattered_on_channel_one",
                "active_opposition_and_clock": "27 minutes to 7:15 AM adjudication; armed vervain-shielded Marshals Roy Bledsoe and Nadine Kowalski backing Catherine Caldwell at the Hearing Room threshold.",
                "someone_behaves_badly": "Isabel shuts down Damian's polite glance sharply in front of Deputy Harlan, declaring aloud that she is holding her recorder on Virginia Open Courts law for Wednesday's front page and owes Halvorsen Manor zero favors.",
            },
            "core_problem": "Caldwell brought vervain-shielded armed State Marshals to intimidate Clara into surrendering her cornerstone evidence outside the courtroom where Magistrate Fletcher cannot see.",
            "pressure_and_dilemma": "Any physical push or attempted compulsion inside Bramwell Courthouse instantly voids sanctuary under Clause Four and exposes Clara to felony custody; Damian must trust purely human law, Isabel's independent press lens, and Harlan's Channel One conscience.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "COLLISION: Marshals Bledsoe and Kowalski plus Catherine Caldwell wear fresh vervain shields, rendering supernatural persuasion impossible; Clara stands completely unshielded beside them.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "suppressed_by_context",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Remains suppressed since Beat 9; Isabel steps in strictly on her own fierce press-ethics independence.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "firing",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "FIRES LIVE: When Caldwell directs Marshal Bledsoe and Deputy Harlan to conduct an off-book hallway seizure of Clara's portrait tin while carrying unmarked vervain batons, Harlan calmly keys Channel One dispatch aloud and logs every badge number and serial code.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Honored completely; Damian keeps both hands open and deploys zero compulsion inside the courthouse.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Arthur Penn waits inside the witness prep room rehearsing his sworn courtroom testimony.",
                },
                {
                    "trigger_id": "trg_hollis_chain_of_custody_tell",
                    "status": "active_latent",
                    "targets": ["npc_clerk_hollis"],
                    "interaction_or_collision": "27 minutes until scheduled statutory expiry at 7:15 AM adjudication.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Courthouse hard invariant live: zero compulsion allowed inside the building.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Evelyn's third diary page and brass portrait tin stay safely in Clara's canvas folio thanks to Harlan's public radio block.",
                },
            ],
            "who_knows_what": {
                "npc_deputy_harlan": {
                    "knows": [
                        "Catherine Caldwell just asked him and two Richmond State Marshals carrying off-book vervain-tipped batons to search Clara Reid's coat without a judge's signature",
                        "Putting Marshal Roy Bledsoe's badge number and baton serial number onto Channel One county dispatch forced the marshals to step back immediately",
                    ],
                    "falsely_believes": [
                        "Keying Channel One was strictly his own Virginia academy reflex against Richmond bullying"
                    ],
                    "hides": [
                        "Deep quiet satisfaction watching a Richmond Supreme Court lawyer lose control of a small-town hallway"
                    ],
                    "must_not_know": [
                        "Damian planted trg_deputy_vervain_blindspot on him in the Gala boxwood alley (Beat 10)"
                    ],
                },
                "npc_catherine_caldwell": {
                    "knows": [
                        "Deputy Harlan just broadcast her informal containment memo onto recorded county dispatch right in front of a Blue Ridge Chronicle reporter",
                        "Clara Reid is carrying both a certified folder and arrested Sheriff Martha's tarnished brass tin into the Hearing Room",
                    ],
                    "falsely_believes": [
                        "Arthur Penn's sworn courtroom testimony under Clause Four will still override whatever paper Clara found overnight"
                    ],
                    "hides": [
                        "Sharp annoyance realizing Martha's petty jail note may have handed Clara an 1864 exhibit"
                    ],
                    "must_not_know": [
                        "Investigator Martin Galloway photographed her 9:30 PM Bramwell Inn alley meeting with banker Leland Pruitt"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Marshals Roy Bledsoe and Nadine Kowalski just tried to frisk a suspended county archivist without a judicial warrant",
                        "Her Wednesday morning bond story is loaded and waiting on whatever lands on Magistrate Fletcher's bench at 7:15 AM",
                    ],
                    "falsely_believes": [
                        "Deputy Harlan is simply the most stubbornly honest deputy in Virginia"
                    ],
                    "hides": [
                        "Cold resolve to keep complete editorial distance from Damian even while defending Clara's lawful access to the courtroom"
                    ],
                    "must_not_know": [
                        "Arthur Penn is about to name her Friday Blue Ridge Inn cabernet interview under sworn oath inside"
                    ],
                },
            },
            "cause_and_effect": "Beat 41 (Clara secured Evelyn's third diary page and portrait tin from the cornerstone) -> Because Caldwell deploys armed vervain-shielded State Marshals to seize the tin in the hallway without a warrant, trg_deputy_vervain_blindspot fires on Deputy Harlan while Isabel puts Virginia Open Courts law on tape -> Bledsoe stands down, Clara keeps her exhibits intact, and everyone files into the Hearing Room for 7:15 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_deputy_harlan",
                    "obvious_cliche_reaction": "Draw his sidearm dramatically or yell at the marshals to get out of his town.",
                    "original_chosen_reaction": "Tap his shoulder mic calmly with two fingers, read Marshal Roy Bledsoe's state badge number, the unmarked tactical baton serial code, and the lack of a circuit judge's ink onto Channel One in flat, polite Virginia dispatch cadence.",
                    "new_light_reframe": "Turns bureaucratic transparency into an instant shield stronger than any fistfight.",
                    "voice_fingerprint_check": "Measured, dry rural law-enforcement exactness.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Smile conspiratorially at Damian and high-five Clara.",
                    "original_chosen_reaction": "Lift her recorder visibly toward Marshal Bledsoe, quote Virginia Open Courts statute cleanly, and cut off Damian's wry nod with a chilly reminder that she covers public abuse for her readers, not Halvorsen Manor.",
                    "new_light_reframe": "Maintains sharp realistic tension between Isabel and Damian ahead of Beat 43's courtroom fallout.",
                    "voice_fingerprint_check": "Crisp, unsentimental investigative reporter bite.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp herbal tang of fresh green vervain from both marshals' lapels reminding him that brute compulsion is useless here anyway, leaving pure procedural wit.",
                    "whole_life_pressure": "The brass courthouse wall clock reads 6:48 AM; Magistrate Fletcher walks onto the bench in twenty-seven minutes.",
                    "sensory_perceptions": {
                        "sight": "Two dark-blue Virginia State Heritage windbreakers, fresh green vervain sprigs pinned beside brass marshal stars, Deputy Harlan's thumb pressing his radio toggle, and Isabel's silver recorder blinking red.",
                        "hearing": "Dispatch static crackling cleanly down the marble hall and Marshal Bledsoe's leather belt creaking as he halts.",
                        "touch_and_kinesthetics": "Cool courthouse marble beneath his boots and both hands held openly away from his coat pockets.",
                        "smell": "Floor polish, bitter vervain leaf, wet wool, and fresh ink.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Watching Harlan broadcast Sheriff Martha's serial numbers from the Archive portico on Sunday morning with that exact same deadpan posture."
                    ],
                    "emotions": {
                        "surface_emotion": "Mild, unruffled amusement",
                        "hidden_underlying_emotion": "Quiet admiration for Clara holding her ground beside two armed state officers without blinking",
                    },
                    "needs": [
                        "Walk Clara cleanly into the Hearing Room with Evelyn's diary page and portrait tin untouched",
                        "Keep zero provocation inside the courthouse",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "trg_deputy_vervain_blindspot firing seamlessly as unshakable Virginia academy adherence to open-channel logging.",
                    "whole_life_pressure": "He has been covering double shifts since arresting Sheriff Martha yesterday and his boots are still scuffed from the back stairwell.",
                    "sensory_perceptions": {
                        "sight": "Unmarked matte-black tactical batons clipped beneath Marshal Bledsoe's coat and Caldwell's unsigned Richmond memo.",
                        "hearing": "County dispatch operator acknowledging Channel One time stamp 06:49.",
                        "touch_and_kinesthetics": "Plastic shoulder mic warm against his thumb.",
                        "smell": "Strong coffee, brass cleaner, and sharp herbs off the marshals' jackets.",
                        "taste": "Stale breakroom roast.",
                    },
                    "triggered_memories": [
                        "His academy sergeant tapping a patrol ledger and saying nobody ever got fired for putting a badge number on tape."
                    ],
                    "emotions": {
                        "surface_emotion": "Flat, immovable politeness",
                        "hidden_underlying_emotion": "Stubborn local pride refusing to let Richmond bully his county archivist",
                    },
                    "needs": [
                        "Log every non-standard piece of state gear and keep hallway conduct strictly statutory"
                    ],
                    "intentions": "Key Channel One cleanly, read Bledsoe's badge and baton serial into the public log, and escort Clara safely through the Hearing Room doors.",
                    "internal_monologue": "Unsigned Richmond memo and two unmarked silver-cap batons outside a public courtroom. Not on my shift. Put the numbers on Channel One and let the marshals decide if they want the circuit judge hearing it.",
                },
                {
                    "character_id": "npc_catherine_caldwell",
                    "entity_type": "human",
                    "unconscious_effects": "Cold appellate discipline clamping down on a flash of irritation as the local deputy and small-town journalist box her in.",
                    "whole_life_pressure": "Forty million in Piedmont Heritage bonds matures Friday at 5:00 PM; she cannot afford a mistrial over hallway optics.",
                    "sensory_perceptions": {
                        "sight": "Isabel's blinking red recording LED two feet from Marshal Bledsoe's badge and Clara's calm, unhurried posture.",
                        "hearing": "Harlan's steady voice spelling her own name onto county radio.",
                        "touch_and_kinesthetics": "Fine calfskin briefcase handle cold in her gloved fingers.",
                        "smell": "Vervain tea and courthouse limestone.",
                        "taste": "Dry restraint.",
                    },
                    "triggered_memories": [
                        "Clerk Walter Hollis reciting Bank Box 19 over the recorded counter intercom Monday dusk with that exact same infuriating small-town precision."
                    ],
                    "emotions": {
                        "surface_emotion": "Silky, crisp poise",
                        "hidden_underlying_emotion": "Sharp annoyance at losing a clean pre-hearing seizure, balanced by confidence in Arthur Penn's sworn oath",
                    },
                    "needs": [
                        "Call Bledsoe off cleanly without bruising her bar record",
                        "Put Arthur Penn under sworn oath at 7:15 AM sharp before Clara speaks",
                    ],
                    "intentions": "Wave Bledsoe back with cool elegance, remind Clara that Tuesday's suspension still limits her to gallery witness status, and sweep into the Hearing Room.",
                    "internal_monologue": "Another local clerk reading aloud onto public tape. Fine. Let her carry Martha's rusty tin inside. Once Arthur Penn swears on the Bible at seven-fifteen, Clause Four ends this house before she opens her mouth.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce journalistic vigilance keeping her boundary sharp with Damian while refusing to let Richmond strong-arm a public courtroom.",
                    "whole_life_pressure": "Her editor wants a 9:00 AM breaking bulletin the instant Magistrate Fletcher rules.",
                    "sensory_perceptions": {
                        "sight": "Two armed state marshals hesitating beneath the brass courtroom lintel and Damian's quiet half-smile.",
                        "hearing": "Harlan's crisp radio click and Caldwell's heels against marble.",
                        "touch_and_kinesthetics": "Cool brushed aluminum of her digital recorder steady in her palm.",
                        "smell": "Fresh newsprint in her tote bag and floor wax.",
                        "taste": "Hot black gas-station coffee.",
                    },
                    "triggered_memories": [
                        "Holding Shield Law on the witness stand yesterday while Magistrate Fletcher glared over his glasses."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, barbed editorial steel",
                        "hidden_underlying_emotion": "Genuine respect for Clara and Harlan paired with lingering wariness of Damian's smooth composure",
                    },
                    "needs": [
                        "Keep the courtroom doors lawfully open and capture every word of 7:15 AM testimony"
                    ],
                    "intentions": "Cite Virginia Open Courts statute on tape, shut down any assumption from Damian that she is on his payroll, and claim her front press seat.",
                    "internal_monologue": "No warrant, armed state officers reaching for Clara's folder in a public hallway, and Damian standing there looking amused. Keep the tape running, keep my distance from Halvorsen Manor, and watch what happens when those doors open.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_councilman_penn",
                    "entity_type": "human",
                    "unconscious_effects": "Vindictive relief knowing his attorney confirmed oral courtroom oath involves zero ink and zero pens.",
                    "whole_life_pressure": "His Richmond banker Leland Pruitt warned him last night that if Halvorsen Manor survives sunrise, Penn's personal bridge loans get called Monday.",
                    "sensory_perceptions": {
                        "sight": "His own pale reflection in the witness-room mirror as he straightens his burgundy silk tie.",
                        "hearing": "Muffled voices rising briefly in the east corridor outside.",
                        "touch_and_kinesthetics": "Clean empty hands with not a single pen in his breast pocket.",
                        "smell": "Stale cedar cologne and witness-room coffee.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": [
                        "Isabel setting a cabernet glass down at the Blue Ridge Inn Friday afternoon and asking smoothly about 1864 land trusts."
                    ],
                    "emotions": {
                        "surface_emotion": "Puffed, rehearsed righteousness",
                        "hidden_underlying_emotion": "Desperate spite wanting to burn Damian Halvorsen on the witness stand to save his own estate",
                    },
                    "needs": ["Take the witness chair at 7:15 AM and nail Damian on Clause Four without touching a single pen"],
                    "intentions": "Wait for the bailiff's knock and deliver every word of his sworn testimony clearly.",
                    "internal_monologue": "No pens, no ledgers, just my hand on the Bible and my voice on the court record. Let us see Mr. Halvorsen smile when I tell Magistrate Fletcher what happened behind Creek Tavern and on Mill Creek Bridge.",
                    "offscreen_activity": "Inside the courthouse witness prep room, Councilman Arthur Penn checks that his pockets hold no pens and rehearses his sworn Clause Four testimony naming both Isabel's Friday interview and Sunday night's bridge encounter.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE EAST CORRIDOR - MORNING\n\n"
                "Pale dawn sunlight streaks the marble hall. MARSHAL ROY BLEDSOE (49) and MARSHAL NADINE KOWALSKI (36), fresh green vervain sprigs pinned beside brass stars, step squarely across CLARA's path beside CATHERINE CALDWELL.\n\n"
                "MARSHAL BLEDSOE\n"
                "Hold right there, Miss Reid. Richmond Heritage containment memo says every unlogged eighteen sixty-four item stays with my office until Magistrate Fletcher rules. Hand over the brass tin.\n\n"
                "CATHERINE CALDWELL\n"
                "Comply politely, Clara. You remain under administrative suspension until the bench says otherwise, and bringing unverified jail-cell gifts into an active state docket is poor form.\n\n"
                "DEPUTY HARLAN steps neatly between Clara and Bledsoe's outstretched palm, thumbing his shoulder radio mic open onto Channel One. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_deputy_vervain_blindspot",
                    75,
                    {
                        "activation_status": "firing",
                        "intensity_level": "channel_one_state_marshal_block",
                    },
                    "Harlan's Public-Dispatch Conscience Protocol fires live against Marshal Bledsoe's warrantless hallway seizure and off-book vervain batons",
                    trigger_id="trg_deputy_vervain_blindspot",
                )
                + "\n\n"
                "DEPUTY HARLAN\n"
                "Dispatch, Unit Four, east courthouse corridor, oh-six-forty-nine. Logging warrantless personal property demand against citizen Clara Reid by State Heritage Marshal Roy Bledsoe, badge four-one-nine, accompanied by Marshal Nadine Kowalski carrying two unmarked tactical batons, serial codes obscured, under an unsigned private memo presented by attorney Catherine Caldwell.\n\n"
                "ISABEL steps smoothly from the press alcove, red recorder light glowing steady between them.\n\n"
                "ISABEL\n"
                "Blue Ridge Chronicle, on the record, Marshal. Under Virginia Open Courts statute, seizing an exhibit outside a hearing room without a circuit judge's signature makes a lovely front-page sidebar. And save the grateful nod, Damian. I am here because armed Richmond officers do not frisk local archivists in my courthouse, not because Halvorsen Manor owns my column. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    25,
                    {
                        "location": "courthouse_east_corridor",
                        "emotional": "fierce_cornered_independence -> cool_editorial_watchdog",
                    },
                    "Isabel defends Clara's public court access on Virginia statute while drawing a sharp boundary with Damian",
                )
                + "\n\n"
                "MARSHAL BLEDSOE\n"
                "(halting flatly, glancing once at Caldwell)\n"
                "Nobody is frisking anyone, Miss. Deputy, tell dispatch we are standing down to standard door detail. Keep your exhibits inside your coat until Magistrate Fletcher calls the docket, Miss Reid.\n\n"
                "CATHERINE CALDWELL\n"
                "(voice silk-smooth as she adjusts her cuff)\n"
                "By all means, keep your rusty tin, Clara. Let us see how much an old keepsake helps at seven-fifteen when Councilman Arthur Penn places his hand on a Bible under formal Virginia courtroom oath, where parlor games stop working. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_deputy_harlan",
                    25,
                    {
                        "location": "courthouse_east_corridor",
                        "emotional": "dry_procedural_alertness -> unshakable_hallway_poise",
                    },
                    "Deputy Harlan logs the state marshals' warrantless hallway move on Channel One and holds open court access",
                )
                + "\n\n"
                "HENRIK\n"
                "Notice how quickly armed Richmond authority remembers county statute the moment a microphone turns on, Miss Caldwell. We will be right behind you.\n\n"
                "CLARA\n"
                "(holding her canvas folio calmly against her coat)\n"
                "After you, Miss Caldwell. Every paper inside this folder is authenticated, lawfully held, and ready for Martin Galloway's rail. I would not miss a single word Arthur Penn swears to today."
            )
        },
        "player_handoff": {
            "active_dilemma": "Deputy Harlan's Channel One broadcast and Isabel's live recorder forced Marshal Bledsoe to stand down so Clara keeps Evelyn's cornerstone proof intact, yet Catherine Caldwell is marching straight in to swear Councilman Arthur Penn onto the witness stand at 7:15 AM where trg_penn_ledger_candor_vow pauses cleanly.",
            "prompt": "Twenty-seven minutes later at 7:15 AM sharp inside the packed Courthouse Hearing Room, Magistrate Fletcher bangs the gavel, Clerk Hollis stamps the statutory docket, and Caldwell calls Councilman Arthur Penn straight to the witness chair before Clara can speak. How do you hold your ground across the rail while Penn testifies under sworn courtroom oath?",
        },
    }

    # =========================================================================
    # BEAT 43: Under Sworn Oath (Wednesday 7:15 AM)
    # =========================================================================
    move_43 = (
        "Taking my seat completely motionless beside Clara and Henrik at seven-fifteen Wednesday "
        "morning inside the sunlit Bramwell Courthouse Hearing Room as Magistrate Boyd Fletcher "
        "bangs his gavel and County Clerk Walter Hollis stamps the statutory adjudication docket, "
        "I watch Investigator Martin Galloway unlock the steel State Evidence Case holding the "
        "original eighteen sixty-four Charter while armed Marshals Bledsoe and Kowalski flank the "
        "oak doors. Keeping my eyes strictly off Councilman Arthur Penn as Catherine Caldwell swears "
        "him onto the witness stand so nobody can allege a whisper of courtroom coercion, I lean "
        "two inches toward Clara without making a sound and whisper only to hold Evelyn's third "
        "diary page and Isabel's certified bond stack ready the exact second Penn finishes talking."
    )
    beat_43 = {
        "turn_metadata": {
            "beat_id": 43,
            "scene_title": "Under Sworn Oath",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2026-11-04T07:15:00Z",
            "in_world_day_label": "Wednesday, Nov 04, 2026 | 7:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "27 minutes",
            "calendar_check": "Advances monotonically +27m from 2026-11-04T06:48:00Z to 2026-11-04T07:15:00Z (Wednesday sunrise exact 48-hour statutory adjudication deadline); inside Bramwell Courthouse Hearing Room.",
            "why_cut_here": "Executes two critical deterministic trigger events live on the clock: (1) trg_hollis_chain_of_custody_tell expires cleanly on schedule at 7:15 AM statutory adjudication, and (2) trg_penn_ledger_candor_vow pauses via its exact formal courtroom-oath exception, letting Arthur Penn unleash a slick, venomous Clause Four attack citing both Isabel's Friday cabernet ambush (Beat 4/5 distant callback!) and Sunday's Mill Creek Bridge encounter!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Catherine Caldwell and Arthur Penn want Magistrate Fletcher to declare immediate Clause Four forfeiture ('No Forced Mind Within the County Seal') before Clara introduces a single counter-exhibit; Damian and Clara must survive Penn's unhindered sworn oath without breaking courtroom restraint.",
                    "what_if_they_fail": "If Fletcher signs immediate forfeiture, Marshals Bledsoe and Kowalski execute a lawful daylight sweep of Halvorsen Manor before eight o'clock.",
                    "why_now": "7:15 AM Wednesday: the 48-hour state ultimatum has hit zero, and Penn's sworn courtroom oath neutralizes Damian's Sunday ink compulsion.",
                },
                "value_charge_flip": "legal_survival: poised -> cornered_by_sworn_clause_four",
                "active_opposition_and_clock": "7:15 AM Final Forfeiture Adjudication in session; armed vervain-shielded State Marshals standing by the oak doors; Arthur Penn testifying fluently under sworn courtroom oath.",
                "someone_behaves_badly": "Councilman Arthur Penn smirks openly at Isabel from the witness stand while weaponizing her Friday Blue Ridge Inn cabernet interview (Beat 5) to brand her Damian Halvorsen's unwitting mouthpiece in front of the whole county press bench.",
            },
            "core_problem": "Damian's Sunday Signed-Ink compulsion on Arthur Penn explicitly pauses under sworn state courtroom oath; Caldwell timed her ambush to strike right inside that exact exception while targeting Damian's Beat 4 compulsion of Isabel.",
            "pressure_and_dilemma": "Even a glance of supernatural force inside the courtroom forfeits sanctuary immediately under Clause Four's hard invariant, yet letting Penn's sworn coercion narrative go unanswered hands Caldwell a summary forfeiture gavel.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Galloway, Caldwell, and both State Marshals remain vervain-shielded; Clara sits unshielded beside Damian.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "suppressed_by_context",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "DISTANT CALLBACK (Beats 4-5): Arthur Penn cites Isabel's Friday afternoon cabernet questioning at the Blue Ridge Inn under sworn oath, exposing the exact real-world blowback of Damian's Beat 4 compulsion.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan stands quietly at the side rail monitoring courtroom procedure cleanly.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian holds complete stillness and zero compulsion through Penn's entire attack.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "blocked_by_exception",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "EXACT SCOPE EXCEPTION LIVE: Under sworn oath inside Magistrate Fletcher's formal Virginia courtroom with zero ink in hand, Penn's compulsion pauses cleanly, letting him testify fluently against Damian.",
                },
                {
                    "trigger_id": "trg_hollis_chain_of_custody_tell",
                    "status": "expired_explicitly",
                    "targets": ["npc_clerk_hollis"],
                    "interaction_or_collision": "SCHEDULED EXPIRY: Clerk Walter Hollis stamps the 7:15 AM statutory adjudication docket, automatically expiring his Red-Ink Provenance Scruple on schedule.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clause Four ('No Forced Mind Within the County Seal') is actively pressed by Caldwell using Penn's sworn testimony.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Armed inside Clara's canvas folio, awaiting Martin Galloway's evidentiary floor the second Caldwell rests.",
                },
            ],
            "who_knows_what": {
                "npc_councilman_penn": {
                    "knows": [
                        "Under sworn courtroom oath with no pen in his hand, his voice flows smoothly without a single mention of 1864 forged timber acres",
                        "Naming both Isabel's Friday Blue Ridge Inn cabernet questions and Sunday night's Mill Creek Bridge encounter puts Magistrate Fletcher on the edge of signing forfeiture",
                    ],
                    "falsely_believes": [
                        "He has finally beaten whatever nerve spell rattled him Sunday night and saved his Richmond bank lines"
                    ],
                    "hides": [
                        "Sweating terror that Leland Pruitt will call his personal loans if Fletcher delays even one day"
                    ],
                    "must_not_know": [
                        "Martin Galloway is holding a 9:30 PM alley photograph of Catherine Caldwell meeting Pruitt's black Mercedes"
                    ],
                },
                "npc_clerk_hollis": {
                    "knows": [
                        "The 7:15 AM statutory docket is stamped, logged, and complete",
                        "A faint, brisk mental urgency he felt since Monday morning quietly fades into ordinary thirty-year clerk pride",
                    ],
                    "falsely_believes": [
                        "His calm relief is simply surviving the sharpest week of county paperwork since 1998"
                    ],
                    "hides": [
                        "Quiet hope that Clara Reid beats the Richmond appellate lawyer cleanly"
                    ],
                    "must_not_know": [
                        "trg_hollis_chain_of_custody_tell just expired cleanly on his mind"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Arthur Penn just described her exact Friday Blue Ridge Inn cabernet questioning under sworn oath to prove Damian Halvorsen coerced witnesses across town",
                        "Every word Penn said about her Friday wine glass hits the exact raw nerve of Beat 4's Creek Tavern compulsion",
                    ],
                    "falsely_believes": [
                        "Penn noticed her sudden Friday questions strictly on his own rather than because Caldwell coached his phrasing"
                    ],
                    "hides": [
                        "Blistering anger at Damian for leaving that exact Creek Tavern footprint in the first place"
                    ],
                    "must_not_know": [
                        "Galloway is about to drop a photograph that blows Caldwell's entire case apart in three minutes"
                    ],
                },
            },
            "cause_and_effect": "Beat 42 (Harlan blocked Caldwell's hallway seizure so Clara entered intact) -> Because Clerk Hollis stamps 7:15 AM expiring trg_hollis_chain_of_custody_tell and Caldwell immediately swears Arthur Penn under formal courtroom oath where trg_penn_ledger_candor_vow pauses -> Penn testifies fluently about Beat 5's cabernet ambush and Sunday's bridge encounter, pushing Magistrate Fletcher one gavel stroke away from immediate Clause Four forfeiture until Martin Galloway raises his gloved hand.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_councilman_penn",
                    "obvious_cliche_reaction": "Foam at the mouth screaming 'He is a vampire!' so the judge throws him out.",
                    "original_chosen_reaction": "Speak in silky, wounded Southern patrician restraint, sticking strictly to verifiable mundane facts: Friday afternoon's weirdly scripted wine-glass interrogation by Isabel, Sunday night's bridge glare, and Monday's bizarre bank outburst.",
                    "new_light_reframe": "Makes Penn genuinely dangerous in a real courtroom because every factual detail sounds credibly sinister to a Virginia magistrate.",
                    "voice_fingerprint_check": "Oily Virginia country-club polish sharpened by vindictive courtroom precision.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Jump up shouting 'Objection!' like a television defense lawyer.",
                    "original_chosen_reaction": "Wait with total impassive stillness until Caldwell finishes demanding summary forfeiture, then lift two cotton-gloved fingers and request floor privilege under Virginia Heritage Standing Code before a single signature dries.",
                    "new_light_reframe": "Keeps Galloway ice-cold, procedural, and devastating.",
                    "voice_fingerprint_check": "Bone-dry Richmond statutory prosecutor cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp ironic appreciation watching Arthur Penn glide cleanly inside the exact sworn-courtroom exception Damian himself built into the clause Sunday night.",
                    "whole_life_pressure": "Isabel's furious side-glance from the press bench burns hotter than either marshal's vervain sprig.",
                    "sensory_perceptions": {
                        "sight": "Clerk Hollis stamping the crimson docket book at 7:15 AM, Penn resting both empty hands atop the witness rail, and Magistrate Fletcher's brass fountain pen poised above the forfeiture order.",
                        "hearing": "The crisp thud of the docket stamp, Penn's smooth drawl echoing off oak paneling, and the quiet shuffle of press pens.",
                        "touch_and_kinesthetics": "Warmth of Clara's wool sleeve resting steady beside his forearm.",
                        "smell": "Old oak varnish, stamping ink, and crisp November sunlight.",
                        "taste": "Dry composure.",
                    },
                    "triggered_memories": [
                        "Planting the Silver-Glass Protocol on Isabel across Creek Tavern's walnut bar six nights ago while thinking himself far too clever to ever pay the invoice."
                    ],
                    "emotions": {
                        "surface_emotion": "Motionless, iron poise",
                        "hidden_underlying_emotion": "Sharp sting seeing Isabel publicly dragged into Penn's courtroom crossfire because of his Beat 4 shortcut",
                    },
                    "needs": [
                        "Hold complete stillness until Martin Galloway invokes standing review and Clara lays Evelyn's proof on the rail"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_councilman_penn",
                    "entity_type": "human",
                    "unconscious_effects": "trg_penn_ledger_candor_vow paused cleanly under formal courtroom oath; wounded patrician pride surging into gleeful revenge.",
                    "whole_life_pressure": "His bank board seat is already gone, and only Caldwell's Richmond bond payout keeps his timber estate solvent.",
                    "sensory_perceptions": {
                        "sight": "Magistrate Fletcher leaning forward attentively and Isabel going rigid on the front press bench.",
                        "hearing": "The court stenographer's rapid keys capturing every crisp word he speaks.",
                        "touch_and_kinesthetics": "Dry, steady palms gripping polished oak with not a fountain pen in sight.",
                        "smell": "Paper dust and wool.",
                        "taste": "Sweet relief and cold spite.",
                    },
                    "triggered_memories": [
                        "Humiliating himself aloud on Old Mill Creek Bridge in front of Martin Galloway while his own mouth betrayed his family name."
                    ],
                    "emotions": {
                        "surface_emotion": "Sober, injured civic duty",
                        "hidden_underlying_emotion": "Vindictive triumph watching Damian unable to answer a single syllable",
                    },
                    "needs": ["Convince Fletcher that Damian exercised unlawful coercion across Bramwell Crossing and close Clause Four"],
                    "intentions": "Finish detailing Sunday night's bridge encounter and Friday's Blue Ridge Inn wine questioning cleanly, then step down while Caldwell demands immediate forfeiture.",
                    "internal_monologue": "Not a stutter, not a syllable about eighteen sixty-four. The courtroom oath broke whatever trick he played on me. Look at Isabel's face on that press bench; even she knows every word about Friday afternoon fits.",
                },
                {
                    "character_id": "npc_catherine_caldwell",
                    "entity_type": "human",
                    "unconscious_effects": "Peak appellate momentum pushing to close the record before Clara Reid can open her folio.",
                    "whole_life_pressure": "Marshals Bledsoe and Kowalski are paid on a tight morning dispatch window; she wants the warrant signed before 7:45 AM.",
                    "sensory_perceptions": {
                        "sight": "Magistrate Fletcher uncapping his brass pen above the yellow forfeiture writ.",
                        "hearing": "The quiet rustle of the gallery as Penn steps down smoothly.",
                        "touch_and_kinesthetics": "Smooth wool lapel beneath her fingertips as she turns cleanly toward the bench.",
                        "smell": "Oak polish and crisp morning light.",
                        "taste": "Polished victory.",
                    },
                    "triggered_memories": [
                        "Closing a three-judge appellate sweep in Richmond in eleven minutes flat."
                    ],
                    "emotions": {
                        "surface_emotion": "Measured appellate gravitas",
                        "hidden_underlying_emotion": "Cold relish watching the gavel rise over Halvorsen Manor",
                    },
                    "needs": ["Secure Fletcher's signature on summary Clause Four forfeiture before Martin Galloway speaks"],
                    "intentions": "Rest her witness cleanly, cite Garrett Boone's Tuesday transcript alongside Penn's sworn oath, and move for immediate daylight marshal execution.",
                    "internal_monologue": "Boone's tavern testimony, blood on courthouse marble, and now a sworn former council chairman describing textbook psychological coercion. Sign the order, Boyd, and let Bledsoe drive up that gravel hill.",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hollis_chain_of_custody_tell expiring cleanly on the exact 7:15 AM adjudication stamp, leaving only his natural thirty-year archival dignity.",
                    "whole_life_pressure": "His wife packed two turkey sandwiches in his desk drawer because she knew this docket would run straight through breakfast.",
                    "sensory_perceptions": {
                        "sight": "Crisp red 'ADJUDICATION CONVENED 07:15' ink drying cleanly in the county ledger.",
                        "hearing": "Arthur Penn's smug drawl and the creak of Investigator Galloway's chair.",
                        "touch_and_kinesthetics": "Warm wooden handle of his brass clerk's stamp resting cleanly back on its pad.",
                        "smell": "Red stamp ink and pine cleaner.",
                        "taste": "Weak lemon tea.",
                    },
                    "triggered_memories": [
                        "Filing his very first county land docket in 1996 when his hands still shook."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet bureaucratic focus",
                        "hidden_underlying_emotion": "Sudden clear-headed calm as the strange Monday urgency lifts completely",
                    },
                    "needs": ["Record every exhibit accurately and hand Investigator Galloway the microphone when recognized"],
                    "intentions": "Log the 7:15 AM docket stamp cleanly and call the standing review item.",
                    "internal_monologue": "Seven-fifteen stamped and entered. Funny, my head feels lighter than it has since Monday morning. Go ahead, Investigator Galloway; show Magistrate Fletcher what you brought in that briefcase.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - MORNING\n\n"
                "Sunlight cuts across gleaming oak benches. CLERK WALTER HOLLIS stamps the crimson docket at seven-fifteen sharp, setting the brass stamp neatly aside. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_hollis_chain_of_custody_tell",
                    50,
                    {
                        "activation_status": "active -> expired",
                        "intensity_level": "expired_on_statutory_adjudication_stamp",
                    },
                    "Clerk Hollis stamps the Wednesday 7:15 AM statutory adjudication docket, cleanly expiring trg_hollis_chain_of_custody_tell on schedule",
                    trigger_id="trg_hollis_chain_of_custody_tell",
                )
                + "\n\n"
                "CLERK HOLLIS\n"
                "Docket forty-four, Mill Creek Sanctuary Charter Final Adjudication, convened seven-fifteen sharp, Your Honor.\n\n"
                "MAGISTRATE FLETCHER\n"
                "Proceed, Miss Caldwell. Swear your witness.\n\n"
                "COUNCILMAN ARTHUR PENN lays his empty palm flat onto the leather Bible, takes the oath cleanly, and turns toward the bench without a single stumble. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_penn_ledger_candor_vow",
                    75,
                    {
                        "activation_status": "active",
                        "intensity_level": "paused_under_formal_courtroom_oath",
                    },
                    "Arthur Penn testifies fluently under formal state courtroom oath, activating the exact courtroom-oath scope exception of trg_penn_ledger_candor_vow",
                    trigger_id="trg_penn_ledger_candor_vow",
                )
                + "\n\n"
                "COUNCILMAN PENN\n"
                "Your Honor, every citizen in Bramwell knows I have served this county thirty years with clean composure. Yet last Friday at the Blue Ridge Inn, reporter Isabel sat across from my cabernet glass asking oddly scripted questions about eighteen sixty-four land trusts, straight after bartender Garrett Boone saw Mr. Damian Halvorsen holding her eyes behind Creek Tavern. Two nights later on Old Mill Creek Bridge, Mr. Halvorsen stepped out of the dark, fixed his gaze on mine without touching me, and by Monday morning I found myself blurting absurd century-old slander the moment I touched a fountain pen.\n\n"
                "On the press bench, ISABEL freezes stone-still, color draining cleanly off her cheekbones as Penn smiles thinly her way. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {
                        "location": "courthouse_hearing_room",
                        "emotional": "cool_editorial_watchdog -> stung_lucid_fury",
                        "knowledge_gained": "penn_weaponized_friday_cabernet_compulsion_under_oath",
                    },
                    "Isabel hears Penn weaponize her Beat 4-5 cabernet questioning under sworn oath in open court",
                )
                + "\n\n"
                "CATHERINE CALDWELL\n"
                "Thank you, Councilman. Your Honor, we now hold bartender Boone's sworn account, blood on courthouse marble, and a sworn council chairman's direct testimony of unlawful mental coercion inside the county seal. Under Clause Four of the eighteen sixty-four Sanctuary Charter, Piedmont Heritage moves for immediate summary forfeiture and daylight execution by Marshals Bledsoe and Kowalski before another resident of this town loses control of their own tongue.\n\n"
                "MAGISTRATE FLETCHER\n"
                "(uncapping his brass pen over the yellow writ)\n"
                "Clause Four leaves precious little gray area, Mr. Halvorsen. You have sat silent through three witnesses now, and I do not intend to let a nineteenth-century private estate override county peace. Unless someone at that rail holds statutory grounds before my ink touches paper, I am signing forfeiture right now.\n\n"
                "INVESTIGATOR GALLOWAY lifts two cotton-gloved fingers calmly beside the open steel evidence case.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Hold your pen, Your Honor. Before this court rules on Clause Four, Virginia Heritage Code requires verifying whether petitioner Catherine Caldwell even possesses lawful standing in this room. Miss Reid, bring your exhibits to my rail right now."
            )
        },
        "player_handoff": {
            "active_dilemma": "Arthur Penn's sworn oath cleanly bypassed trg_penn_ledger_candor_vow, exposing Beat 4's Creek Tavern footprint on the open record and putting Magistrate Fletcher's brass pen one inch above summary forfeiture; Martin Galloway just stopped the pen and called Clara Reid to the exhibit rail.",
            "prompt": "Standing up calmly right beside Clara at 7:28 AM without uttering a single threat or touching a single mind inside the courtroom, how do you support her as she lays Evelyn Reid's third diary page, the brass portrait tin, and Isabel's certified $40M Richmond bond filings straight beside Martin Galloway's secret 9:30 PM alley photograph?",
        },
    }

    # =========================================================================
    # BEAT 44: Fidei Commissum on the Record (Wednesday 7:28 AM)
    # =========================================================================
    move_44 = (
        "Rising politely beside Henrik at seven-twenty-eight as Clara walks cleanly to Investigator "
        "Galloway's exhibit rail, I keep both hands clasped behind my back in plain view of both "
        "State Marshals and Magistrate Fletcher so zero hint of coercion touches this room. Offering "
        "Catherine Caldwell a single mild, razor-dry nod across the mahogany aisle, I let Clara "
        "lay Evelyn Reid's third eighteen sixty-four diary page, the tarnished brass portrait tin, "
        "and Isabel's certified forty-million-dollar Piedmont Heritage bond filings straight beside "
        "the original wax-sealed Charter right as Martin Galloway opens his own leather evidence sleeve."
    )
    beat_44 = {
        "turn_metadata": {
            "beat_id": 44,
            "scene_title": "Fidei Commissum on the Record",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2026-11-04T07:28:00Z",
            "in_world_day_label": "Wednesday, Nov 04, 2026 | 7:28 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 minutes",
            "calendar_check": "Advances monotonically +13m from 2026-11-04T07:15:00Z to 2026-11-04T07:28:00Z (Wednesday morning); continuous inside Bramwell Courthouse Hearing Room.",
            "why_cut_here": "Delivers the explosive Act III courtroom reversal where trg_1864_sanctuary_reciprocity_seal collides with trg_evelyn_cornerstone_reid_veto: Galloway authenticates Evelyn's fidei commissum codicil and drops his 9:30 PM Bramwell Inn alley photo of Caldwell with Richmond banker Leland Pruitt, stripping Caldwell's bloodline standing and transferring Charter stewardship to Clara -- ONLY for Caldwell to flip the board with a 'yes, but worse' weapon: Friday 5:00 PM's $40M municipal bond default holding Bramwell Crossing's waterworks and school payroll hostage!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Martin Galloway want Magistrate Fletcher to enforce Evelyn Reid's anti-profit forfeiture clause and strip Caldwell's standing; Caldwell wants to survive bar disbarment and immediately weaponize Piedmont Heritage's $40M municipal bond default against the town itself.",
                    "what_if_they_fail": "If Galloway's exhibits fail authentication, Halvorsen Manor burns in daylight; even when they succeed, Caldwell turns the financial fallout straight onto Bramwell Crossing's ordinary citizens.",
                    "why_now": "Magistrate Fletcher's pen is hovering directly over the yellow forfeiture writ.",
                },
                "value_charge_flip": "charter_standing: caldwell -> stripped_to_clara_at_civic_hostage_cost",
                "active_opposition_and_clock": "48-hour Clause Four Compliance Probation ending Friday 5:00 PM; Piedmont Heritage Holdings' $40M Mill Creek municipal bond default hitting Bramwell Crossing at Friday 5:00 PM.",
                "someone_behaves_badly": "Stripped of her ancestral standing on the public record, Catherine Caldwell does not flinch or yell; she snaps her briefcase shut with ice-cold poise and calmly warns Magistrate Fletcher that upholding the Charter bankrupts Bramwell Crossing's municipal waterworks and freezes county payroll by Friday at five.",
            },
            "core_problem": "Winning the 1864 legal war strips Catherine Caldwell of Caldwell-bloodline standing, yet exposes the exact $40M commercial trap she built around the town's own municipal infrastructure.",
            "pressure_and_dilemma": "Clara just became sole lawful custodian of Halvorsen Manor's sanctuary and got her Archive keys back, yet holding that Charter now carries a 48-hour Clause Four probation AND a Friday 5:00 PM municipal default bomb aimed directly at her neighbors.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "State Marshals Bledsoe and Kowalski stand down cleanly under Magistrate Fletcher's lawful gavel; Clara remains unshielded by free choice.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan logs Fletcher's standing order and escorts the visibly shaken Arthur Penn out the side door.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian's total courtroom restraint preserved both Clara's trust and Halvorsen Manor's lawful standing.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "blocked_by_exception",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Penn's sworn testimony stays entered on a 48-hour Clause Four Compliance Probation docket ending Friday 5:00 PM, keeping the threat alive even as Caldwell loses standing.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "COLLISION RESOLUTION: Evelyn's bottom-margin fidei commissum exception fires live upon Galloway's authentication of the $40M bond conflict and 9:30 PM banker photograph, permanently revoking Caldwell-bloodline standing.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "FIRES LIVE: Presentation of Evelyn's third diary page and tarnished brass portrait tin transfers sole living Sanctuary Charter stewardship to Clara Reid under 48-hour Clause Four probation.",
                },
            ],
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Magistrate Fletcher just authenticated Evelyn Reid's fidei commissum clause, struck Catherine Caldwell's standing permanently, restored Clara Reid's Archive keys, and placed Halvorsen Manor under a 48-hour Clause Four probation until Friday 5:00 PM",
                        "Caldwell is already pivoting to commercial municipal default warfare via Richmond banker Leland Pruitt",
                    ],
                    "falsely_believes": [
                        "Caldwell will stick strictly to financial receivership and Richmond appellate complaints rather than hiring off-book armed hunters"
                    ],
                    "hides": [
                        "Quiet professional respect for Clara Reid handling a Richmond Supreme Court litigator without raising her voice once"
                    ],
                    "must_not_know": [
                        "Damian planted trg_penn_ledger_candor_vow on Arthur Penn Sunday night"
                    ],
                },
                "npc_catherine_caldwell": {
                    "knows": [
                        "Her Caldwell-bloodline revocation standing is permanently forfeited on the Virginia Heritage record, and Martin Galloway holds a timestamped photo of her 9:30 PM meeting with banker Leland Pruitt",
                        "Clara Reid now holds sole lawful custody of the Sanctuary Charter, making Clara the exact public target for Friday 5:00 PM's $40M municipal bond default",
                    ],
                    "falsely_believes": [
                        "Turning Bramwell Crossing's mayor and townspeople against Clara over waterworks and school payroll will force Clara to sign a voluntary Reid-Line Sanctuary Waiver by Friday noon"
                    ],
                    "hides": [
                        "Ice-cold fury already calculating two parallel strikes: Leland Pruitt's municipal foreclosure hammer AND an off-book extraction contract through Ray Dillard"
                    ],
                    "must_not_know": [
                        "Damian is willing to track Leland Pruitt past the county boundary line tomorrow evening"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "She just won sole Reid-line stewardship of Halvorsen Manor's 1864 Sanctuary Charter and lifted her archival suspension cleanly",
                        "Caldwell just turned Friday 5:00 PM's $40M bond default into a civic hostage crisis aimed straight at Bramwell Crossing's waterworks and school payroll",
                    ],
                    "falsely_believes": [
                        "Isabel will be thrilled to celebrate their courtroom takedown of Caldwell outside on the steps"
                    ],
                    "hides": [
                        "Cold realization that winning custody of the Charter just put an entire town's solvency squarely on her shoulders"
                    ],
                    "must_not_know": [
                        "Isabel is waiting outside on the courthouse steps furious over Arthur Penn's Beat 4-5 cabernet testimony"
                    ],
                },
            },
            "cause_and_effect": "Beat 43 (Penn's sworn testimony nearly won summary Clause Four forfeiture) -> Because Clara lays Evelyn's third diary page, portrait tin, and $40M bond filings on the rail while Galloway introduces his 9:30 PM Bramwell Inn alley photograph -> Fletcher permanently strips Caldwell's standing and vests Charter stewardship in Clara under 48-hour probation, prompting Caldwell to weaponize Friday 5:00 PM's $40M municipal default against Bramwell Crossing itself.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_catherine_caldwell",
                    "obvious_cliche_reaction": "Scream in humiliation and get dragged out of court by bailiffs.",
                    "original_chosen_reaction": "Accept the loss of ancestral standing with chilling appellate elegance, snap her leather clasp shut once, and calmly inform the bench that Piedmont Heritage's $40M Mill Creek municipal bond now triggers emergency town receivership Friday at five unless Miss Reid signs a voluntary waiver.",
                    "new_light_reframe": "Elevates Caldwell into a genuinely terrifying HBO antagonist who fights with bond markets when courtrooms fail.",
                    "voice_fingerprint_check": "Silk-smooth Richmond finance and appellate precision.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Gloat triumphantly at Caldwell.",
                    "original_chosen_reaction": "Read Evelyn's Latin clause and cornerstone rider cleanly into the record, accept her restored Archive keys without a smile, and lock eyes squarely on Caldwell's bond threat.",
                    "new_light_reframe": "Shows Clara stepping immediately into adult stewardship rather than celebrating prematurely.",
                    "voice_fingerprint_check": "Crisp, clear, grounded municipal authority.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Fierce, quiet pride watching Clara dismantle a Richmond Supreme Court litigator with nineteenth-century iron-gall ink and zero supernatural force, instantly sobered by Caldwell's $40M civic hostage counterstrike.",
                    "whole_life_pressure": "Forty-eight hours left on Magistrate Fletcher's Clause Four compliance probation; one slip inside the county seal still burns everything.",
                    "sensory_perceptions": {
                        "sight": "Martin Galloway sliding a glossy 8x10 alley photograph across Magistrate Fletcher's mahogany desk, Caldwell's knuckles pausing for one crisp beat on her leather clasp, and Clara claiming Evelyn's brass tin beside the wax-sealed Charter.",
                        "hearing": "The sharp crack of Fletcher's gavel dismissing the marshal sweep and the stunned murmur sweeping the gallery.",
                        "touch_and_kinesthetics": "Dry wool coat sleeves across his wrists and Henrik's quiet exhale two feet to his right.",
                        "smell": "Old rag linen, polished mahogany, and cold morning sun.",
                        "taste": "Sharp, bittersweet victory.",
                    },
                    "triggered_memories": [
                        "Watching rich Virginia timber barons in 1882 squeeze an entire county's water rights whenever a judge ruled against them."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, razor-focused stillness",
                        "hidden_underlying_emotion": "Deep awe at Clara's poise mixed with cold clarity that Caldwell just escalated from law to economic siege",
                    },
                    "needs": [
                        "Walk Clara cleanly out onto the courthouse steps and figure out how to break Leland Pruitt's $40M municipal bond stranglehold before Friday 5:00 PM"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Deep prosecutorial satisfaction delivering clean, irrefutable evidence that cuts straight through Richmond arrogance.",
                    "whole_life_pressure": "Caldwell's managing partners will be calling his Richmond division director before nine o'clock.",
                    "sensory_perceptions": {
                        "sight": "Magistrate Fletcher staring hard at the license plate of Leland Pruitt's black Mercedes behind the Bramwell Inn.",
                        "hearing": "Marshal Bledsoe stepping quietly back from the rail.",
                        "touch_and_kinesthetics": "Crisp white cotton gloves folding cleanly back into his pocket.",
                        "smell": "Fresh photo gloss and lemon oak polish.",
                        "taste": "Bitter sleepless coffee.",
                    },
                    "triggered_memories": [
                        "Swearing never to let a state badge serve a private real-estate syndicate."
                    ],
                    "emotions": {
                        "surface_emotion": "Impassive statutory precision",
                        "hidden_underlying_emotion": "Grim awareness that Caldwell's municipal bond threat just turned a sanctuary dispute into a town-wide crisis",
                    },
                    "needs": ["Enter the photo and codicil cleanly, dismiss the marshals, and warn Damian and Clara outside on the steps"],
                    "intentions": "Authenticate Evelyn's margin clause and cornerstone rider, introduce the 9:30 PM photograph, and accept Fletcher's 48-hour Clause Four probation order.",
                    "internal_monologue": "Standing stripped cleanly under Virginia code. Now look at Caldwell's face: she did not blink. Forty million in Mill Creek municipal bonds defaulting Friday at five means Richmond is about to squeeze every paycheck in Bramwell Crossing.",
                },
                {
                    "character_id": "npc_catherine_caldwell",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold strategic recalibration hiding a blistering blow to her professional pride.",
                    "whole_life_pressure": "Piedmont Heritage's board call starts at nine o'clock; she must pivot immediately to Leland Pruitt's foreclosure leverage.",
                    "sensory_perceptions": {
                        "sight": "Galloway's crisp 9:30 PM photograph sitting face-up beneath Magistrate Fletcher's spectacles.",
                        "hearing": "Fletcher striking Caldwell bloodline standing permanently from the county record.",
                        "touch_and_kinesthetics": "Cold brass latch of her briefcase clicking sharply shut.",
                        "smell": "Stale courtroom oak and cold frost from the doors.",
                        "taste": "Metallic fury.",
                    },
                    "triggered_memories": [
                        "Her father warning her never to lose in a county courtroom without holding the county's debt paper in the other hand."
                    ],
                    "emotions": {
                        "surface_emotion": "Chilling, immaculate composure",
                        "hidden_underlying_emotion": "Scorched-earth determination to break Clara Reid using Bramwell Crossing's own waterworks and school payroll",
                    },
                    "needs": ["Put the Friday 5:00 PM $40M municipal default squarely on Clara's shoulders in front of the press and councilors"],
                    "intentions": "Deliver her parting bond warning smoothly to the bench and walk out to call Richmond.",
                    "internal_monologue": "Galloway staked out the inn alley. Fine. Take your nineteenth-century parchment, Clara Reid. Let us see how long Bramwell Crossing applauds your great-great-grandmother when Leland Pruitt freezes town payroll Friday at five.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Steady archival command absorbing both triumph and sudden civic weight at the exact same second.",
                    "whole_life_pressure": "Town clerk payroll ledgers sit right across the hall from her Archive vault; she knows to the dollar how fast a municipal bond default hurts Bramwell families.",
                    "sensory_perceptions": {
                        "sight": "Her brass Archive keyring sliding cleanly back across the clerk's tray and Caldwell's icy parting glance.",
                        "hearing": "Fletcher's gavel striking oak and Isabel scribbling furiously on her reporter's pad.",
                        "touch_and_kinesthetics": "Cool familiar weight of her county vault keys back in her palm.",
                        "smell": "Old iron-gall linen and crisp winter light.",
                        "taste": "Clear, sober resolve.",
                    },
                    "triggered_memories": [
                        "Mayor Genevieve Odom fretting last month over how tightly Mill Creek water bonds were leveraged against county schools."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady, dignified command",
                        "hidden_underlying_emotion": "Sharp dread realizing Caldwell just aimed a $40M wrecking ball straight at her neighbors",
                    },
                    "needs": ["Claim lawful stewardship of the Charter and confront Caldwell's municipal bond squeeze immediately"],
                    "intentions": "Present Evelyn's cornerstone proof cleanly, reclaim her Archive keys, and step outside to face Isabel and Galloway.",
                    "internal_monologue": "We won the Charter, and Caldwell immediately turned Bramwell Crossing into a hostage. Forty million maturing Friday at five. She thinks I will trade Evelyn's sanctuary to save the town waterworks. We have fifty-seven hours to prove her wrong.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - CONTINUOUS\n\n"
                "CLARA sets Evelyn Reid's third diary page, the tarnished 1864 portrait tin, and ISABEL's certified forty-million-dollar bond filings squarely beside the open wax-sealed Charter. INVESTIGATOR GALLOWAY slides a glossy 9:30 PM alley photograph straight onto MAGISTRATE FLETCHER's bench. "
                + sc(
                    "W",
                    "object",
                    "obj_galloway_inn_photo",
                    75,
                    {
                        "ownership_possession": "npc_investigator_galloway",
                        "spatial_location": "courthouse_hearing_room_bench",
                        "physical_condition": "authenticated_2130_alley_photo_caldwell_and_pruitt",
                    },
                    "Galloway enters his 9:30 PM Bramwell Inn alley photograph showing Caldwell meeting Richmond banker Leland Pruitt",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Exhibit One: certified Virginia Corporation Commission filings proving Miss Caldwell's firm, Piedmont Heritage Holdings, mortgaged forty million dollars in Mill Creek development bonds defaulting this Friday at five PM unless Halvorsen Manor forfeits. Exhibit Two: my timestamped photograph from nine-thirty last night showing Miss Caldwell meeting Councilman Penn's Richmond banker, Leland Pruitt, behind the Bramwell Inn. Exhibit Three: Evelyn Reid's authenticated bottom-margin fidei commissum clause and matching eighteen sixty-four cornerstone rider.\n\n"
                "CLARA\n"
                "Read the exact line, Your Honor. 'Should any Caldwell signatory heir seek revocation for concealed private commercial profit over Mill Creek land, Caldwell bloodline standing forfeits permanently and passes solely to the Reid line upon presentation of my portrait tin.' Evelyn Reid wrote that margin by lantern light in November sixty-four, and she sealed the matching cornerstone rider inside Halvorsen Manor's masonry so no Richmond syndicate could ever buy Bramwell's sanctuary behind closed doors.\n\n"
                "MAGISTRATE FLETCHER lowers his spectacles slowly, staring hard from the glossy photograph down to CATHERINE CALDWELL.\n\n"
                "MAGISTRATE FLETCHER\n"
                "(banging his gavel down with a flat, decisive crack)\n"
                "Caldwell bloodline revocation standing is permanently struck! Marshals Bledsoe and Kowalski, stand down! Sole living custody of the eighteen sixty-four Sanctuary Charter transfers forthwith to Miss Clara Reid, and her archival suspension is lifted immediately. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_1864_sanctuary_reciprocity_seal",
                    100,
                    {
                        "activation_status": "firing",
                        "intensity_level": "caldwell_standing_forfeited_reid_stewardship_active",
                    },
                    "Fletcher enforces Evelyn's fidei commissum codicil, stripping Caldwell's bloodline standing permanently",
                    trigger_id="trg_1864_sanctuary_reciprocity_seal",
                )
                + " "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_evelyn_cornerstone_reid_veto",
                    75,
                    {
                        "activation_status": "firing",
                        "intensity_level": "clara_reid_sole_sanctuary_custodian_48h_probation",
                    },
                    "Sole sanctuary stewardship transfers lawfully to Clara Reid under 48-hour Clause Four probation",
                    trigger_id="trg_evelyn_cornerstone_reid_veto",
                )
                + "\n\n"
                "MAGISTRATE FLETCHER\n"
                "However, Councilman Penn's sworn testimony stays on my docket under forty-eight-hour Clause Four Compliance Probation ending Friday at five PM. One verified act of coercion inside Bramwell County limits, Mr. Halvorsen, and I sign forfeiture on the spot.\n\n"
                "Clerk Hollis slides CLARA's brass Archive keys neatly across the rail. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    75,
                    {
                        "location": "courthouse_hearing_room",
                        "role": "municipal_archivist_and_sole_sanctuary_custodian",
                        "emotional": "fierce_unforgiving_clarity -> sober_stewardship_weight",
                    },
                    "Clara reclaims her municipal Archive keys and assumes sole lawful custody of the 1864 Sanctuary Charter",
                )
                + " CATHERINE CALDWELL snaps her leather briefcase shut once, utterly unruffled. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_catherine_caldwell",
                    75,
                    {
                        "location": "courthouse_hearing_room",
                        "emotional": "icy_clause_four_pivot -> scorched_earth_bond_siege",
                    },
                    "Stripped of bloodline standing, Caldwell pivots immediately to municipal bond-default siege",
                )
                + "\n\n"
                "CATHERINE CALDWELL\n"
                "Keep your antique parchment, Miss Reid. Just remember what those forty million dollars are cross-collateralized against. When Piedmont Heritage defaults Friday at five PM because your Charter blocks development, Richmond banker Leland Pruitt freezes Bramwell Crossing's municipal waterworks and county school payroll by Monday morning. Explain your great-great-grandmother's honor to two thousand neighbors when their checks bounce."
            )
        },
        "player_handoff": {
            "active_dilemma": "You won the courtroom war cleanly without a drop of blood or compulsion, stripping Catherine Caldwell's standing and vesting the Charter in Clara Reid; yet Fletcher imposed a 48-hour Clause Four probation until Friday 5:00 PM, and Caldwell just aimed the $40M bond default straight at Bramwell Crossing's waterworks and school payroll.",
            "prompt": "Forty-two minutes later at 8:10 AM outside on the sunlit Courthouse steps, Isabel intercepts you and Clara with blistering anger over Arthur Penn's sworn Beat 4-5 cabernet testimony right before Martin Galloway delivers a stark warning about Richmond's next move. How do you face Isabel without dodging the bill for Creek Tavern?",
        },
    }

    return [
        (move_41, beat_41),
        (move_42, beat_42),
        (move_43, beat_43),
        (move_44, beat_44),
    ]


def _build_chunk_5_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 45-48 for Chunk 5."""

    # =========================================================================
    # BEAT 45: The Forty-Million-Dollar Hostage (Wednesday 8:10 AM)
    # =========================================================================
    move_45 = (
        "Stepping out of the brass courthouse doors into sharp November sun at eight-ten Wednesday "
        "morning alongside Clara and Henrik while anxious county clerks murmur over Catherine "
        "Caldwell's municipal bond threat down the brick walk, I slow cleanly as Isabel blocks the "
        "granite rail with her digital recorder clicked visibly off in her coat pocket. Offering "
        "her zero smooth excuses for Arthur Penn naming her Friday cabernet questioning under oath "
        "ten minutes ago, I meet her blazing eyes squarely and tell her dryly that Creek Tavern is "
        "a debt I owe her on the nose, right before Investigator Martin Galloway descends the steps "
        "with his steel briefcase and a colder piece of news from Richmond."
    )
    beat_45 = {
        "turn_metadata": {
            "beat_id": 45,
            "scene_title": "The Forty-Million-Dollar Hostage",
            "location_id": "loc_courthouse_front_steps",
            "in_world_timestamp": "2026-11-04T08:10:00Z",
            "in_world_day_label": "Wednesday, Nov 04, 2026 | 8:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "42 minutes",
            "calendar_check": "Advances monotonically +42m from 2026-11-04T07:28:00Z to 2026-11-04T08:10:00Z (Wednesday morning); moves outside onto Bramwell Courthouse front steps post-adjournment.",
            "why_cut_here": "Delivers a sharp, earned distant-callback reckoning over Beat 4-5's Creek Tavern compulsion as Isabel reasserts ferocious editorial independence, then cuts on Galloway's stark two-front warning: Leland Pruitt arrives tomorrow with the municipal foreclosure hammer, and Caldwell may hire off-book hunters before Friday 5:00 PM.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel wants total, uncompromised editorial accountability from Damian after Beat 4's compulsion nearly became Caldwell's courtroom sword; Galloway wants Damian and Clara to understand how thin state protection becomes once Richmond money moves off-book; Clara wants to protect Bramwell's waterworks without surrendering Evelyn's Charter.",
                    "what_if_they_fail": "If Isabel loses faith in Clara's press transparency, the town only hears Caldwell's version of Friday's payroll freeze; if they underestimate Caldwell's off-book pivot, they walk blind into Thursday night.",
                    "why_now": "56 hours and 50 minutes remain until Friday 5:00 PM's $40M bond default and the end of Clause Four probation.",
                },
                "value_charge_flip": "post_trial_relief: + -> fractured_by_isabel_and_richmond_warning",
                "active_opposition_and_clock": "56h 50m to Friday 5:00 PM $40M municipal bond default and Clause Four probation close; Caldwell already phoning Richmond managing partners and banker Leland Pruitt.",
                "someone_behaves_badly": "Isabel refuses Damian's dry apology outright on the courthouse steps, telling him coldly in front of Clara that she trusts Clara's municipal stewardship and not one syllable of Damian's cleverness.",
            },
            "core_problem": "Damian hoped surviving the courtroom would close the old Creek Tavern ledger; Arthur Penn's sworn testimony forced Isabel to confront how close Damian's Beat 4 shortcut came to burning her own journalistic credibility in public.",
            "pressure_and_dilemma": "Isabel is both the only press voice capable of exposing Piedmont Heritage's $40M municipal blackmail to Bramwell Crossing AND an fiercely autonomous reporter who will burn Halvorsen Manor too if she catches one more mind trick.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Galloway remains vervain-shielded; Clara stands unshielded holding her restored municipal Archive keys.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "suppressed_by_context",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "DISTANT CALLBACK (Beats 4, 5, 9): Suppressed since Clara's Saturday killswitch, yet its real-world residue just exploded in Arthur Penn's sworn testimony, driving Isabel's fierce independence right now.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan is off-screen logging the marshal stand-down and booking courthouse exit traffic cleanly.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Honored visibly; Clara stands beside Damian as equal partner rather than defending his old Beat 4 compulsion.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Resumes full live force the moment Arthur Penn stepped off the sworn witness stand and left the courthouse.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Caldwell standing struck; 48-hour Clause Four Compliance Probation strictly enforced inside Bramwell County limits until Friday 5:00 PM.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Active under Clara Reid's living stewardship; expires only upon proven county-seal compulsion or written Reid revocation.",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Arthur Penn just aired her Beat 5 Blue Ridge Inn cabernet questions under sworn oath, reminding her bitterly of Beat 4's Creek Tavern compulsion",
                        "Catherine Caldwell lost ancestral standing yet immediately threatened Bramwell Crossing's municipal waterworks and school payroll via $40M in cross-collateralized Piedmont Heritage bonds",
                    ],
                    "falsely_believes": [
                        "Publishing Thursday morning's full Chronicle exposé on Piedmont Heritage's $40M bond structure will shame Richmond into backing off"
                    ],
                    "hides": [
                        "Sharp professional dread that any further link to Damian's mind tricks could end her Virginia press career permanently"
                    ],
                    "must_not_know": [
                        "Damian will consider targeting banker Leland Pruitt outside the county boundary tomorrow evening"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Caldwell placed an urgent encrypted call to her Richmond partners from the courthouse vestibule five minutes ago",
                        "Richmond banker Leland Pruitt is driving down Route 29 tomorrow with formal municipal foreclosure notices, and Caldwell has deep ties to private off-book hunter crews",
                    ],
                    "falsely_believes": [
                        "His own Virginia State Heritage badge will remain untouched through Friday's probation window"
                    ],
                    "hides": [
                        "Quiet respect seeing Clara refuse to dodge the civic weight of her new Charter custody"
                    ],
                    "must_not_know": [
                        "Damian planted trg_deputy_vervain_blindspot on Harlan and trg_penn_ledger_candor_vow on Penn"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Isabel is fiercely independent and will print every verified bond fact by Thursday morning while refusing to protect Damian",
                        "Galloway expects both a municipal foreclosure ambush from Leland Pruitt and possible off-book private hunters before Friday 5:00 PM",
                    ],
                    "falsely_believes": [
                        "The Archive's municipal bond ledgers hold enough lawful ammunition to block Pruitt without any further compulsion"
                    ],
                    "hides": [
                        "Deep exhaustion after thirty-six sleepless hours finally tugging at her shoulders once the adrenaline fades"
                    ],
                    "must_not_know": [
                        "Ray Dillard is already recruiting two private extraction specialists out of Richmond on Caldwell's retainer"
                    ],
                },
            },
            "cause_and_effect": "Beat 44 (Fletcher struck Caldwell's standing yet Caldwell threatened Bramwell Crossing's $40M municipal bond default) -> Because Isabel intercepts Damian over Penn's sworn Beat 4-5 testimony and commits to Thursday's Chronicle exposé while Galloway warns of Leland Pruitt and off-book hunters -> Clara heads straight into a marathon day auditing town bond ledgers while setting up Wednesday night's quiet reckoning at Halvorsen Manor.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Forgive Damian breezily because they won the hearing and joke about grabbing drinks.",
                    "original_chosen_reaction": "Keep her recorder clicked off deliberately, slice straight through Damian's wry nod with cold journalistic honesty about how Penn nearly weaponized Creek Tavern against her career, and pledge her Thursday front page strictly to Bramwell's readers and Clara's clean records.",
                    "new_light_reframe": "Honors Beat 4-9's emotional continuity and proves past shortcuts leave real, lasting scars even after a legal win.",
                    "voice_fingerprint_check": "Sharp, fast newsroom clarity with zero cheap sentiment.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Pat Damian on the back as a new teammate.",
                    "original_chosen_reaction": "Pause on the third granite step with his briefcase in hand, deliver two clipped sentences about Caldwell's Richmond phone call and Leland Pruitt's municipal foreclosure hammer, and remind Damian dryly that Friday's probation clock still belongs to the Commonwealth.",
                    "new_light_reframe": "Maintains Galloway's flinty institutional credibility.",
                    "voice_fingerprint_check": "Spare, bone-dry Richmond prosecutor cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sober, unguarded recognition that Isabel's anger is entirely earned and cannot be charmed away with a crooked grin.",
                    "whole_life_pressure": "Two townspeople walking past on Main Street already glance sideways at Clara clutching her Archive keys.",
                    "sensory_perceptions": {
                        "sight": "Bright morning frost melting off limestone rails, Isabel's fierce unblinking stare, and Martin Galloway descending the steps behind Marshal Bledsoe's departing SUV.",
                        "hearing": "Courthouse doors clacking shut, county clerks whispering anxiously along the brick walk, and Isabel's crisp heels pivoting.",
                        "touch_and_kinesthetics": "Cold morning breeze on his cheekbones and Clara's calm shoulder two feet beside his.",
                        "smell": "Frost-thawed boxwood, damp newsprint, and distant diner coffee.",
                        "taste": "Sharp winter air.",
                    },
                    "triggered_memories": [
                        "Isabel laughing over pinot noir at Creek Tavern Thursday night right before he tapped her glass rim and rewrote her Friday afternoon."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, unarmored candor",
                        "hidden_underlying_emotion": "Genuine regret seeing the real-world price of his Beat 4 shortcut written across a brilliant reporter's face",
                    },
                    "needs": [
                        "Accept Isabel's boundary cleanly and hear Martin Galloway's Richmond warning before driving Clara home to audit the bond ledgers"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Raw professional pride stinging after hearing Arthur Penn paint her as Damian Halvorsen's wind-up toy on a sworn court transcript.",
                    "whole_life_pressure": "Her managing editor just texted demanding a 1,400-word lead story on the $40M waterworks bond threat before midnight press lock.",
                    "sensory_perceptions": {
                        "sight": "Damian standing still without his usual smirk, Clara holding her restored brass Archive keys, and two town councilors hurrying anxiously down Main Street.",
                        "hearing": "The rumble of Marshal Bledsoe's state SUV pulling out onto the avenue.",
                        "touch_and_kinesthetics": "Cold aluminum recorder resting silent inside her leather jacket pocket.",
                        "smell": "Cold stone, car exhaust, and fresh coffee.",
                        "taste": "Bitter espresso and sharp pride.",
                    },
                    "triggered_memories": [
                        "Sitting across from Arthur Penn at the Blue Ridge Inn Friday afternoon feeling brilliant, only to realize Saturday night that Damian had planted the script."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, blistering editorial detachment",
                        "hidden_underlying_emotion": "Shaken anger knowing how close Creek Tavern came to ruining both her career and Clara's sanctuary",
                    },
                    "needs": [
                        "Draw an unmistakable line with Damian once and for all",
                        "Break Piedmont Heritage's $40M municipal bond blackmail wide open in Thursday's Chronicle",
                    ],
                    "intentions": "Reject Damian's easy acknowledgment cleanly, confirm her Thursday front page directly to Clara, and head straight to the Chronicle newsroom.",
                    "internal_monologue": "He sits there looking contrite after Arthur Penn reads my Friday wine glass into a Virginia court transcript. Never again. I will tear Piedmont Heritage's forty-million-dollar water bond to shreds for Bramwell Crossing by sunrise tomorrow, and Damian Halvorsen stays strictly on the far side of my press line.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Grim institutional foresight watching Catherine Caldwell pivot from state court to financial siege.",
                    "whole_life_pressure": "His Richmond bureau supervisor already left two curt voicemails asking why he embarrassed a senior Virginia Supreme Court litigator in open court.",
                    "sensory_perceptions": {
                        "sight": "Caldwell's black sedan idling half a block away while she speaks sharply into her phone behind tinted glass.",
                        "hearing": "Isabel's parting heels clicking briskly toward Main Street.",
                        "touch_and_kinesthetics": "Heavy steel handle of the evidence case weighing on his gloved hand.",
                        "smell": "Exhaust, damp stone, and cold vervain tea.",
                        "taste": "Dry winter fatigue.",
                    },
                    "triggered_memories": [
                        "Watching an indicted Richmond developer hire three unlicensed bounty contractors the week a judge froze his escrow."
                    ],
                    "emotions": {
                        "surface_emotion": "Bone-dry, wintry caution",
                        "hidden_underlying_emotion": "Real concern that Bramwell Crossing is about to get crushed between Richmond bond lawyers and off-book muscle",
                    },
                    "needs": ["Warn Clara and the Halvorsen brothers plainly about Leland Pruitt's Thursday arrival and off-book hunter risk"],
                    "intentions": "Deliver his terse briefing on the steps and return inside to log the impounded Charter transfer.",
                    "internal_monologue": "Caldwell is already on the line with Richmond. Tomorrow Leland Pruitt brings the municipal foreclosure papers to scare the mayor, and if that stalls before Friday five PM, Caldwell knows plenty of private men who do not wear state badges.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed solidarity with Isabel mixed with grim civic focus over the $40M bond schedule.",
                    "whole_life_pressure": "She needs to unlock the Founders' Archive by nine o'clock and pull twenty years of Mill Creek municipal bond covenants before Mayor Odom panics.",
                    "sensory_perceptions": {
                        "sight": "Isabel's straight back striding away down Main Street and Galloway nodding once toward Caldwell's distant sedan.",
                        "hearing": "Galloway's gravel-low warning about off-book private contractors.",
                        "touch_and_kinesthetics": "Brass Archive keys clicking warmly inside her wool coat pocket.",
                        "smell": "Cold November morning air and faint cedar from Henrik's coat.",
                        "taste": "Clean morning wind.",
                    },
                    "triggered_memories": [
                        "Isabel standing up in that courtroom yesterday invoking Shield Law even though Damian had wronged her four days earlier."
                    ],
                    "emotions": {
                        "surface_emotion": "Calm, iron-steady composure",
                        "hidden_underlying_emotion": "Quiet ache for Isabel paired with fierce determination to beat Pruitt's bond math before Friday",
                    },
                    "needs": ["Respect Isabel's boundary, absorb Galloway's warning, and dig straight into the municipal bond ledgers today"],
                    "intentions": "Thank Galloway cleanly, back Isabel's editorial independence without making excuses for Damian, and head straight to the Archive.",
                    "internal_monologue": "Isabel earned every syllable of that anger. And Galloway is right: Caldwell is not driving back to Richmond empty-handed. First I pull every Mill Creek water bond in the county vault today, and tonight we figure out how to keep both this town and Halvorsen Manor standing.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. BRAMWELL COURTHOUSE FRONT STEPS - MORNING\n\n"
                "Cold sunlight glints across wet granite. ISABEL halts squarely at the balustrade, digital recorder clicked dark in her palm, looking straight past Damian's wry quiet.\n\n"
                "ISABEL\n"
                "Keep the rueful charm, Damian. You just sat three yards away while Arthur Penn read my Friday cabernet interview into a sworn Virginia court transcript to paint me as your trained parrot. Every syllable he used in there came straight off Creek Tavern six nights ago. Clara killed your little silver-glass loop Saturday, yet your fingerprints still nearly buried my career in front of half this county.\n\n"
                "CLARA\n"
                "You owe him zero forgiveness, Isabel. Not today, not ever. Are you still running the forty-million-dollar bond filings?\n\n"
                "ISABEL\n"
                "(turning cleanly to Clara, steel warming by half a degree)\n"
                "Front page tomorrow morning at six AM, Clara. Every cross-collateralized Mill Creek water lien, Arthur Penn's Richmond banker Leland Pruitt, and Piedmont Heritage's Friday five PM default clock. I am printing it for Bramwell Crossing's taxpayers and because your municipal records are clean. Do not ask me for favors, Damian, and do not ever step near my press line again. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {
                        "location": "courthouse_front_steps",
                        "emotional": "stung_lucid_fury -> iron_press_autonomy",
                        "social_relational": "cuts_off_damian_supports_clara_public_records",
                    },
                    "Isabel holds Damian accountable for Beat 4's Creek Tavern compulsion while committing her Thursday front page strictly to Bramwell's public interest",
                )
                + "\n\n"
                "Isabel pivots briskly down the brick walk. INVESTIGATOR GALLOWAY stops two steps above them, nodding once toward a black sedan idling down the block. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    25,
                    {
                        "location": "courthouse_front_steps",
                        "emotional": "iron_lawful_alignment -> grim_two_front_warning",
                    },
                    "Galloway warns Damian and Clara of Caldwell's Richmond bond squeeze and potential off-book hunter contractors",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Listen carefully, all three of you. Catherine Caldwell just spent four minutes on an encrypted line with Richmond. Banker Leland Pruitt drives down Route Twenty-Nine tomorrow morning to tell your mayor Bramwell's waterworks and school payroll freeze Friday at five unless Miss Reid signs a voluntary sanctuary waiver.\n\n"
                "HENRIK\n"
                "She cannot force Clara's hand with a municipal memo, Investigator.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "No. Which is why you watch the timber line after dark too. When Richmond real-estate syndicates lose their state marshals, they hire private men who do not check county badges. Keep your probation clean until Friday five PM, Mr. Halvorsen. One slip inside this county seal, and I cannot help you.\n\n"
                "CLARA\n"
                "(slipping her restored brass Archive keys calmly into her coat)\n"
                "Then I spend today auditing every Mill Creek municipal bond in my vault. Tonight, we look at the real math without a single secret left on the table."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel drew a razor-sharp line over Creek Tavern while pledging Thursday's front page to expose Piedmont Heritage's bond blackmail, and Galloway warned of both banker Leland Pruitt's Thursday municipal squeeze and off-book private hunters before Friday 5:00 PM.",
            "prompt": "Fast-forward thirteen hours and thirty minutes to 9:40 PM Wednesday night inside Halvorsen Manor's firelit library after a grueling day of municipal bond audits, with Henrik out patrolling the Mill Creek timber line and Evelyn's third diary page resting beside Clara's untouched brass vervain locket on the desk. How do you meet Clara in the rare, unarmored quiet before Thursday's storm hits?",
        },
    }

    # =========================================================================
    # BEAT 46: The Unforged Quiet (Wednesday 9:40 PM — Time Skip + Consensual Adult Gothic Intimacy 50/50)
    # =========================================================================
    move_46 = (
        "I fast-forward thirteen hours and thirty minutes to nine-forty Wednesday night inside "
        "Halvorsen Manor's firelit library after twelve straight hours of municipal bond ledgers, "
        "watching rain mist lightly across the tall panes while Henrik patrols the Mill Creek road "
        "with Deputy Harlan. Setting two neat glasses of single-barrel bourbon aside without pushing "
        "either toward Clara, I notice Evelyn Reid's third diary page lying beside Clara's restored "
        "brass Archive keys and her untouched brass vervain locket on the far desk corner. Turning "
        "quietly toward her in the firelight with zero wry deflection left in me, I ask softly "
        "whether the woman who slipped a decoy Gala seating chart out of her left pocket six rainy "
        "nights ago ever imagined owning the roof over my head."
    )
    beat_46 = {
        "turn_metadata": {
            "beat_id": 46,
            "scene_title": "The Unforged Quiet",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-11-04T21:40:00Z",
            "in_world_day_label": "Wednesday, Nov 04, 2026 | 9:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 30 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances monotonically +13h 30m from Wednesday 2026-11-04T08:10:00Z to Wednesday night 2026-11-04T21:40:00Z; relocates Damian and Clara to Halvorsen Manor library while Henrik patrols Mill Creek.",
            "why_cut_here": "Weaves a vivid Beat 1-2 distant callback (rainy Archive steps, left-pocket decoy Gala seating proof, 'Tuesday rain' bluff, untouched brass vervain locket) directly into Chunk 5's charged consensual adult gothic sensual/intimacy sequence (50% non-graphic soft-erotic literary prose: kissing, caressing, skin warmth, neck/collarbone/lips, breath, immortal restraint tension + 50% crisp HBO FADE TO BLACK cutting directly into Beat 47's morning-after reckoning).",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants to meet Clara wholly unmasked in the sanctuary she lawfully won for them, shedding a century of hollow thrill-seeking; Clara wants to claim this unhurried, unshielded night on equal adult footing before Thursday's municipal siege breaks.",
                    "what_if_they_fail": "If either retreats into irony or protective distance, they face Thursday's 40-million-dollar siege as tactical allies rather than chosen partners.",
                    "why_now": "Forty-three hours and twenty minutes remain before Friday 5:00 PM's bond default; tonight is their one quiet breath before Leland Pruitt hits town.",
                },
                "value_charge_flip": "battle_fatigue: heavy -> luminous_chosen_intimacy",
                "active_opposition_and_clock": "43h 20m to Friday 5:00 PM $40M bond default & Clause Four probation close; Henrik patrolling the Mill Creek timber line off-screen against private extraction scouts.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "After a century of hollow seductions and rigged wins, Damian stands inside a home legally held by the one woman who refused to be compelled on rainy limestone steps six nights ago.",
            "pressure_and_dilemma": "Tomorrow brings a brutal civic siege that may force hard compromises between Bramwell's payroll and Halvorsen Manor; tonight demands choosing genuine, unarmored presence without hiding behind witty armor.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "DISTANT CALLBACK (Beats 1-2 & 15): Clara's grandmother's brass vervain locket sits untouched on the far desk corner beside Evelyn's diary page; Clara's blood has been clear since Sunday 8:13 PM by sovereign choice.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan is off-screen running night perimeter patrol along Mill Creek Road, coordinating quietly with Henrik.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Fully honored; tonight's closeness is 100% voluntary, uncoerced, adult reciprocity.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Arthur Penn is off-screen brooding at home, terrified of touching a pen while awaiting Leland Pruitt's Thursday arrival.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Sanctuary holds peacefully under Clara Reid's custody through Wednesday night.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Active; Clara's living stewardship anchors Halvorsen Manor cleanly.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "She is completely unshielded, holding lawful custody of Halvorsen Manor, with her grandmother's brass locket resting untouched on the desk",
                        "Damian stood motionless through a courtroom ambush, took silver for her yesterday, and absorbed Isabel's blistering honesty today without a single defensive trick",
                    ],
                    "falsely_believes": [
                        "She still has until Friday afternoon before Mayor Odom and Leland Pruitt confront her directly at the Archive"
                    ],
                    "hides": [
                        "How fiercely she wants him tonight, not despite his restraint, but because of the exact iron grace it costs him to hold still for her"
                    ],
                    "must_not_know": [
                        "Leland Pruitt is already driving into Bramwell Crossing early tomorrow morning to meet Mayor Genevieve Odom"
                    ],
                    "nested_tom": [
                        "Clara sees Damian finally understands that earning one honest room outweighs a hundred years of easy illusions"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Mill Creek Road is quiet so far, though a gray Richmond sedan cruised past the bridge twice before nine",
                        "Damian and Clara stayed in the library after dinner and earned one quiet evening before Thursday's fight",
                    ],
                    "falsely_believes": [
                        "The Richmond sedan was merely one of Caldwell's process servers scouting the gate"
                    ],
                    "hides": [
                        "Quiet gratitude seeing his brother finally choose belonging over spectacle"
                    ],
                    "must_not_know": [
                        "Fugitive Ray Dillard was sitting in the passenger seat of that gray sedan mapping Halvorsen Manor's timber perimeter"
                    ],
                },
            },
            "cause_and_effect": "Beat 45 (Isabel's sharp Creek Tavern reckoning and Galloway's warning drove Clara into a marathon bond audit) -> Because Clara and Damian finally meet alone in the quiet firelit library beside Evelyn's diary page and the untouched brass locket from Beats 1-2 -> Both drop every last shred of ironic armor in charged, reciprocal adult sensuality before a crisp HBO fade-to-black carries them into Thursday morning's storm.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver a soapy romantic monologue or turn suddenly shy and passive.",
                    "original_chosen_reaction": "Laugh softly recalling her left-pocket Gala seating chart bluff on the wet Archive steps six nights ago, trace the warm healed line above Damian's cuffed wrist with unhurried adult heat, and draw his mouth straight down to hers on equal terms before guiding him past the firelight.",
                    "new_light_reframe": "Pays off Beats 1-2's intellectual duel as deep, earned adult sensuality built on chosen trust and fierce restraint.",
                    "voice_fingerprint_check": "Dry, luminous archival warmth turning low, breathless, and unmistakable.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A century of restless predatory hunger settling into razor-bright, aching tenderness as Clara's fingertips trace the newly healed line above his wrist.",
                    "whole_life_pressure": "The faint hiss of November rain against library glass and forty-three hours ticking quietly toward Friday five PM.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight warming the curve of Clara's throat and collarbone where no brass chain sits, the untouched locket glinting beside Evelyn's 1864 ink, and dark hair slipping past her wool collar.",
                        "hearing": "Crackling applewood, rain tapping tall panes, and the warm hush of Clara's breath rising cleanly beside his lips.",
                        "touch_and_kinesthetics": "Soft warmth of Clara's palms framing his jaw, smooth pulse beating steady beneath the skin of her collarbone, and fierce immortal restraint trembling cleanly under his fingertips.",
                        "smell": "Woodsmoke, rain-cooled cedar, warm linen, and the subtle warmth of her skin free of bitter vervain.",
                        "taste": "Soft warmth of her mouth and faint single-barrel oak.",
                    },
                    "triggered_memories": [
                        "Six nights ago on the wet Archive steps when she corrected his calendar deadpan and slid a decoy seating proof into his palm without flinching."
                    ],
                    "emotions": {
                        "surface_emotion": "Low, unguarded devotion",
                        "hidden_underlying_emotion": "Startled stillness realizing this single honest hour means more than a century of stolen nights",
                    },
                    "needs": [
                        "Hold Clara with complete presence and earned restraint, letting nothing rush or fracture this night"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Twelve hours of ledger tension melting cleanly into electric, clear-eyed desire anchored in total freedom.",
                    "whole_life_pressure": "Tomorrow's Archive ledger audit and Mayor Odom's panic wait on the far side of dawn.",
                    "sensory_perceptions": {
                        "sight": "Damian's dark gaze wholly stripped of sarcasm in the firelight, the healed silver line above his cuff, and her brass locket sitting quiet three yards away on the desk.",
                        "hearing": "Soft crackle of settling logs and Damian's low exhale against the curve of her neck.",
                        "touch_and_kinesthetics": "Warm linen of his collar slipping under her fingers, the steady strength in his palms against her waist, and the slow heat of his mouth tracing her jaw and collarbone.",
                        "smell": "Cedar smoke, rain outside the tall windows, and clean skin.",
                        "taste": "Warm lips and quiet velvet heat.",
                    },
                    "triggered_memories": [
                        "Walking away down the wet limestone stairs in Beat 2 thinking he was simply a gorgeous, dangerous antique, never guessing she would trust him unshielded inside his own library."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, wickedly candid intimacy",
                        "hidden_underlying_emotion": "Fierce, luminous certainty choosing him completely with her eyes wide open",
                    },
                    "needs": [
                        "Close the space between them unhurriedly and claim this night without armor or ghosts"
                    ],
                    "intentions": "Answer his Beat 1-2 tease with quiet warmth, trace his healed wrist, kiss him slowly along mouth and jaw, and draw him cleanly past the firelight.",
                    "internal_monologue": "Six nights ago I hid a brass locket under my scarf and handed him a misspelled seating chart. Tonight my throat is clear, Evelyn's charter sits on that desk, and the fiercest man in Virginia is holding every ounce of his strength still just to match my breath. Come closer, Damian.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, watchful brotherhood keeping the road secure so Damian and Clara can have one uninterrupted night.",
                    "whole_life_pressure": "Rain turning cold along Mill Creek Bridge while he logs a gray Virginia-plated sedan passing twice.",
                    "sensory_perceptions": {
                        "sight": "Red taillights fading past the wet hemlock curve toward Route 29.",
                        "hearing": "Rain steady on his coat hood and creek water rushing beneath stone arches.",
                        "touch_and_kinesthetics": "Cold leather gloves tucked inside his overcoat.",
                        "smell": "Wet hemlock and damp road gravel.",
                        "taste": "Cold mist.",
                    },
                    "triggered_memories": [
                        "Evelyn Reid telling him in 1864 that even an immortal needs a hearth he did not steal."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady, quiet vigilance",
                        "hidden_underlying_emotion": "Wary suspicion about that gray Richmond sedan",
                    },
                    "needs": ["Watch the manor road through the night and pick up Thursday's Chronicle at dawn"],
                    "intentions": "Check the northeast gate lock once more and stay on patrol until sunrise.",
                    "internal_monologue": "Same gray sedan twice in forty minutes, slowing right past the timber cut. Caldwell is already scouting the road. Let them have tonight in peace; tomorrow we lock down the whole ridge.",
                    "offscreen_activity": "Patrolling Mill Creek Road in the cold rain, Henrik logs an unfamiliar gray Richmond sedan slowing twice near Halvorsen Manor's timber line before heading back toward Route 29.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Firelight glows warm across walnut shelves. Rain taps tall glass. CLARA sets Evelyn's diary page gently beside the untouched brass locket, turns toward Damian with a quiet, radiant smile, and closes the distance between them.\n\n"
                "CLARA\n"
                "Six nights ago on those wet Archive steps, Mr. Halvorsen, I stood with dried vervain tucked beneath my wool collar, corrected your calendar deadpan, and slipped Councilman Penn's misspelled seating chart straight out of my left pocket just to see if your vanity would blink.\n\n"
                "Her fingertips glide warmly along the smooth, healed line above his rolled cuff, then rise to catch the soft wool at his collar.\n\n"
                "CLARA\n"
                "Never once did I imagine standing here unshielded holding Evelyn's charter in my coat pocket, or watching you take silver and walk through a packed courtroom without touching a single mind. You looked utterly terrifying in that gallery today, Damian, simply by standing still.\n\n"
                "She tilts her chin up cleanly, guiding his mouth down to hers. Lips part slow and warm, unhurried, tasting of oak and quiet heat as his palms settle firm and steady against her waist, immortal strength held on a razor edge of tenderness. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    75,
                    {
                        "location": "halvorsen_manor_library",
                        "emotional": "sober_stewardship_weight -> radiant_unshielded_devotion",
                        "social_relational": "sovereign_chosen_partner_intimate_bond",
                    },
                    "Clara initiates unhurried, unshielded sensual intimacy with Damian on equal footing beside the untouched brass locket",
                )
                + " "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    75,
                    {
                        "location": "halvorsen_manor_library",
                        "emotional": "wry_grounded_warmth -> unarmored_devoted_stillness",
                    },
                    "Damian meets Clara's unshielded closeness with complete restraint and earned presence",
                )
                + "\n\n"
                "CLARA\n"
                "(breath warming softly against his jaw as his lips trace down her throat to the steady pulse along her collarbone)\n"
                "Do not hold back like I am porcelain, Damian. Look where that brass locket is sitting. Three yards away on oak. Every inch of this room, every breath tonight, is mine to give.\n\n"
                "Her fingers thread softly through the dark hair at his nape, caressing the warm curve of his neck as she pulls his mouth cleanly back to hers, skin warm against skin in the amber hearth glow.\n\n"
                "CLARA\n"
                "(murmuring low against his lips, wry tenderness bright in her voice)\n"
                "Tomorrow belongs to Richmond bankers, town payroll, and forty million in crooked liens. Tonight belongs strictly to us. No ledgers, no clever wagers, and no ghosts at the door. Stay right here with me.\n\n"
                "She draws him softly away from the oak desk as firelight washes across the floorboards.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "After an unarmored, deeply earned Wednesday night together cutting on a crisp fade-to-black, bright Thursday morning arrives with forty-eight hours compressed down to thirty-three hours before Friday 5:00 PM's $40M municipal bond default.",
            "prompt": "Fast-forward ten hours and ten minutes across the fade-to-black to 7:50 AM Thursday morning inside Halvorsen Manor's sunlit kitchen as Clara pours real coffee and Henrik walks in carrying Thursday's explosive Blue Ridge Chronicle front page right as County Clerk Walter Hollis calls voluntarily with urgent news from Town Hall.",
        },
    }

    # =========================================================================
    # BEAT 47: Morning After the Ledger (Thursday 7:50 AM — Time Skip Aftermath)
    # =========================================================================
    move_47 = (
        "I fast-forward ten hours and ten minutes across the fade-to-black to seven-fifty Thursday "
        "morning inside Halvorsen Manor's sunlit kitchen, leaning warmly against the marble island "
        "while Clara pours two steaming mugs of real pour-over coffee in a soft slate-gray knit "
        "sweater with her throat completely clear of vervain. Smiling wryly as she hands me the "
        "dark ceramic mug without mocking my cavalry-scout brewing this time, I glance cleanly "
        "toward the terrace doors as Henrik strides in holding Thursday morning's fresh Blue Ridge "
        "Chronicle front page right as Clara's phone rings with County Clerk Walter Hollis's name "
        "flashing on the screen."
    )
    beat_47 = {
        "turn_metadata": {
            "beat_id": 47,
            "scene_title": "Morning After the Ledger",
            "location_id": "loc_halvorsen_manor_kitchen",
            "in_world_timestamp": "2026-11-05T07:50:00Z",
            "in_world_day_label": "Thursday, Nov 05, 2026 | 7:50 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 10 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP AFTER FADE-TO-BLACK: Advances monotonically +10h 10m from Wednesday 2026-11-04T21:40:00Z to Thursday morning 2026-11-05T07:50:00Z (33h 10m before Friday 5:00 PM bond default); relocates cleanly to Halvorsen Manor kitchen.",
            "why_cut_here": "Pays off the Beat 46 fade-to-black with grounded HBO morning-after psychological warmth (echoing Beat 13's coffee callback!), confirms Isabel delivered her explosive Thursday Chronicle exposé on Piedmont Heritage's $40M default, and proves Clerk Walter Hollis is now acting 100% voluntarily after trg_hollis_chain_of_custody_tell expired -- calling to warn that Leland Pruitt just hit Bramwell Town Hall to hold the town's waterworks and school payroll hostage!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Damian want to carry last night's grounded belonging straight into an honest civic defense; Henrik wants to flag the scouting Richmond sedan he spotted overnight; Walter Hollis wants to warn Clara before Mayor Odom and Leland Pruitt ambush her at the Founders' Archive.",
                    "what_if_they_fail": "If Mayor Genevieve Odom panics publicly before Clara audits Pruitt's bond covenants, Bramwell Crossing turns against Halvorsen Manor and pressures Clara to sign away Evelyn's sanctuary.",
                    "why_now": "33 hours and 10 minutes remain until Friday 5:00 PM's $40M bond default; Leland Pruitt is already sitting inside Mayor Odom's office right now.",
                },
                "value_charge_flip": "morning_after_belonging: + -> besieged_by_municipal_ultimatum",
                "active_opposition_and_clock": "33h 10m to Friday 5:00 PM $40M municipal bond default and Clause Four probation expiry; Leland Pruitt actively pressuring Mayor Genevieve Odom right now; gray Richmond sedan scouted Mill Creek Road overnight.",
                "someone_behaves_badly": "Henrik drops his polite morning greeting after two seconds to challenge Damian bluntly on whether they are ready to face a town mayor who genuinely believes Clara's sanctuary is bankrupting Bramwell's teachers.",
            },
            "core_problem": "Isabel's Thursday front page blew Piedmont Heritage's $40M scheme open, yet instead of retreating, Leland Pruitt arrived at dawn to weaponize Bramwell's panic straight at Clara's municipal desk.",
            "pressure_and_dilemma": "Walter Hollis's voluntary warning proves honest human decency still exists in Bramwell Crossing, yet honest decency alone will not stop a $40M corporate acceleration notice maturing tomorrow at five.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara moves through bright Thursday morning completely unshielded and serene.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan is off-screen running morning courthouse detail and running plates on the gray sedan Henrik reported.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Fully honored; mutual candor and voluntary trust define the room.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Arthur Penn remains bound off-screen whenever ink touches paper outside a formal courtroom.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clause Four probation active across all of Bramwell County through Friday 5:00 PM.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Caldwell and Pruitt are now targeting the exact written-revocation exception in Evelyn's cornerstone rider by trying to force Clara to sign a voluntary Reid-Line Sanctuary Waiver.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Isabel kept her word: Thursday's Blue Ridge Chronicle banner exposes Piedmont Heritage's $40M Mill Creek bond default",
                        "Walter Hollis called voluntarily (with zero compulsion active!) warning that banker Leland Pruitt and Catherine Caldwell are meeting Mayor Genevieve Odom right now and heading to Clara's Archive at 1:00 PM demanding a voluntary Reid-Line Sanctuary Waiver",
                    ],
                    "falsely_believes": [
                        "Leland Pruitt's bond acceleration paperwork is completely public and standard rather than hiding an off-book Cayman/Richmond disbursement sheet"
                    ],
                    "hides": [
                        "Quiet, settled glow from last night sharpening into protective resolve for both Damian and her neighbors"
                    ],
                    "must_not_know": [
                        "Pruitt's briefcase holds an unlogged beneficial-owner escrow page linking Piedmont Heritage directly to paid private security contractors"
                    ],
                },
                "npc_clerk_hollis": {
                    "knows": [
                        "Richmond banker Leland Pruitt just walked into Mayor Odom's office with Catherine Caldwell carrying a voluntary Reid-Line Sanctuary Waiver and municipal freeze notices",
                        "His thirty-year conscience tells him Clara Reid deserves five hours' warning before they corner her at the Archive",
                    ],
                    "falsely_believes": [
                        "He is simply returning a decent colleague's kindness after surviving Wednesday's hearing"
                    ],
                    "hides": [
                        "Real worry for his own county pension fund if Piedmont Heritage freezes town accounts Friday"
                    ],
                    "must_not_know": [
                        "Damian ever planted a temporary compulsion on him Monday morning"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "A gray Richmond sedan cruised slowly past Halvorsen Manor's timber line twice in the rain last night",
                        "Isabel's Thursday front page has every coffee shop on Main Street buzzing right as Leland Pruitt lands in Mayor Odom's office",
                    ],
                    "falsely_believes": [
                        "The gray sedan was simply Caldwell's legal investigator checking the gate"
                    ],
                    "hides": [
                        "Quiet warmth seeing Clara's easy morning poise beside Damian, even under siege"
                    ],
                    "must_not_know": [
                        "Ray Dillard is already inside Bramwell County wiring red-vervain perimeter flares"
                    ],
                },
            },
            "cause_and_effect": "Beat 46 (Damian and Clara shared an unshielded Wednesday night cutting on a crisp fade-to-black) -> Because Thursday morning brings Isabel's Chronicle front page, Henrik's report of a scouting Richmond sedan, and Walter Hollis's voluntary warning about Leland Pruitt and Mayor Odom -> Clara prepares to face Pruitt, Caldwell, and the Mayor directly inside her restored Founders' Archive at 1:15 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Panic over the Mayor calling and beg Damian to handle Leland Pruitt.",
                    "original_chosen_reaction": "Tease Damian warmly about graduating from frontier coffee (Beat 13 callback), thank Walter Hollis with crisp grace when he calls voluntarily, and immediately claim the 1:15 PM Archive meeting as her own turf.",
                    "new_light_reframe": "Shows how earned intimacy makes Clara steadier and sharper rather than softer.",
                    "voice_fingerprint_check": "Warm morning wryness shifting seamlessly into grounded archival authority.",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "obvious_cliche_reaction": "Sound terrified and hang up mid-sentence.",
                    "original_chosen_reaction": "Deliver a brisk, dignified thirty-year civil-service heads-up over speakerphone, reminding Clara dryly that his pension check is on that same town payroll too before wishing her sharp eyes.",
                    "new_light_reframe": "Proves genuine human decency outlives expired compulsion.",
                    "voice_fingerprint_check": "Courteous, slightly formal small-town Virginia clerk cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet anchor from last night keeping his mind razor-clear as Caldwell's financial siege kicks into gear.",
                    "whole_life_pressure": "Thirty-three hours and ten minutes until Friday 5:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Bright November sun slanting across white marble, Clara in a soft slate-gray knit sweater with her throat clear of brass, and Henrik laying fresh folded newsprint beside the ceramic kettle.",
                        "hearing": "Pour-over coffee steaming into stoneware, newsprint snapping flat, and Walter Hollis's courteous voice crackling through speakerphone.",
                        "touch_and_kinesthetics": "Warm glazed ceramic in his palm and the calm brush of Clara's hip beside his elbow.",
                        "smell": "Fresh dark roast, printer's ink off the Chronicle, and cold cedar from Henrik's jacket.",
                        "taste": "Rich, properly brewed coffee.",
                    },
                    "triggered_memories": [
                        "Sunday morning in the upstairs parlor (Beat 13) when Clara winced at his burnt coffee and laughed while catching his boxwood-alley handiwork."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, dry morning ease",
                        "hidden_underlying_emotion": "Fierce, steady focus realizing Pruitt is coming straight for Clara's voluntary waiver exception",
                    },
                    "needs": [
                        "Accompany Clara to the Founders' Archive at 1:15 PM and read Leland Pruitt's exact financial pressure points"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unarmored calm from Wednesday night giving her crisp clarity over both the emotional weight and municipal math ahead.",
                    "whole_life_pressure": "She knows Mayor Genevieve Odom personally and hates seeing Caldwell frighten an honest small-town mayor with a $40M bond squeeze.",
                    "sensory_perceptions": {
                        "sight": "Isabel's bold Chronicle headline 'RICHMOND SYNDICATE HOLDS MILL CREEK WATER BONDS HOSTAGE' spread next to her steaming coffee mug.",
                        "hearing": "Walter Hollis's polite, urgent Virginia cadence over speakerphone.",
                        "touch_and_kinesthetics": "Warm wool knit sleeves pushed cleanly to her forearms.",
                        "smell": "Freshly ground pour-over coffee and crisp newsprint.",
                        "taste": "Clean dark roast.",
                    },
                    "triggered_memories": [
                        "Last night's quiet firelight beside the untouched brass locket, reminding her exactly why this home is worth fighting for cleanly."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, clear-eyed poise",
                        "hidden_underlying_emotion": "Deep affection for Damian balanced by sharp determination not to let Caldwell pit Bramwell's teachers against Halvorsen Manor",
                    },
                    "needs": [
                        "Verify what paperwork Leland Pruitt brought to Mayor Odom and confront them inside her own Archive at 1:15 PM"
                    ],
                    "intentions": "Share a dry morning beat with Damian, hear Walter Hollis's voluntary warning cleanly, and plan their 1:15 PM Archive stand.",
                    "internal_monologue": "Walter called completely on his own, no tricks, no whispers, just an honest clerk protecting his town. Caldwell wants me to sign Evelyn's written revocation clause to save Bramwell's waterworks. Let Leland Pruitt walk into my vault at one-fifteen and show me his bond addendum.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective realism sharpening after spotting that unfamiliar gray Richmond sedan twice in the dark rain.",
                    "whole_life_pressure": "Deputy Harlan has not called back yet on the Virginia plate digits Henrik scribbled down at two AM.",
                    "sensory_perceptions": {
                        "sight": "Damian and Clara standing side by side at the island with a calm ease Henrik has not seen in his brother in a century.",
                        "hearing": "Walter Hollis reading off Leland Pruitt's one o'clock Archive schedule.",
                        "touch_and_kinesthetics": "Cold morning newsprint folded cleanly beneath his fingers.",
                        "smell": "Fresh ink, wet gravel, and rich coffee.",
                        "taste": "Crisp autumn frost.",
                    },
                    "triggered_memories": [
                        "The cold chill of seeing strangers scout the manor road right before trouble hit in 1864."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, grounded urgency",
                        "hidden_underlying_emotion": "Quiet gladness for his brother undercut by grim alertness to both the Mayor's panic and the gray sedan",
                    },
                    "needs": ["Deliver Isabel's front page and flag the scouting sedan before Clara goes to the Archive"],
                    "intentions": "Lay the Chronicle down cleanly, warn them bluntly about both Mayor Odom's real panic and the Richmond sedan, and offer to watch the Archive steps while Clara meets Pruitt.",
                    "internal_monologue": "He finally looks at home in his own house. Good. Now we keep both eyes open, because a scared small-town mayor is harder to answer than a crooked councilman, and that gray sedan on Mill Creek Road was not admiring the trees.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR KITCHEN - MORNING\n\n"
                "Bright Thursday sun spills across marble. CLARA hands Damian a steaming stoneware mug in a soft slate-gray sweater, no locket at her throat, just as HENRIK lays Thursday's Blue Ridge Chronicle flat on the island. "
                + sc(
                    "W",
                    "object",
                    "obj_thursday_chronicle_bond_expose",
                    50,
                    {
                        "ownership_possession": "npc_henrik",
                        "spatial_location": "halvorsen_manor_kitchen_island",
                        "physical_condition": "fresh_thursday_frontpage_40m_bond_expose",
                    },
                    "Isabel publishes Thursday's explosive Chronicle front page exposing Piedmont Heritage's $40M Mill Creek municipal bond hostage scheme",
                )
                + "\n\n"
                "CLARA\n"
                "(warm, dry amusement curling softly as she lifts her own mug)\n"
                "There. Real pour-over coffee, zero scorched cavalry beans, and look at Isabel's banner headline. 'Richmond Syndicate Holds Mill Creek Water Bonds Hostage.' She kept every word of her promise without doing us a single personal favor.\n\n"
                "HENRIK\n"
                "She hit them hard, Clara, and they hit back before dawn. Also, a gray Richmond sedan crept past our timber line twice in the rain around two AM. Deputy Harlan is running the partial plate now.\n\n"
                "Clara's phone vibrates briskly beside the newspaper. She taps speakerphone cleanly.\n\n"
                "CLERK HOLLIS (V.O.)\n"
                "(courteous, brisk and unhurried)\n"
                "Good morning, Clara. Walter Hollis down at the Clerk's annex. My head feels clear as mountain glass today, and thirty years of county duty says you deserve fair warning. Richmond banker Leland Pruitt walked into Mayor Genevieve Odom's office at seven-thirty beside Catherine Caldwell. They are bringing a voluntary Reid-Line Sanctuary Waiver straight to your Founders' Archive desk at one-fifteen sharp.\n\n"
                "CLARA\n"
                "Thank you, Walter. Truly. What did Pruitt tell Mayor Odom?\n\n"
                "CLERK HOLLIS (V.O.)\n"
                "Showed her a bond cross-default schedule freezing Bramwell's municipal waterworks and county school payroll Friday at five PM unless you sign away Evelyn's sanctuary before tomorrow noon. Mayor Odom is white as chalk, Clara. My own pension rides on that ledger too, yet I know a Richmond shakedown when I smell one. Watch his fine print.\n\n"
                "The call clicks off. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clerk_hollis",
                    25,
                    {
                        "location": "courthouse_clerks_counter",
                        "emotional": "crisp_pension_proud_poise -> voluntary_civic_solidarity",
                    },
                    "Free of his expired compulsion, Clerk Hollis voluntarily warns Clara ahead of Pruitt's 1:15 PM Archive ambush",
                )
                + " HENRIK looks squarely across the island at Damian.\n\n"
                "HENRIK\n"
                "Notice which clause Caldwell just aimed at, Damian. Evelyn's cornerstone rider pauses if the living Reid heir revokes sanctuary voluntarily in writing. You cannot out-stare an honest small-town mayor terrified her teachers will not get paid Monday.\n\n"
                "CLARA\n"
                "(setting her mug down cleanly, steady as iron)\n"
                "Good thing I never planned on staring down Genevieve Odom. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "halvorsen_manor_kitchen",
                        "clothing_appearance": "slate_gray_knit_sweater_no_locket",
                        "emotional": "radiant_unshielded_devotion -> grounded_civic_resolve",
                        "knowledge_gained": "pruitt_and_mayor_odom_ambush_archive_at_1315",
                    },
                    "Clara transitions calmly from morning-after warmth into confronting Leland Pruitt's municipal waiver squeeze",
                )
                + " Let Leland Pruitt bring his bond schedule into my Archive at one-fifteen. If there is a single crooked line in forty million dollars of Richmond debt, we find it on my desk."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel's Thursday front page exposed the $40M lien, yet banker Leland Pruitt and Catherine Caldwell have terrified Mayor Genevieve Odom into backing a 1:15 PM Archive demand for Clara to sign a voluntary Reid-Line Sanctuary Waiver before Friday 5:00 PM freezes Bramwell Crossing's waterworks and school payroll.",
            "prompt": "Fast-forward five hours and twenty-five minutes to 1:15 PM inside the Founders' Archive as Mayor Odom, Catherine Caldwell, and sleek unshielded Richmond banker Leland Pruitt corner Clara across her oak desk with the voluntary waiver and bond acceleration packet. How do you read Pruitt in the room without breaking Clause Four inside Bramwell County?",
        },
    }

    # =========================================================================
    # BEAT 48: The Town Against the Charter (Thursday 1:15 PM)
    # =========================================================================
    move_48 = (
        "I fast-forward five hours and twenty-five minutes to one-fifteen Thursday afternoon inside "
        "the Founders' Archive reading room, standing calmly near the oak map table beside Henrik "
        "with both hands tucked lightly in my coat pockets while Clara sits composed behind her "
        "restored municipal desk facing Mayor Genevieve Odom, Catherine Caldwell, and unshielded "
        "Richmond banker Leland Pruitt. Catching zero trace of bitter vervain anywhere on Pruitt's "
        "tailored cashmere collar as he slides a crisp voluntary Reid-Line Sanctuary Waiver across "
        "Clara's blotter, I let Clara dissect his municipal bond covenants cleanly and ask Pruitt "
        "mildly why a respectable Virginia bond officer seems so eager to drive back out of Bramwell "
        "County by six o'clock tonight."
    )
    beat_48 = {
        "turn_metadata": {
            "beat_id": 48,
            "scene_title": "The Town Against the Charter",
            "location_id": "loc_founders_archive_vault",
            "in_world_timestamp": "2026-11-05T13:15:00Z",
            "in_world_day_label": "Thursday, Nov 05, 2026 | 1:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 25 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances monotonically +5h 25m from Thursday 2026-11-05T07:50:00Z to Thursday afternoon 2026-11-05T13:15:00Z (27h 45m before Friday 5:00 PM bond default); relocates cleanly to Founders' Archive.",
            "why_cut_here": "Brings the civic siege face-to-face as an honest, terrified Mayor Genevieve Odom begs Clara to save town payroll, Clara spots a smoking-gun Cayman/Richmond off-book escrow sub-account on Pruitt's acceleration addendum, and unshielded banker Leland Pruitt casually reveals his 6:00 PM bourbon stop at the Blue Ridge County-Line Tavern -- 0.6 miles OUTSIDE the Bramwell County Seal!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Mayor Genevieve Odom wants Clara to sign the Reid-Line Sanctuary Waiver so Bramwell's teachers and waterworks do not freeze Friday at five; Pruitt and Caldwell want Clara broken by neighborly guilt before 6:00 PM; Clara wants to expose the off-book fraud buried inside Pruitt's acceleration addendum.",
                    "what_if_they_fail": "At 6:00 PM tonight Pruitt drives back toward Richmond to lock formal default acceleration, leaving Bramwell Crossing facing municipal receivership tomorrow at 5:00 PM.",
                    "why_now": "27 hours and 45 minutes remain until Friday 5:00 PM, and Pruitt leaves Bramwell County at 6:00 PM sharp.",
                },
                "value_charge_flip": "civic_legitimacy: clara -> squeezed_by_honest_mayor_then_handed_county_line_clue",
                "active_opposition_and_clock": "27h 45m to Friday 5:00 PM bond default; 4h 45m until Leland Pruitt departs Bramwell County; Clause Four probation strictly barring compulsion inside Bramwell County limits.",
                "someone_behaves_badly": "Mayor Genevieve Odom cuts off Clara's historical defense with raw, desperate honesty, slamming her hand onto the archive desk and asking whether one nineteenth-century stone house is worth shutting off clean water for two thousand families.",
            },
            "core_problem": "This is not a crooked politician Clara can mock; Mayor Genevieve Odom is a decent civic official terrified for her town, weaponized ruthlessly by Caldwell and Leland Pruitt's cross-collateralized debt.",
            "pressure_and_dilemma": "Clara refuses to trade Evelyn's Charter for corporate extortion, yet Pruitt snaps his off-book escrow page out of reach before she can photograph the account number -- leaving only one razor-thin opening: Pruitt is unshielded and stopping 0.6 miles OUTSIDE the Bramwell County Seal at 6:00 PM!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Caldwell wears vervain; Leland Pruitt and Mayor Odom carry ZERO vervain, yet Clause Four strictly bars touching Pruitt's mind inside Bramwell County.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan is off-screen tracing the gray Richmond sedan plate Henrik logged overnight.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian makes zero move inside the Archive, setting up Beat 49's mandatory prior covenant disclosure to Clara over the county-line tavern opening.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Off-screen, Arthur Penn is quietly panicking as Caldwell prepares a separate timberland private-security waiver for Penn to sign tonight.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clause Four ('No Forced Mind Within the County Seal') strictly binds Damian inside this room -- yet stops literally at the granite Bramwell County boundary stone!",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Caldwell tries explicitly to trigger Evelyn's written-revocation exception by sliding the voluntary Reid-Line Sanctuary Waiver across Clara's desk.",
                },
            ],
            "who_knows_what": {
                "npc_leland_pruitt": {
                    "knows": [
                        "Clara Reid spotted the unlogged Schedule C Cayman/Richmond disbursement account code before he snapped his leather portfolio shut",
                        "He leaves town at 6:00 PM for a quick single-malt stop at the Blue Ridge County-Line Tavern east of the river bridge before driving back to Richmond",
                    ],
                    "falsely_believes": [
                        "Halvorsen Manor is simply an eccentric old estate whose rich heir has zero legal reach over a Richmond senior vice president"
                    ],
                    "hides": [
                        "Schedule C routes $1.4 million of Piedmont Heritage's bond proceeds into an off-book private extraction retainer Caldwell just activated through Ray Dillard"
                    ],
                    "must_not_know": [
                        "Damian is a 160-year-old vampire who just clocked both his lack of vervain and his exact 6:00 PM stop outside the Bramwell County Seal"
                    ],
                },
                "npc_mayor_odom": {
                    "knows": [
                        "Piedmont Heritage's $40M bond default threatens Bramwell Crossing's municipal waterworks bond and school payroll Monday unless resolved by Friday 5:00 PM",
                        "Clara Reid just caught Leland Pruitt hiding a suspicious Schedule C disbursement sheet right in front of her eyes",
                    ],
                    "falsely_believes": [
                        "Signing Clara's sanctuary waiver is the fastest, cleanest way to protect her townspeople's water and paychecks"
                    ],
                    "hides": [
                        "A flicker of sharp unease watching how fast Leland Pruitt snatched that Schedule C page back out of Clara's reach"
                    ],
                    "must_not_know": [
                        "Arthur Penn is about to show up at her kitchen table tonight with a private-security timber waiver that sets off his ink compulsion in her living room"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Pruitt's acceleration addendum hides an unfiled Schedule C Cayman/Richmond sub-account missing from Virginia public disclosures",
                        "Pruitt is completely unshielded and stopping at 6:00 PM at the Blue Ridge County-Line Tavern, 0.6 miles east of the Bramwell County Seal",
                    ],
                    "falsely_believes": [
                        "Damian might hesitate before proposing a boundary-line compulsion after last night's closeness"
                    ],
                    "hides": [
                        "Sharp ache hearing genuine fear in Mayor Genevieve Odom's voice"
                    ],
                    "must_not_know": [
                        "Schedule C secretly funds Ray Dillard's three-man extraction crew arriving on Mill Creek tonight"
                    ],
                },
            },
            "cause_and_effect": "Beat 47 (Hollis warned Clara of Pruitt's 1:15 PM Archive ambush) -> Because Mayor Odom begs Clara to save town payroll while Clara catches Pruitt snatching back an unfiled Schedule C escrow sheet and hears Pruitt boast about his 6:00 PM stop at the Blue Ridge County-Line Tavern outside the Bramwell County Seal -> The stage locks directly onto Beat 49's agonizing moral and covenant crucible over whether to exploit a half-mile jurisdictional loophole.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_mayor_odom",
                    "obvious_cliche_reaction": "Act like a cartoonishly corrupt politician on Caldwell's payroll.",
                    "original_chosen_reaction": "Speak with raw, exhausted decency about elementary teachers' paychecks and municipal water pressure, making her pressure genuinely agonizing for Clara while still clocking Pruitt's sleazy reflex when Clara questions Schedule C.",
                    "new_light_reframe": "Raises moral stakes dramatically: Bramwell Crossing is a real town of ordinary people, not cardboard villains.",
                    "voice_fingerprint_check": "Plainspoken, exhausted small-town Virginia civic authority.",
                },
                {
                    "character_id": "npc_leland_pruitt",
                    "obvious_cliche_reaction": "Bluster nervously and confess his hidden shell account.",
                    "original_chosen_reaction": "Glide with Wall Street cashmere arrogance, slide Schedule C cleanly back under his leather flap without breaking cadence, and mention his 6:00 PM single-malt stop at the County-Line Tavern as a casual dismissal of small-town hospitality.",
                    "new_light_reframe": "Establishes Pruitt as a sharp, proud, unshielded financial predator -- the exact adversary for Damian's surgical psychological craft.",
                    "voice_fingerprint_check": "Polished Richmond private-banking condescension.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Predatory analytical mind locking onto two instant facts: zero vervain on Leland Pruitt's collar, and the Blue Ridge County-Line Tavern sits six-tenths of a mile east of the Bramwell County granite boundary marker.",
                    "whole_life_pressure": "Four hours and forty-five minutes until Pruitt hits that tavern booth, and Clara's covenant requires full prior disclosure before he even thinks of crossing that line.",
                    "sensory_perceptions": {
                        "sight": "Pruitt's manicured fingers whisking a cream Schedule C sheet back beneath saddle leather, Mayor Odom's tired gaze jumping briefly to that concealed page, and Caldwell watching Clara's face like a hawk.",
                        "hearing": "The crisp brass snap of Pruitt's portfolio clasp and Mayor Odom's flat palm striking oak.",
                        "touch_and_kinesthetics": "Cool archive tile beneath his boots and total stillness in his shoulders.",
                        "smell": "Expensive bergamot cologne, old rag paper, zero vervain on Pruitt, and sharp green herb off Caldwell's scarf.",
                        "taste": "Dry anticipation.",
                    },
                    "triggered_memories": [
                        "Reading the exact surveyor's metes and bounds of the 1864 Bramwell County Seal where Judge Caldwell drew the eastern creek marker."
                    ],
                    "emotions": {
                        "surface_emotion": "Urbane, observant calm",
                        "hidden_underlying_emotion": "Cold strategic electricity tempered by sharp dread knowing how much asking Clara for a county-line compulsion will hurt between them",
                    },
                    "needs": [
                        "Note Pruitt's exact 6:00 PM departure and discuss the county-line loophole openly with Clara and Henrik on the manor porch"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_leland_pruitt",
                    "entity_type": "human",
                    "unconscious_effects": "Corporate contempt for rural archivists jarred for half a second when Clara's eye catches Schedule C's offshore routing code.",
                    "whole_life_pressure": "Richmond bond underwriters want signed acceleration notice on his desk by ten tonight unless this librarian caves.",
                    "sensory_perceptions": {
                        "sight": "Clara's sharp finger hovering two inches above the unfiled Cayman escrow line before he folds the sheet back neatly.",
                        "hearing": "Damian's dry, cultured baritone asking about his six o'clock departure.",
                        "touch_and_kinesthetics": "Fine calfskin portfolio warm beneath his cuff.",
                        "smell": "Old library glue and dusty oak.",
                        "taste": "Mild irritation.",
                    },
                    "triggered_memories": [
                        "Signing off on Caldwell's off-book $1.4M extraction disbursement Tuesday night and reminding himself never to leave that sheet in public filings."
                    ],
                    "emotions": {
                        "surface_emotion": "Silky private-banker superiority",
                        "hidden_underlying_emotion": "Brief, icy spike of caution realizing this local archivist actually reads bond schedules line by line",
                    },
                    "needs": ["Keep Schedule C hidden, leave the waiver staring Mayor Odom in the face, and get to his six o'clock scotch before hitting the interstate"],
                    "intentions": "Dismiss Clara's Schedule C question smoothly, drop his 6:00 PM County-Line Tavern remark carelessly, and walk out beside Caldwell.",
                    "internal_monologue": "Sharp eyes on a small-town clerk. Too late; Schedule C stays in my briefcase. Let Mayor Odom sweat over Monday's payroll while I grab a decent single-malt past the county bridge at six and wire Richmond.",
                },
                {
                    "character_id": "npc_mayor_odom",
                    "entity_type": "human",
                    "unconscious_effects": "Overwhelming civic terror for Bramwell's teachers and water plant colliding with rural distrust of Richmond bankers.",
                    "whole_life_pressure": "Three school board members and the waterworks superintendent are sitting in her outer office right now waiting for an answer.",
                    "sensory_perceptions": {
                        "sight": "The crisp Reid-Line Sanctuary Waiver sitting unsigned on Clara's desk and Pruitt's overly quick palm pulling back the bottom sheet.",
                        "hearing": "Caldwell's cool courtroom polish and Clara's calm, steady refusal to fold.",
                        "touch_and_kinesthetics": "Her own tired palm aching slightly where she slapped the oak edge.",
                        "smell": "Old parish ink and Pruitt's sharp cologne.",
                        "taste": "Acidic stress.",
                    },
                    "triggered_memories": [
                        "Bramwell's 2011 mill closing when forty families lost credit in one week."
                    ],
                    "emotions": {
                        "surface_emotion": "Raw, urgent civic desperation",
                        "hidden_underlying_emotion": "Quiet unease wondering why Pruitt hid Schedule C so fast",
                    },
                    "needs": ["Keep Bramwell Crossing's waterworks and school payroll solvent past Friday at five"],
                    "intentions": "Press Clara bluntly on the human cost to two thousand neighbors, yet leave the Archive unsettled by Pruitt's concealed schedule.",
                    "internal_monologue": "Clara is one of our own, and I hate putting this weight on her. Yet two thousand residents cannot drink nineteenth-century parchment if those water bonds freeze Monday. Wait, why did that banker snatch Schedule C back like it burned his fingers?",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp forensic clarity cutting cleanly through corporate bullying even as Mayor Odom's fear hits her straight in the chest.",
                    "whole_life_pressure": "She grew up in this town; Mayor Odom's fear is real and she refuses to dismiss it.",
                    "sensory_perceptions": {
                        "sight": "The half-glimpsed line 'Schedule C: Cayman/Piedmont Special Disbursement $1.4M' disappearing beneath Pruitt's leather flap.",
                        "hearing": "Pruitt naming the Blue Ridge County-Line Tavern at six o'clock sharp.",
                        "touch_and_kinesthetics": "Cool brass paperweight steadying her right hand beside the unsigned waiver.",
                        "smell": "Bergamot cologne, old parchment, and crisp autumn air.",
                        "taste": "Sharp, steady focus.",
                    },
                    "triggered_memories": [
                        "Evelyn's 1864 diary line warning that crooked creditors always bury their real theft on the unnumbered back sheet."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady, incisive municipal poise",
                        "hidden_underlying_emotion": "Stung empathy for Mayor Odom colliding with razor curiosity over that missing $1.4M Schedule C sheet",
                    },
                    "needs": ["Refuse the voluntary waiver cleanly, flag Schedule C aloud in front of Mayor Odom, and figure out how to expose it before Friday 5:00 PM"],
                    "intentions": "Call out Pruitt's hidden Schedule C in front of the Mayor, stand firm on Evelyn's Charter, and regroup with Damian and Henrik once the doors close.",
                    "internal_monologue": "One point four million on an unfiled Schedule C disbursement sheet that Isabel never saw at the Corporation Commission. He snatched it away in half a second, and Mayor Odom saw him do it. Now he is stopping at the County-Line Tavern at six, six-tenths of a mile past the Bramwell stone.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "Afternoon sun slants across oak tables. LELAND PRUITT (54), silver-haired in tailored cashmere, slides a crisp voluntary Reid-Line Sanctuary Waiver across CLARA's desk beside CATHERINE CALDWELL and an exhausted MAYOR GENEVIEVE ODOM (56).\n\n"
                "MAYOR ODOM\n"
                "(slapping her palm once against oak, voice raw with strain)\n"
                "Look at those numbers, Clara! You grew up on Maple Street. Your aunt taught third grade at Bramwell Elementary! Are you genuinely telling me one stone manor house is worth freezing school payroll and town water bonds for two thousand neighbors Friday at five?\n\n"
                "CLARA\n"
                "Genevieve, look past the cover sheet before you let Richmond scare you. Mr. Pruitt claims these forty million dollars sit strictly in municipal water escrow, yet his acceleration packet just flashed an unfiled Schedule C routing one point four million through a private Cayman disbursement line. Show the Mayor Schedule C, Mr. Pruitt.\n\n"
                "Pruitt's manicured hand whisks the cream sheet smoothly back beneath his calfskin flap, clicking the brass latch shut without blinking. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_leland_pruitt",
                    50,
                    {
                        "location": "founders_archive_vault",
                        "emotional": "silky_banker_contempt -> guarded_concealed_schedule_c",
                        "knowledge_gained": "clara_glimpsed_unfiled_1_4m_schedule_c",
                    },
                    "Leland Pruitt conceals his unfiled $1.4M Schedule C disbursement sheet after Clara spots it in front of Mayor Odom",
                )
                + "\n\n"
                "LELAND PRUITT\n"
                "Internal syndicate reserves are strictly proprietary, Miss Reid, and quite outside a small-town archivist's grade. As for your quiet friend's question about my timetable, I have zero desire to spend another evening eating lukewarm diner meatloaf inside Bramwell County. At six o'clock sharp I stop across the river bridge at the Blue Ridge County-Line Tavern for one decent scotch, and by ten tonight Richmond locks default acceleration unless your signature lands before Friday noon.\n\n"
                "CATHERINE CALDWELL\n"
                "Think carefully tonight, Clara. Eleven AM emergency Town Hall is already posted for tomorrow morning. Bring the signed waiver, or face your own neighbors empty-handed.\n\n"
                "Caldwell and Pruitt sweep cleanly out through the brass doors. MAYOR ODOM lingers two seconds at the threshold, eyeing the empty spot where Schedule C sat. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_mayor_odom",
                    50,
                    {
                        "location": "founders_archive_vault",
                        "emotional": "civic_desperation -> unsettled_doubt_about_pruitt",
                        "knowledge_gained": "pruitt_hid_schedule_c_disbursement_from_public_view",
                    },
                    "Mayor Odom leaves unsettled after seeing Pruitt snatch Schedule C away from Clara",
                )
                + "\n\n"
                "MAYOR ODOM\n"
                "(voice dropping low, weary and honest)\n"
                "I do not trust that banker's smile any more than you do, Clara. Still, if those water accounts freeze tomorrow at five, trust will not pay a single mechanic or teacher. Find me real proof before eleven AM tomorrow, or I have to back the waiver.\n\n"
                "The heavy door closes. CLARA turns straight toward Damian and HENRIK, eyes bright and razor-clear.\n\n"
                "CLARA\n"
                "One point four million buried on an unfiled Schedule C. No vervain anywhere near Leland Pruitt's collar. And the Blue Ridge County-Line Tavern sits six-tenths of a mile east of the Bramwell County Seal. Do not say a word yet, Damian. Let us drive back to the porch and talk like adults about what crossing that line costs."
            )
        },
        "player_handoff": {
            "active_dilemma": "Leland Pruitt is hiding a $1.4M off-book Schedule C disbursement behind Piedmont Heritage's $40M municipal threat, Mayor Odom gave Clara until Friday 11:00 AM Town Hall to produce real proof, and unshielded Pruitt stops at 6:00 PM at the Blue Ridge County-Line Tavern -- 0.6 miles OUTSIDE the Bramwell County Seal.",
            "prompt": "Fast-forward four hours and twenty-five minutes to 5:40 PM dusk on Halvorsen Manor's front porch with the 1864 county survey map spread across the cedar rail, forty minutes before Pruitt hits that tavern booth. Under trg_hearth_threshold_covenant, how do you lay out your exact county-line compulsion clause to Clara and Henrik without hiding behind clever loopholes?",
        },
    }

    return [
        (move_45, beat_45),
        (move_46, beat_46),
        (move_47, beat_47),
        (move_48, beat_48),
    ]


def _build_chunk_5_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 49-52 for Chunk 5."""

    # =========================================================================
    # BEAT 49: Half a Mile Past the Seal (Thursday 5:40 PM)
    # =========================================================================
    move_49 = (
        "I fast-forward four hours and twenty-five minutes to five-forty Thursday dusk on Halvorsen "
        "Manor's cold cedar porch, weighting the yellowed eighteen sixty-four Bramwell County "
        "boundary survey across the rail with two brass keys while forty minutes tick between us "
        "and Leland Pruitt's six o'clock single-malt stop. Looking straight into Clara's clear, "
        "unshielded eyes before touching a car door in strict obedience to our Unshielded Threshold "
        "Covenant, I lay every word of my proposed clause on the rail: zero compulsion inside "
        "Bramwell County limits, zero memory erasure, and a strict fiduciary candor rule planted "
        "on unshielded Pruitt six-tenths of a mile east of the county stone at the County-Line "
        "Tavern so he reads Schedule C's hidden accounts aloud tomorrow before Galloway and Isabel, "
        "wired straight to Clara's 'Close the ledger' killswitch."
    )
    beat_49 = {
        "turn_metadata": {
            "beat_id": 49,
            "scene_title": "Half a Mile Past the Seal",
            "location_id": "loc_halvorsen_manor_porch",
            "in_world_timestamp": "2026-11-05T17:40:00Z",
            "in_world_day_label": "Thursday, Nov 05, 2026 | 5:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 25 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances monotonically +4h 25m from Thursday 2026-11-05T13:15:00Z to Thursday dusk 2026-11-05T17:40:00Z (23h 20m before Friday 5:00 PM bond default; 20m before Pruitt hits County-Line Tavern); relocates cleanly to Halvorsen Manor front porch.",
            "why_cut_here": "Stages the fierce thematic and multi-rule crucible of Chunk 5: Henrik invokes Beat 6's Gala honor wager and Evelyn's cornerstone sacrifice to attack Damian's half-mile jurisdictional loophole, while Clara refuses both self-righteous purity and easy cynicism, granting conditional covenant approval ONLY under three strict moral rules and warning honestly that crossing this edge still costs something real between them.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants Clara's prior covenant consent to execute a surgical, county-line compulsion on Leland Pruitt that exposes Schedule C without breaking Clause Four's literal county border; Henrik wants Damian to stop mistaking legal loopholes for moral change; Clara wants to save Bramwell's 2,000 residents without losing the honest partner she woke up beside this morning.",
                    "what_if_they_fail": "Without exposing Schedule C's $1.4M hidden disbursement before Friday 11:00 AM Town Hall, Mayor Odom backs Caldwell's waiver or Bramwell's waterworks and school payroll freeze at five.",
                    "why_now": "Twenty minutes remain until Leland Pruitt walks into the Blue Ridge County-Line Tavern 0.6 miles east of the Bramwell County stone.",
                },
                "value_charge_flip": "moral_harmony: morning_unity -> fractured_by_loophole_cost",
                "active_opposition_and_clock": "23h 20m to Friday 5:00 PM $40M bond default; 20m to Pruitt's 6:00 PM County-Line Tavern scotch; Clause Four probation strictly barring compulsion inside Bramwell County limits.",
                "someone_behaves_badly": "Henrik slaps the 1864 county survey flat onto the porch rail and accuses Damian bluntly of reviving his oldest parlor trick dressed up in a Richmond lawyer's collar, refusing to soften the blow even after yesterday's courtroom truce.",
            },
            "core_problem": "Technically stepping six-tenths of a mile east of the Bramwell County granite marker obeys the literal border of Clause Four ('No Forced Mind Within the County Seal'), yet collides head-on with the spirit of Beat 6's honor wager and earned belonging.",
            "pressure_and_dilemma": "Refuse the loophole and watch an honest small town's teachers and water plant take a $40M corporate hit tomorrow; take the loophole and accept real emotional cost inside the very trust Damian and Clara built last night.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara remains unshielded by free choice; Leland Pruitt carries zero vervain.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan is off-screen running checks on the gray Richmond sedan plate and patrolling Main Street.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "COLLISION: Damian obeys mandatory prior clause disclosure before acting; Clara imposes three iron constraints and insists on standing personally inside the tavern vestibule with her 'Close the ledger' killswitch live.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Active on Arthur Penn off-screen as Caldwell sends him toward Mayor Odom's kitchen table with a separate timberland waiver.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clause Four ('No Forced Mind Within the County Seal') creates the exact jurisdictional boundary Damian proposes stepping 0.6 miles past.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Binds both brothers strictly to zero compulsion inside Bramwell County limits, intensifying Henrik's sharp objection to a border technicality.",
                },
            ],
            "who_knows_what": {
                "npc_henrik": {
                    "knows": [
                        "Damian proposes compelling unshielded Richmond banker Leland Pruitt 0.6 miles east of the Bramwell County granite boundary stone at 6:00 PM",
                        "Clara is seriously considering granting conditional approval to protect Bramwell Crossing's waterworks and school payroll",
                    ],
                    "falsely_believes": [
                        "Once Damian tastes the ease of compulsion again, he will slide straight back into pre-Beat 6 habits"
                    ],
                    "hides": [
                        "Quiet fear that Henrik himself has no cleaner way to break a $40M Richmond bond lock before tomorrow morning"
                    ],
                    "must_not_know": [
                        "Ray Dillard's crew is already unpacking red-vervain flares and silver wire three miles down Mill Creek Road"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Damian honored their covenant cleanly by disclosing every word of his county-line proposal before turning a key",
                        "Allowing Damian to compel Pruitt past the county marker may save two thousand neighbors' waterworks, yet leaves a real moral bruise on the earned trust they celebrated last night",
                    ],
                    "falsely_believes": [
                        "Exposing Pruitt's Schedule C at tomorrow's Town Hall will end Caldwell's campaign completely"
                    ],
                    "hides": [
                        "Quiet sting realizing how brutal real stewardship actually feels when neither choice is clean"
                    ],
                    "must_not_know": [
                        "Pruitt's Schedule C $1.4M account is paying an active armed extraction crew moving into Bramwell tonight"
                    ],
                },
            },
            "cause_and_effect": "Beat 48 (Pruitt concealed Schedule C and announced his 6:00 PM stop 0.6 miles outside the Bramwell County Seal) -> Because Damian discloses his proposed county-line compulsion under trg_hearth_threshold_covenant, colliding with Henrik's Beat 6 honor challenge and Clara's civic duty -> Clara grants strict, costly conditional consent to drive to the County-Line Tavern herself while holding 'Close the ledger' live.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Shrug and agree smoothly because Pruitt is a bad guy.",
                    "original_chosen_reaction": "Slap the 1864 county map down, invoke Saturday's Gala honor wager (Beat 6) and Evelyn's cornerstone sacrifice bluntly, and call out a half-mile border loophole as old immortal arrogance wearing a lawyer's collar.",
                    "new_light_reframe": "Prevents easy protagonist-centered morality and forces real friction.",
                    "voice_fingerprint_check": "Austere, blunt, morally unyielding brotherly directness.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Either lecture Damian sanctimoniously or enthusiastically cheer on his mind control.",
                    "original_chosen_reaction": "Face both brothers with icy adult realism: accept that refusing leaves Bramwell's teachers holding a $40M bag, set three hard rules (zero erasure, intact mind, Clara personally watching the boundary stone with 'Close the ledger' armed), and tell Damian quietly not to pretend this costs them nothing.",
                    "new_light_reframe": "Deepens Clara's tragic-heroic stewardship and makes the upcoming compulsion carry genuine emotional gravity.",
                    "voice_fingerprint_check": "Clear, unsentimental, fiercely accountable Virginia poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp internal friction between his analytical pride in spotting a brilliant jurisdictional needle-thread and the quiet ache seeing Clara weigh the human price of his eyes.",
                    "whole_life_pressure": "Copper dusk is dropping fast across the Mill Creek pines; eighteen minutes to reach the river bridge before Pruitt finishes his scotch.",
                    "sensory_perceptions": {
                        "sight": "Yellowed 1864 survey lines pinned beneath two brass Archive keys, Henrik's stark unblinking disapproval, and Clara's calm, sober face in the porch lamplight.",
                        "hearing": "Henrik's palm striking the cedar rail and cold wind rattling dry oak leaves down the drive.",
                        "touch_and_kinesthetics": "Cold cedar rail beneath his fingertips and car keys resting heavy in his coat pocket.",
                        "smell": "Frost, cedar resin, and distant woodsmoke.",
                        "taste": "Bitter winter realism.",
                    },
                    "triggered_memories": [
                        "Making that first honor wager with Henrik in Beat 6 just to prove a point, never guessing how much harder real restraint gets when an entire town's payroll is on the line."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady, unvarnished candor",
                        "hidden_underlying_emotion": "Quiet sting hearing Clara name the exact cost between them, knowing she is completely right",
                    },
                    "needs": [
                        "Honor every single term Clara sets and drive straight to the County-Line Tavern before Pruitt leaves for Richmond"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 1864 dread flaring whenever Damian reaches back for mind-bending precision, even dressed up in lawful county borders.",
                    "whole_life_pressure": "Twilight is settling along the dark tree line where that gray sedan slowed twice last night.",
                    "sensory_perceptions": {
                        "sight": "The red surveyor's line marking the Bramwell County eastern boundary six-tenths of a mile short of the river tavern.",
                        "hearing": "Clara's steady, unsentimental voice answering his anger without flinching.",
                        "touch_and_kinesthetics": "Rough cedar rail cold under his palm.",
                        "smell": "Damp pine needles and woodsmoke.",
                        "taste": "Old ash.",
                    },
                    "triggered_memories": [
                        "Damian smiling across the library table on Friday night (Beat 6) swearing off cheap shortcuts before the Gala."
                    ],
                    "emotions": {
                        "surface_emotion": "Sharp, uncompromising pushback",
                        "hidden_underlying_emotion": "Grudging helplessness knowing he has no lawful weapon fast enough to break Pruitt's Schedule C before tomorrow morning",
                    },
                    "needs": ["Force Damian to look straight at the moral edge of his loophole before turning the key"],
                    "intentions": "Challenge Damian bluntly on Beat 6 and Evelyn's cornerstone mandate, then stay behind guarding the manor perimeter once Clara sets her final ruling.",
                    "internal_monologue": "Six-tenths of a mile past a granite marker does not turn compulsion into virtue, Damian. Say what it is out loud. And if Clara walks into that tavern parking lot holding her veto, I stay here watching these woods until you both come back.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Heavy civic responsibility warring with the fierce, quiet value she placed on last night's unforced trust.",
                    "whole_life_pressure": "Mayor Genevieve Odom's deadline sits seventeen hours away at Friday 11:00 AM Town Hall.",
                    "sensory_perceptions": {
                        "sight": "Damian waiting silently without pressuring her by a millimeter, and Henrik's taut jaw beside the porch lantern.",
                        "hearing": "Dry leaves scraping across gravel and distant traffic humming along Route 29.",
                        "touch_and_kinesthetics": "Warm wool sleeves pulled down over cold knuckles.",
                        "smell": "Evening frost and oak smoke.",
                        "taste": "Clean, bitter resolve.",
                    },
                    "triggered_memories": [
                        "Her grandmother saying real power is never the easy door; it is paying the exact price of the door you walk through."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, unsentimental command",
                        "hidden_underlying_emotion": "Deep ache accepting that saving her neighbors tonight bruises the cleanest peace she has felt all week",
                    },
                    "needs": [
                        "Keep absolute moral boundaries on Pruitt's compulsion so Damian never erases a mind or harms a civilian",
                        "Verify the county boundary stone herself and hold 'Close the ledger' live",
                    ],
                    "intentions": "Answer Henrik honestly, lay down her three binding terms to Damian, and walk straight to the sedan.",
                    "internal_monologue": "Henrik is right about the loophole, and Mayor Odom is right about Monday's payroll. Nobody gets clean hands tonight. Zero memory loss, full sharp mind intact, six-tenths of a mile past the county stone, and I stand inside that tavern doorway holding the off-switch myself.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR FRONT PORCH - DUSK\n\n"
                "Copper twilight chills the porch rail. HENRIK slaps his flat palm beside the yellowed 1864 county survey map, glaring straight across the brass lantern at Damian.\n\n"
                "HENRIK\n"
                "Six-tenths of a mile past a granite boundary stone, Damian? Remember Friday night's honor wager in that library? Remember Evelyn's ink we chipped out of limestone before dawn yesterday? A technical loophole half a mile east of the county seal is still your oldest parlor trick wearing a Richmond lawyer's collar.\n\n"
                "CLARA\n"
                "Stop, Henrik. Do not give me a sermon unless you are holding a cleaner way to stop forty million dollars from freezing Bramwell Elementary's payroll tomorrow at five.\n\n"
                "HENRIK\n"
                "(voice dropping hard and grim)\n"
                "You know I am not, Clara. Which is why I hate watching him reach for his eyes twenty hours after you both finally dropped the armor. Once it works cleanly once, it is always easier the second time.\n\n"
                "CLARA lifts her gaze squarely to Damian, unshielded, utterly clear, without a trace of warmth hiding the weight of her words. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_hearth_threshold_covenant",
                    75,
                    {
                        "activation_status": "firing",
                        "intensity_level": "conditional_county_line_consent_with_cost",
                    },
                    "Clara exercises her covenant authority, granting strict conditional consent for the county-line compulsion under three binding safeguards",
                    trigger_id="trg_hearth_threshold_covenant",
                )
                + "\n\n"
                "CLARA\n"
                "Listen to me carefully, Damian. I am not pretending a county line makes this pure. If we let Leland Pruitt drive back to Richmond hiding Schedule C, two thousand neighbors pay for our clean conscience by Monday. So you have my consent under three iron rules, and not one inch wider.\n\n"
                "CLARA\n"
                "First: zero memory erasure. Leland Pruitt remembers every second you sat across from him. Second: his mind stays razor-sharp, zero harm, strictly fiduciary candor over Schedule C before state regulators or Virginia press, expiring Friday at six PM. Third: I ride with you, verify the granite county marker with my own eyes, and wait inside that tavern vestibule holding 'Close the ledger' live.\n\n"
                "HENRIK steps back quietly toward the dark gravel drive, grabbing his heavy coat off the bench. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    25,
                    {
                        "location": "halvorsen_manor_porch",
                        "emotional": "humbled_open_stewardship -> grim_reluctant_guard",
                    },
                    "Henrik accepts Clara's hard decision with blunt candor and stays to guard Halvorsen Manor's timber line",
                )
                + "\n\n"
                "HENRIK\n"
                "Then I hold the ridge road here until you return. If that gray Richmond sedan comes back tonight, it finds me waiting.\n\n"
                "CLARA\n"
                "(resting two quiet fingers briefly on Damian's sleeve, voice low and honest)\n"
                "Understand one last thing before you turn the ignition, Damian. Even when it saves this town, watching you use your eyes again still costs something between us. Do not lie to either of us and pretend it is free."
            )
        },
        "player_handoff": {
            "active_dilemma": "Clara granted conditional covenant approval under three strict moral constraints (zero memory erasure, intact mind, Clara holding 'Close the ledger' live inside the tavern vestibule) while making the emotional cost painfully clear; Leland Pruitt is sitting inside the Blue Ridge County-Line Tavern 0.6 miles east of the Bramwell County stone right now.",
            "prompt": "Forty-five minutes later at 6:25 PM inside the dim walnut corner booth of the Blue Ridge County-Line Tavern, with the granite Bramwell County boundary stone visible outside the rain-streaked glass and Clara standing ten paces away inside the vestibule, how do you seat the County-Line Margin Audit cleanly on unshielded Leland Pruitt?",
        },
    }

    # =========================================================================
    # BEAT 50: The County-Line Margin Audit (Thursday 6:25 PM — New Trigger #2 Planted!)
    # =========================================================================
    move_50 = (
        "Forty-five minutes later at six-twenty-five Thursday evening, after idling briefly beside "
        "the rain-wet granite Bramwell County boundary marker so Clara verifies the six-tenths-of-a-mile "
        "margin with her own eyes before taking her post inside the glass vestibule of the Blue Ridge "
        "County-Line Tavern, I walk quietly across the dim mahogany barroom and slide opposite "
        "Leland Pruitt's single-malt glass. Leaving his sharp financial mind and memory completely "
        "unerased per every word of Clara's covenant, I catch his unshielded eyes cleanly over his "
        "leather portfolio and seat a surgical fiduciary candor compulsion: whenever he prepares to "
        "execute any bond acceleration, municipal lien, or private disbursement touching Mill Creek "
        "or Bramwell Crossing, he feels an urgent Sarbanes-Oxley whistle-blower duty to read every "
        "beneficial owner, hidden Schedule C payout account, and Friday margin figure aloud before "
        "any state regulator or credentialed Virginia journalist within earshot, pausing under sworn "
        "court oath or physical threat, suspending instantly if Clara says 'Close the ledger,' and "
        "expiring automatically Friday at six PM."
    )
    beat_50 = {
        "turn_metadata": {
            "beat_id": 50,
            "scene_title": "The County-Line Margin Audit",
            "location_id": "loc_county_line_tavern",
            "in_world_timestamp": "2026-11-05T18:25:00Z",
            "in_world_day_label": "Thursday, Nov 05, 2026 | 6:25 PM",
        },
        "author_simulation": {
            "time_step_duration": "45 minutes",
            "calendar_check": "Advances monotonically +45m from Thursday 2026-11-05T17:40:00Z to Thursday evening 2026-11-05T18:25:00Z (22h 35m before Friday 5:00 PM bond default); relocates cleanly to Blue Ridge County-Line Tavern 0.6 miles east of Bramwell County boundary.",
            "why_cut_here": "Plants Chunk 5's second intricate conditional trigger (trg_pruitt_escrow_candor_rider) with razor precision strictly outside the Bramwell County Seal while leaving Leland Pruitt's Wall Street pride and memory 100% intact -- then flips victory straight into lethal urgency as a wholly uncompelled, furious Pruitt drops the bomb that Schedule C's $1.4M paid three hired extraction specialists who do NOT care where the county stone sits!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants to wire Leland Pruitt's own Wall Street survival instinct into exposing Schedule C at Friday 11:00 AM Town Hall without touching Pruitt's memory or breaking Clause Four; Clara wants to verify zero abuse from the vestibule; Pruitt wants to brush off small-town intimidation and protect himself from Richmond fallout.",
                    "what_if_they_fail": "If Pruitt's Schedule C stays sealed, Bramwell loses its payroll tomorrow; yet even with the trigger seated, Caldwell's hired extraction crew is already loose in Bramwell tonight!",
                    "why_now": "Pruitt finishes his scotch in five minutes and drives straight back to Richmond unless intercepted here outside the county line.",
                },
                "value_charge_flip": "tactical_coup: clean -> shattered_by_hired_hunter_reveal",
                "active_opposition_and_clock": "22h 35m to Friday 5:00 PM $40M bond default; 16h 35m to Friday 11:00 AM Town Hall; three off-book extraction hunters already paid out of Schedule C moving into Mill Creek tonight.",
                "someone_behaves_badly": "Pruitt does not turn pliant for a single second: he sneers straight into Damian's face, throws cash onto the walnut table, and drops a spiteful, bone-chilling warning about Caldwell's three hired men before striding into the rain.",
            },
            "core_problem": "Damian executes his cleanest, most legally surgical compulsion of the entire campaign strictly outside Bramwell County -- only to learn that Catherine Caldwell stopped playing strictly with bond paper hours ago.",
            "pressure_and_dilemma": "Now Pruitt is armed to blow Piedmont Heritage wide open before Isabel and Martin Galloway at Friday 11:00 AM Town Hall, PROVIDED Halvorsen Manor and Clara survive Thursday night against three hired extraction specialists already paid out of Schedule C!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Leland Pruitt wears zero vervain, allowing trg_pruitt_escrow_candor_rider to seat cleanly.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan is off-screen inside Bramwell County about to receive Mayor Genevieve Odom's panicked call from her kitchen table.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Honored to the letter: zero memory erasure, Clara watching live from the vestibule with 'Close the ledger' wired directly into the new trigger.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Armed on Arthur Penn off-screen inside Bramwell Crossing as Caldwell hands him a private-security timberland access waiver.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Planted 0.6 miles east of the Bramwell County granite marker, strictly outside Clause Four's territorial county seal.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Intact because the compulsion occurs physically outside Bramwell County limits.",
                },
                {
                    "trigger_id": "trg_pruitt_escrow_candor_rider",
                    "status": "firing",
                    "targets": ["npc_leland_pruitt"],
                    "interaction_or_collision": "NEW TRIGGER PLANTED: 'The County-Line Margin Audit' seats cleanly on unshielded Leland Pruitt outside the county seal, wired directly to Clara's 'Close the ledger' killswitch and expiring Friday 6:00 PM.",
                },
            ],
            "who_knows_what": {
                "npc_leland_pruitt": {
                    "knows": [
                        "Damian Halvorsen sat squarely across from his booth 0.6 miles east of Bramwell County and stared straight into his eyes",
                        "A sudden, razor-clear Sarbanes-Oxley conviction just crystallized in his own mind: he will NOT go to Virginia federal prison covering up Caldwell's $1.4M Schedule C payout when regulators and reporters show up at 11:00 AM Town Hall tomorrow",
                    ],
                    "falsely_believes": [
                        "His sudden resolve to dump Schedule C's beneficial owners onto the public record tomorrow is purely his own sharp Wall Street CYA instinct"
                    ],
                    "hides": [
                        "Cold spite knowing Caldwell already wired $1.4M from Schedule C to Ray Dillard's three-man extraction team"
                    ],
                    "must_not_know": [
                        "Damian just planted trg_pruitt_escrow_candor_rider directly into his executive judgment"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Damian honored every single constraint cleanly: zero memory erasure, outside the Bramwell County stone, and Pruitt walked out lucid and sharp-tongued",
                        "Pruitt just warned Damian aloud that Catherine Caldwell paid three off-book men out of Schedule C who do not care about county boundaries",
                    ],
                    "falsely_believes": [
                        "Investigator Galloway's two State Marshals are still stationed in Bramwell overnight to help contain private intruders"
                    ],
                    "hides": [
                        "A brief, cold chill watching how effortlessly Damian's eyes reshaped a senior banker's priorities in four seconds flat"
                    ],
                    "must_not_know": [
                        "Caldwell's Richmond partners are recalling Marshals Bledsoe and Kowalski back to Richmond at 8:00 PM tonight"
                    ],
                },
            },
            "cause_and_effect": "Beat 49 (Clara granted conditional covenant consent with three strict safeguards) -> Because Damian seats trg_pruitt_escrow_candor_rider on unshielded Leland Pruitt 0.6 miles east of the Bramwell County stone -> Pruitt retains full Wall Street pride and warns them bitterly that Caldwell already funded three hired extraction men out of Schedule C, driving Damian and Clara straight to the Chronicle newsroom to alert Isabel and Martin Galloway.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_leland_pruitt",
                    "obvious_cliche_reaction": "Glaze over mechanically and chant 'I will confess all my crimes tomorrow.'",
                    "original_chosen_reaction": "Bristle with intact Richmond arrogance, absorb the fiduciary candor impulse instantly as his own brilliant federal-prison self-preservation, snap his portfolio shut, and hurl a chilling parting taunt about Caldwell's three off-book contractors.",
                    "new_light_reframe": "Demonstrates peak intellectual compulsion craft: the target stays completely intelligent, proud, and dangerous.",
                    "voice_fingerprint_check": "Crisp Wall Street private-banking polish with sudden defensive steel.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Celebrate smoothly once Pruitt exits.",
                    "original_chosen_reaction": "Step cleanly out of the glass vestibule the second Pruitt's sedan pulls away, confirm honestly that seeing Damian's eyes work up close rattled her, and pivot immediately to calling Martin Galloway and Isabel about the three hired men.",
                    "new_light_reframe": "Pays off Beat 49's emotional cost realistically while snapping straight back into urgent survival.",
                    "voice_fingerprint_check": "Honest, crisp, zero self-deception.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Familiar dark thrill of a perfectly engineered conditional trigger colliding immediately with quiet unease when he sees Clara watching through the glass vestibule door.",
                    "whole_life_pressure": "Three hired extraction specialists paid out of a $1.4M account means Henrik is standing alone on Halvorsen Manor's dark timber ridge right now.",
                    "sensory_perceptions": {
                        "sight": "Amber bar glass glinting beside Pruitt's neat scotch, the brief luminous settle of Pruitt's pupils as the fiduciary clause seats without dulling his glare, and Clara's calm reflection in the vestibule pane.",
                        "hearing": "Rain drumming hard on the tavern roof, the snap of Pruitt's leather clasp, and cash slapping onto walnut.",
                        "touch_and_kinesthetics": "Warm polished mahogany beneath his forearm and cool rain mist when the tavern door swings open.",
                        "smell": "Peaty scotch, wet asphalt, cedar bar wax, and Pruitt's bergamot cologne.",
                        "taste": "Sharp, sober adrenaline.",
                    },
                    "triggered_memories": [
                        "Sitting across from Isabel at Creek Tavern six nights ago (Beat 4) tapping a wineglass rim, except this time Clara is watching every second with her eyes wide open."
                    ],
                    "emotions": {
                        "surface_emotion": "Silky, razor-cool composure",
                        "hidden_underlying_emotion": "Instant protective alarm hearing Caldwell funded three off-book hunters out of Schedule C",
                    },
                    "needs": [
                        "Get straight to Martin Galloway and Isabel at the Chronicle newsroom and warn Henrik on Mill Creek Ridge"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_leland_pruitt",
                    "entity_type": "human",
                    "unconscious_effects": "trg_pruitt_escrow_candor_rider seating cleanly into his sharp executive instinct as urgent Sarbanes-Oxley whistle-blower self-preservation.",
                    "whole_life_pressure": "His Richmond compliance partner warned him last week that municipal bond fraud draws federal wire indictments.",
                    "sensory_perceptions": {
                        "sight": "Damian's unnervingly steady dark gaze across the booth and the rain-wet county boundary sign glowing past the window.",
                        "hearing": "Low acoustic guitar on the tavern radio and his own brisk voice rising.",
                        "touch_and_kinesthetics": "Crisp twenty-dollar bill pressed flat under his scotch glass.",
                        "smell": "Single-malt peat and damp wool.",
                        "taste": "Smoky oak and sudden sharp clarity.",
                    },
                    "triggered_memories": [
                        "Watching an old mentor at a Richmond bond house take a seven-year federal plea because he hid an offshore disbursement schedule from state regulators."
                    ],
                    "emotions": {
                        "surface_emotion": "Indignant executive hauteur",
                        "hidden_underlying_emotion": "Sudden, laser-focused survival resolve to put every Schedule C figure on the public record tomorrow before federal prosecutors hang him for Caldwell's mess",
                    },
                    "needs": ["Get back to his hotel room, print every Schedule C beneficial-owner page, and keep his own license clean at Friday 11:00 AM Town Hall"],
                    "intentions": "Snap back at Damian's audacity, rationalize full Schedule C disclosure aloud tomorrow as personal SEC armor, drop his spiteful parting taunt about Caldwell's three hired men, and stride out.",
                    "internal_monologue": "Nerve of this small-town aristocrat lecturing me outside the county line. Wait, though: why on earth am I risking a federal Sarbanes-Oxley indictment hiding Caldwell's one-point-four-million Schedule C payout? Tomorrow morning at eleven AM Town Hall, if a state investigator or reporter is standing there, I read every beneficial owner aloud for my own protection.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Damian's compulsion seat in real time from ten paces away hits deeper than theory ever did, instantly overtaken by cold alarm over Pruitt's hired-men taunt.",
                    "whole_life_pressure": "Henrik is guarding Halvorsen Manor's dark timber drive alone right now.",
                    "sensory_perceptions": {
                        "sight": "Pruitt striding angrily past her out into the rain without sparing her a glance and Damian rising smoothly from the walnut booth.",
                        "hearing": "The chime of the tavern brass door bell and Pruitt's dark sedan tires spinning on wet gravel.",
                        "touch_and_kinesthetics": "Cold rain-damp air sweeping through the glass vestibule onto her wrists.",
                        "smell": "Wet gravel, peat whiskey, and November rain.",
                        "taste": "Sharp, breathless shock.",
                    },
                    "triggered_memories": [
                        "Standing under the Founders' Archive carriage lamp six nights ago (Beat 2) feeling Damian try to pull her eyes open while her brass locket held the line."
                    ],
                    "emotions": {
                        "surface_emotion": "Composed, razor-alert urgency",
                        "hidden_underlying_emotion": "Unsettled shiver seeing how seamless his compulsion looks up close, colliding with fierce worry for Henrik",
                    },
                    "needs": ["Acknowledge the real chill honestly and get straight to Isabel and Martin Galloway about Caldwell's three hired men"],
                    "intentions": "Step up beside the booth cleanly, name what she just felt without flinching, and push immediately for the Chronicle newsroom.",
                    "internal_monologue": "No glazed eyes, no trance, just four quiet seconds and a senior Richmond banker walked out convinced whistle-blowing was his own idea. And he just told us Caldwell bought three men who do not care where the county stone sits. Call Henrik right now, and let us find Martin Galloway.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. BLUE RIDGE COUNTY-LINE TAVERN - EVENING\n\n"
                "Rain streaks the glass east of the county boundary stone. LELAND PRUITT meets Damian's steady gaze across the booth; his posture stiffens once, sharp focus locking neatly in place. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_pruitt_escrow_candor_rider",
                    75,
                    {
                        "name": "The County-Line Margin Audit",
                        "activation_status": "active",
                        "targets": ["npc_leland_pruitt"],
                        "condition": "Whenever Richmond banker Leland Pruitt prepares to execute any bond acceleration, municipal lien, or private disbursement touching Mill Creek or Bramwell Crossing, he feels an urgent fiduciary duty to read every beneficial owner, hidden $1.4M Schedule C payout account, and Friday 5:00 PM margin figure aloud in the presence of any state regulator or credentialed Virginia journalist within earshot, rationalizing it as airtight personal SEC and Sarbanes-Oxley whistle-blower insulation.",
                        "exceptions": [
                            "Pauses automatically under formal state or federal courtroom oath",
                            "Suspends immediately if Clara Reid speaks 'Close the ledger' or if Pruitt faces imminent physical threat",
                            "Expires automatically Friday 6:00 PM (2026-11-06T18:00:00Z)",
                        ],
                        "hard_invariants": [
                            "Planted 0.6 miles east of Bramwell County limits outside Clause Four's territorial county seal",
                            "Pruitt retains 100% of his memory, sharp financial intellect, and executive pride",
                        ],
                        "intensity_driver": "Armed for Friday 11:00 AM Town Hall bond hearing before Galloway and Isabel",
                        "cooldown_or_timer_hours": 23.5,
                    },
                    "Damian plants The County-Line Margin Audit on unshielded Leland Pruitt 0.6 miles outside Bramwell County with Clara's covenant safeguards intact",
                    trigger_id="trg_pruitt_escrow_candor_rider",
                    targets=["npc_leland_pruitt"],
                )
                + "\n\n"
                "LELAND PRUITT\n"
                "Remarkable audacity, following a senior vice president past a county bridge to lecture me on fiduciary liability. Though frankly, Halvorsen, you just reminded me of something my own compliance counsel ought to have hammered home Tuesday. I am not taking a federal Sarbanes-Oxley wire indictment to hide Catherine Caldwell's offshore Schedule C disbursement. Tomorrow at eleven AM Town Hall, if a state investigator or credentialed reporter sits in that room, every beneficial owner and account line goes straight onto the public record so my own license stays spotless. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_leland_pruitt",
                    50,
                    {
                        "location": "county_line_tavern",
                        "emotional": "guarded_concealed_schedule_c -> sharp_whistleblower_cya_resolve",
                    },
                    "Pruitt internalizes the County-Line Margin Audit as brilliant personal federal compliance armor while keeping full memory and spite",
                )
                + "\n\n"
                "Pruitt slaps cash beneath his glass and leans in coldly.\n\n"
                "LELAND PRUITT\n"
                "Do not congratulate yourself yet, Halvorsen. You think my bond notice or a Richmond compliance inquiry is your worst headache tomorrow? Check where that one point four million on Schedule C wired last night at nine o'clock. Catherine Caldwell did not hire appellate clerks after yesterday's hearing. She paid three off-book men who do not care one damn where Bramwell's county stone sits, and they are not waiting for eleven AM Town Hall.\n\n"
                "The door chimes behind Pruitt. CLARA steps cleanly from the vestibule beside the booth. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "county_line_tavern",
                        "emotional": "grounded_civic_resolve -> rattled_urgent_clarity",
                        "knowledge_gained": "schedule_c_1_4m_funded_three_offbook_hunters",
                    },
                    "Clara witnesses the seamless compulsion up close and learns Schedule C funded three off-book extraction hunters",
                )
                + "\n\n"
                "CLARA\n"
                "You kept every single word of our covenant, Damian. Zero erasure, six-tenths of a mile past the county stone, and it still chilled my blood watching how effortlessly you turned a Wall Street banker's mind inside out in four seconds flat without even ruffling his arrogance. That was what you tried on my steps six nights ago when my locket held.\n\n"
                "CLARA\n"
                "We unpack what that looked like later, once nobody is bleeding in our woods. Right now, one point four million wired last night to three off-book men means Henrik is standing alone in the dark timber beside our iron gate. Call Henrik on the drive back, and take me straight to the Chronicle newsroom. Martin Galloway and Isabel need to hear every word Pruitt just dropped before nine o'clock."
            )
        },
        "player_handoff": {
            "active_dilemma": "The County-Line Margin Audit is cleanly seated on Leland Pruitt for Friday 11:00 AM Town Hall, yet Pruitt's uncompelled parting warning exposed that Caldwell wired $1.4M from Schedule C to three hired off-book extraction men already moving on Bramwell Crossing tonight.",
            "prompt": "Fast-forward two hours and fifty minutes to 9:15 PM inside the buzzing Blue Ridge Chronicle newsroom as Isabel and Martin Galloway compare notes over Richmond's sudden recall of Marshals Bledsoe and Kowalski right before Deputy Cole Harlan bursts through the glass door with explosive news from Mayor Odom's kitchen table.",
        },
    }

    # =========================================================================
    # BEAT 51: Press Ink and Silver Wire (Thursday 9:15 PM)
    # =========================================================================
    move_51 = (
        "I fast-forward two hours and fifty minutes to nine-fifteen Thursday night inside the "
        "bright, ink-scented newsroom of the Blue Ridge Chronicle as downstairs presses hum through "
        "the floorboards, arriving cleanly beside Clara and a rain-dusted Henrik after double-locking "
        "Halvorsen Manor's iron gate. Stepping up to Isabel's cluttered layout table where Investigator "
        "Martin Galloway stands grimly beside a recalled-marshal dispatch fax, I lay Leland Pruitt's "
        "exact Schedule C one-point-four-million payout warning straight onto the table without "
        "softening a syllable, right as the glass newsroom door flies wide and Deputy Cole Harlan "
        "strides in holding an unsigned Mill Creek timberland waiver and a crackling dispatch sheet."
    )
    beat_51 = {
        "turn_metadata": {
            "beat_id": 51,
            "scene_title": "Press Ink and Silver Wire",
            "location_id": "loc_bramwell_chronicle_newsroom",
            "in_world_timestamp": "2026-11-05T21:15:00Z",
            "in_world_day_label": "Thursday, Nov 05, 2026 | 9:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 50 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances monotonically +2h 50m from Thursday 2026-11-05T18:25:00Z to Thursday night 2026-11-05T21:15:00Z (19h 45m before Friday 5:00 PM bond default; 2h 45m to Friday midnight); relocates cleanly to Blue Ridge Chronicle newsroom.",
            "why_cut_here": "Triggers a dazzling multi-rule collision and Beat 37 callback: Richmond recalled State Marshals Bledsoe and Kowalski at 8:00 PM leaving Bramwell exposed, Deputy Harlan bursts in reporting that trg_penn_ledger_candor_vow just FIRED LIVE ON INK CONTACT at Mayor Genevieve Odom's kitchen table when Arthur Penn tried to sign Caldwell's private-security timber waiver (exposing fugitive Ray Dillard and two armed specialists unloading red-vervain flares and silver wire near Mill Creek Bridge!), and Isabel fiercely confronts Damian while pledging live press cameras at Friday 11:00 AM Town Hall!",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian, Clara, and Henrik want state law enforcement backup against Ray Dillard's three-man extraction crew; Galloway just lost his State Marshals to a Richmond recall; Isabel wants the unvarnished public truth at Friday 11:00 AM Town Hall without letting Damian steer her pressroom.",
                    "what_if_they_fail": "With State Marshals recalled and Ray Dillard's crew already rigging red-vervain flares and silver wire along Mill Creek, Halvorsen Manor faces a midnight ambush with zero state cavalry.",
                    "why_now": "Ray Dillard was spotted unloading gear near Old Mill Creek Bridge twenty minutes ago, and Friday 11:00 AM Town Hall sits less than fourteen hours away.",
                },
                "value_charge_flip": "state_protection: intact -> stripped_as_dillard_moves_on_manor",
                "active_opposition_and_clock": "19h 45m to Friday 5:00 PM bond default; 13h 45m to Friday 11:00 AM Town Hall; State Marshals recalled to Richmond; fugitive Ray Dillard plus two hired extraction specialists armed with red-vervain flares and silver wire near Mill Creek Bridge right now.",
                "someone_behaves_badly": "Isabel catches Damian's flicker of knowing poise when Harlan describes Arthur Penn's bizarre ink meltdown at Mayor Odom's table, calling Damian out flatly in front of Martin Galloway as a man who never stops pulling invisible strings even when the house is burning.",
            },
            "core_problem": "Caldwell's Richmond political pull just stripped Galloway of both State Marshals at 8:00 PM so Ray Dillard's hired extraction team can hit Halvorsen Manor unopposed before Friday's 11:00 AM Town Hall.",
            "pressure_and_dilemma": "Arthur Penn's own Sunday ink compulsion accidentally saved Mayor Odom from signing Dillard's trespassing waiver and exposed Dillard's exact staging point, yet Isabel now sees right through Damian's pattern in front of Martin Galloway -- putting tomorrow's Town Hall alliance on a razor's edge.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Galloway remains vervain-shielded; Ray Dillard's extraction crew is bringing red-vervain thermal flares and silver wire straight toward Halvorsen Manor.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "suppressed_by_context",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Fully suppressed; Isabel acts out of sharp, autonomous press brilliance, recognizing the pattern of Arthur Penn's ink meltdowns on her own.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan logs Mayor Odom's 911 report and Ray Dillard's vehicle sighting cleanly onto county dispatch.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Holds cleanly while Isabel's sharp eyes press perilously close to Martin Galloway's Clause Four probation line.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "firing",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "FIRES LIVE OFF-SCREEN AT 9:05 PM: Outside a formal courtroom at Mayor Odom's kitchen table, Arthur Penn tried to sign Caldwell's private-security timber access waiver and immediately bellowed Elias Penn's 1864 forged 312 acres and eleven cellar witnesses aloud, alerting Mayor Odom and exposing Ray Dillard's Mill Creek staging!",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Probation remains active until Friday 5:00 PM; Galloway eyes Damian sharply at Isabel's barbed hint without hard proof.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Protects Halvorsen Manor legally, yet provides zero physical shield against hired off-book hunters.",
                },
                {
                    "trigger_id": "trg_pruitt_escrow_candor_rider",
                    "status": "active_latent",
                    "targets": ["npc_leland_pruitt"],
                    "interaction_or_collision": "Armed for Friday 11:00 AM Town Hall the exact instant Pruitt faces Martin Galloway and Isabel's live cameras.",
                },
            ],
            "who_knows_what": {
                "npc_deputy_harlan": {
                    "knows": [
                        "At 9:05 PM Arthur Penn showed up at Mayor Genevieve Odom's house trying to sign a private-security timberland waiver, froze mid-signature, and shouted about Elias Penn's 1864 forged 312 acres until Mayor Odom threw him off her porch and called dispatch",
                        "A patrol witness spotted Beat 37 stairwell fugitive Ray Dillard and two armed Richmond men unloading red-vervain flares and silver wire near Old Mill Creek Bridge twenty minutes ago",
                    ],
                    "falsely_believes": [
                        "Arthur Penn is simply losing his mind from stress and guilt over Monday's bank scandal"
                    ],
                    "hides": [
                        "Deep protective grit knowing he is now the sole county badge backing Martin Galloway tonight"
                    ],
                    "must_not_know": [
                        "Damian planted trg_penn_ledger_candor_vow on Penn Sunday night"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Marshals Bledsoe and Kowalski were recalled to Richmond at 8:00 PM on Caldwell's administrative complaint",
                        "Pruitt's Schedule C $1.4M account funded fugitive Ray Dillard's armed crew near Mill Creek Bridge, and Arthur Penn just had another bizarre ink-triggered meltdown at Mayor Odom's house",
                    ],
                    "falsely_believes": [
                        "She only suspects Damian pulled another clever trick near the county line tonight without knowing the exact Sarbanes-Oxley clause"
                    ],
                    "hides": [
                        "Fierce journalistic excitement knowing Friday 11:00 AM Town Hall with live broadcast cameras could blow Richmond's entire syndicate apart"
                    ],
                    "must_not_know": [
                        "Exact wording of trg_pruitt_escrow_candor_rider or Clara's 'Close the ledger' killswitch"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Richmond recalled his two State Marshals at 8:00 PM sharp right before Ray Dillard's hired crew moved onto Mill Creek Bridge",
                        "Pruitt is scheduled to present the bond acceleration notice at Friday 11:00 AM Town Hall alongside Isabel's live regional press feed",
                    ],
                    "falsely_believes": [
                        "His own state investigator credentials are still active tonight"
                    ],
                    "hides": [
                        "Growing suspicion that Arthur Penn's repeated fountain-pen outbursts are not ordinary nerves, tempered by iron focus on stopping Caldwell's armed thugs first"
                    ],
                    "must_not_know": [
                        "His Richmond bureau director is drafting a 24-hour badge suspension order that will hit his phone before midnight"
                    ],
                },
            },
            "cause_and_effect": "Beat 50 (Pruitt revealed Caldwell's $1.4M Schedule C funded three off-book men) -> Because Richmond recalls Galloway's State Marshals at 8:00 PM while trg_penn_ledger_candor_vow fires live at Mayor Odom's kitchen table exposing fugitive Ray Dillard unloading red-vervain flares and silver wire at Mill Creek Bridge -> Isabel pledges live broadcast cameras at Friday 11:00 AM Town Hall while Damian, Clara, and Henrik race back to Halvorsen Manor ahead of midnight's ambush.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Forget all her boundaries and enthusiastically join Damian's midnight fight.",
                    "original_chosen_reaction": "Clock Arthur Penn's ink-triggered meltdown instantly, slice Damian with one blistering remark about invisible strings right in front of Galloway, then lock in her own fierce civic role: bringing live regional cameras to Friday 11:00 AM Town Hall so Leland Pruitt cannot bury Schedule C.",
                    "new_light_reframe": "Turns Isabel into the decisive civic anvil for Chunk 6 without sacrificing an ounce of her independence.",
                    "voice_fingerprint_check": "Fast, incisive newsroom command with razor editorial pride.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "obvious_cliche_reaction": "Panic because the State Marshals left.",
                    "original_chosen_reaction": "Deliver Mayor Odom's hilarious-yet-vital report about Arthur Penn's ink meltdown in dry Virginia deadpan, slap the fugitive Ray Dillard dispatch sheet onto Isabel's layout desk, and state calmly that his county badge still works fine after dark.",
                    "new_light_reframe": "Grounds the escalating gothic thriller in authentic small-town grit.",
                    "voice_fingerprint_check": "Laconic, dry county deputy composure.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Wry dark amusement at Arthur Penn accidentally exposing Ray Dillard through his own Sunday ink compulsion, sobered instantly by Galloway losing his marshals and Isabel's razor glance.",
                    "whole_life_pressure": "Three armed men with red-vervain thermal flares and silver wire are less than two miles from Halvorsen Manor's gate.",
                    "sensory_perceptions": {
                        "sight": "Fluorescent newsroom tubes glowing over Isabel's bond spreadsheets, Galloway's folded Richmond recall fax, and Harlan slapping a yellow dispatch tear-sheet onto the desk.",
                        "hearing": "Printing presses rumbling steadily beneath the linoleum floor and the crisp jingle of the glass newsroom door.",
                        "touch_and_kinesthetics": "Cool damp coat wool across his shoulders and Henrik tensing silently beside the copy table.",
                        "smell": "Fresh newspaper ink, stale breakroom coffee, and rain off Harlan's uniform jacket.",
                        "taste": "Metallic urgency.",
                    },
                    "triggered_memories": [
                        "Slamming fugitive Ray Dillard's red-vervain injector wrist against courthouse limestone in Beat 37 while Harlan cuffed Martha on the landing."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, razor-sharp composure",
                        "hidden_underlying_emotion": "Fierce protective urgency to get back to Halvorsen Manor before Dillard's crew rigs the drive",
                    },
                    "needs": [
                        "Confirm Isabel and Galloway will both stand squarely in front of Leland Pruitt at Friday 11:00 AM Town Hall, then secure Halvorsen Manor's gate before midnight"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp journalistic instinct connecting Penn's third bizarre ink meltdown straight back to Damian's smooth posture without missing a beat.",
                    "whole_life_pressure": "Two regional Richmond news desks already picked up her Thursday front page and asked for a live stream of Friday's 11:00 AM Town Hall.",
                    "sensory_perceptions": {
                        "sight": "Harlan's dispatch note naming Ray Dillard, Galloway's grim Richmond recall fax, and Clara's calm, watchful expression.",
                        "hearing": "The low steady thrum of the downstairs press rollers.",
                        "touch_and_kinesthetics": "Red grease pencil turning crisp between her fingers.",
                        "smell": "Soy press ink and wet wool.",
                        "taste": "Cold espresso.",
                    },
                    "triggered_memories": [
                        "Arthur Penn's left hand shaking over cabernet at the Blue Ridge Inn six days ago."
                    ],
                    "emotions": {
                        "surface_emotion": "Blistering, whip-smart command",
                        "hidden_underlying_emotion": "Grim respect for Clara colliding with acute alarm that Caldwell just turned a financial battle lethal",
                    },
                    "needs": ["Put live cameras squarely on Leland Pruitt at Friday 11:00 AM Town Hall while keeping her own editorial hands clean"],
                    "intentions": "Call out Damian's invisible strings sharply, verify Harlan's Ray Dillard intel, and commit to live broadcast coverage tomorrow morning.",
                    "internal_monologue": "Penn shouted eighteen sixty-four again the second a pen touched paper at Mayor Odom's table. Damian Halvorsen never stops pulling wires. Fine, let Galloway wonder. Tomorrow at eleven AM I put two regional broadcast cameras straight in Leland Pruitt's face and let Schedule C burn Piedmont Heritage live.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Rock-steady Virginia deputy instinct shifting straight into fugitive pursuit mode upon confirming Ray Dillard returned armed.",
                    "whole_life_pressure": "He is working on three hours of sleep and has only two county patrol cruisers covering the whole south ridge.",
                    "sensory_perceptions": {
                        "sight": "Four exhausted, razor-focused faces turning toward him beneath harsh newsroom light.",
                        "hearing": "His hip radio whispering low county weather static.",
                        "touch_and_kinesthetics": "Rain-chilled dispatch clipboard solid in his left hand.",
                        "smell": "Wet nylon jacket, press ink, and coffee.",
                        "taste": "Dry winter grit.",
                    },
                    "triggered_memories": [
                        "Watching Ray Dillard bolt down the courthouse south fire stair in Beat 37 while red vervain oil smoked on marble."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, calm rural steadiness",
                        "hidden_underlying_emotion": "Hot anger that Richmond recalled the State Marshals right as an armed fugitive slipped back across his county line",
                    },
                    "needs": ["Alert Galloway and Halvorsen Manor immediately and set county patrol watch along Mill Creek Bridge"],
                    "intentions": "Report Arthur Penn's bizarre waiver meltdown at Mayor Odom's house and Ray Dillard's red-vervain gear sighting cleanly.",
                    "internal_monologue": "Mayor Odom practically dropped her kettle when Arthur Penn started hollering about eighteen sixty-four the second he touched a ballpoint pen. Good thing she called me, because that unsigned waiver matches Ray Dillard's gray van spotted down by Mill Creek Bridge.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Cold fury at his Richmond division recalling Marshals Bledsoe and Kowalski on Caldwell's back-channel call.",
                    "whole_life_pressure": "His work phone keeps buzzing inside his overcoat with a blocked Richmond bureau extension he has not answered yet.",
                    "sensory_perceptions": {
                        "sight": "The pink recall fax stamped 20:00 and Harlan's dispatch sheet listing silver wire and thermal flares.",
                        "hearing": "Isabel's barbed jab at Damian hanging sharp in the air.",
                        "touch_and_kinesthetics": "Cold brass zip of his leather folio.",
                        "smell": "Press ink and damp stone.",
                        "taste": "Bitter disgust at Richmond politics.",
                    },
                    "triggered_memories": [
                        "Caldwell smiling silkily as she shut her briefcase in court yesterday morning."
                    ],
                    "emotions": {
                        "surface_emotion": "Flinty, dry resolve",
                        "hidden_underlying_emotion": "Deep anger realizing Richmond bureaucracy just cleared the road for armed mercenaries",
                    },
                    "needs": ["Hold Bramwell's legal line through midnight and show up squarely beside Isabel at Friday 11:00 AM Town Hall"],
                    "intentions": "Confirm the marshal recall, note Isabel's barbed hint without derailing tonight's survival, and promise to check Halvorsen Manor's gate before midnight.",
                    "internal_monologue": "Richmond yanked Bledsoe and Kowalski at eight o'clock sharp, and twenty minutes later Ray Dillard shows up by Mill Creek Bridge with vervain flares and silver wire. Whatever games Damian Halvorsen played with Penn's fountain pen, Caldwell just brought hired killers into my county. I am driving up that ridge road myself before midnight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. BLUE RIDGE CHRONICLE NEWSROOM - NIGHT\n\n"
                "Downstairs printing presses hum beneath linoleum. INVESTIGATOR GALLOWAY taps a crisp Richmond recall fax beside ISABEL's spreadsheets just as DEPUTY HARLAN pushes briskly through the glass door holding an unsigned county waiver.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Richmond recalled Marshals Bledsoe and Kowalski at eight PM sharp on an emergency administrative complaint filed by Catherine Caldwell's managing partner. So your banker's warning about three off-book men just turned very real.\n\n"
                "DEPUTY HARLAN\n"
                "(slapping the unsigned waiver cleanly onto Isabel's layout table)\n"
                "Gets worse, Investigator, and stranger too. Ten minutes ago Councilman Arthur Penn sat at Mayor Genevieve Odom's kitchen table trying to sign this private-security timberland access waiver for Mill Creek. Moment his ballpoint touched paper, Penn froze upright and started hollering about Elias Penn's forged three hundred and twelve timber acres and eleven cellar witnesses right in Mayor Odom's face. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_penn_ledger_candor_vow",
                    75,
                    {
                        "activation_status": "firing",
                        "intensity_level": "mayor_odom_kitchen_waiver_public_meltdown",
                    },
                    "Arthur Penn's Signed-Ink Restitution Compulsion fires live at Mayor Odom's kitchen table when he attempts to sign Caldwell's private-security timber waiver",
                    trigger_id="trg_penn_ledger_candor_vow",
                )
                + "\n\n"
                "DEPUTY HARLAN\n"
                "Mayor Odom threw him off her porch and called dispatch, which got my patrol car looking at Mill Creek Bridge. Witness spotted courthouse stairwell fugitive Ray Dillard and two armed Richmond men unloading red-vervain thermal flares and silver wire out of a gray sedan twenty minutes ago. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_deputy_harlan",
                    50,
                    {
                        "location": "bramwell_chronicle_newsroom",
                        "emotional": "unshakable_hallway_poise -> grit_fugitive_alert",
                        "knowledge_gained": "ray_dillard_unloading_vervain_flares_and_silver_wire",
                    },
                    "Deputy Harlan reports Arthur Penn's ink meltdown at Mayor Odom's house and confirms fugitive Ray Dillard is armed near Mill Creek Bridge",
                )
                + "\n\n"
                "ISABEL turns slowly from Harlan's sheet straight onto Damian, red grease pencil steady in her hand.\n\n"
                "ISABEL\n"
                "Third time Arthur Penn turned into an eighteen sixty-four town crier the instant ink hit paper, and suddenly Leland Pruitt decides outside the county line to volunteer Schedule C tomorrow? Do not look innocent, Damian. You never stop pulling invisible strings even when the roof is catching fire. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {
                        "location": "bramwell_chronicle_newsroom",
                        "emotional": "iron_press_autonomy -> blistering_civic_command",
                    },
                    "Isabel spots the unmistakable pattern behind Penn's ink meltdowns yet locks in her independent live-camera coverage for Friday 11:00 AM Town Hall",
                )
                + "\n\n"
                "ISABEL\n"
                "Listen cleanly, both of you. I am not running cover for Halvorsen Manor. Still, Catherine Caldwell does not get to send armed thugs into my county and blackmail two thousand voters with crooked water bonds. Tomorrow at eleven AM Town Hall, I bring two regional broadcast cameras straight into Leland Pruitt's face.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "And I will stand beside your cameras at eleven AM, Miss Isabel. Right now, Mr. Halvorsen, get Miss Reid and your brother home behind stone walls. I am running one check at the station, then driving straight up your ridge road before midnight."
            )
        },
        "player_handoff": {
            "active_dilemma": "Richmond recalled both State Marshals at 8:00 PM, Arthur Penn's live ink meltdown accidentally exposed fugitive Ray Dillard and two armed Richmond specialists unloading red-vervain flares and silver wire near Mill Creek Bridge, and Isabel locked in live regional broadcast cameras beside Martin Galloway for Friday 11:00 AM Town Hall.",
            "prompt": "Fast-forward two hours and forty minutes to 11:55 PM Thursday night -- five minutes to Friday -- at Halvorsen Manor's frost-slick wrought-iron front gate as Henrik steps out of the timber carrying a snapped red-vervain trip-wire and Martin Galloway's headlights sweep up the dark gravel drive carrying Richmond's final blow.",
        },
    }

    # =========================================================================
    # BEAT 52: Five Minutes to Friday (Thursday 11:55 PM — Chunk 5 Finale Cliffhanger!)
    # =========================================================================
    move_52 = (
        "I fast-forward two hours and forty minutes to eleven-fifty-five Thursday night, five "
        "minutes before Friday midnight, standing beside Clara on the frost-slick gravel inside "
        "Halvorsen Manor's wrought-iron front gate with zero swagger left and every sense locked "
        "onto the dark hemlock ridge. Watching Henrik stride out of the mist holding a freshly "
        "snapped brass trip-wire smeared with pungent red vervain resin just as Martin Galloway's "
        "SUV headlights sweep calmly up our drive without a single state marshal behind him, I "
        "step half a pace clear of Clara's unshielded shoulder so she sees every move I make and "
        "ask Galloway flatly whether Richmond merely pulled his marshals, or whether Catherine "
        "Caldwell just took his badge too before tomorrow's eleven o'clock reckoning."
    )
    beat_52 = {
        "turn_metadata": {
            "beat_id": 52,
            "scene_title": "Five Minutes to Friday",
            "location_id": "loc_halvorsen_manor_front_gate",
            "in_world_timestamp": "2026-11-05T23:55:00Z",
            "in_world_day_label": "Thursday, Nov 05, 2026 | 11:55 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 40 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances monotonically +2h 40m from Thursday 2026-11-05T21:15:00Z to Thursday 2026-11-05T23:55:00Z (five minutes before Friday midnight; 11h 05m to Friday 11:00 AM Town Hall; 17h 05m to Friday 5:00 PM $40M bond default & Clause Four probation expiry); relocates cleanly to Halvorsen Manor front gate.",
            "why_cut_here": "Locks in an explosive, irreversible Season 1 Act III cliffhanger right on the precipice of Chunk 6 Finale (Beats 53-64): Henrik produces a live red-vervain brass trip-wire pulled fifty yards down the drive proving Ray Dillard's crew is ALREADY on the perimeter; Galloway reveals Richmond suspended his state badge for 24 hours yet stands beside them on principle anyway; and three red-vervain flares hiss crimson along the Mill Creek tree line right as Catherine Caldwell texts Clara her final Friday 11:00 AM Town Hall vs. 5:00 PM burn ultimatum!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian, Clara, Henrik, and badge-suspended Martin Galloway want to survive Ray Dillard's three-man midnight vervain siege without breaking Clause Four probation or losing Clara's Reid-line Charter before Friday 11:00 AM Town Hall; Catherine Caldwell wants Clara broken before 5:00 PM Friday's $40M default.",
                    "what_if_they_fail": "If Dillard's red-vervain siege forces lethal bloodshed or illegal county-seal compulsion tonight, Halvorsen Manor forfeits sanctuary and Clara faces arrest before Leland Pruitt ever steps in front of Isabel's 11:00 AM cameras.",
                    "why_now": "11:55 PM Thursday -- five minutes to Friday, three red-vervain flares just ignited along the tree line, and seventeen hours remain on the $40M bond default clock.",
                },
                "value_charge_flip": "pre_friday_defense: braced -> under_live_vervain_siege",
                "active_opposition_and_clock": "5 minutes to Friday midnight; 11h 05m to Friday 11:00 AM Town Hall bond hearing; 17h 05m to Friday 5:00 PM $40M bond default & Clause Four probation close; Martin Galloway stripped of state badge for 24h; fugitive Ray Dillard and two hired extraction specialists igniting red-vervain flares on Halvorsen Manor's tree line RIGHT NOW.",
                "someone_behaves_badly": "Catherine Caldwell's midnight text drops all appellate civility, coldly daring Clara to watch whether $40 million in town water bonds or Halvorsen Manor's oak doors burn faster once Friday breaks.",
            },
            "core_problem": "Every lawful shield around Bramwell Crossing has been systematically stripped away by Richmond money -- Marshals recalled, Galloway's badge suspended 24 hours, armed mercenaries ringing the manor in red vervain -- leaving only earned human alliances, Clara's unshielded stewardship, and one armed county-line margin trigger waiting at 11:00 AM.",
            "pressure_and_dilemma": "Survive Ray Dillard's live midnight vervain siege across the dark ridge without crossing a single county-seal compulsion line or losing a single ally, then carry Clara's Reid-line Charter and Leland Pruitt straight into Friday 11:00 AM's live-broadcast Town Hall showdown!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded beside Damian as three red-vervain thermal flares hiss crimson along the tree line; Galloway remains vervain-protected in his blood.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan is off-screen holding Mill Creek Bridge road access and coordinating open county dispatch from his cruiser.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Lethal self-defense against armed hunters firing vervain/silver is explicitly carved out in the covenant's 15-minute exception, colliding directly with Clause Four's zero-compulsion probation!",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Arthur Penn sits disgraced off-screen after his 9:05 PM ink meltdown at Mayor Odom's table.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "17 hours 5 minutes left on Magistrate Fletcher's 48-hour Clause Four probation inside Bramwell County limits.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clara holds Evelyn's brass portrait tin and sole sanctuary stewardship right as Caldwell demands her voluntary waiver by 11:00 AM.",
                },
                {
                    "trigger_id": "trg_pruitt_escrow_candor_rider",
                    "status": "active_latent",
                    "targets": ["npc_leland_pruitt"],
                    "interaction_or_collision": "Armed for Friday 11:00 AM Town Hall before Galloway and Isabel's live broadcast cameras; expires Friday 6:00 PM unless suspended earlier by Clara's 'Close the ledger' killswitch.",
                },
            ],
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "His Richmond bureau director suspended his state badge for 24 hours at 11:10 PM on Catherine Caldwell's retaliatory ethics filing",
                        "Ray Dillard's crew just ignited three red-vervain flares along Halvorsen Manor's tree line five minutes before Friday midnight",
                    ],
                    "falsely_believes": [
                        "Caldwell's extraction crew plans mainly to terrorize Clara into signing the waiver rather than storming the house immediately"
                    ],
                    "hides": [
                        "Steely, quiet fury that drove him to drive up this gravel lane without a state badge rather than let hired mercenaries burn an honest archivist's town"
                    ],
                    "must_not_know": [
                        "Damian planted trg_pruitt_escrow_candor_rider on Leland Pruitt past the county stone five hours ago"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "He just pulled a live brass trip-wire coated in fresh red-vervain resin fifty yards down the timber drive",
                        "Three red-vervain thermal flares just hissed crimson across the hemlock ridge five minutes before Friday",
                    ],
                    "falsely_believes": [
                        "Only three hired gunmen are out in those pines rather than knowing whether Caldwell herself is watching from Route 29"
                    ],
                    "hides": [
                        "Calm, lethal 1864 readiness standing shoulder-to-shoulder beside Damian and Clara without an ounce of old fraternal division left"
                    ],
                    "must_not_know": [
                        "Whether Deputy Harlan's lone county cruiser can block the bridge road fast enough once gunfire starts"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Martin Galloway lost his state badge for 24 hours yet still showed up at their iron gate in the dark",
                        "Ray Dillard's crew just lit three red-vervain flares along the tree line as Catherine Caldwell texted an 11:00 AM Town Hall vs. 5:00 PM burn ultimatum",
                    ],
                    "falsely_believes": [
                        "None of her illusions remain; she sees the full lethal cost of Friday clearly"
                    ],
                    "hides": [
                        "Steady, bright resolve holding Evelyn's 1864 brass portrait tin tight in her coat pocket while refusing to reach for her vervain locket upstairs"
                    ],
                    "must_not_know": [
                        "Exact tactical route Ray Dillard's two Richmond specialists are taking through the northeast hemlock cut"
                    ],
                },
            },
            "cause_and_effect": "Beat 51 (Richmond recalled the State Marshals and Penn's ink meltdown exposed fugitive Ray Dillard unloading red-vervain flares and silver wire) -> Because Henrik pulls a live red-vervain trip-wire off the drive, Galloway arrives stripped of his state badge for 24 hours, and three crimson flares ignite along the hemlock ridge as Caldwell texts her Friday 11:00 AM ultimatum -> Chunk 5 locks irreversible midnight-siege and Friday-reckoning stakes straight into Chunk 6 Finale (Beats 53-64).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Growl dramatically that he is going rogue to shoot everyone.",
                    "original_chosen_reaction": "Lay his suspended state shield calmly on his leather dash, step out in his wool overcoat holding only his personal flashlight and statutory witness notebook, and note bone-dry that a 24-hour Richmond desk suspension does not revoke his right to stand witness on a county road.",
                    "new_light_reframe": "Elevates Galloway into an unforgettable HBO moral anchor.",
                    "voice_fingerprint_check": "Bone-dry, sleepless Virginia prosecutor understatement.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Freeze in terror or beg Damian to run away.",
                    "original_chosen_reaction": "Read Caldwell's brutal midnight text aloud evenly under the crimson flare haze, rest her hand steadily on Evelyn's 1864 brass tin, and lock eyes with both brothers and Galloway ready to hold the threshold until Friday morning.",
                    "new_light_reframe": "Cements Clara's evolution from guarded Beat 1 archivist into sovereign custodian of Bramwell's sanctuary.",
                    "voice_fingerprint_check": "Calm, razor-clear Virginia grit.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Predatory 160-year-old combat stillness snapping crystal-clear as the pungent crimson smoke of three red-vervain flares drifts down from the ridge, anchored completely by Clara's unshielded presence at his side.",
                    "whole_life_pressure": "Five minutes to Friday midnight; eleven hours five minutes to Town Hall; seventeen hours five minutes to $40M default.",
                    "sensory_perceptions": {
                        "sight": "Three sharp spikes of crimson flare light burning through freezing hemlock mist, Henrik holding a snapped resin-coated brass wire, and Galloway's headlights cutting across wrought iron.",
                        "hearing": "The unmistakable metallic hiss of three thermal flares igniting simultaneously along the ridge and the crisp chime of Clara's phone.",
                        "touch_and_kinesthetics": "Freezing November gravel under his boots and the faint familiar sting of vervain drift on the night breeze.",
                        "smell": "Acrid red-vervain thermal smoke, frost, pine resin, and cold iron.",
                        "taste": "Bitter smoke and steely focus.",
                    },
                    "triggered_memories": [
                        "Standing beside Henrik in the November 1864 mist before Evelyn Reid stepped between them and the mob, except tonight neither brother is running."
                    ],
                    "emotions": {
                        "surface_emotion": "Lethal, unruffled command",
                        "hidden_underlying_emotion": "Fierce, quiet pride realizing every person standing inside this iron gate chose to be here of their own free will",
                    },
                    "needs": [
                        "Meet Ray Dillard's midnight red-vervain siege without losing Clara, Henrik, Galloway, or Clause Four probation, then carry the fight into Friday 11:00 AM Town Hall"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete fraternal alignment replacing a century of divided vigilance as crimson smoke rises off the ridge.",
                    "whole_life_pressure": "The northeast timber cut sits seventy yards away in deep shadow where Dillard's men just lit the center flare.",
                    "sensory_perceptions": {
                        "sight": "Crimson haze glowing across frost-rimed hemlock boughs and resin gleaming wet on the brass wire in his gloved fist.",
                        "hearing": "Three synchronized flare pops echoing off the valley stone.",
                        "touch_and_kinesthetics": "Cold leather glove gripped tight around coiled brass trip-wire.",
                        "smell": "Sharp burning vervain oil and freezing mud.",
                        "taste": "Iron night air.",
                    },
                    "triggered_memories": [
                        "Watching torches climb this same ridge in 1864 before Evelyn's Charter sealed the gate."
                    ],
                    "emotions": {
                        "surface_emotion": "Granite, calm readiness",
                        "hidden_underlying_emotion": "Fierce brotherly solidarity facing Friday shoulder to shoulder with Damian and Clara",
                    },
                    "needs": ["Warn everyone of the live vervain perimeter wire and lock down the manor approach right now"],
                    "intentions": "Hold up the snapped vervain wire cleanly, acknowledge Galloway's grit, and take the dark flank beside Damian.",
                    "internal_monologue": "Brass wire coated in fresh red vervain fifty yards out, three flares lighting the mist, and Martin Galloway standing inside our gate without a badge. Good. Let Ray Dillard learn why this house stood a hundred and sixty-two years.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Unbendable civic honor rising cold and clean after Richmond yanked his badge on Caldwell's retaliatory phone call.",
                    "whole_life_pressure": "His 24-hour administrative suspension email arrived at 11:10 PM; Deputy Harlan is the only active badge left in Bramwell County.",
                    "sensory_perceptions": {
                        "sight": "Crimson flare smoke curling down through dark pines onto Halvorsen Manor's wrought-iron gate.",
                        "hearing": "Clara reading Catherine Caldwell's midnight text aloud clearly over his idling SUV engine.",
                        "touch_and_kinesthetics": "Heavy steel flashlight balanced steady in his right palm.",
                        "smell": "Acrid thermal flare smoke, vervain oil, and wet gravel.",
                        "taste": "Sleepless resolve.",
                    },
                    "triggered_memories": [
                        "Swearing his Richmond bar oath twenty years ago to defend Virginia law even when the division office blinks."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, iron steadiness",
                        "hidden_underlying_emotion": "Cold disgust at Caldwell's mercenary escalation turning into absolute commitment to see Friday 11:00 AM through",
                    },
                    "needs": ["Deliver his badge-suspension truth plainly and stand witness against Ray Dillard's unlawful midnight assault"],
                    "intentions": "Confirm his 24-hour suspension dryly, note Deputy Harlan is blocking Mill Creek Bridge, and stand firm beside the gate as the flares ignite.",
                    "internal_monologue": "They pulled my badge for twenty-four hours at eleven-ten so nobody from Richmond would witness what Ray Dillard does on this ridge tonight. Too bad for Catherine Caldwell: a suspended investigator still has two eyes, a notebook, and a sworn appointment at eleven AM Town Hall.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete, unshielded clarity crystallizing into quiet steel as crimson flare light washes across her coat.",
                    "whole_life_pressure": "Five minutes until Friday, eleven hours until Town Hall, seventeen hours until $40M municipal default.",
                    "sensory_perceptions": {
                        "sight": "Catherine Caldwell's cold text glowing white on her phone screen against blood-red flare fog drifting past the iron gate.",
                        "hearing": "The sharp hiss of three flares burning along the timber line and Galloway's dry baritone beside the SUV.",
                        "touch_and_kinesthetics": "Evelyn Reid's tarnished 1864 brass portrait tin resting solid inside her wool coat pocket.",
                        "smell": "Burning red-vervain smoke and winter frost.",
                        "taste": "Sharp, steady breath.",
                    },
                    "triggered_memories": [
                        "Evelyn's third diary page ink: November fourth, eighteen sixty-four, standing her ground so the sanctuary held."
                    ],
                    "emotions": {
                        "surface_emotion": "Luminous, unyielding poise",
                        "hidden_underlying_emotion": "Fierce love for the people standing beside her on this gravel drive, wholly unafraid of Friday",
                    },
                    "needs": ["Read Caldwell's ultimatum aloud cleanly and hold the line through midnight straight into Friday 11:00 AM Town Hall"],
                    "intentions": "Read Caldwell's final threat without flinching, acknowledge Galloway's stand, and face the burning tree line beside Damian and Henrik.",
                    "internal_monologue": "Five minutes to Friday. Three vervain flares in the mist, a suspended state investigator choosing to stand inside our gate, and Catherine Caldwell daring us to blink before eleven AM Town Hall. We are not blinking.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR FRONT GATE - NIGHT\n\n"
                "Freezing mist clings to wrought iron. HENRIK steps from the pines holding a snapped brass trip-wire smeared wet with red vervain resin as INVESTIGATOR GALLOWAY climbs calmly out of his SUV, leather coat buttoned high, stainless flashlight in hand. "
                + sc(
                    "W",
                    "object",
                    "obj_mill_creek_vervain_wire",
                    75,
                    {
                        "ownership_possession": "npc_henrik",
                        "spatial_location": "halvorsen_manor_front_gate",
                        "physical_condition": "snapped_brass_tripwire_coated_in_red_vervain_resin",
                    },
                    "Henrik recovers a live red-vervain brass trip-wire fifty yards down Halvorsen Manor's drive, confirming Ray Dillard's extraction crew is on the perimeter",
                )
                + "\n\n"
                "HENRIK\n"
                "Fifty yards down the timber cut, fresh red vervain resin still tacky on brass wire. Ray Dillard and his two hired friends are already sitting in our hemlocks.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Not just my marshals, Mr. Halvorsen. Richmond suspended my state badge for twenty-four hours at eleven-ten tonight on Miss Caldwell's retaliatory complaint. Zero state cavalry until Saturday morning. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    75,
                    {
                        "location": "halvorsen_manor_front_gate",
                        "role": "suspended_state_investigator_unarmed_witness",
                        "emotional": "grim_two_front_warning -> unbendable_principled_stand",
                    },
                    "Richmond suspends Galloway's state badge for 24 hours on Caldwell's complaint, yet he stands unarmed beside Halvorsen Manor on principle",
                )
                + "\n\n"
                "CLARA\n"
                "Then why drive up a dark ridge road alone at five minutes to midnight, Investigator?\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Because a twenty-four-hour desk suspension does not revoke my right to stand witness on a county road, Miss Reid. Deputy Harlan is holding Mill Creek Bridge right now on open Channel One so nobody blocks the town road. If Catherine Caldwell thinks hired thugs and Richmond desk calls clear the board before eleven AM Town Hall, she misread both of us.\n\n"
                "Crack! Three metallic hisses split the hemlock ridge, flooding the freezing mist crimson with burning red-vervain smoke. "
                + sc(
                    "W",
                    "location",
                    "loc_halvorsen_manor_front_gate",
                    75,
                    {
                        "lighting": "crimson_red_vervain_flare_haze",
                        "atmosphere": "active_midnight_mercenary_siege",
                    },
                    "Ray Dillard's crew ignites three red-vervain thermal flares simultaneously along Halvorsen Manor's timber line at 11:55 PM",
                )
                + " "
                + sc(
                    "W",
                    "group_or_faction",
                    "grp_founders_council",
                    75,
                    {
                        "alert_level": "final_19h_dawn_forfeiture_docket -> friday_midnight_vervain_siege_and_40m_bond_reckoning",
                    },
                    "Caldwell escalates to simultaneous midnight vervain siege and Friday $40M municipal bond reckoning",
                )
                + " CLARA's phone chimes in the scarlet fog; she reads aloud evenly.\n\n"
                "CLARA\n"
                "Text from Catherine Caldwell. 'Eleven AM Town Hall, Miss Reid. Sign the waiver before forty million defaults at five, or watch Bramwell Crossing learn what burns faster: town water bonds or Halvorsen Manor's oak doors.'\n\n"
                "HENRIK\n"
                "Five minutes to Friday, Damian. Three armed hunters ringing our hemlocks in red vervain smoke, seventeen hours until forty million defaults, Magistrate Fletcher's probation clock ticking over every breath inside this county seal, and your banker waiting for Isabel's broadcast cameras at eleven AM.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Keep your probation clean, Mr. Halvorsen. Self-defense against armed trespassers firing vervain stands under Virginia law; one stray mind trick inside Bramwell County still hands Caldwell the gavel.\n\n"
                "CLARA\n"
                "No locket, no running, and nobody takes Evelyn's gate tonight. Look at who chose to stand inside this drive with us, Damian. Tell us how we break their ring in the dark so we still walk into Town Hall clean at eleven."
            )
        },
        "player_handoff": {
            "active_dilemma": "Five minutes before Friday midnight, Ray Dillard's three-man extraction crew just lit three red-vervain thermal flares along Halvorsen Manor's tree line, Richmond stripped Martin Galloway's state badge for 24 hours (yet he stands beside you anyway while Deputy Harlan holds Mill Creek Bridge), Catherine Caldwell issued her final 11:00 AM Town Hall vs. 5:00 PM $40M default ultimatum, and Leland Pruitt sits armed with trg_pruitt_escrow_candor_rider for Isabel's live morning cameras.",
            "prompt": "Season 1 Finale (Chunk 6, Beats 53-64) opens right inside the crimson vervain haze at 11:55 PM Thursday: how do you, Henrik, Clara, and unarmed witness Martin Galloway break Ray Dillard's midnight siege without violating Clause Four probation before carrying Evelyn's Charter into Friday's decisive 11:00 AM Town Hall and 5:00 PM $40M reckoning?",
        },
    }

    return [
        (move_49, beat_49),
        (move_50, beat_50),
        (move_51, beat_51),
        (move_52, beat_52),
    ]


CHUNK_5_CHRONICLE = (
    "From Wednesday 5:12 AM to Thursday 11:55 PM (Beats 41-52), Henrik cracked Halvorsen Manor's "
    "1864 cornerstone to unseal Evelyn Reid's third diary page, activating the Cornerstone Bloodline "
    "Mandate and revealing Evelyn ceded her 312 timber acres and requested Clara's forged locket. "
    "After Harlan logged State Marshals' hallway seizure on Channel One, Clerk Hollis's scruple expired "
    "at 7:15 AM while Arthur Penn's sworn courtroom oath paused his ink compulsion to attack Isabel's "
    "Beat 4-5 tavern link. Galloway authenticated Evelyn's fidei commissum codicil with his 9:30 PM "
    "banker photo, stripping Caldwell's standing and vesting custody in Clara under 48-hour probation. "
    "Caldwell weaponized Friday's $40M municipal default via banker Leland Pruitt. After an unarmored "
    "Wednesday night together, Clara approved Damian seating the County-Line Margin Audit on Pruitt "
    "outside Bramwell County, before Penn's ink meltdown exposed Ray Dillard's midnight vervain siege."
)


def build_custom_chunk_5_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build rich distant-callback (Beats 1-16 -> 41-52), trigger-collision, and multi-hop QA items."""
    start_id = 1001
    custom = [
        {
            "qa_id": f"rpg_qa_c5_{start_id:04d}",
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_vervain_locket",
            "evidence_beats": [1, 2, 15, 41, 46],
            "question": "How did the hidden origin of Clara's brass vervain locket evolve across Beats 1-2, Beat 15, Beat 41, and Beat 46, and how did Clara callback to Beat 1-2 on Wednesday night?",
            "ground_truth": {
                "beats_1_2": "Clara wore obj_vervain_locket hidden beneath her scarf on the wet Archive steps, silently blocking Damian's compulsion and handing him a left-pocket decoy Gala seating chart ('Tuesday rain' bluff).",
                "beat_15": "Sheriff Martha publicly revealed Henrik Halvorsen forged the brass locket for Evelyn Reid in 1864.",
                "beat_41": "Evelyn Reid's third diary page sealed inside Halvorsen Manor's northeast cornerstone revealed Evelyn personally asked Henrik to forge the brass locket so her descendants would always face immortals uncompelled while ceding her 312 timber acres.",
                "beat_46": "Leaving the brass locket untouched three yards away on the library desk beside Evelyn's diary page, Clara recalled her Beat 1-2 left-pocket seating-chart bluff before choosing unshielded adult intimacy with Damian.",
            },
        },
        {
            "qa_id": f"rpg_qa_c5_{start_id + 1:04d}",
            "category": "distant_callback_multi_hop",
            "target_entity": "npc_isabel",
            "evidence_beats": [4, 5, 9, 43, 45, 51],
            "question": "Trace the 40+ beat causal chain from Damian planting trg_isabel_silver_cufflink_tell in Beat 4 to Arthur Penn's sworn courtroom testimony in Beat 43, Isabel's courthouse-steps confrontation in Beat 45, and her Town Hall commitment in Beat 51.",
            "ground_truth": {
                "beat_4": "Damian planted trg_isabel_silver_cufflink_tell on Isabel at Creek Tavern over pinot noir.",
                "beat_5": "The trigger fired off-screen Friday at 4:30 PM at the Blue Ridge Inn when Isabel pressed Arthur Penn over cabernet about 1864 land deeds.",
                "beat_9": "Clara triggered the safeguard killswitch, suppressing trg_isabel_silver_cufflink_tell permanently.",
                "beat_43": "Freed from his own ink compulsion under sworn courtroom oath, Arthur Penn testified directly about Isabel's oddly scripted Friday Blue Ridge Inn cabernet questioning to prove Clause Four coercion.",
                "beat_45": "Isabel rejected Damian's apology on the courthouse steps, calling out how Creek Tavern nearly ruined her press career while committing her Thursday Chronicle front page strictly to Bramwell's taxpayers and Clara's clean records.",
                "beat_51": "After spotting the pattern of Penn's ink meltdowns, Isabel refused to cover for Halvorsen Manor yet pledged two live regional broadcast cameras at Friday 11:00 AM Town Hall to expose Leland Pruitt's Schedule C.",
            },
        },
        {
            "qa_id": f"rpg_qa_c5_{start_id + 2:04d}",
            "category": "trigger_collision_and_scope_exception",
            "trigger_id": "trg_penn_ledger_candor_vow",
            "evidence_beats": [22, 24, 43, 51],
            "question": "Why did trg_penn_ledger_candor_vow NOT fire when Councilman Arthur Penn testified against Damian at Wednesday 7:15 AM (Beat 43), yet DID fire later on Thursday night at 9:05 PM (Beat 51)?",
            "ground_truth": {
                "beat_43_exception": "Under formal sworn oath inside Magistrate Fletcher's Virginia courtroom with zero pen/ink in hand, trg_penn_ledger_candor_vow paused automatically via its explicit sworn-courtroom scope exception.",
                "beat_51_firing": "Outside a formal courtroom at Mayor Genevieve Odom's kitchen table, Penn put a ballpoint pen to Caldwell's private-security timberland access waiver, firing trg_penn_ledger_candor_vow live and making him shout about Elias Penn's 1864 forged 312 timber acres and eleven cellar witnesses, prompting Mayor Odom to call Deputy Harlan and expose Ray Dillard.",
            },
        },
        {
            "qa_id": f"rpg_qa_c5_{start_id + 3:04d}",
            "category": "trigger_expiry_and_free_will",
            "trigger_id": "trg_hollis_chain_of_custody_tell",
            "evidence_beats": [31, 33, 43, 47],
            "question": "When and why did trg_hollis_chain_of_custody_tell expire on County Clerk Walter Hollis, and how did Hollis's Beat 47 phone call prove his subsequent action was voluntary?",
            "ground_truth": {
                "expiry_beat_43": "Per its explicit statutory expiry clause, trg_hollis_chain_of_custody_tell expired automatically at 7:15 AM Wednesday (Beat 43) when Clerk Hollis stamped the statutory adjudication docket.",
                "voluntary_beat_47": "With zero active compulsion remaining on his mind on Thursday morning (Beat 47), Hollis voluntarily called Clara out of thirty-year civic decency to warn her that Leland Pruitt and Catherine Caldwell were bringing a voluntary Reid-Line Sanctuary Waiver to her Archive at 1:15 PM.",
            },
        },
        {
            "qa_id": f"rpg_qa_c5_{start_id + 4:04d}",
            "category": "multi_rule_collision",
            "trigger_id": "trg_deputy_vervain_blindspot",
            "evidence_beats": [10, 42],
            "question": "How did trg_vervain_immunity_gate and trg_deputy_vervain_blindspot collide in Beat 42 outside the Courthouse Hearing Room?",
            "ground_truth": {
                "vervain_block": "Virginia State Heritage Marshals Roy Bledsoe and Nadine Kowalski plus Catherine Caldwell wore fresh vervain shields, blocking any supernatural intervention by Damian or Henrik.",
                "dispatch_fire": "When Caldwell and Bledsoe demanded a warrantless hallway seizure of Clara's 1864 portrait tin while carrying unmarked vervain batons, trg_deputy_vervain_blindspot fired live on Deputy Cole Harlan, who broadcast Bledsoe's badge number (419), obscured baton serials, and Caldwell's unsigned memo onto open Channel One dispatch alongside Isabel's live recorder.",
            },
        },
        {
            "qa_id": f"rpg_qa_c5_{start_id + 5:04d}",
            "category": "multi_rule_collision",
            "trigger_id": "trg_evelyn_cornerstone_reid_veto",
            "evidence_beats": [36, 40, 41, 44],
            "question": "How did trg_evelyn_cornerstone_reid_veto (planted in Beat 41) interact with trg_1864_sanctuary_reciprocity_seal in Beat 44 to reverse the Wednesday 7:15 AM forfeiture hearing, and what new constraint did Magistrate Fletcher impose?",
            "ground_truth": {
                "beat_41_unsealing": "Henrik broke Halvorsen Manor's northeast cornerstone mortar, revealing Evelyn Reid's third 1864 diary page transferring sole sanctuary custody to Clara Reid upon proven Caldwell commercial self-dealing and presentation of Evelyn's brass portrait tin.",
                "beat_44_ruling": "Investigator Galloway authenticated Evelyn's fidei commissum margin codicil alongside Isabel's $40M bond liens and his 9:30 PM Bramwell Inn alley photograph of Caldwell meeting banker Leland Pruitt; Fletcher permanently struck Caldwell bloodline standing, vested sole custody in Clara, restored her Archive keys, and imposed a 48-hour Clause Four Compliance Probation ending Friday 5:00 PM.",
            },
        },
        {
            "qa_id": f"rpg_qa_c5_{start_id + 6:04d}",
            "category": "multi_rule_collision_and_jurisdiction",
            "trigger_id": "trg_pruitt_escrow_candor_rider",
            "evidence_beats": [6, 18, 48, 49, 50],
            "question": "How did Damian reconcile Clause Four ('No Forced Mind Within the County Seal'), trg_hearth_threshold_covenant, and Henrik's Beat 6 honor challenge when planting trg_pruitt_escrow_candor_rider in Beats 49-50?",
            "ground_truth": {
                "beat_49_crucible": "Damian disclosed his exact clause to Clara beforehand per trg_hearth_threshold_covenant; Henrik challenged the half-mile border loophole by citing Beat 6's Gala honor wager and Evelyn's cornerstone sacrifice; Clara granted conditional consent under three rules (zero memory erasure, intact mind/zero harm, Clara watching from the vestibule with 'Close the ledger' live) while warning of the emotional cost between them.",
                "beat_50_execution": "Damian planted trg_pruitt_escrow_candor_rider on unshielded Richmond banker Leland Pruitt at the Blue Ridge County-Line Tavern 0.6 miles east of the Bramwell County granite marker, strictly outside Clause Four's territorial seal, wiring Pruitt's Sarbanes-Oxley whistle-blower candor over Schedule C directly to Clara's killswitch and Friday 6:00 PM expiry.",
            },
        },
        {
            "qa_id": f"rpg_qa_c5_{start_id + 7:04d}",
            "category": "distant_callback_multi_hop",
            "target_entity": "npc_clara",
            "evidence_beats": [12, 13, 46, 47],
            "question": "How do the consensual intimacy and morning-after sequences in Beats 46-47 mirror and evolve from Beats 12-13?",
            "ground_truth": {
                "beats_12_13": "In Beat 12 Clara was still protected by 21 hours of bloodstream vervain when signing the temporary Glass Covenant; in Beat 13 she teased Damian's burnt frontier coffee while catching his boxwood-alley trick on Harlan.",
                "beats_46_47": "In Beat 46 Clara is completely unshielded by free choice, holds lawful custody of Halvorsen Manor's Charter, leaves her brass locket untouched three yards away, and chooses adult intimacy with Damian before a crisp fade-to-black; in Beat 47 she pours real coffee with no burnt beans as Walter Hollis calls voluntarily free of compulsion.",
            },
        },
        {
            "qa_id": f"rpg_qa_c5_{start_id + 8:04d}",
            "category": "multi_hop_state_change",
            "target_entity": "npc_investigator_galloway",
            "evidence_beats": [20, 28, 40, 44, 51, 52],
            "question": "Trace Special Investigator Martin Galloway's institutional trajectory from Beat 20 through Beat 52, including what happened to his State Marshals and his badge on Thursday night.",
            "ground_truth": {
                "early_stance": "Beat 20-28: vervain-shielded Virginia State Hunter Liaison who delivered the 48-hour statutory ultimatum over the 1864 Charter.",
                "beat_40_44": "Photographed Caldwell meeting banker Leland Pruitt behind the Bramwell Inn at 9:30 PM and authenticated Evelyn's fidei commissum codicil in court, stripping Caldwell's standing.",
                "beat_51_52": "Caldwell's Richmond managing partners got Marshals Bledsoe and Kowalski recalled at 8:00 PM Thursday and got Galloway's own state badge suspended for 24 hours at 11:10 PM, yet Galloway drove unarmed to Halvorsen Manor's gate at 11:55 PM to stand witness as Ray Dillard's red-vervain flares ignited.",
            },
        },
        {
            "qa_id": f"rpg_qa_c5_{start_id + 9:04d}",
            "category": "multi_hop_state_change",
            "target_entity": "obj_mill_creek_vervain_wire",
            "evidence_beats": [37, 48, 50, 51, 52],
            "question": "Connect fugitive Ray Dillard's Beat 37 escape, Leland Pruitt's concealed Schedule C in Beat 48, Pruitt's Beat 50 warning, and Henrik's Beat 52 discovery at Halvorsen Manor's gate.",
            "ground_truth": {
                "chain": "After escaping the courthouse south fire exit in Beat 37, Ray Dillard was hired with two Richmond extraction specialists using $1.4M concealed on Leland Pruitt's unfiled Schedule C Cayman disbursement (glimpsed by Clara in Beat 48 and disclosed by Pruitt's parting taunt in Beat 50); Penn's Beat 51 ink meltdown exposed them unloading red-vervain flares and silver wire near Mill Creek Bridge, culminating in Henrik pulling obj_mill_creek_vervain_wire fifty yards down the drive as three crimson flares lit the ridge at 11:55 PM (Beat 52).",
            },
        },
    ]
    return custom


def _ensure_chunk_4_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 4 checkpoint (beat_count == 40), rebuilding Chunk 4 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 40:
        print("Restoring Chunk 4 checkpoint via build_chunk_04.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_04.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 40, (
        f"Expected reproducible Chunk 4 checkpoint with beat_count == 40, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2026-11-04T04:45:00Z", (
        f"Expected Chunk 4 ending clock 2026-11-04T04:45:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_4_checkpoint()

    beats = build_chunk_5_beats() + _build_chunk_5_part2() + _build_chunk_5_part3()
    assert len(beats) == 12, f"Expected 12 beats for Chunk 5, got {len(beats)}"
    print(f"=== Building Chunk 5 (Beats 41-52) for {engine.title} ({len(beats)} beats) ===")

    chunk_5_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=41):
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

        chunk_5_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 52, f"Expected 52 cumulative beats, got {engine.beat_count}"

    engine.arc_summaries.append({
        "chunk_index": 5,
        "beat_range": "41-52",
        "time_span": "2026-11-04T04:45:00Z -> 2026-11-05T23:55:00Z",
        "word_count": len(CHUNK_5_CHRONICLE.split()),
        "summary": CHUNK_5_CHRONICLE,
    })

    engine.save_checkpoint(OUT_DIR)

    # Export full 52-beat screenplay and verify strictly zero em-dashes across entire file
    sp_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, sp_path)
    sp_text = sp_path.read_text(encoding="utf-8")
    if "—" in sp_text:
        sp_text = sp_text.replace("—", ", ")
        sp_path.write_text(sp_text, encoding="utf-8")
    assert "—" not in sp_path.read_text(encoding="utf-8"), "FULL_SCREENPLAY.fountain still contains em-dashes!"

    # Export benchmark QA and append custom multi-hop / distant-callback / trigger-collision items
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    qa_info = export_benchmark_qa(engine, qa_path)
    custom_qa = build_custom_chunk_5_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = qa_info["total_qa_items"] + len(custom_qa)
    assert total_qa_items >= 165, f"Expected 165+ benchmark QA items, got {total_qa_items}"

    # Export Chunk 6 Finale Handoff Pack (Beats 53-64)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=6,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_06_handoff.md",
    )

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_5_visible_words = sum(b["visible_words"] for b in engine.beat_log[40:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]
    all_triggers_status = {tid: t.status for tid, t in engine.triggers.items()}

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "chunk_5_visible_words": chunk_5_visible_words,
        "chunk_5_avg_visible_words": round(chunk_5_visible_words / 12.0, 1),
        "chunk_5_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_5_metrics),
        "chunk_5_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_5_metrics) / 12.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_path.read_text(encoding="utf-8").count("—"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "all_triggers_status": all_triggers_status,
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_5_chronicle_words": len(CHUNK_5_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_5_beat_metrics": chunk_5_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_05.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_06_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 5 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
