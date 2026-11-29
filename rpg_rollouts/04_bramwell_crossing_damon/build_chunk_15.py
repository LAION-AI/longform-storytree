"""Build Chunk 15 -- Season 4 Act I: The Aquifer Writ & The Crown Archivist (Beats 193-208)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 14 Season 3 Finale checkpoint
(`beat_count == 192` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 14 if needed), advances 16 sequential beats
(Beats 193-208) from Thursday, Jan 7, 2027 (11:05 PM) through Tuesday, Jan 19, 2027 (7:45 PM),
validates every beat with zero errors, zero warnings, 350-500 visible screenplay words,
and >=0.80 dialogue ratio, folds world/mind/narrative state deterministically, extends the
unbroken zero-compulsion streak from 128 to 144 consecutive beats across Seasons 2, 3, and
Season 4 Act I, preserves all permanent costs intact (396 ceded/eased acres, $700,000 public
endowments, Henrik's scarred shoulder, Vivienne's self-funded Alderbrook walls, Galloway's
Blue Ridge exile with his $14 brass bleed valve, Isabel's fiercely independent 5-paper
Atlantic bureau, Celeste Bain's 12-month Bahamian Bar probation, and real friction inside
the Rotating Seven-House Council), escalates both overarching Season 4 clocks while planting
2 tightly plotted Season 4 Act I triggers (`trg_mill_creek_aquifer_patent_injunction` and
`trg_crown_springhouse_treaty_compliance_bench`), appends a ~170-word Season 4 Act I chronicle
summary to `engine.arc_summaries`, and exports:
  - world_state.json (208 cumulative beats)
  - beats.jsonl (208 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 208 beats, zero em-dashes, zero en-dashes)
  - benchmark_qa.jsonl (cumulative auto + Chunk 6-15 cross-season QA items)
  - chunk_16_handoff.md (Season 4 Act II handoff brief for Beats 209-224)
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


def _audit_triggers(
    active_ids: list[str],
    overrides: dict[str, tuple[str, str]] | None = None,
) -> list[dict[str, Any]]:
    """Build explicit audit entries for the exact active trigger set entering a beat."""
    ov = overrides or {}
    defaults: dict[str, tuple[list[str], str, str]] = {
        "trg_vervain_immunity_gate": (
            ["npc_clara", "npc_sheriff_martha"],
            "active_latent",
            "London diplomats, rotating coastal custodians, and Vivienne Hargrave maintain hereditary vervain discipline while Clara stands wholly unshielded and corporate biotech targets remain unshielded mortals.",
        ),
        "trg_hearth_threshold_covenant": (
            ["pc_damian", "npc_clara", "npc_henrik"],
            "firing",
            "Damian honors zero compulsion across every Virginia farmer, state hydrologist, biotech litigator, journalist, and diplomat with Clara's 'Close the ledger' armed.",
        ),
        "trg_1864_sanctuary_reciprocity_seal": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
            "active_latent",
            "Vault One, 312 municipal waterworks acres, 84 north-orchard public river-trail easement acres, and $700,000 in public endowments stand permanently recorded under Virginia law.",
        ),
        "trg_london_privy_admiralty_archivist": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_margaret_fenwick", "npc_vivienne_hargrave"],
            "active_latent",
            "45-day Crown-Admiralty Transatlantic Archive inspection led by Senior Crown Archivist Dr. Alistair Finch auditing the new Rotating Seven-House Council and Halvorsen Manor's 84-acre public river-trail easement.",
        ),
        "trg_bramwell_vervain_botanical_patent_syndicate": (
            ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_isabel", "npc_deputy_harlan", "npc_investigator_galloway"],
            "firing",
            "30-day Virginia agricultural sampling and botanical alkaloid patent claim pressed by Shenandoah Bio-Botanicals and Dr. Marcus Aldridge targeting Mill Creek and Alderbrook Hall.",
        ),
        "trg_mill_creek_aquifer_patent_injunction": (
            ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_russell_dalton", "npc_diane_kellerman", "npc_raymond_cho"],
            "firing",
            "14-day Mill Creek Hydro-Botanical Aquifer Sampling Writ seeking compulsory subsurface rootstock cores across the shared water table and genome disclosure of Vault Two's dormant Verbena sanguinea hyemalis seed vial.",
        ),
        "trg_crown_springhouse_treaty_compliance_bench": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_margaret_fenwick", "npc_graham_pinckney", "npc_eleanor_marsh", "npc_alistair_finch"],
            "firing",
            "21-day Crown-Admiralty Springhouse Boundary and Rotating Council Compliance Review tying treaty ratification to lawful daylight protection of the Mill Creek botanical watershed and unified seven-house governance.",
        ),
    }
    out: list[dict[str, Any]] = []
    for tid in active_ids:
        tgts, st, note = defaults[tid]
        if tid in ov:
            st, note = ov[tid]
        out.append({
            "trigger_id": tid,
            "status": st,
            "targets": tgts,
            "interaction_or_collision": note,
        })
    return out


FIVE_START = [
    "trg_vervain_immunity_gate",
    "trg_hearth_threshold_covenant",
    "trg_1864_sanctuary_reciprocity_seal",
    "trg_london_privy_admiralty_archivist",
    "trg_bramwell_vervain_botanical_patent_syndicate",
]

SIX_WITH_AQUIFER = FIVE_START + ["trg_mill_creek_aquifer_patent_injunction"]

SEVEN_WITH_CROWN_BENCH = SIX_WITH_AQUIFER + ["trg_crown_springhouse_treaty_compliance_bench"]


def _build_chunk_15_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 193-196 (Tracks by the Springhouse, The Botanist in the Creek Bed, The First Rotating Council Friction, Four Courses of Lime Stone)."""

    # =========================================================================
    # BEAT 193: Tracks by the Springhouse (Thursday, Jan 7, 2027 | 11:05 PM)
    # =========================================================================
    move_193 = (
        "Twenty minutes after leaving the snow-draped Founders' Archive steps, I walk "
        "unhurriedly up the newly flagged eighty-four-acre north-orchard river trail beside "
        "unshielded Clara under steady January snow with open hands and zero compulsion across "
        "one hundred and twenty-nine straight beats. Spotting Henrik's brass storm lantern "
        "halted low beside our eighteen sixty-four limestone springhouse culvert as Sheriff "
        "Cole Harlan's patrol beams sweep the roadside trailhead, I step cleanly behind Henrik's "
        "scarred shoulder and ask quietly what Shenandoah Bio-Botanicals left behind in our snow."
    )
    beat_193 = {
        "turn_metadata": {
            "beat_id": 193,
            "scene_title": "Tracks by the Springhouse",
            "location_id": "loc_north_orchard_springhouse_trail",
            "in_world_timestamp": "2027-01-07T23:05:00Z",
            "in_world_day_label": "Thursday, Jan 7, 2027 | 11:05 PM",
        },
        "author_simulation": {
            "time_step_duration": "20 minutes",
            "calendar_check": "Advances monotonically +20m from 2027-01-07T22:45:00Z (Beat 192) to 2027-01-07T23:05:00Z; grounded along Halvorsen Manor's newly dedicated 84-acre public river-trail easement.",
            "why_cut_here": "Opens Season 4 Act I twenty minutes after Beat 192 by turning the newly opened 84-acre public easement into immediate live terrain: corporate soil-core boots crossed two feet past Russell Dalton's creek verge straight into Bramwell's springhouse culvert.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian, Clara, Henrik, and Sheriff Harlan want documented proof of boundary trespass along the newly opened springhouse trail before morning thaw erases footprints; Shenandoah Bio-Botanicals' field team already probed dormant red vervain rootstock near the springhouse weir.",
                    "what_if_they_fail": "Shenandoah claims undisturbed agricultural baseline access along Mill Creek without a county trespass citation on record.",
                    "why_now": "Heavy January snow will bury the fresh boot prints and steel auger cap within thirty minutes if Harlan does not photograph and log them onto Channel One tonight.",
                },
                "value_charge_flip": "homecoming_serenity: warm_peace -> sharp_boundary_intrusion",
                "active_opposition_and_clock": "30-day Shenandoah Bio-Botanicals agricultural patent clock (29d 15h remaining) and 45-day London Crown-Admiralty inspection clock (41d 18h remaining).",
                "someone_behaves_badly": "Sheriff Harlan snaps dry irritation at private Roanoke contractors dropping plastic survey flags along Bramwell's brand-new public trail after dark.",
            },
            "core_problem": "Dedicating Halvorsen Manor's outer 84 north-orchard and springhouse acres to open public river access closed Henrik's 1864 rider cleanly, yet opened a lawful daytime corridor right beside Mill Creek's dormant vervain aquifer.",
            "pressure_and_dilemma": "Closing the public trail would breach Season 3's irrevocable Dual-Bench easement and invite London Crown forfeiture, yet leaving it unmonitored lets Shenandoah's field samplers map the springhouse weir.",
            "active_triggers_and_rules_audit": _audit_triggers(
                FIVE_START,
                {
                    "trg_bramwell_vervain_botanical_patent_syndicate": (
                        "firing",
                        "Fresh boot tracks and a dropped steel soil-auger cap stamped SBB-ROANOKE prove Shenandoah Bio-Botanicals' samplers already probed Mill Creek's springhouse verge.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Boot prints crossed two feet over neighboring landowner Russell Dalton's fence line directly onto Halvorsen Manor's newly public 84-acre springhouse easement",
                        "The dropped steel soil-auger cap stamped SBB-ROANOKE smells faintly of bruised dormant red vervain root",
                    ],
                    "falsely_believes": [
                        "That Dr. Marcus Aldridge is relying strictly on county agricultural zoning rather than aggressive subsurface water-table litigation"
                    ],
                    "hides": [
                        "Quiet unease seeing corporate boots test the exact springhouse trail opened three days ago"
                    ],
                    "must_not_know": [
                        "That London's Dr. Alistair Finch is already boarding an early transatlantic flight four weeks ahead of February"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "His scarred left shoulder aches in wet January snow, and fresh lug-sole treads crossed inside the 1864 limestone culvert twenty minutes ahead of Damian and Clara",
                        "Crushed dormant red vervain root clings inside the threaded grooves of the dropped steel auger cap",
                    ],
                    "falsely_believes": [
                        "That Russell Dalton leased his creek bottom out of simple greed rather than steep medical debt"
                    ],
                    "hides": [
                        "Old protective annoyance at watching strangers stand inside the springhouse stone he guarded quietly for a century"
                    ],
                    "must_not_know": [
                        "That a carved 1864 Crown-Admiralty Broad Arrow sits buried beneath ice on the culvert lintel"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "He logged the dropped SBB-ROANOKE soil-auger cap and fresh lug prints onto Channel One at 11:05 PM before snow covers them",
                        "Neighboring orchardist Russell Dalton leased his private lower creek bottom to Shenandoah Bio-Botanicals earlier this week",
                    ],
                    "falsely_believes": [
                        "That Shenandoah is simply an overeager Roanoke pharmaceutical startup chasing rare winter mountain herbs"
                    ],
                    "hides": [
                        "Quiet small-town frustration knowing Russell Dalton has been falling behind on county property taxes since his wife's Roanoke hospital stays"
                    ],
                    "must_not_know": [
                        "Supernatural compulsion-blocking properties of red vervain or Halvorsen biology"
                    ],
                },
            },
            "cause_and_effect": "Beat 192 (Damian and Clara closed Season 3 on Beat 1's snowy steps while Henrik walked home past the open 84-acre springhouse trail) -> Because Henrik spotted fresh trespass tracks and a dropped Shenandoah auger cap inside the culvert -> Sheriff Harlan logs the first official Channel One boundary violation and sets up tomorrow morning's confrontation at Russell Dalton's creek verge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Demand they lock the 84-acre river trail immediately and threaten to chase Roanoke surveyors off with immortal speed.",
                    "original_chosen_reaction": "Keep his hands off the steel cap so Sheriff Harlan photographs clean chain of custody, honoring the permanent public trail even while annoyed.",
                    "new_light_reframe": "Shows Henrik's post-Season-3 growth: guarding open ground through lawful evidence instead of locked walls.",
                    "voice_fingerprint_check": "Dry, measured craftsman precision with quiet mountain familiarity.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "obvious_cliche_reaction": "Promise to arrest Dr. Marcus Aldridge on sight at dawn.",
                    "original_chosen_reaction": "Log the two-foot encroachment strictly by the book while reminding everyone Russell Dalton holds lawful private title on his own side of the creek fence.",
                    "new_light_reframe": "Keeps institutional law realistic and foreshadows Russell Dalton's human dilemma.",
                    "voice_fingerprint_check": "Plainspoken Virginia sheriff procedural cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp protective alertness tempered by 129 consecutive beats of deliberate zero-compulsion discipline.",
                    "whole_life_pressure": "Two overlapping Season 4 clocks pressing straight into Bramwell's winter quiet.",
                    "sensory_perceptions": {
                        "sight": "Fresh lug-sole prints pressed into wet snow two feet past the cedar easement marker beside a matte-steel cap stamped SBB-ROANOKE.",
                        "hearing": "Mill Creek rushing black beneath shelf ice and Sheriff Harlan's radio clicking live.",
                        "touch_and_kinesthetics": "Cold snowflakes melting across his wool cuff as he keeps both palms open in sight.",
                        "smell": "Sharp bruised crimson vervain root rising faintly off wet steel beneath winter pine.",
                        "taste": "Lingering oak bourbon from Beat 192 mixed with icy mist.",
                    },
                    "triggered_memories": ["Finding Ray Dillard's red-vervain tripwire down by the timber line on a freezing November midnight."],
                    "emotions": {
                        "surface_emotion": "Dry, cool scrutiny",
                        "hidden_underlying_emotion": "Wry fascination noting how corporate lawyers use public trails smarter than mercenaries ever used shotguns",
                    },
                    "needs": ["Keep chain of custody spotless and prepare to face Shenandoah in daylight tomorrow"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Archival instinct mapping boundary lines instantly alongside calm trust in Damian's unforced hands.",
                    "whole_life_pressure": "Rotating Seven-House Council's inaugural archival video session scheduled for 1:30 PM tomorrow.",
                    "sensory_perceptions": {
                        "sight": "A bright blue plastic survey ribbon snapping in snow wind right along Russell Dalton's rusted wire fence.",
                        "hearing": "Harlan's camera shutter clicking cleanly in the falling snow.",
                        "touch_and_kinesthetics": "Gloved fingers brushing snow off her coat sleeve while standing clear of the prints.",
                        "smell": "Wet limestone, pine needles, and crushed dormant root.",
                        "taste": "Cold snow air.",
                    },
                    "triggered_memories": ["Watching county clerks record the 84-acre public river-trail deed live on Judge Halstead's screen three days ago."],
                    "emotions": {
                        "surface_emotion": "Crisp forensic poise",
                        "hidden_underlying_emotion": "Sharp awareness that opening the trail invited clever corporate pressure right to their springhouse",
                    },
                    "needs": ["Verify exact parcel boundaries before Dr. Marcus Aldridge puts boots in the creek at dawn"],
                    "intentions": "Pair Harlan's Channel One report with Vault Two's 1864 watershed survey before 9:15 AM tomorrow.",
                    "internal_monologue": "Three days after our public trail opened, a Roanoke biotech crew is already tasting soil two feet inside the springhouse stone. Good thing Henrik never touched that steel cap; let Cole log every inch cleanly before snow fills the tracks.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Mild stiff ache across his Season 1 scarred shoulder mixed with quiet pride that he called the sheriff instead of handling intruders in the dark.",
                    "whole_life_pressure": "Two mortised oak portico posts still waiting for dry morning air.",
                    "sensory_perceptions": {
                        "sight": "Yellow storm-lantern glow illuminating dark iron-rich mud clinging to the auger cap's brass threads.",
                        "hearing": "Snow hissing softly against hot lantern glass.",
                        "touch_and_kinesthetics": "Warm brass bail resting in his gloved right hand while his scarred left shoulder stays sheltered under heavy wool.",
                        "smell": "Bruised dormant red vervain root and wet limestone.",
                        "taste": "Clean frosty air.",
                    },
                    "triggered_memories": ["Standing on the snowy west portico yesterday watching Mrs. Holloway's grandson wave from this exact trail."],
                    "emotions": {
                        "surface_emotion": "Dry, grounded vigilance",
                        "hidden_underlying_emotion": "Stubborn determination not to regret opening the 84 acres just because corporate sharks tested the fence",
                    },
                    "needs": ["Hand Harlan the untouched evidence and hear who owns the adjacent blue survey stakes"],
                    "intentions": "Point out the root residue cleanly and meet Aldridge on the boundary line tomorrow morning.",
                    "internal_monologue": "Crushed winter vervain root inside steel auger threads two feet past our cedar trail post. Ten weeks ago I would have dragged whoever dropped it off the hill by his collar; tonight Cole Harlan bags it on Channel One.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran county fairness refusing to bully a cash-strapped neighbor while clamping down hard on Roanoke corporate trespass.",
                    "whole_life_pressure": "Two rookie deputies splitting overnight winter road shifts in three inches of snow.",
                    "sensory_perceptions": {
                        "sight": "Clean ruler scale laid beside two fresh lug footprints inside the cedar easement post.",
                        "hearing": "Dispatcher confirming his timestamp cleanly through his shoulder mic.",
                        "touch_and_kinesthetics": "Nitrile evidence bag crinkling stiff in twenty-six-degree cold.",
                        "smell": "Cruiser exhaust fading uphill and sharp damp creek mud.",
                        "taste": "Stale diner peppermint.",
                    },
                    "triggered_memories": ["Seeing Russell Dalton quietly ask Clerk Hollis about an installment plan on his autumn tax bill."],
                    "emotions": {
                        "surface_emotion": "Steady, no-nonsense county command",
                        "hidden_underlying_emotion": "Quiet concern for Russell Dalton getting squeezed between Roanoke medical bills and biotech lawyers",
                    },
                    "needs": ["Bag the steel auger cap cleanly and deliver a formal boundary warning to Aldridge at 9:15 AM"],
                    "intentions": "Log the encroachment on Channel One and brief Mayor Odom before sunrise.",
                    "internal_monologue": "Two feet across the cedar easement stake after dark with an unmarked soil cap. Dr. Marcus Aldridge is going to get a polite lesson in Bramwell County property lines at nine-fifteen sharp tomorrow, right beside Russell Dalton's fence.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought investigative drive humming late in her five-paper pressroom.",
                    "whole_life_pressure": "Five regional editors awaiting her morning verification memo on Shenandoah Bio-Botanicals.",
                    "sensory_perceptions": {
                        "sight": "Glowing Delaware LLC registry filings reflecting off her glasses.",
                        "hearing": "Quiet night radiator hum in the Chronicle newsroom.",
                        "touch_and_kinesthetics": "Warm stoneware coffee mug beside her keyboard.",
                        "smell": "Fresh newsprint and burnt dark roast.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Pulling Piedmont Heritage's $40M filings through the night back in November."],
                    "emotions": {
                        "surface_emotion": "Razor journalistic concentration",
                        "hidden_underlying_emotion": "Growing suspicion spotting a familiar Washington patent shell backing Roanoke's new biotech play",
                    },
                    "needs": ["Verify Shenandoah Bio-Botanicals' Series-B corporate partners before Friday's noon press lock"],
                    "intentions": "Cross-check Piedmont Bio-Ventures LP against federal Delaware filings overnight.",
                    "internal_monologue": "Funny how a brand-new Roanoke botanical startup suddenly carries eight million in fresh Washington venture money the exact week Bayshore entered Nassau receivership.",
                    "offscreen_activity": "Isabel pulls Delaware corporate registrations overnight linking Shenandoah Bio-Botanicals to a newly formed Washington venture vehicle and checks Dulles customs manifests.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NORTH-ORCHARD SPRINGHOUSE TRAIL - NIGHT\n\n"
                "Snow falls through yellow storm-lantern light beside the 1864 limestone springhouse. HENRIK holds his lantern low over two lug footprints and a steel auger cap stamped SBB-ROANOKE as SHERIFF COLE HARLAN bags it beside Damian and unshielded CLARA.\n\n"
                "HENRIK\n"
                "Two feet inside our new eighty-four-acre river-trail post, Damian, and fresh enough that snowfall has not filled the heel treads yet. Do not touch the brass threads; there is crushed dormant red vervain root still wet inside the groove. "
                + sc("W", "object", "obj_shenandoah_auger_cap", 25, {"ownership_possession": "npc_deputy_harlan_county_evidence", "spatial_location": "north_orchard_springhouse_trail", "physical_condition": "steel_auger_cap_stamped_sbb_roanoke_with_crushed_vervain_root"}, "Henrik leaves the dropped Shenandoah auger cap untouched for Sheriff Harlan to log cleanly into county evidence")
                + "\n\n"
                "SHERIFF COLE HARLAN\n"
                "Channel One dispatch, eleven-zero-five PM at the north-orchard springhouse culvert. Logging unpermitted after-hours encroachment two feet inside Bramwell's public heritage easement, recovering one dropped steel core cap stamped SBB-ROANOKE. Good discipline leaving it untouched, Henrik.\n\n"
                "CLARA\n"
                "Look six feet downhill past our cedar trail post, Cole. That bright blue plastic survey ribbon is stapled onto Russell Dalton's wire fence right where his lower creek bottom touches both the three hundred twelve waterworks acres and our springhouse outfall. "
                + sc("M", "person_or_agent", "npc_clara", 25, {"location": "north_orchard_springhouse_trail", "knowledge_gained": "shenandoah_probed_springhouse_culvert_from_russell_dalton_creek_verge"}, "Clara links the encroaching auger cap directly to Russell Dalton's leased creek parcel")
                + "\n\n"
                "SHERIFF COLE HARLAN\n"
                "Before anybody paints Russell Dalton as a Richmond villain, remember his wife spent four months in Roanoke oncology this fall. Clerk Hollis told me Russell asked for a tax extension in November. If Shenandoah Bio-Botanicals offered him real cash to lease five muddy acres of lower creek bank, a proud sixty-two-year-old orchardist does not turn that down lightly.\n\n"
                "HENRIK\n"
                "We are not blaming an honest neighbor for paying hospital bills, Cole. Still, whoever walked up out of Dalton's creek bed in the dark knew exactly where wild hill vervain grows thickest beside stone water.\n\n"
                "CLARA\n"
                "And notice the timing, Damian. Three days after Judge Halstead recorded our eighty-four-acre public river trail, corporate boots test the culvert before midnight. We do not shut the public trail; London's Dr. Alistair Finch audits that easement in six weeks, and closing a gate gives him every reason to question our good faith. "
                + sc("N", "rule_or_effect", "trg_bramwell_vervain_botanical_patent_syndicate", 25, {"activation_status": "firing", "intensity_level": "nighttime_springhouse_verge_probe_logged"}, "Shenandoah Bio-Botanicals probes the springhouse verge on the first night after filing its 30-day claim", trigger_id="trg_bramwell_vervain_botanical_patent_syndicate")
                + "\n\n"
                "SHERIFF COLE HARLAN\n"
                "Nine-fifteen sharp tomorrow morning at Russell Dalton's creek gate. Mayor Odom is coming along too, and I am serving Dr. Marcus Aldridge my trespass warning straight into his hand in broad daylight. Get some warm cider upstairs, folks; snow is thickening fast."
            )
        },
        "player_handoff": {
            "active_dilemma": "Shenandoah Bio-Botanicals already probed two feet inside Halvorsen Manor's newly public 84-acre springhouse easement from cash-strapped neighbor Russell Dalton's leased creek bank.",
            "prompt": "How do you approach tomorrow morning's 9:15 AM daylight boundary confrontation with Dr. Marcus Aldridge and Russell Dalton?",
        },
    }

    # =========================================================================
    # BEAT 194: The Botanist in the Creek Bed (Friday, Jan 8, 2027 | 9:15 AM)
    # =========================================================================
    move_194 = (
        "Ten hours and ten minutes later at nine-fifteen crisp Friday morning along the snow-bright "
        "wire fence separating Russell Dalton's lower creek bottom from our three hundred twelve "
        "municipal waterworks acres and eighty-four-acre river trail, I stand calmly beside Clara, "
        "Henrik, Mayor Genevieve Odom, and Sheriff Cole Harlan with empty hands and zero compulsion "
        "across one hundred and thirty straight beats. Catching zero trace of bitter vervain on "
        "either proud sixty-two-year-old Russell Dalton or urbane Roanoke pharma-botanist Dr. Marcus "
        "Aldridge as Aldridge inspects a yellow soil-coring sled, I drop my gaze politely past both "
        "unshielded men and ask Aldridge mildly why a pharmaceutical lab needs midnight samples inside "
        "a public springhouse culvert."
    )
    beat_194 = {
        "turn_metadata": {
            "beat_id": 194,
            "scene_title": "The Botanist in the Creek Bed",
            "location_id": "loc_mill_creek_dalton_verge",
            "in_world_timestamp": "2027-01-08T09:15:00Z",
            "in_world_day_label": "Friday, Jan 8, 2027 | 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 10 minutes",
            "calendar_check": "Advances monotonically +10h 10m from 2027-01-07T23:05:00Z (Beat 193) to 2027-01-08T09:15:00Z; Friday morning daylight along Mill Creek.",
            "why_cut_here": "Introduces Dr. Marcus Aldridge and Russell Dalton face-to-face in broad daylight: Aldridge smoothly deflects the midnight auger cap while Dalton snaps fierce working-class pride over his $95,000 lease and hospital bills, escalating directly to Richmond's agricultural docket.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Sheriff Harlan and Mayor Odom want Aldridge's survey crew off Bramwell's municipal watershed verge; Aldridge wants uninterrupted soil and alkaloid sampling rights backed by Virginia agricultural law; Dalton wants $95,000 in clean lease income to pay Roanoke medical debt without charity or sermons.",
                    "what_if_they_fail": "Aldridge wins state administrative access across the creek boundary and locks wild red vervain alkaloids inside a proprietary corporate patent.",
                    "why_now": "Aldridge's Richmond IP counsel Diane Kellerman files Shenandoah's joint-aquifer sampling brief at noon sharp.",
                },
                "value_charge_flip": "civic_solidarity: assumed_local_unity -> fractured_economic_resentment",
                "active_opposition_and_clock": "Shenandoah Bio-Botanicals' noon Richmond filing and 30-day Virginia agricultural clock; both Aldridge and Dalton are wholly unshielded mortals testing Damian's zero-compulsion restraint.",
                "someone_behaves_badly": "Russell Dalton cuts Mayor Odom and Clara off sharply with raw working-class anger, refusing to let hilltop landowners lecture him about creek mud while his wife fights cancer in Roanoke.",
            },
            "core_problem": "Bramwell Crossing cannot win a daylight conservation fight by shaming a proud, debt-strapped neighbor who lawfully leased his own five acres of creek bottom.",
            "pressure_and_dilemma": "Pressuring Dalton through town politics alienates a lifelong Bramwell resident and plays straight into Aldridge's hands; compelling either unshielded man would shatter 130 consecutive beats of honor and void sanctuary.",
            "active_triggers_and_rules_audit": _audit_triggers(
                FIVE_START,
                {
                    "trg_hearth_threshold_covenant": (
                        "firing",
                        "Both Dr. Marcus Aldridge and Russell Dalton stand unshielded within six feet; Damian keeps zero compulsion intact for 130 straight beats.",
                    ),
                    "trg_bramwell_vervain_botanical_patent_syndicate": (
                        "firing",
                        "Aldridge confirms his Richmond counsel Diane Kellerman is filing a joint-aquifer sampling brief at noon.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_marcus_aldridge": {
                    "knows": [
                        "Bramwell's Mill Creek watershed and Alderbrook Hall's river bottom hold an extraordinarily potent frost-hardy Verbena sanguinea alkaloid profile worth hundreds of millions in clinical neuro-calmative patents",
                        "His surveyor crossed two feet onto the new public trail last night, which he calmly frames as an honest snow-drift error",
                        "His Richmond patent litigator Diane Kellerman files a joint-aquifer sampling brief at noon",
                    ],
                    "falsely_believes": [
                        "That red vervain is purely a rare pharmaceutical neuro-vascular calmative alkaloid, with zero knowledge of vampires or supernatural compulsion"
                    ],
                    "hides": [
                        "Clause 11 buried inside Russell Dalton's $95,000 lease granting Shenandoah an irrevocable 99-year subsurface mineral and water-rights option"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian, Henrik, or red vervain's mind-shielding properties"
                    ],
                },
                "npc_russell_dalton": {
                    "knows": [
                        "He signed a six-month $95,000 botanical sampling lease with Shenandoah Bio-Botanicals to cover his wife Martha-Anne's Roanoke oncology bills and back orchard taxes",
                        "His deed runs cleanly down to the rusted wire fence bordering Mill Creek",
                    ],
                    "falsely_believes": [
                        "That Shenandoah's lease expires cleanly in six months without touching his family orchard's permanent title"
                    ],
                    "hides": [
                        "Bone-deep exhaustion and wounded pride hating that half the town knows his finances"
                    ],
                    "must_not_know": [
                        "Anything supernatural about Halvorsen Manor or that Aldridge slipped a 99-year subsurface option into Clause 11"
                    ],
                },
                "npc_mayor_odom": {
                    "knows": [
                        "Sheriff Harlan logged last night's two-foot encroachment onto Channel One",
                        "Bramwell's 312 municipal waterworks acres and 84 river-trail acres stand permanently protected on county rolls",
                    ],
                    "falsely_believes": [
                        "That pointing out town watershed conservation will immediately persuade Russell Dalton to back out"
                    ],
                    "hides": [
                        "Genuine guilt realizing she misread how badly Russell Dalton's hospital bills hit him"
                    ],
                    "must_not_know": [
                        "Anything supernatural about Damian, Henrik, or vervain"
                    ],
                },
            },
            "cause_and_effect": "Beat 193 (Harlan logged Shenandoah's dropped auger cap beside Dalton's fence) -> Because Harlan serves the trespass warning in front of Dalton and Aldridge smoothly turns the boundary line into a public-patent offensive -> Mayor Odom realizes Bramwell faces a real economic wedge inside its own town while Aldridge's lawyer prepares a noon Richmond filing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcus_aldridge",
                    "obvious_cliche_reaction": "Sneer like a cartoon corporate villain and threaten to bulldoze the town.",
                    "original_chosen_reaction": "Apologize with genuine scientific polish for his junior tech's two-foot snow-drift error, hand Harlan his business card cleanly, and pivot calmly to the therapeutic clinical promise of Appalachian botanical patents.",
                    "new_light_reframe": "Makes Aldridge far more dangerous in daylight: he sounds reasonable, modern, and lawful.",
                    "voice_fingerprint_check": "Urbane, persuasive pharmaceutical-research executive cadence.",
                },
                {
                    "character_id": "npc_russell_dalton",
                    "obvious_cliche_reaction": "Tear up his lease on the spot after one polite civic speech.",
                    "original_chosen_reaction": "Snap raw mountain dignity straight back at Mayor Odom and Clara, defending his right to pay his wife's oncology bills off his own five acres without taking hilltop sermons.",
                    "new_light_reframe": "Grounds Season 4's conflict in real human dignity and economic cost.",
                    "voice_fingerprint_check": "Blunt, weathered Blue Ridge orchardist syntax.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant recognition of how easily four seconds of eye contact would make Aldridge pack his sled, followed by calm, unforced refusal.",
                    "whole_life_pressure": "130 consecutive beats of uncompelled restraint holding steady against an unshielded corporate predator.",
                    "sensory_perceptions": {
                        "sight": "Bright yellow soil-coring sled resting on Russell Dalton's snowy bank beside crisp orange municipal waterworks stakes.",
                        "hearing": "Russell Dalton's rough voice snapping over the rush of icy Mill Creek.",
                        "touch_and_kinesthetics": "Crisp winter sun warming his dark wool sleeves while his hands stay empty.",
                        "smell": "Diesel generator exhaust from Aldridge's pickup, cold snow, and zero vervain on either man.",
                        "taste": "Clean morning frost.",
                    },
                    "triggered_memories": ["Standing across an espresso cup from unshielded Julian Brooks in Goochland and beating Paul Hendricks without using his eyes."],
                    "emotions": {
                        "surface_emotion": "Urbane, dry attentiveness",
                        "hidden_underlying_emotion": "Quiet respect for Russell Dalton's stubborn independence beneath his anger",
                    },
                    "needs": ["Size up Dr. Marcus Aldridge's true legal lever without humiliating Russell Dalton"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcus_aldridge",
                    "entity_type": "human",
                    "unconscious_effects": "Ambition masked as clinical philanthropy, enjoying the feeling of outclassing rural county officials cleanly on paper.",
                    "whole_life_pressure": "Piedmont Bio-Ventures LP's Washington board demanding verified rootstock alkaloid assays inside thirty days.",
                    "sensory_perceptions": {
                        "sight": "Sheriff Harlan's clean county badge and the stately stone facade of Halvorsen Manor rising beyond the white oaks.",
                        "hearing": "Russell Dalton defending his lease loudly without Aldridge lifting a finger.",
                        "touch_and_kinesthetics": "Warm fleece-lined gloves gripping a sleek aluminum tablet.",
                        "smell": "Cold creek ice and fresh peppermint gum.",
                        "taste": "Crisp spearmint.",
                    },
                    "triggered_memories": ["Reading the Bramwell Chronicle's five-paper syndicate story about frost-hardy red vervain thriving beside an 1864 watershed trust."],
                    "emotions": {
                        "surface_emotion": "Polished scientific courtesy",
                        "hidden_underlying_emotion": "Sharp corporate certainty that a small county cannot outspend a Washington patent docket",
                    },
                    "needs": ["Defuse Harlan's trespass citation smoothly and keep Russell Dalton firmly aligned while Kellerman files at noon"],
                    "intentions": "Accept the warning graciously, drop Diane Kellerman's noon filing onto the table, and watch Bramwell scramble.",
                    "internal_monologue": "My tech left a cap two feet across a snowed-over stake, trivial error. Let the sheriff feel thorough while Russell Dalton reminds the mayor why ninety-five thousand dollars beats nostalgia, and by noon Diane puts the aquifer writ straight onto Richmond's calendar.",
                },
                {
                    "character_id": "npc_russell_dalton",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Blue Ridge self-reliance flaring defensive whenever town leaders look like they are judging his solvency.",
                    "whole_life_pressure": "Three stacked Roanoke hospital invoices sitting unpaid on his kitchen table.",
                    "sensory_perceptions": {
                        "sight": "Mayor Odom's tailored wool coat and Halvorsen Manor's newly planted cedar trail posts.",
                        "hearing": "Cold wind rattling dry oak leaves along his fence line.",
                        "touch_and_kinesthetics": "Stiff arthritic knuckles curled tight inside worn leather work gloves.",
                        "smell": "Woodsmoke from his own chimney and wet creek mud.",
                        "taste": "Bitter morning coffee.",
                    },
                    "triggered_memories": ["Signing Shenandoah's thick lease folder at his kitchen table Tuesday night while his wife slept upstairs after chemo."],
                    "emotions": {
                        "surface_emotion": "Bristling working-class anger",
                        "hidden_underlying_emotion": "Quiet fear that if Shenandoah walks away, he loses forty years of orchard ground to medical debt",
                    },
                    "needs": ["Protect his dignity and keep his $95,000 lease check intact"],
                    "intentions": "Tell Mayor Odom and Halvorsen Manor to stay on their side of the wire fence.",
                    "internal_monologue": "Easy to preach about historic creek mud when you have seven hundred thousand dollars to donate to county trusts. My wife needs Roanoke oncology paid this month, and Dr. Aldridge put ninety-five thousand clean dollars on my table without asking me to beg.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Immediate empathy clocking Russell Dalton's real human pain rather than arguing with his pride.",
                    "whole_life_pressure": "Coordinating the Rotating Seven-House Council video meeting at 1:30 PM while Aldridge's counsel files in Richmond at noon.",
                    "sensory_perceptions": {
                        "sight": "Aldridge's practiced ease contrasting sharply with the deep fatigue under Russell Dalton's eyes.",
                        "hearing": "Aldridge mentioning his Richmond IP litigator Diane Kellerman smoothly.",
                        "touch_and_kinesthetics": "Cold air stinging her bare cheeks beside Damian's steady sleeve.",
                        "smell": "Snow, creek water, and diesel idle.",
                        "taste": "Crisp mountain air.",
                    },
                    "triggered_memories": ["Facing Mayor Odom's exhausted panic over Bramwell Elementary payroll back in Season 1 Beat 48."],
                    "emotions": {
                        "surface_emotion": "Calm, respectful steadiness",
                        "hidden_underlying_emotion": "Quiet anger at Aldridge using a neighbor's hospital bills as a human shield",
                    },
                    "needs": ["De-escalate with Dalton respectfully and find out what fine print sits inside his lease"],
                    "intentions": "Step back cleanly from Dalton's fence, signal Mayor Odom to hold fire, and prepare for today's Seven-House call.",
                    "internal_monologue": "Never fight a proud man in front of the corporation writing his check. Let Russell keep his dignity right now, pull Isabel's corporate filings, and find out what Dr. Marcus Aldridge hid inside that ninety-five-thousand-dollar lease.",
                },
                {
                    "character_id": "npc_mayor_odom",
                    "entity_type": "human",
                    "unconscious_effects": "Civic protectiveness briefly colliding with awkward guilt over missing Russell Dalton's quiet struggle.",
                    "whole_life_pressure": "Bramwell Town Council waterworks engineering budget due Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Russell Dalton glaring straight over the rusted barbwire fence.",
                        "hearing": "Aldridge smoothly naming Virginia agricultural statutes.",
                        "touch_and_kinesthetics": "Cold boot soles sinking an inch into crusted creek snow.",
                        "smell": "Frost and wet alder bark.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing on her porch throwing Arthur Penn off her steps in November."],
                    "emotions": {
                        "surface_emotion": "Chastened civic grit",
                        "hidden_underlying_emotion": "Quiet resolve to find Russell Dalton an honest municipal alternative before Aldridge swallows his farm",
                    },
                    "needs": ["Back Harlan's boundary warning without turning Russell Dalton into a town outcast"],
                    "intentions": "Hold Bramwell's 312 waterworks acres untouchable and ask Clara to check conservation-trust stewardship options.",
                    "internal_monologue": "Russell is right, I came out here swinging before asking how Martha-Anne is holding up in Roanoke. Still, Marcus Aldridge does not get one drop of our municipal watershed.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Goochland independence overseeing her own masonry crew in winter air.",
                    "whole_life_pressure": "Fifth lime-and-stone course of Alderbrook's burnt east glasshouse curing ahead of weekend freeze.",
                    "sensory_perceptions": {
                        "sight": "Four crisp courses of pale limestone rising plumb along Alderbrook's east footings.",
                        "hearing": "Trowels scraping mortar cleanly beside the James River.",
                        "touch_and_kinesthetics": "Lime dust coating her canvas work gloves.",
                        "smell": "Wet hydraulic lime and cold river clay.",
                        "taste": "Strong hot black tea.",
                    },
                    "triggered_memories": ["Telling Henrik on Beat 114 she would rebuild Alderbrook's burnt glasshouse with her own hands and zero charity."],
                    "emotions": {
                        "surface_emotion": "Proud, focused craft",
                        "hidden_underlying_emotion": "Sharp readiness expecting Aldridge's lawyers to knock on Goochland's iron gate before Sunday",
                    },
                    "needs": ["Finish inspecting her fourth stone course and draft her botanical prior-art brief"],
                    "intentions": "Stay at Alderbrook Hall preparing scientific taxonomy records against Shenandoah's patent claim.",
                    "internal_monologue": "Four clean lime courses up on my own five-year budget. Let Marcus Aldridge drive east whenever he likes; he will find real botanical science waiting behind my gate.",
                    "offscreen_activity": "Vivienne inspects four freshly laid lime-and-stone courses on Alderbrook Hall's east conservatory walls and assembles fifteen years of Cambridge cold-frame cultivar logs.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. MILL CREEK DALTON VERGE - MORNING\n\n"
                "Morning sun glints off orange municipal stakes beside a rusted wire fence. DR. MARCUS ALDRIDGE, forty-eight, steps smoothly from a yellow soil-coring sled as SHERIFF COLE HARLAN holds out the bagged steel cap opposite Damian, unshielded CLARA, HENRIK, MAYOR ODOM, and RUSSELL DALTON, sixty-two.\n\n"
                "MARCUS ALDRIDGE\n"
                "My sincere apologies, Sheriff Harlan, and to you, Mr. Halvorsen. My field technician misread a snow-drifted cedar stake by twenty-four inches last evening. I have already pulled him off site. Shenandoah Bio-Botanicals respects every municipal marker on your three hundred twelve waterworks acres and your new eighty-four-acre river trail. "
                + sc("W", "person_or_agent", "npc_marcus_aldridge", 25, {"location": "mill_creek_dalton_verge", "age": 48, "role": "founder_shenandoah_bio_botanicals", "vervain_protected": False, "emotional": "polished_scientific_courtesy"}, "Dr. Marcus Aldridge appears face-to-face on Dalton's creek verge without vervain protection and smoothly deflects Harlan's trespass citation")
                + "\n\n"
                "SHERIFF COLE HARLAN\n"
                "Appreciated, Doctor, yet this warning stays logged on Channel One. One more boot across that public trail without county clearance ends in a trespass arrest, snow drift or not.\n\n"
                "MAYOR ODOM\n"
                "Russell, honestly, we all grew up drinking off this watershed. Why on earth did you sign a Roanoke patent company onto Mill Creek without even calling Town Hall first?\n\n"
                "RUSSELL DALTON steps sharp to his wire fence, weathered face flushing hard.\n\n"
                "RUSSELL DALTON\n"
                "Spare me the hilltop lecture, Genevieve! My wife spent four months in Roanoke oncology while half this council held ribbon cuttings on seven-hundred-thousand-dollar trusts! Dr. Aldridge paid ninety-five thousand clean dollars for a six-month soil lease on five muddy acres I hold free and clear. I am not begging Halvorsen Manor or Town Hall to save my orchard! "
                + sc("M", "person_or_agent", "npc_russell_dalton", 25, {"location": "mill_creek_dalton_verge", "age": 62, "role": "neighboring_mill_creek_orchardist", "vervain_protected": False, "emotional": "bristling_working_class_dignity", "knowledge_gained": "town_officials_challenging_shenandoah_lease"}, "Russell Dalton fiercely defends his $95,000 six-month botanical lease to pay his wife's Roanoke hospital bills")
                + "\n\n"
                "CLARA\n"
                "He is right, Genevieve. Nobody here has any business lecturing Russell on how he pays his hospital bills. Good morning, Russell; please give Martha-Anne our very best.\n\n"
                "MARCUS ALDRIDGE\n"
                "Admirable grace, Miss Reid. And since everyone values clean law in Bramwell Crossing, allow me full candor too: our preliminary frost-hardy red vervain assay shows a remarkable neuro-vascular calmative alkaloid. At noon sharp, my Richmond patent counsel Diane Kellerman files a formal Virginia Department of Agriculture joint-aquifer sampling brief. Pure science, strict statute, and zero broken fences. Good day, folks. "
                + sc("N", "rule_or_effect", "trg_bramwell_vervain_botanical_patent_syndicate", 25, {"activation_status": "firing", "intensity_level": "noon_richmond_aquifer_filing_announced"}, "Aldridge announces Diane Kellerman's noon Virginia Department of Agriculture joint-aquifer filing", trigger_id="trg_bramwell_vervain_botanical_patent_syndicate")
                + "\n\n"
                "Aldridge strolls easily back toward his pickup while Dalton turns grimly up his snowy lane. HENRIK lowers his voice beside Clara and Damian.\n\n"
                "HENRIK\n"
                "Not one hint of bitter leaf on either man, Damian, and you kept your eyes straight on the snow. Now find out what Diane Kellerman is filing at noon before our one-thirty coastal council call turns ugly."
            )
        },
        "player_handoff": {
            "active_dilemma": "Unshielded Dr. Marcus Aldridge smoothly deflected Harlan's warning behind Russell Dalton's genuine medical debt and announced a noon Virginia agricultural filing.",
            "prompt": "How do you prepare for Clara's 1:30 PM inaugural Rotating Seven-House Coastal Council meeting while Diane Kellerman files in Richmond?",
        },
    }

    # =========================================================================
    # BEAT 195: The First Rotating Council Friction (Friday, Jan 8, 2027 | 1:30 PM)
    # =========================================================================
    move_195 = (
        "Four hours and fifteen minutes later at one-thirty Friday afternoon inside Founders' Archive "
        "Reading Room with Vault One and Vault Two locked cleanly behind Clerk Walter Hollis's rail, "
        "I stand motionless beside Henrik and Investigator Martin Galloway with open hands and zero "
        "compulsion across one hundred and thirty-one straight beats. Listening calmly as unshielded "
        "Clara opens her first Rotating Seven-House Coastal Council video session with inaugural "
        "chair Margaret Fenwick, Charleston's Graham Pinckney, Baltimore's Eleanor Marsh, St. Michaels's "
        "Owen Gallagher, and Savannah's Lydia Brennan, I hold quiet ground as coastal tempers flare "
        "right before Isabel Morales strides through the glass vestibule clutching a fresh Dulles wire."
    )
    beat_195 = {
        "turn_metadata": {
            "beat_id": 195,
            "scene_title": "The First Rotating Council Friction",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-01-08T13:30:00Z",
            "in_world_day_label": "Friday, Jan 8, 2027 | 1:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h 15m from 2027-01-08T09:15:00Z (Beat 194) to 2027-01-08T13:30:00Z; Friday afternoon inside Founders' Archive Reading Room.",
            "why_cut_here": "Delivers real post-reform governance friction inside the Rotating Seven-House Council (no instant unanimity!) and drops the first major Season 4 Act I twist via Isabel's unbought 5-paper bureau: London's Dr. Alistair Finch cleared Dulles customs four weeks ahead of schedule.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Owen Gallagher want joint Seven-House Council prior-art funding to block Shenandoah Bio-Botanicals' vervain patent; Graham Pinckney refuses to spend Charleston's dues on a Virginia creek-bed fight while Eleanor Marsh bristles under Margaret Fenwick's inaugural gavel.",
                    "what_if_they_fail": "Bramwell faces a Washington patent syndicate alone while looking fractured right before London's Crown Archivist arrives.",
                    "why_now": "Isabel breaks news that Senior Crown Archivist Dr. Alistair Finch already cleared Dulles customs and booked the Blue Ridge Inn for Monday morning.",
                },
                "value_charge_flip": "seven_house_unity: newly_ratified_7_0 -> testy_coastal_gridlock",
                "active_opposition_and_clock": "Rotating Council gridlock colliding head-on with Dr. Alistair Finch's four-week-early arrival in Virginia (Monday morning!) and Aldridge's 30-day biotech clock.",
                "someone_behaves_badly": "Graham Pinckney flatly refuses to commit a dollar of Charleston dues to Bramwell's creek-bed dispute, and Eleanor Marsh fires a barbed remark at Margaret Fenwick's slow committee process.",
            },
            "core_problem": "Replacing Baltimore's 162-year unilateral chairmanship with an equal rotating seven-house council cured authoritarian blind spots, yet introduced real democratic slowness and regional turf wars when crises move fast.",
            "pressure_and_dilemma": "If Bramwell begs Baltimore to bypass Fenwick's chair, they ruin the Season 3 reform; if they wait for slow seven-house consensus, Aldridge and Finch arrive before the council even agrees on a budget.",
            "active_triggers_and_rules_audit": _audit_triggers(
                FIVE_START,
                {
                    "trg_london_privy_admiralty_archivist": (
                        "firing",
                        "Isabel's five-paper wire reveals Dr. Alistair Finch cleared Dulles customs four weeks ahead of late February and booked the Blue Ridge Inn for Monday.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_margaret_fenwick": {
                    "knows": [
                        "As inaugural 6-month rotating chair, she must enforce equal dues and prevent Baltimore from backseat-driving while keeping Charleston from walking out",
                        "Shenandoah Bio-Botanicals filed an agricultural sampling claim abutting Bramwell's watershed",
                    ],
                    "falsely_believes": [
                        "That the council has forty full days before London's Dr. Alistair Finch arrives in Virginia"
                    ],
                    "hides": [
                        "Sharp irritation at Eleanor Marsh's condescending comment about Baltimore speed"
                    ],
                    "must_not_know": [
                        "That Finch is already on American soil until Isabel announces it"
                    ],
                },
                "npc_graham_pinckney": {
                    "knows": [
                        "Charleston just finished paying steep local chancery fees expelling Victor Delacroix and reclaiming Wharf 14",
                        "He has zero patience for funding Virginia agricultural patent disputes before Charleston's own ledgers settle",
                    ],
                    "falsely_believes": [
                        "That Shenandoah Bio-Botanicals is purely a local Virginia biotech nuisance unconnected to Charleston or Nassau"
                    ],
                    "hides": [
                        "Residual distrust of northern central committees telling Charleston where to wire money"
                    ],
                    "must_not_know": [
                        "That Bayshore's distressed maritime investors are secretly financing Shenandoah's parent venture fund"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Her five-paper Atlantic bureau confirmed British diplomat-archivist Dr. Alistair Finch and surveyor Philippa Grant cleared Dulles customs at 10:15 AM and reserved two suites at the Blue Ridge Inn starting Monday morning",
                        "Martin Galloway's newly quiet Blue Ridge office is tracing who inside Richmond's agricultural board tipped Aldridge off",
                    ],
                    "falsely_believes": [
                        "That Finch's early arrival is strictly a formal transatlantic historic-easement inspection accelerated by press attention"
                    ],
                    "hides": [
                        "Dry amusement watching powerful coastal politicians snap at each other on speakerphone"
                    ],
                    "must_not_know": [
                        "Supernatural vervain immunity mechanics or vampire biology"
                    ],
                },
            },
            "cause_and_effect": "Beat 194 (Aldridge announced Diane Kellerman's noon agricultural filing along Dalton's creek verge) -> Because Clara requests emergency seven-house botanical prior-art backing -> Pinckney balks, Marsh clashes with Fenwick over rotating-council speed, and Isabel explodes their comfortable six-week calendar by announcing Dr. Alistair Finch already landed at Dulles.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Cheerfully wire Charleston money immediately out of gratitude for Season 3.",
                    "original_chosen_reaction": "Refuse flatly to write a blank check for Virginia creek mud while Charleston's own Wharf 14 legal bills are still wet, demanding hard cross-harbor proof first.",
                    "new_light_reframe": "Preserves genuine post-reform political friction inside the Rotating Seven-House Council.",
                    "voice_fingerprint_check": "Tart, territorial Charleston Battery trustee cadence.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Serenely accept her reduced role without a flicker of ego.",
                    "original_chosen_reaction": "Drop one razor-dry jab noting Baltimore would have docketed a protective brief before lunch while Fenwick's committee is still debating dues, immediately drawing Fenwick's fire.",
                    "new_light_reframe": "Honors realistic institutional human ego after surrendering 162 years of chairmanship.",
                    "voice_fingerprint_check": "Cool, razor-clipped Baltimore registrar irony.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Dry amusement watching democracy prove messier than autocracy yet infinitely sturdier when it holds.",
                    "whole_life_pressure": "Two Season 4 clocks suddenly compressing simultaneously.",
                    "sensory_perceptions": {
                        "sight": "Five coastal faces arrayed across Clara's conference screen while Isabel strides cleanly past Walter Hollis's brass rail.",
                        "hearing": "Pinckney's crisp Lowcountry drawl clashing sharply against Marsh's Baltimore clip.",
                        "touch_and_kinesthetics": "Cool oak table edge under his relaxed fingertips.",
                        "smell": "Old cedar bindings, Martin Galloway's thermos coffee, and fresh newsprint off Isabel's coat.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Watching Margaret Fenwick and Graham Pinckney strip Eleanor Marsh's staffing footnote three days ago in Nassau."],
                    "emotions": {
                        "surface_emotion": "Quiet, watchful poise",
                        "hidden_underlying_emotion": "Wry appreciation that nobody in this alliance behaves like a rubber stamp",
                    },
                    "needs": ["Keep Clara's council standing steady and absorb Finch's four-week-early arrival"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Calm archival rigor keeping the video room anchored even as senior trustees bicker.",
                    "whole_life_pressure": "Managing Vault One, Aldridge's noon filing, and now Finch arriving Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Isabel tapping a crisp Dulles customs print right onto the oak blotter.",
                        "hearing": "Owen Gallagher defending Bramwell's watershed precedent firmly over static.",
                        "touch_and_kinesthetics": "Warm fountain pen balanced evenly between her ungloved fingers.",
                        "smell": "Beeswax floor polish and winter wool.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Eleanor Marsh showing up fourteen days early in Season 2 and Celeste Bain showing up sixteen days early in Season 3."],
                    "emotions": {
                        "surface_emotion": "Crisp, unflappable command",
                        "hidden_underlying_emotion": "Sharp wryness noting that not a single visitor in Bramwell Crossing ever arrives on the printed date",
                    },
                    "needs": ["Get Margaret Fenwick on the road to Bramwell before Monday and drive east to back Vivienne tomorrow"],
                    "intentions": "De-escalate Pinckney cleanly without begging and coordinate tomorrow morning's Alderbrook visit with Julian Brooks.",
                    "internal_monologue": "Four weeks early. Of course London's Crown Archivist cleared Dulles this morning while Graham and Eleanor are still testing the rotating gavel. Fine; Margaret drives down Sunday, and tomorrow morning we stand beside Vivienne in Goochland.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded Blue Ridge exile pride, genuinely pleased his radiator finally stopped rattling.",
                    "whole_life_pressure": "Tracking down which Richmond agricultural clerk leaked Bramwell's soil coordinates before dawn.",
                    "sensory_perceptions": {
                        "sight": "Clerk Walter Hollis quietly double-checking Vault Two's herbarium accession slip.",
                        "hearing": "Isabel dropping the Dulles arrival timestamp onto the table.",
                        "touch_and_kinesthetics": "Warm steel thermos tucked calmly beneath his elbow.",
                        "smell": "Black coffee and damp wool.",
                        "taste": "Strong dark roast.",
                    },
                    "triggered_memories": ["Tightening his $14 brass bleed valve Tuesday night and enjoying dead silence in his rural exile office."],
                    "emotions": {
                        "surface_emotion": "Gruff, steady practicality",
                        "hidden_underlying_emotion": "Dry amusement hearing coastal aristocrats argue over committee bills",
                    },
                    "needs": ["Pull the exact noon Richmond docket text from Diane Kellerman and trace the state-board leak"],
                    "intentions": "Check Clerk Hollis's afternoon fax tray and keep Virginia law spotless ahead of Finch.",
                    "internal_monologue": "My radiator finally quits knocking after two months, and London flies in four weeks early while a Roanoke pharma outfit hits our creek bed. Never a dull winter up on this mountain.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce journalistic independence refusing to treat coastal custodians as anything other than public figures.",
                    "whole_life_pressure": "Five Atlantic editors expecting her weekend story on Shenandoah Bio-Botanicals' corporate donors.",
                    "sensory_perceptions": {
                        "sight": "Margaret Fenwick's face tightening visibly on the conference monitor at the mention of Dulles.",
                        "hearing": "Clerk Hollis's wall clock ticking cleanly toward two.",
                        "touch_and_kinesthetics": "Crisp cold paper edges pinched between her fingers.",
                        "smell": "Pressroom toner and snowmelt.",
                        "taste": "Cold seltzer.",
                    },
                    "triggered_memories": ["Telling Eleanor Marsh in Nassau that her five-paper bureau covers the Rotating Council just as relentlessly as Hugh Albury."],
                    "emotions": {
                        "surface_emotion": "Sharp, unbought briskness",
                        "hidden_underlying_emotion": "Pure reporter's thrill landing a Dulles scoop ahead of all seven coastal offices",
                    },
                    "needs": ["Get Margaret Fenwick's on-the-record reaction to Finch's early arrival and keep digging into Shenandoah's backers"],
                    "intentions": "Drop the Dulles confirmation cleanly, decline any closed-door embargo, and chase Shenandoah's Washington LP.",
                    "internal_monologue": "Seven historic maritime houses and not one of them knew Senior Crown Archivist Dr. Alistair Finch already cleared Dulles at ten-fifteen. Let Senator Fenwick earn that inaugural gavel.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp Whitehall diplomatic discipline grounded in hereditary vervain habit and unsentimental treaty rigor.",
                    "whole_life_pressure": "An anonymous Washington treaty complaint that landed on London's desk Friday morning demanding immediate verification.",
                    "sensory_perceptions": {
                        "sight": "Northern Virginia winter highway frost sliding past a hired sedan window beside Philippa Grant's rolled 1864 ordnance survey tube.",
                        "hearing": "Philippa reading the Nassau Dual-Bench transcript and Celeste Bain's 12-month probation order aloud.",
                        "touch_and_kinesthetics": "Warm wool gloves resting neatly over a royal-waxed London leather pouch.",
                        "smell": "Dry chamomile-vervain infusion from his silver flask and leather upholstery.",
                        "taste": "Crisp bitter vervain.",
                    },
                    "triggered_memories": ["Reviewing Nigel Pemberton's Heathrow debrief noting Halvorsen Manor paid 84 permanent acres rather than trading Charleston."],
                    "emotions": {
                        "surface_emotion": "Dry Oxford composure",
                        "hidden_underlying_emotion": "Sharp intellectual curiosity about the Virginia house that survived three winter storms without forcing one human mind",
                    },
                    "needs": ["Review the anonymous treaty complaint privately over the weekend before confronting Bramwell's rotating council Monday morning"],
                    "intentions": "Settle into northern Virginia archives Saturday, then arrive at the Blue Ridge Inn Monday at 8:40 AM sharp.",
                    "internal_monologue": "An anonymous Washington brief claims Bramwell's newly decentralized council cannot shield its own botanical watershed from commercial patenting. Best inspect Halvorsen Manor's springhouse trail with my own eyes before Whitehall drafts a word.",
                    "offscreen_activity": "Dr. Alistair Finch and surveyor Philippa Grant clear Dulles customs four weeks ahead of schedule with the Nassau court bundle and an original 1864 Crown-Admiralty survey of Mill Creek.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "Five coastal custodians crowd the oak conference monitor opposite unshielded CLARA, HENRIK, Damian, INVESTIGATOR GALLOWAY, and CLERK WALTER HOLLIS. GRAHAM PINCKNEY taps his Charleston blotter sharply over speaker.\n\n"
                "GRAHAM PINCKNEY (V.O.)\n"
                "Slow down, Margaret, and spare me Virginia urgency. Charleston just finished paying steep chancery bills expelling Victor Delacroix and unlocking Wharf Fourteen. We ratified equal dues seventy-two hours ago, not a blank coastal checkbook for a Roanoke pharmaceutical startup poking a creek fence. Bring me proof Shenandoah touches South Carolina before asking my trustees for a dime. "
                + sc("M", "group_or_faction", "grp_rotating_seven_house_council", 25, {"cohesion": "inaugural_7_0_reform -> real_coastal_budget_friction", "alert_level": "elevated_virginia_biotech_dispute"}, "Graham Pinckney refuses to spend Charleston dues on Bramwell's creek-bed dispute without direct cross-harbor proof")
                + "\n\n"
                "ELEANOR MARSH (V.O.)\n"
                "Charming demonstration of committee speed, Margaret. Under Baltimore's old gavel, a unified seven-house botanical brief would already sit on Richmond's agricultural docket before noon.\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Hold your tongue, Eleanor. Under Baltimore's old gavel, St. Michaels bled quietly for eight years while nobody read their bond sheets. Equal governance means Graham gets his say without a lecture.\n\n"
                "OWEN GALLAGHER (V.O.)\n"
                "Actually, Graham, hear me out from St. Michaels before you close your wallet. If a private biotech syndicate patents wild frost-hardy vervain off one treaty watershed, every coastal town's natural defense turns into corporate intellectual property by autumn. Clara is right to flag this early.\n\n"
                "The glass vestibule door swings open. ISABEL strides straight to the oak table, dropping a crisp Dulles customs wire squarely beneath the webcam lens.\n\n"
                "ISABEL\n"
                "Hate to interrupt your inaugural committee squabble, Senator Fenwick, yet my five-paper Atlantic bureau just verified something none of your seven coastal offices caught. London's Senior Crown Archivist Dr. Alistair Finch and surveyor Philippa Grant cleared Dulles customs at ten-fifteen this morning, four weeks ahead of February, and booked two rooms at Bramwell's Blue Ridge Inn starting Monday morning. "
                + sc("N", "rule_or_effect", "trg_london_privy_admiralty_archivist", 25, {"activation_status": "firing", "intensity_level": "dr_alistair_finch_arrived_four_weeks_early_via_dulles"}, "Dr. Alistair Finch clears Dulles four weeks early, booking Bramwell's Blue Ridge Inn for Monday", trigger_id="trg_london_privy_admiralty_archivist")
                + "\n\n"
                "Silence drops hard across the speakerphone. MARGARET FENWICK exhales once, steel clicking immediately back into command.\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Four weeks early means somebody wired Whitehall a complaint before our ink even dried. I drive down from Annapolis Sunday night, Clara. And Julian Brooks leaves Baltimore at dawn to meet you and Vivienne at Alderbrook Hall tomorrow morning before Dr. Aldridge's lawyers touch Goochland's soil.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "My radiator finally shut up for fourteen bucks, and London flies in a month early. Good luck keeping that committee polite by Monday, Miss Reid."
            )
        },
        "player_handoff": {
            "active_dilemma": "Real friction broke out inside the Rotating Seven-House Council just as Isabel revealed London's Dr. Alistair Finch already landed at Dulles four weeks early for Monday morning.",
            "prompt": "How do you back Vivienne Hargrave at Alderbrook Hall tomorrow morning while Diane Kellerman presses Shenandoah's soil claim?",
        },
    }

    # =========================================================================
    # BEAT 196: Four Courses of Lime Stone (Saturday, Jan 9, 2027 | 10:20 AM)
    # =========================================================================
    move_196 = (
        "Twenty hours and fifty minutes later at ten-twenty bright Saturday morning east along the "
        "James River at Alderbrook Hall, I step calmly out of our sedan beside unshielded Clara and "
        "Chief Conservation Chemist Julian Brooks with empty hands and zero compulsion across one "
        "hundred and thirty-two straight beats. Pausing respectfully three paces behind Dr. Vivienne "
        "Hargrave as she checks plumb along four freshly laid lime-and-stone courses rising strictly "
        "on her own five-year budget over her burnt east glasshouse ruins, I keep my eyes clear of "
        "unshielded state hydrologist Raymond Cho and Richmond patent litigator Diane Kellerman as "
        "they approach Vivienne's wrought-iron gate beside Dr. Marcus Aldridge."
    )
    beat_196 = {
        "turn_metadata": {
            "beat_id": 196,
            "scene_title": "Four Courses of Lime Stone",
            "location_id": "loc_alderbrook_hall_conservatory_ruins",
            "in_world_timestamp": "2027-01-09T10:20:00Z",
            "in_world_day_label": "Saturday, Jan 9, 2027 | 10:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 50 minutes",
            "calendar_check": "Advances monotonically +20h 50m from 2027-01-08T13:30:00Z (Beat 195) to 2027-01-09T10:20:00Z; Saturday morning at Alderbrook Hall in Goochland County.",
            "why_cut_here": "Reaffirms Vivienne Hargrave's fierce self-funded independence (four lime-and-stone courses up on her own budget!), introduces honest state hydrologist Raymond Cho and ruthless IP litigator Diane Kellerman, and reveals Kellerman's devastating pivot straight at Clara's Vault Two dormant seed vial.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne wants to block Shenandoah's Goochland soil-core petition on pure botanical taxonomy without accepting Halvorsen rescue; Diane Kellerman wants Virginia agricultural access to Alderbrook's cold-hardy cultivar genome and Clara's Vault Two herbarium seed vial.",
                    "what_if_they_fail": "Shenandoah forces compulsory state inspection of both Alderbrook's beds and Vault Two's dormant Verbena sanguinea hyemalis vial.",
                    "why_now": "Diane Kellerman already obtained an expedited preliminary sampling docket for Bramwell's courthouse counter at 4:40 PM today.",
                },
                "value_charge_flip": "scientific_defense: confident_prior_art -> vault_two_seed_vial_targeted",
                "active_opposition_and_clock": "Diane Kellerman and Dr. Marcus Aldridge weaponizing public Season 2 court records (Vault Two's Beat 123 herbarium accession!) alongside honest state hydrologist Raymond Cho.",
                "someone_behaves_badly": "Vivienne snaps crisp Tidewater steel at Damian before he even takes a step toward her iron gate, reminding him this masonry is hers alone.",
            },
            "core_problem": "The very public transparency that saved Bramwell Crossing in Season 2, logging Vivienne's dormant Verbena sanguinea hyemalis seed vial cleanly into Vault Two's public herbarium in Beat 123, just handed a corporate patent litigator a lawful statutory target.",
            "pressure_and_dilemma": "Destroying or hiding Vault Two's logged seed vial would constitute criminal spoliation and mirror Hugh Albury's perjury; leaving it exposed lets Kellerman demand genome sequencing under Virginia Public Agricultural Access rules.",
            "active_triggers_and_rules_audit": _audit_triggers(
                FIVE_START,
                {
                    "trg_hearth_threshold_covenant": (
                        "firing",
                        "Three unshielded mortals (Aldridge, Kellerman, honest hydrologist Raymond Cho) stand within ten feet outside Bramwell County; Damian maintains 132 consecutive zero-compulsion beats.",
                    ),
                    "trg_bramwell_vervain_botanical_patent_syndicate": (
                        "firing",
                        "Kellerman connects Alderbrook's cold-hardy cultivar directly to Bramwell's public Vault Two Beat 123 dormant seed accession.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Four lime-and-stone courses of her burnt east glasshouse rose this week strictly on her own five-year restructured budget",
                        "Verbena sanguinea hyemalis is her fifteen-year Cambridge-and-Goochland bred heritage cultivar, NOT a wild discoverable mineral crop",
                        "Diane Kellerman just cited Vault Two's public Beat 123 dormant seed accession aloud",
                    ],
                    "falsely_believes": [
                        "That proving Cambridge cultivar prior art alone will stop Kellerman from reaching Vault Two"
                    ],
                    "hides": [
                        "Fierce quiet pride running her thumb across plumb mortar paid for without one Halvorsen dollar"
                    ],
                    "must_not_know": [
                        "That Shenandoah's Washington backers are tied to Bayshore Maritime's distressed investors"
                    ],
                },
                "npc_diane_kellerman": {
                    "knows": [
                        "Public Bramwell County court records from December 2026 document a $450,000 Botanical and Archival Conservation Endowment plus a sealed Vault Two herbarium vial of dormant Verbena sanguinea hyemalis seed",
                        "Under Virginia Public Agricultural Access statutes, an expedited subsurface hydro-botanical writ can compel split-core testing and public herbarium inspection",
                    ],
                    "falsely_believes": [
                        "That Bramwell's archivist and Alderbrook's botanist are simply hoarding a lucrative unlicensed pharmaceutical compound"
                    ],
                    "hides": [
                        "Quiet professional delight catching Vivienne and Clara genuinely off-guard with Vault Two's public accession code"
                    ],
                    "must_not_know": [
                        "Anything supernatural about vervain or Halvorsen Manor"
                    ],
                },
                "npc_raymond_cho": {
                    "knows": [
                        "He is an honest Virginia Department of Agriculture soil hydrologist tasked solely with verifying whether Mill Creek and James River samples represent wild native flora or private heritage cultivars",
                        "Dr. Hargrave's Cambridge cold-frame breeding notebooks look scientifically rigorous",
                    ],
                    "falsely_believes": [
                        "That this is a standard high-stakes agricultural IP dispute between a private botanist and a Roanoke pharmaceutical firm"
                    ],
                    "hides": [
                        "Mild professional skepticism toward Aldridge's unusually fast Richmond scheduling"
                    ],
                    "must_not_know": [
                        "Anything supernatural about vervain, Damian, or coastal treaties"
                    ],
                },
            },
            "cause_and_effect": "Beat 195 (Fenwick dispatched Julian Brooks to Alderbrook ahead of Finch's Monday arrival) -> Because Vivienne refutes Aldridge's wild-crop taxonomy cleanly before honest state hydrologist Raymond Cho -> Diane Kellerman pivots coldly to Bramwell's own public Beat 123 Vault Two herbarium log, setting up today's 4:40 PM subsurface writ service.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_kellerman",
                    "obvious_cliche_reaction": "Threaten Vivienne with corrupt state officials.",
                    "original_chosen_reaction": "Compliment Vivienne's masonry calmly, acknowledge Cho's scientific neutrality, and surgically cite Bramwell's own public December 7 Vault Two accession number against them.",
                    "new_light_reframe": "Turns Clara's beloved Season 2 victory (Beat 123's dormant seed vial!) into a razor-sharp Season 4 legal weapon.",
                    "voice_fingerprint_check": "Crisp, unsentimental Richmond patent-litigator precision.",
                },
                {
                    "character_id": "npc_raymond_cho",
                    "obvious_cliche_reaction": "Act as Aldridge's bought stooge.",
                    "original_chosen_reaction": "Inspect Vivienne's breeding notebooks fairly, note her cultivar pedigree on his clipboard, and insist on strictly neutral statutory procedure.",
                    "new_light_reframe": "Creates honest institutional weight rather than cartoon corruption.",
                    "voice_fingerprint_check": "Methodical, fair-minded state hydrologist cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant admiration for Vivienne's mortar-dusted autonomy, paired with sharp strategic focus on Kellerman's public-record move.",
                    "whole_life_pressure": "Sixty miles east of Bramwell County with three unshielded mortals standing across an iron gate.",
                    "sensory_perceptions": {
                        "sight": "Four crisp courses of pale Virginia limestone rising steady above Alderbrook's burnt east footings.",
                        "hearing": "Diane Kellerman reciting Vault Two's December 7 accession number without blinking.",
                        "touch_and_kinesthetics": "Cold James River breeze brushing his wool collar while his hands rest calm at his sides.",
                        "smell": "Wet lime mortar, winter clay, and crisp herbal vervain clinging to Vivienne's wool.",
                        "taste": "Cold river air.",
                    },
                    "triggered_memories": ["Standing on Halvorsen Manor's snowy portico in Beat 123 watching Vivienne press that sealed borosilicate seed vial into Clara's palm."],
                    "emotions": {
                        "surface_emotion": "Cool, attentive restraint",
                        "hidden_underlying_emotion": "Wry respect recognizing Diane Kellerman as a genuinely sharp adversary",
                    },
                    "needs": ["Stand three paces back as Vivienne owns her gate and race Kellerman back to Bramwell by 4:40 PM"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Uncompromising self-reliance guarding every stone she funded herself.",
                    "whole_life_pressure": "Mason crew waiting on afternoon mortar mix before temperatures drop below freezing.",
                    "sensory_perceptions": {
                        "sight": "Raymond Cho penciling neat notes beside her 1859 ribbed glass footings.",
                        "hearing": "Kellerman naming Clara's Vault Two seed vial cleanly across the iron rails.",
                        "touch_and_kinesthetics": "Dry lime grit dusting her canvas gloves as she holds her Cambridge breeding ledger steady.",
                        "smell": "Hydraulic lime, cold cedar, and her own winter vervain tea.",
                        "taste": "Bitter vervain leaf.",
                    },
                    "triggered_memories": ["Swearing on Beat 114 she would rebuild Alderbrook's east glasshouse with her own sweat and zero Halvorsen favors."],
                    "emotions": {
                        "surface_emotion": "Imperious Tidewater rigor",
                        "hidden_underlying_emotion": "Cold fury realizing corporate lawyers read her Beat 123 gift to Clara like a shopping list",
                    },
                    "needs": ["Keep Raymond Cho strictly anchored to botanical fact and block Kellerman from touching Vault Two's vial"],
                    "intentions": "Shut down Aldridge's wild-crop claim in front of Cho, then join Clara by speaker at Hollis's counter at 4:40 PM.",
                    "internal_monologue": "Four lime courses up strictly on my own five-year budget, and not one Halvorsen dollar in the mortar. I just gutted Aldridge's wild-crop theory in front of Raymond Cho, yet Diane Kellerman is smart: she went straight for Clara's Vault Two herbarium vial.",
                },
                {
                    "character_id": "npc_diane_kellerman",
                    "entity_type": "human",
                    "unconscious_effects": "Clinical patent-bar precision taking real pride in finding statutory levers others miss.",
                    "whole_life_pressure": "Preliminary hearing calendar closing at Bramwell Courthouse at 5:00 PM sharp today.",
                    "sensory_perceptions": {
                        "sight": "Julian Brooks holding his aluminum spectrometer steady beside Clara Reid.",
                        "hearing": "Raymond Cho verifying Vivienne's fifteen-year Cambridge notebooks.",
                        "touch_and_kinesthetics": "Crisp cream folder tucked neatly under her tailored camel wool elbow.",
                        "smell": "Fresh wet limestone and cold James River mist.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Spotting Vault Two's December 7 public botanical accession line while auditing Bramwell's $450,000 conservation trust filing."],
                    "emotions": {
                        "surface_emotion": "Ice-smooth courtroom polish",
                        "hidden_underlying_emotion": "Quiet satisfaction seeing Clara Reid's gaze sharpen on cue",
                    },
                    "needs": ["Serve the 14-day Mill Creek Hydro-Botanical Aquifer Writ cleanly at Bramwell Courthouse before 5:00 PM"],
                    "intentions": "Leave Goochland's gate politely and beat Clara back west to Clerk Hollis's counter.",
                    "internal_monologue": "Dr. Hargrave's Cambridge notebooks are solid; private glasshouse seizure here would stall for months. Good thing Bramwell's municipal archivist logged a dormant seed vial straight into public county custody on December seventh.",
                },
                {
                    "character_id": "npc_raymond_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet scientific integrity allergic to rushed corporate shortcuts.",
                    "whole_life_pressure": "Three winter watershed inspections backlogged across Albemarle and Goochland.",
                    "sensory_perceptions": {
                        "sight": "Fifteen years of meticulous cold-frame germination tables inside Vivienne's canvas binder.",
                        "hearing": "Diane Kellerman pivoting effortlessly from Goochland soil to Bramwell's municipal vault.",
                        "touch_and_kinesthetics": "Cold brass clipboard chilling his gloved palm.",
                        "smell": "Wet lime mortar and river mud.",
                        "taste": "Plain green tea.",
                    },
                    "triggered_memories": ["Reviewing standard Virginia heritage-crop exemptions at Virginia Tech extension workshops."],
                    "emotions": {
                        "surface_emotion": "Methodical, impartial curiosity",
                        "hidden_underlying_emotion": "Growing suspicion that Shenandoah's legal pace is far hotter than normal pharmaceutical fieldwork",
                    },
                    "needs": ["Record accurate hydrological and botanical facts without favoring either side"],
                    "intentions": "Log Dr. Hargrave's cultivar records honestly and inspect Mill Creek's water table strictly by statutory protocol.",
                    "internal_monologue": "Dr. Hargrave's winter selection logs are textbook private horticulture, not wild forage. Still, if Mill Creek's subterranean water table connects Russell Dalton's bank to Bramwell's springhouse, my hydrological report has to tell the plain truth either way.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp protective steadiness over Vault Two's herbarium tray without showing a crack of panic.",
                    "whole_life_pressure": "Sixty miles of winter highway back to Clerk Walter Hollis before Kellerman arrives at 4:40 PM.",
                    "sensory_perceptions": {
                        "sight": "Vivienne standing straight beside four fresh stone courses without letting Damian step ahead of her.",
                        "hearing": "Kellerman quoting Vault Two's December 7 accession code verbatim.",
                        "touch_and_kinesthetics": "Warm wool coat pocket where her county key ring rests heavy.",
                        "smell": "Wet limestone and river air.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Placing Vivienne's dormant Verbena sanguinea hyemalis seed vial gently into Vault Two beside her retired brass locket in Beat 128."],
                    "emotions": {
                        "surface_emotion": "Cool archival poise",
                        "hidden_underlying_emotion": "Fierce resolve refusing to let corporate lawyers turn public conservation transparency into a weapon",
                    },
                    "needs": ["Beat Kellerman back to Bramwell Courthouse and keep Julian Brooks's spectroscopy on the record"],
                    "intentions": "Drive west immediately with Damian and Julian Brooks to meet Kellerman at Clerk Hollis's counter at 4:40 PM.",
                    "internal_monologue": "Kellerman read our December seventh court docket down to the footnote. She thinks logging Vivienne's dormant seed vial into Vault Two handed her a public patent key. Let us beat her back to Walter Hollis's counter and see what she actually signed.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet craft focus holding down Bramwell Crossing while Clara and Damian drive east.",
                    "whole_life_pressure": "Checking the 84-acre springhouse culvert hourly with Sheriff Harlan's deputies.",
                    "sensory_perceptions": {
                        "sight": "Clean white snow untouched around the springhouse stone.",
                        "hearing": "Mill Creek flowing steady beneath dark ice.",
                        "touch_and_kinesthetics": "Warm oiled oak handle of his mortise chisel.",
                        "smell": "Fresh white oak shavings and pine frost.",
                        "taste": "Spiced apple cider.",
                    },
                    "triggered_memories": ["Walking the snowy west portico with Damian in Beat 188 feeling 162 years of stone finally lift."],
                    "emotions": {
                        "surface_emotion": "Steady watchfulness",
                        "hidden_underlying_emotion": "Quiet unease awaiting London's Dr. Alistair Finch Monday morning",
                    },
                    "needs": ["Keep Halvorsen Manor's 84-acre trail spotless and clear of unauthorized boots"],
                    "intentions": "Finish trimming the portico post and walk down to Clerk Hollis's courthouse counter by 4:30 PM.",
                    "internal_monologue": "Trail is spotless today; two hikers waved from the oak footbridge an hour ago. Whatever Kellerman carries west from Goochland, Walter Hollis and I will be waiting by the brass rail.",
                    "offscreen_activity": "Henrik monitors the 84-acre public river trail peacefully beside Sheriff Harlan's routine patrol and walks down to Bramwell Courthouse ahead of 4:40 PM.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ALDERBROOK HALL CONSERVATORY RUINS - MORNING\n\n"
                "Four crisp courses of pale lime-and-stone masonry rise over Alderbrook's burnt east footings. VIVIENNE HARGRAVE blocks her iron gate with mortar-dusted gloves, waving Damian gently three paces back beside unshielded CLARA and JULIAN BROOKS as MARCUS ALDRIDGE, DIANE KELLERMAN, forty-three, and state hydrologist RAYMOND CHO, forty-five, halt outside.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Stay three paces back, Damian; this stone is mine, funded on my own five-year budget with zero Halvorsen mortar. Good morning, Mr. Cho. Before Shenandoah wastes Virginia's gasoline, inspect fifteen winters of Cambridge cold-frame germination logs proving Verbena sanguinea hyemalis is a private bred heritage cultivar, never wild commercial forage. "
                + sc("W", "location", "loc_alderbrook_hall_conservatory_ruins", 25, {"physical_condition": "four_courses_self_funded_lime_stone_masonry_rising_plumb"}, "Vivienne's self-funded east glasshouse rebuild stands four lime-and-stone courses high with zero Halvorsen charity")
                + "\n\n"
                "RAYMOND CHO flips two pages carefully, jotting crisp pencil marks on his brass clipboard.\n\n"
                "RAYMOND CHO\n"
                "Methodical taxonomy, Dr. Hargrave. Fifteen generations of documented frost selection clearly distinguish your glasshouse stock from wild forage under Virginia Code. My preliminary Goochland report will note your private cultivar status plainly. "
                + sc("M", "person_or_agent", "npc_raymond_cho", 25, {"location": "alderbrook_hall_conservatory_ruins", "age": 45, "role": "virginia_dept_of_agriculture_soil_hydrologist", "vervain_protected": False, "emotional": "methodical_impartial_respect"}, "Honest state hydrologist Raymond Cho validates Vivienne's Cambridge heritage-cultivar breeding logs")
                + "\n\n"
                "MARCUS ALDRIDGE\n"
                "Respectable science, Vivienne, truly. And Mr. Brooks, glad Baltimore's Chief Chemist enjoys fresh country air. Yet we did not drive to Goochland expecting you to hand over private glasshouse beds.\n\n"
                "DIANE KELLERMAN steps smoothly beside the wrought iron, lifting a stamped cream folder.\n\n"
                "DIANE KELLERMAN\n"
                "Good morning, Archivist Reid. Diane Kellerman, patent counsel for Shenandoah Bio-Botanicals. Since Bramwell Crossing publicly recorded a four-hundred-fifty-thousand-dollar Botanical Conservation Endowment and logged a sealed borosilicate vial of dormant Verbena sanguinea hyemalis seed into municipal Vault Two on December seventh, public agricultural access applies cleanly. "
                + sc("M", "person_or_agent", "npc_diane_kellerman", 25, {"location": "alderbrook_hall_conservatory_ruins", "age": 43, "role": "richmond_patent_litigator_shenandoah", "vervain_protected": False, "emotional": "ice_smooth_courtroom_polish"}, "Patent litigator Diane Kellerman targets Vault Two's public Beat 123 dormant seed accession")
                + "\n\n"
                "JULIAN BROOKS\n"
                "That vial sits inside an archival herbarium for historic preservation, Counselor, not corporate pharmaceutical reverse-engineering! Every gram of dormant seed Dr. Hargrave placed into Vault Two belongs to a documented nineteenth-century ecological heritage collection under municipal conservation rules.\n\n"
                "DIANE KELLERMAN\n"
                "Tell it to Richmond's agricultural docket, Mr. Brooks. Public conservation trusts funded by seven hundred thousand dollars of recorded court endowments carry explicit statutory transparency clauses. At four-forty sharp this afternoon I serve our fourteen-day Mill Creek Hydro-Botanical Aquifer Sampling Writ across Clerk Walter Hollis's counter in Bramwell Crossing. Beat the traffic west, Miss Reid; snow is picking up past Charlottesville.\n\n"
                "CLARA\n"
                "Stay with your masonry crew, Vivienne, finish checking that fourth stone course before freeze hits, and keep your phone on speaker at four-thirty. We beat Grant Whitaker's lawyers in snow once before; Diane Kellerman is about to meet Walter Hollis."
            )
        },
        "player_handoff": {
            "active_dilemma": "While honest state hydrologist Raymond Cho validated Vivienne's private glasshouse cultivar, Diane Kellerman pivoted straight at Vault Two's publicly logged Beat 123 dormant seed vial and heads west to serve an expedited aquifer writ at 4:40 PM.",
            "prompt": "How do you counter Diane Kellerman at Clerk Walter Hollis's courthouse counter at 4:40 PM without forcing a single mind?",
        },
    }

    return [
        (move_193, beat_193),
        (move_194, beat_194),
        (move_195, beat_195),
        (move_196, beat_196),
    ]


def _build_chunk_15_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 197-200 (The Subsurface Writ, Ninety-Five Thousand and an Honest Table, Cedar Smoke and Unforced Skin, Whitehall in the Blue Ridge)."""

    # =========================================================================
    # BEAT 197: The Subsurface Writ (Saturday, Jan 9, 2027 | 4:40 PM)
    # =========================================================================
    move_197 = (
        "Six hours and twenty minutes later at four-forty cold Saturday dusk inside Bramwell "
        "Courthouse's marble clerk vestibule beside Clerk Walter Hollis's brass grille, I stand "
        "motionless near Henrik, Sheriff Cole Harlan, Investigator Martin Galloway, unshielded "
        "Clara, and Julian Brooks with empty hands and zero compulsion across one hundred and "
        "thirty-three straight beats while Dr. Vivienne Hargrave listens live on speakerphone "
        "from Goochland. As patent litigator Diane Kellerman slides Shenandoah Bio-Botanicals' "
        "fourteen-day Mill Creek Hydro-Botanical Aquifer Sampling Writ across Hollis's blotter "
        "within range of Isabel Morales's glowing press recorder, I drop my eyes off unshielded "
        "Kellerman and ask mildly why a pharmaceutical syndicate seeking a national alkaloid patent "
        "excluded every other Appalachian county and filed exclusively on the GPS coordinates of "
        "two eighteen sixty-four Virginia watersheds."
    )
    beat_197 = {
        "turn_metadata": {
            "beat_id": 197,
            "scene_title": "The Subsurface Writ",
            "location_id": "loc_courthouse_clerks_counter",
            "in_world_timestamp": "2027-01-09T16:40:00Z",
            "in_world_day_label": "Saturday, Jan 9, 2027 | 4:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 20 minutes",
            "calendar_check": "Advances monotonically +6h 20m from 2027-01-09T10:20:00Z (Beat 196) to 2027-01-09T16:40:00Z; Saturday dusk at Bramwell Courthouse Clerk's counter.",
            "why_cut_here": "Plants Season 4 Act I Trigger #1 (`trg_mill_creek_aquifer_patent_injunction`), showcases Damian's intellectual non-compulsion leverage catching Diane Kellerman off-balance in front of Isabel's recorder, and arms Clara with Galloway's discovery of Clause 11 buried inside Russell Dalton's lease.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Diane Kellerman wants formal Virginia county docketing of a 14-day aquifer sampling and Vault Two seed-disclosure writ; Clara, Galloway, and Hollis want to protect Vault Two and expose why Shenandoah targeted only 1864 treaty coordinates.",
                    "what_if_they_fail": "Shenandoah extracts Mill Creek's rootstock aquifer and forces open Vault Two's dormant Verbena sanguinea hyemalis vial inside fourteen days.",
                    "why_now": "Clerk Hollis's counter closes at 5:00 PM Saturday and Magistrate Fletcher's preliminary hearing docket locks for Thursday afternoon.",
                },
                "value_charge_flip": "legal_initiative: corporate_ambush -> corporate_motive_exposed_on_tape",
                "active_opposition_and_clock": "NEW 14-day Mill Creek Hydro-Botanical Aquifer Sampling Writ (`trg_mill_creek_aquifer_patent_injunction`, 336h) paired with Shenandoah's overarching 30-day patent claim.",
                "someone_behaves_badly": "Diane Kellerman dismisses Clerk Walter Hollis's county archive protocol with cool Richmond condescension before Isabel's live recorder makes her recalibrate on the spot.",
            },
            "core_problem": "Shenandoah Bio-Botanicals framed a targeted raid on two 1864 sanctuary watersheds as neutral pharmaceutical sampling while hiding a 99-year subsurface mineral option inside Russell Dalton's lease.",
            "pressure_and_dilemma": "Blocking Kellerman's lawful service would violate Virginia clerk procedure; accepting service opens a 14-day clock threatening both the springhouse aquifer and Vault Two's dormant seed vial.",
            "active_triggers_and_rules_audit": _audit_triggers(
                FIVE_START,
                {
                    "trg_hearth_threshold_covenant": (
                        "firing",
                        "Unshielded Diane Kellerman stands two yards away; Damian uses pure intellectual Socratic framing rather than compulsion (133 straight zero-compulsion beats).",
                    ),
                    "trg_bramwell_vervain_botanical_patent_syndicate": (
                        "firing",
                        "Escalates into formal 14-day court-enforced subsurface aquifer and Vault Two seed-disclosure litigation.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_diane_kellerman": {
                    "knows": [
                        "Her 14-day Mill Creek Hydro-Botanical Aquifer Sampling Writ is now formally logged on Clerk Hollis's county docket with preliminary hearing Thursday at 2:20 PM",
                        "Damian Halvorsen's pointed GPS question in front of Isabel Morales's recorder hit dangerously close to Piedmont Bio-Ventures LP's private investor mandate",
                    ],
                    "falsely_believes": [
                        "That nobody in Bramwell Crossing has pulled Russell Dalton's recorded deed memorandum yet"
                    ],
                    "hides": [
                        "Sharp unease that Piedmont Bio-Ventures LP's Washington partners insisted exclusively on Bramwell and Goochland coordinates"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian or red vervain"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Clerk Hollis's land-recording drawer holds a summary memorandum of Russell Dalton's $95,000 lease containing a buried Clause 11: a 99-year irrevocable subsurface mineral and water-rights option",
                        "Kellerman's brief flicker at Damian's GPS question confirms outside Washington money picked these two valleys deliberately",
                    ],
                    "falsely_believes": [
                        "That Shenandoah's Washington backers are simply aggressive biotech patent speculators trying to corner a rare clinical alkaloid"
                    ],
                    "hides": [
                        "Quiet satisfaction watching Hollis shut down Richmond condescension cleanly"
                    ],
                    "must_not_know": [
                        "Supernatural vervain immunity mechanics"
                    ],
                },
                "npc_clerk_hollis": {
                    "knows": [
                        "He stamped Kellerman's 14-day writ strictly according to Virginia code without relinquishing a single millimeter of Vault Two custody prior to Magistrate Fletcher's Thursday ruling",
                        "Russell Dalton's lease memorandum carries a buried 99-year subsurface option",
                    ],
                    "falsely_believes": [
                        "This is strictly a predatory corporate botanical-patent land grab"
                    ],
                    "hides": [
                        "Old-school county-clerk steel refusing to let another Richmond briefcase bully Bramwell"
                    ],
                    "must_not_know": [
                        "Anything supernatural about Halvorsen Manor"
                    ],
                },
            },
            "cause_and_effect": "Beat 196 (Kellerman targeted Vault Two's dormant seed vial at Alderbrook's gate) -> Because Kellerman serves her 14-day aquifer writ at Hollis's counter and Damian's public GPS question rattles her on Isabel's tape while Galloway spots Clause 11 in Dalton's recorded lease -> Clara and Mayor Odom prepare an honest Sunday morning kitchen-table visit to Russell Dalton.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_kellerman",
                    "obvious_cliche_reaction": "Stammer and confess who paid her firm.",
                    "original_chosen_reaction": "Pause half a beat over her brass pen clasp, deflect cleanly with slick pharmaceutical jargon about soil-mineral specificity, and exit briskly before Isabel pushes further.",
                    "new_light_reframe": "Leaves her sharp and credible while giving Isabel and Galloway an unmistakable investigative scent.",
                    "voice_fingerprint_check": "Clipped, disciplined Richmond corporate-litigator poise.",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "obvious_cliche_reaction": "Cower behind the counter or heroically tear up the writ.",
                    "original_chosen_reaction": "Stamp service cleanly by the book while reminding Kellerman that County Vault Two does not open a single velvet tray without Magistrate Fletcher's wet signature.",
                    "new_light_reframe": "Protects Bramwell's ironclad lawful credibility ahead of Finch's Monday audit.",
                    "voice_fingerprint_check": "Thrifty, unshakeable thirty-year Virginia county clerk cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet intellectual pleasure dismantling corporate confidence through a single sharp question rather than four seconds of eye contact.",
                    "whole_life_pressure": "133 straight zero-compulsion beats intact as a new 14-day legal clock begins ticking.",
                    "sensory_perceptions": {
                        "sight": "Diane Kellerman's manicured thumb freezing half a second on her brass briefcase latch at the mention of 1864 GPS coordinates.",
                        "hearing": "Clerk Hollis's heavy date stamp striking cream legal bond with crisp authority.",
                        "touch_and_kinesthetics": "Cool marble balustrade beneath his resting fingers.",
                        "smell": "Floor wax, damp winter wool, and bitter coffee from Galloway's cup.",
                        "taste": "Clean cold air.",
                    },
                    "triggered_memories": ["Standing at this exact marble grille in Beat 33 when Clerk Hollis exposed Box Nineteen on the public intercom."],
                    "emotions": {
                        "surface_emotion": "Mild, razor-observant calm",
                        "hidden_underlying_emotion": "Sharp strategic certainty that whoever wrote Shenandoah's check knows far more about 1864 than Dr. Aldridge lets on",
                    },
                    "needs": ["Watch Kellerman's tell land cleanly for Isabel and Galloway and prepare to meet Russell Dalton on honest human ground tomorrow"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_diane_kellerman",
                    "entity_type": "human",
                    "unconscious_effects": "Instant corporate-counsel reflex smoothing over an unexpected hit on her client's investor geography.",
                    "whole_life_pressure": "Three-hour winter drive back to Richmond ahead of Sunday partner prep.",
                    "sensory_perceptions": {
                        "sight": "Isabel Morales's red digital recorder light angled straight at her collar.",
                        "hearing": "Damian Halvorsen's quiet, devastatingly simple geography question echoing across marble.",
                        "touch_and_kinesthetics": "Cold brass briefcase handle tightening briefly in her gloved grip.",
                        "smell": "Old county ink pads and wet wool coats.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Her Washington syndicate contact circling Bramwell Crossing and Alderbrook Hall in red ink on a state highway map."],
                    "emotions": {
                        "surface_emotion": "Brisk appellate coolness",
                        "hidden_underlying_emotion": "Startled wariness realizing this mountain town spots corporate patterns faster than Richmond expects",
                    },
                    "needs": ["Complete lawful service cleanly and leave before Isabel gets another quote on tape"],
                    "intentions": "Deflect Damian's question smoothly, confirm Thursday's 2:20 PM preliminary hearing, and depart.",
                    "internal_monologue": "How on earth did he pin Piedmont Bio-Ventures' geographic carve-out in one sentence? Smooth it over, cite Appalachian mineral hydrology, and get back on Interstate Sixty-Four before that five-paper reporter starts asking who sits on Marcus's board.",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet county pride treating every Richmond writ with spotless statutory discipline.",
                    "whole_life_pressure": "Closing the county register at 5:00 PM sharp so he makes supper before freezing rain hits.",
                    "sensory_perceptions": {
                        "sight": "Heavy green county docket stamp resting neatly beside his brass glasses.",
                        "hearing": "Vivienne Hargrave's crisp voice crackling over Clara's speakerphone.",
                        "touch_and_kinesthetics": "Warm oak ledger cover steady beneath his palms.",
                        "smell": "Stamp ink and cedar dust.",
                        "taste": "Mint lozenge.",
                    },
                    "triggered_memories": ["Rolling County Asset Tag 409 onto Judge Halstead's live video feed five days ago."],
                    "emotions": {
                        "surface_emotion": "Dry procedural steadiness",
                        "hidden_underlying_emotion": "Quiet satisfaction reminding Richmond lawyers that Bramwell's locks answer only to a bench order",
                    },
                    "needs": ["Log the writ accurately and pass Galloway's Clause 11 land-record copy cleanly to Clara"],
                    "intentions": "Confirm Thursday's 2:20 PM hearing and double-bolt Vault Two.",
                    "internal_monologue": "Serve all the fourteen-day papers you please, Counselor; Vault Two stays double-bolted until Magistrate Fletcher puts wet ink on an order, and Russell Dalton's recorded memorandum has a mighty ugly Clause Eleven hiding on page nine.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Old Henrico prosecutor instinct lighting straight up at Kellerman's half-second hesitation.",
                    "whole_life_pressure": "Waiting on his Richmond agriculture contact to confirm which clerk leaked Bramwell's soil records.",
                    "sensory_perceptions": {
                        "sight": "Kellerman's thumb pausing briefly over her brass latch when Damian asked about GPS coordinates.",
                        "hearing": "Isabel clicking her pen briskly beside the press rail.",
                        "touch_and_kinesthetics": "Folded yellow land-record sheet tucked crisp inside his wool coat.",
                        "smell": "Wet pavement and dark coffee.",
                        "taste": "Black roast.",
                    },
                    "triggered_memories": ["Catching Catherine Caldwell's 9:30 PM alley meeting behind the Blue Ridge Inn."],
                    "emotions": {
                        "surface_emotion": "Dry prosecutor alertness",
                        "hidden_underlying_emotion": "Grudging respect for Damian nailing the exact flaw in Shenandoah's story without lifting a finger",
                    },
                    "needs": ["Show Clara and Mayor Odom the buried 99-year mineral option inside Russell Dalton's lease before Sunday morning"],
                    "intentions": "Hand Clara the Clause 11 copy the second Kellerman leaves the lobby.",
                    "internal_monologue": "Bullseye. Kellerman did not blink once over Vault Two, yet the instant Damian asked why a national pharma startup only leased two eighteen sixty-four valleys, her thumb froze dead on brass. Now let us show Russell Dalton what Clause Eleven actually steals from his orchard.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Calm, electric admiration watching Damian turn a single logical question into daylight leverage.",
                    "whole_life_pressure": "Preparing for both Russell Dalton Sunday morning and London's Dr. Alistair Finch Monday at 8:40 AM.",
                    "sensory_perceptions": {
                        "sight": "Galloway sliding a highlighted county land memorandum across the marble rail.",
                        "hearing": "Vivienne confirming her Cambridge prior-art charts over speakerphone.",
                        "touch_and_kinesthetics": "Warm wool gloves tucked neatly inside her coat pocket.",
                        "smell": "Stamp ink and cold sleet drifting past the brass lobby doors.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing at this counter with Damian when they first realized honest public records cut deeper than threats."],
                    "emotions": {
                        "surface_emotion": "Steady, razor-clear composure",
                        "hidden_underlying_emotion": "Quiet warmth seeing how effortlessly Damian wields sharp intelligence with zero shortcuts",
                    },
                    "needs": ["Bring Clause 11 to Russell Dalton's kitchen table honestly tomorrow morning without charity or pressure"],
                    "intentions": "Read Clause 11 aloud for Vivienne and set up Sunday's 11:15 AM visit with Mayor Odom, Harlan, and Henrik.",
                    "internal_monologue": "Ninety-nine-year irrevocable subsurface mineral and water-rights option buried in Clause Eleven. Aldridge told Russell Dalton it was a clean six-month soil lease. Tomorrow morning at eleven-fifteen, Russell sees every line of his own contract in broad daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran Maryland political resolve determined not to let her inaugural rotating chair stumble before Finch.",
                    "whole_life_pressure": "Packing Annapolis's 1864 maritime charter counter-books for Sunday night's drive south to Bramwell.",
                    "sensory_perceptions": {
                        "sight": "Rain-slick Chesapeake twilight beyond her Annapolis study panes.",
                        "hearing": "Owen Gallagher confirming St. Michaels's municipal bond dossier over speaker.",
                        "touch_and_kinesthetics": "Heavy brass Annapolis seal slipping neatly into her leather satchel.",
                        "smell": "Old cedar and hot Earl Grey tea.",
                        "taste": "Bergamot and bitter vervain leaf.",
                    },
                    "triggered_memories": ["Forcing Eleanor Marsh to accept equal rotating chairmanship four days ago in Nassau."],
                    "emotions": {
                        "surface_emotion": "Crisp senatorial poise",
                        "hidden_underlying_emotion": "Quiet determination to prove rotating governance can face Whitehall standing upright",
                    },
                    "needs": ["Arrive in Bramwell Crossing Sunday night ready to meet Dr. Alistair Finch Monday morning"],
                    "intentions": "Coordinate with Owen Gallagher and depart Annapolis Sunday afternoon.",
                    "internal_monologue": "London arrived four weeks early to test whether our rotating council has a spine. I will be sitting across from Dr. Alistair Finch at the Blue Ridge Inn Monday at eight-forty sharp.",
                    "offscreen_activity": "Inaugural Rotating Chair Margaret Fenwick packs Annapolis's charter dossier and arranges her Sunday drive to Bramwell Crossing ahead of Dr. Alistair Finch.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE CLERK'S COUNTER - DUSK\n\n"
                "CLERK WALTER HOLLIS stamps a cream legal packet crisp behind the brass grille as DIANE KELLERMAN faces unshielded CLARA, Damian, HENRIK, SHERIFF COLE HARLAN, INVESTIGATOR GALLOWAY, JULIAN BROOKS, and ISABEL's glowing recorder while VIVIENNE HARGRAVE listens on speaker.\n\n"
                "DIANE KELLERMAN\n"
                "Served lawfully at four-forty PM, Clerk Hollis: Shenandoah Bio-Botanicals' fourteen-day Mill Creek Hydro-Botanical Aquifer Sampling Writ, returnable before Magistrate Boyd Fletcher Thursday afternoon at two-twenty. Our petition requests supervised subsurface rootstock cores across the continuous Mill Creek water table AND public agricultural genome inspection of Vault Two's dormant Verbena sanguinea hyemalis seed vial. "
                + sc("N", "rule_or_effect", "trg_mill_creek_aquifer_patent_injunction", 75, {"name": "Mill Creek Hydro-Botanical Aquifer Sampling Injunction (14-Day Writ)", "activation_status": "active", "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_russell_dalton", "npc_diane_kellerman", "npc_raymond_cho"], "cooldown_or_timer_hours": 336, "condition": "Served Jan 9 by Diane Kellerman demanding compulsory subsurface rootstock sampling across Mill Creek's shared water table and genome inspection of Vault Two's dormant Verbena sanguinea hyemalis seed vial under Virginia Public Agricultural Access statutes.", "exceptions": ["Cannot physically breach Vault Two's municipal lock or override Bramwell's 312 waterworks acres without Magistrate Fletcher's explicit bench order", "Strictly subject to prior-art botanical heritage proof and lawful landowner consent along Russell Dalton's parcel"], "hard_invariants": ["Zero Halvorsen compulsion permitted on Kellerman, Cho, Dalton, or Fletcher under permanent Clause Four and trg_hearth_threshold_covenant discipline"], "intensity_driver": "season_4_act_1_trigger_1_aquifer_and_vault_two_seed_writ"}, "Diane Kellerman serves Shenandoah Bio-Botanicals' 14-day Mill Creek Hydro-Botanical Aquifer Sampling Writ targeting both the creek aquifer and Vault Two's Beat 123 seed vial", trigger_id="trg_mill_creek_aquifer_patent_injunction")
                + "\n\n"
                "CLERK HOLLIS\n"
                "Logged clean into County Register, Counselor, date and minute stamped straight onto your ribbon. Just spare yourself any trip downstairs to my steel doors; Vault Two does not crack half an inch without Magistrate Fletcher's wet signature, and my ledger stays spotless.\n\n"
                "Kellerman's thumb freezes half a second on her brass briefcase latch at Damian's quiet geography question before smooth courtroom polish returns.\n\n"
                "DIANE KELLERMAN\n"
                "Standard geological mineral specificity, Mr. Halvorsen. Limestone-iron trace profiles narrow Appalachian fieldwork considerably; nothing sinister about reading soil maps accurately instead of guessing across forty valleys. See everyone Thursday at two-twenty.\n\n"
                "Kellerman sweeps briskly through the lobby doors. ISABEL clicks her digital recorder off with dry delight.\n\n"
                "ISABEL\n"
                "Caught that half-second pause clean on stereo audio, Damian. She did not flinch over Vault Two, yet ask why a national pharma lab skipped forty Appalachian counties to hit two eighteen sixty-four valleys and she bolted for the door. Give me until Monday dusk; my five-paper bureau is cracking Piedmont Bio-Ventures LP wide open.\n\n"
                "INVESTIGATOR GALLOWAY slides a highlighted county land memorandum smoothly across marble to Clara.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Meanwhile, Walter pulled Russell Dalton's recorded lease memorandum off shelf three. Read Clause Eleven aloud, Clara. Beneath that shiny ninety-five-thousand-dollar six-month headline sits a buried ninety-nine-year irrevocable subsurface mineral and water-rights option stripping Russell's family orchard equity forever. "
                + sc("M", "person_or_agent", "npc_clara", 25, {"knowledge_gained": "clause_11_buries_99_year_subsurface_option_inside_dalton_lease"}, "Galloway and Hollis uncover Shenandoah's buried 99-year subsurface mineral option in Clause 11 of Russell Dalton's lease")
                + "\n\n"
                "VIVIENNE HARGRAVE (V.O.)\n"
                "Predatory fine print aimed straight at an exhausted neighbor's hospital bills. Do not ambush him with lawyers or hilltop speeches, Clara; take Mayor Odom and Sheriff Harlan cleanly down his lane and show him Clause Eleven at his own kitchen table tomorrow morning."
            )
        },
        "player_handoff": {
            "active_dilemma": "Shenandoah's 14-day aquifer writ (`trg_mill_creek_aquifer_patent_injunction`) is now live for Thursday court, while Galloway uncovered a predatory 99-year subsurface option buried in Clause 11 of Russell Dalton's lease.",
            "prompt": "How do you approach Russell Dalton's farmhouse kitchen at 11:15 AM Sunday while preserving his pride and keeping zero compulsion?",
        },
    }

    # =========================================================================
    # BEAT 198: Ninety-Five Thousand and an Honest Table (Sunday, Jan 10, 2027 | 11:15 AM)
    # =========================================================================
    move_198 = (
        "Eighteen hours and thirty-five minutes later at eleven-fifteen crisp Sunday morning inside "
        "Russell Dalton's modest clapboard farmhouse kitchen overlooking snowy apple rows and Mill "
        "Creek, I remain respectfully beside the porch coat rack with empty hands and zero compulsion "
        "across one hundred and thirty-four straight beats while unshielded Clara, Mayor Genevieve "
        "Odom, Sheriff Cole Harlan, and Henrik sit across worn linoleum from sixty-two-year-old "
        "Russell Dalton. Refusing to nudge a single stressed thought in the proud orchardist's head "
        "as Clara lays a highlighted copy of Shenandoah's buried Clause Eleven right beside a clean "
        "municipal watershed stewardship proposal, I watch quietly to see how honest facts land on "
        "a man fighting for his wife and his land."
    )
    beat_198 = {
        "turn_metadata": {
            "beat_id": 198,
            "scene_title": "Ninety-Five Thousand and an Honest Table",
            "location_id": "loc_dalton_orchard_kitchen",
            "in_world_timestamp": "2027-01-10T11:15:00Z",
            "in_world_day_label": "Sunday, Jan 10, 2027 | 11:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 35 minutes",
            "calendar_check": "Advances monotonically +18h 35m from 2027-01-09T16:40:00Z (Beat 197) to 2027-01-10T11:15:00Z; Sunday late morning in Russell Dalton's farmhouse kitchen.",
            "why_cut_here": "Exemplifies authentic zero-compulsion persuasion and real human dignity: Dalton snaps sharply at Henrik over hilltop charity, catches fire when he reads Aldridge's buried 99-year Clause 11 option, and refuses to be rushed by EITHER side until his own Roanoke cousin-attorney reviews the fine print Monday.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Mayor Odom want Russell Dalton to see Shenandoah's predatory 99-year Clause 11 option and consider a dignified zero-lien public watershed stewardship contract; Dalton wants honest respect and zero charity from wealthy neighbors.",
                    "what_if_they_fail": "Shenandoah retains uncontested private landowner backing on Mill Creek heading into Thursday's preliminary aquifer hearing.",
                    "why_now": "Russell needs to consult his own legal counsel before Thursday's 2:20 PM courthouse sitting while his lease rescission window stays open.",
                },
                "value_charge_flip": "neighbor_trust: resentful_wall -> angry_lucid_self_determination",
                "active_opposition_and_clock": "4 days until Thursday's 2:20 PM preliminary hearing on `trg_mill_creek_aquifer_patent_injunction`; Dr. Alistair Finch arriving at the Blue Ridge Inn in 21 hours.",
                "someone_behaves_badly": "Russell Dalton shuts Henrik down bluntly the instant Henrik tries to speak softly about conservation funds, refusing to accept 'big-house charity' while his wife undergoes Roanoke oncology treatment.",
            },
            "core_problem": "Offering money to a proud working neighbor in distress feels like an insult unless it is structured as real earned municipal craft with zero strings or condescension.",
            "pressure_and_dilemma": "Pushing Dalton to sign today makes Bramwell look just as manipulative as Aldridge; giving him full time and his own lawyer's review risks him staying locked in if Aldridge's fine print holds up.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SIX_WITH_AQUIFER,
                {
                    "trg_hearth_threshold_covenant": (
                        "firing",
                        "Damian stays by the porch coat rack with empty hands and lowered eyes beside wholly unshielded Russell Dalton (134 straight zero-compulsion beats).",
                    ),
                    "trg_mill_creek_aquifer_patent_injunction": (
                        "firing",
                        "Exposing Shenandoah's concealed 99-year Clause 11 mineral option hands Russell Dalton genuine material-nondisclosure grounds to challenge Aldridge's lease.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_russell_dalton": {
                    "knows": [
                        "Clause 11 buried on page nine of his Shenandoah lease grants an irrevocable 99-year subsurface mineral and water-rights option that Dr. Aldridge never disclosed aloud",
                        "Bramwell's public Watershed Board can execute a market-rate, zero-lien native buffer stewardship contract funded out of the town's existing $700,000 public endowments if he independently voids Aldridge's lease",
                        "Nobody at his kitchen table pressured him to sign anything today",
                    ],
                    "falsely_believes": [
                        "That Shenandoah Bio-Botanicals is simply a crooked mineral-and-pharma outfit trying to steal his farm's water rights cheaply"
                    ],
                    "hides": [
                        "Quiet raw relief beneath his stubborn pride realizing he may not have to lose forty years of orchard ground to save his wife"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Halvorsen Manor or red vervain's mind-shielding properties"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Russell Dalton is taking Clause 11 straight to his cousin-attorney in Roanoke first thing Monday morning",
                        "Standing back and letting an ordinary adult keep full agency builds far stronger alliances than rushing a signature",
                    ],
                    "falsely_believes": [
                        "None; reads Dalton's proud pace accurately"
                    ],
                    "hides": [
                        "Warm quiet respect watching Henrik take Dalton's rebuke gracefully without a trace of old aristocratic stiffness"
                    ],
                    "must_not_know": [
                        "That Dr. Alistair Finch already read an anonymous Washington complaint citing this exact creek dispute"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Russell Dalton rejected private Halvorsen help sharply and rightly insisted on dealing strictly through public town stewardship",
                        "Margaret Fenwick arrives from Annapolis tonight ahead of Finch's Monday 8:40 AM meeting",
                    ],
                    "falsely_believes": [
                        "None"
                    ],
                    "hides": [
                        "Quiet wry appreciation remembering how Vivienne Hargrave pushed back with the exact same proud independence"
                    ],
                    "must_not_know": [
                        "What 1864 Crown benchmark sits under the ice inside his own springhouse culvert"
                    ],
                },
            },
            "cause_and_effect": "Beat 197 (Galloway and Hollis found Clause 11 buried in Dalton's recorded lease) -> Because Clara and Mayor Odom present Clause 11 honestly alongside a dignified zero-lien public stewardship option without rushing him -> Dalton refuses instant compliance yet commits to taking Clause 11 to his own Roanoke attorney Monday morning, setting up his explosive courthouse entrance on Thursday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_russell_dalton",
                    "obvious_cliche_reaction": "Burst into grateful tears and immediately sign Bramwell's contract on the spot.",
                    "original_chosen_reaction": "Snap sharply at Henrik first over hilltop charity, grow white-hot angry reading Aldridge's 99-year fine print, and still refuse to sign a single municipal page until his own Roanoke cousin-lawyer reads every comma Monday.",
                    "new_light_reframe": "Preserves real adult skepticism and dignity; makes Dalton a full human being rather than a plot prop.",
                    "voice_fingerprint_check": "Weathered, stubborn Virginia orchardist cadence.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Get offended or offer to quietly pay off Dalton's medical bills anyway.",
                    "original_chosen_reaction": "Take Dalton's sharp rebuke cleanly with one dry nod, pull back from the table, and leave the floor wholly to Mayor Odom and Clara.",
                    "new_light_reframe": "Proves Henrik learned real humility from both Vivienne Hargrave and Season 3.",
                    "voice_fingerprint_check": "Quiet, understated, unpretentious accountability.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet satisfaction feeling how clean it is to leave a cornered mortal wholly sovereign inside his own kitchen.",
                    "whole_life_pressure": "134 straight zero-compulsion beats standing firm as Monday morning's London diplomatic meeting looms.",
                    "sensory_perceptions": {
                        "sight": "Three folded Roanoke hospital statements pinned neatly under a ceramic apple magnet on Russell Dalton's fridge.",
                        "hearing": "Old kitchen kettle whistling softly as Dalton's finger drags across Clause 11's tiny print.",
                        "touch_and_kinesthetics": "Warm painted wainscoting against his relaxed shoulder by the porch doorway.",
                        "smell": "Percolated diner coffee, cinnamon toast, and dry winter firewood.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Standing silent at the back of Bramwell Town Hall in Beat 58 watching ordinary neighbors stand up on their own feet."],
                    "emotions": {
                        "surface_emotion": "Still, respectful detachment",
                        "hidden_underlying_emotion": "Genuine quiet pride watching Clara handle a proud neighbor with zero manipulation",
                    },
                    "needs": ["Keep distance so Dalton feels zero pressure and let the honest facts do their own work"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_russell_dalton",
                    "entity_type": "human",
                    "unconscious_effects": "Stinging betrayal realizing polished Dr. Marcus Aldridge lied straight to his face at this very table.",
                    "whole_life_pressure": "Driving Martha-Anne back down to Roanoke for Tuesday afternoon's oncology infusion.",
                    "sensory_perceptions": {
                        "sight": "Yellow highlighter cutting straight across the words 'ninety-nine-year irrevocable subsurface mineral and water-rights option.'",
                        "hearing": "Mayor Odom speaking plainly without talking down to him.",
                        "touch_and_kinesthetics": "Worn linoleum cool beneath his heavy flannel sleeves.",
                        "smell": "Folgers coffee and applewood stove heat.",
                        "taste": "Bitter black coffee turning sour with anger.",
                    },
                    "triggered_memories": ["Aldridge smiling politely across this exact kitchen table assuring him the lease vanished cleanly in July."],
                    "emotions": {
                        "surface_emotion": "Controlled, smoldering outrage",
                        "hidden_underlying_emotion": "Grudging respect that Clara and the Sheriff left him free to call his own lawyer",
                    },
                    "needs": ["Get his cousin Dale in Roanoke to inspect Clause 11 Monday morning and see if he can void Aldridge for fraudulent inducement"],
                    "intentions": "Send everyone home without signing a word today and drive straight to his cousin's law office at dawn.",
                    "internal_monologue": "Ninety-nine years on my own creek water buried on page nine while Dr. Aldridge looked at my wife's pill bottles and smiled. I am not signing Genevieve Odom's paper blind either, yet Dale in Roanoke is reading Clause Eleven at eight AM sharp tomorrow.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded civic decency trusting an honest neighbor's own judgment.",
                    "whole_life_pressure": "Margaret Fenwick arriving from Annapolis tonight ahead of Finch's 8:40 AM Monday appointment.",
                    "sensory_perceptions": {
                        "sight": "Russell Dalton reading every word of Clause 11 twice with calloused thumbs gripping the page.",
                        "hearing": "Damian standing silent and unhurried beside the porch coat rack.",
                        "touch_and_kinesthetics": "Warm chipped stoneware coffee mug resting untouched before her.",
                        "smell": "Percolator coffee and clean pine firewood.",
                        "taste": "Plain warm coffee.",
                    },
                    "triggered_memories": ["Hearing Vivienne Hargrave insist she wanted real honest craft rather than charity."],
                    "emotions": {
                        "surface_emotion": "Calm, straightforward warmth",
                        "hidden_underlying_emotion": "Deep quiet happiness seeing how far Damian and Henrik both have come since October",
                    },
                    "needs": ["Leave Dalton with full agency, zero debt, and the exact county clerk contact if his lawyer calls"],
                    "intentions": "Fold her folder neatly, thank Russell for his coffee, and head home before dark snow settles.",
                    "internal_monologue": "He did not sign, and I am glad he did not. A man who reads every comma with his own lawyer is not somebody a Roanoke syndicate can push around twice.",
                },
                {
                    "character_id": "npc_mayor_odom",
                    "entity_type": "human",
                    "unconscious_effects": "Honest small-town humility making up for Friday morning's sharp tone at the fence.",
                    "whole_life_pressure": "Monday council budget and keeping Bramwell's waterworks clear of private litigation.",
                    "sensory_perceptions": {
                        "sight": "Three hospital envelopes tucked neatly by the refrigerator.",
                        "hearing": "Russell Dalton's rough voice dropping steady as he reads the stewardship wage schedule.",
                        "touch_and_kinesthetics": "Cold wool coat draped cleanly over her chair back.",
                        "smell": "Cinnamon toast and stove ash.",
                        "taste": "Hot percolator coffee.",
                    },
                    "triggered_memories": ["Apologizing straight to neighbors when she misspoke during her first term as mayor."],
                    "emotions": {
                        "surface_emotion": "Plainspoken civic respect",
                        "hidden_underlying_emotion": "Fierce satisfaction watching Aldridge's sleazy fine print backfire cleanly",
                    },
                    "needs": ["Make clear the municipal watershed stewardship contract is real earned work, never a handout"],
                    "intentions": "Leave the unsigned draft on Russell's table for his Roanoke lawyer to review.",
                    "internal_monologue": "Earned watershed buffer maintenance at honest market rate out of our audited public conservation trust, zero liens on his orchard. Let his cousin Dale read both folders side by side tomorrow morning.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete lack of bruised ego when Russell cuts him off; real grounded calm.",
                    "whole_life_pressure": "Left shoulder aching mildly against cold creek drafts.",
                    "sensory_perceptions": {
                        "sight": "Well-kept hand tools hanging neat inside Russell's back mudroom.",
                        "hearing": "Russell telling him flatly to keep Halvorsen Manor's wallet closed.",
                        "touch_and_kinesthetics": "Warm wool sleeves folded quiet over his lap.",
                        "smell": "Applewood smoke and old linseed oil.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Vivienne Hargrave refusing his offer of timber carpenters back in Beat 114."],
                    "emotions": {
                        "surface_emotion": "Dry, unruffled grace",
                        "hidden_underlying_emotion": "Quiet admiration for a neighbor who keeps his back straight under heavy weight",
                    },
                    "needs": ["Step cleanly out of the way so Town Hall and Clara deal strictly on public terms"],
                    "intentions": "Accept Russell's boundary politely and escort Clara and Damian back up Mill Creek Road.",
                    "internal_monologue": "Fair enough, Russell. Two proud Virginians in two months told me to keep Halvorsen money in my pocket, and both of them were right.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Relentless five-paper investigative focus tracing Piedmont Bio-Ventures LP.",
                    "whole_life_pressure": "Verifying London maritime-arbitrageur ties before Monday evening's print lock.",
                    "sensory_perceptions": {
                        "sight": "Cross-linked Delaware LP partner schedules glowing on dual pressroom screens.",
                        "hearing": "Phone ringing cleanly from her Charleston and Nassau banking stringers.",
                        "touch_and_kinesthetics": "Warm woolen cuffs resting on her wooden desk edge.",
                        "smell": "Press ink and hot lemon tea.",
                        "taste": "Tart lemon.",
                    },
                    "triggered_memories": ["Tracing Palmetto Exchange Bank straight back to Bayshore Maritime Holdings on Christmas morning."],
                    "emotions": {
                        "surface_emotion": "Electric journalistic sharpness",
                        "hidden_underlying_emotion": "Pure vindication spotting two familiar former Dominion minority bondholders inside Piedmont Bio-Ventures",
                    },
                    "needs": ["Lock down second-source confirmation on Piedmont Bio-Ventures LP's London maritime investor by Monday afternoon"],
                    "intentions": "Verify every corporate filing independently without sharing raw notes early.",
                    "internal_monologue": "Former Dominion Clearinghouse minority bondholders paired with a London maritime arbitrageur who took a bath when Bayshore entered Nassau receivership. Tomorrow dusk I hand Bramwell front-page dynamite.",
                    "offscreen_activity": "Isabel confirms through Delaware and Nassau corporate registries that Piedmont Bio-Ventures LP connects former Dominion bondholders and distressed Bayshore maritime investors.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. DALTON ORCHARD KITCHEN - MORNING\n\n"
                "Morning sun warms worn linoleum and three Roanoke hospital statements pinned to the fridge. Damian stands silent by the porch coat rack with empty hands while unshielded CLARA, MAYOR ODOM, SHERIFF COLE HARLAN, and HENRIK sit opposite RUSSELL DALTON.\n\n"
                "RUSSELL DALTON\n"
                "Hold it right there, Henrik Halvorsen. I mean zero disrespect to your family, yet I am not taking one charitable penny off the hill while my wife fights cancer in Roanoke. If you came down my lane offering a quiet handout, save your coffee. "
                + sc("M", "person_or_agent", "npc_russell_dalton", 25, {"location": "dalton_orchard_kitchen", "emotional": "bristling_working_class_dignity -> fiercely_independent_guard"}, "Russell Dalton shuts down any hint of private Halvorsen charity inside his own kitchen")
                + "\n\n"
                "HENRIK\n"
                "Fair hit, Russell. My wallet stays shut, and nobody from Halvorsen Manor owns a stake in what Mayor Odom laid on your table. My apologies for stepping ahead of Genevieve.\n\n"
                "MAYOR ODOM\n"
                "First, I owe you an apology for snapping by your fence Friday morning before asking how Martha-Anne is holding up. Second, read two separate papers before you throw us out. Paper one is Walter Hollis's copy of your own recorded Shenandoah lease, page nine, Clause Eleven.\n\n"
                "Russell Dalton lowers his reading glasses over Clara's yellow-highlighted paragraph. His jaw goes stone-flat.\n\n"
                "RUSSELL DALTON\n"
                "Wait a damn second. 'Irrevocable ninety-nine-year subsurface mineral and water-rights option exercisable upon preliminary assay'? Marcus Aldridge sat at this exact table Tuesday night swearing on his mother's name this lease ended clean in July! "
                + sc("M", "person_or_agent", "npc_russell_dalton", 50, {"emotional": "fiercely_independent_guard -> smoldering_betrayed_clarity", "knowledge_gained": "shenandoah_hid_99_year_subsurface_option_in_clause_11"}, "Russell Dalton discovers Dr. Marcus Aldridge concealed an irrevocable 99-year subsurface mineral and water-rights option inside Clause 11")
                + "\n\n"
                "CLARA\n"
                "And paper two is strictly public business, Russell. Out of Bramwell's already-audited seven-hundred-thousand-dollar public conservation and archive endowments, the Watershed Board can contract market-rate seasonal creek-buffer stewardship directly with your orchard, zero private lien, zero charity, paying honest wages for real hillside work if you ever choose to step free of Shenandoah.\n\n"
                "SHERIFF COLE HARLAN\n"
                "Nobody in this kitchen is asking for your pen today, Russell. Keep both folders and take your own time.\n\n"
                "RUSSELL DALTON\n"
                "Damn right I am not signing anything today, Clara. I do not sign blind for Roanoke, and I do not sign rushed for Town Hall. First thing eight AM tomorrow morning, my cousin Dale in Roanoke reads Clause Eleven line by line. If Marcus Aldridge lied to strip my family's water rights, Thursday afternoon in court is going to get loud. Thanks for coming straight to my door."
            )
        },
        "player_handoff": {
            "active_dilemma": "Russell Dalton refused to be rushed yet took Shenandoah's predatory Clause 11 straight for his own Roanoke attorney tomorrow morning, leaving tonight as the quiet breath before London's Dr. Alistair Finch arrives at 8:40 AM Monday.",
            "prompt": "How do you spend Sunday night back inside Halvorsen Manor's firelit library beside unshielded Clara before Monday morning brings Whitehall to Bramwell Crossing?",
        },
    }

    # =========================================================================
    # BEAT 199: Cedar Smoke and Unforced Skin (Sunday, Jan 10, 2027 | 10:15 PM)
    # [INTIMACY BEAT #1: NON-GRAPHIC SOFT-EROTIC ADULT SENSUAL PROSE + FADE TO BLACK]
    # =========================================================================
    move_199 = (
        "Eleven hours later at ten-fifteen quiet Sunday night inside Halvorsen Manor's firelit "
        "library while cedar logs settle warm inside the stone hearth and Henrik turns in upstairs "
        "nursing his snow-stiff scarred shoulder after welcoming Rotating Chair Margaret Fenwick "
        "into our east guest wing, I set Vault Two's copied eighteen sixty-four creek maps neatly "
        "aside behind one hundred and thirty-five consecutive zero-compulsion beats. Crossing "
        "unhurriedly to unshielded Clara beside the warm firelight, I lift one gentle palm to "
        "brush loose dark hair off her cheekbone and tell her softly that standing silent by "
        "Russell Dalton's porch coat rack today felt ten times richer than bending a hundred "
        "strangers' minds in the dark ever did."
    )
    beat_199 = {
        "turn_metadata": {
            "beat_id": 199,
            "scene_title": "Cedar Smoke and Unforced Skin",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2027-01-10T22:15:00Z",
            "in_world_day_label": "Sunday, Jan 10, 2027 | 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "11 hours",
            "calendar_check": "Advances monotonically +11h from 2027-01-10T11:15:00Z (Beat 198) to 2027-01-10T22:15:00Z; Sunday night inside Halvorsen Manor's firelit library.",
            "why_cut_here": "Delivers Season 4 Act I's earned emotional-sensual contrast breath (50% non-graphic soft-erotic adult prose balancing Beat 205's crisp fade-to-black), weaving the unspoken contrast between empty control and real craft/belonging right before Dr. Alistair Finch's Monday morning diplomatic blow.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Damian want one unhurried, unarmored evening of genuine adult closeness grounded in everything they built honestly together before Whitehall opens inspection at sunrise.",
                    "what_if_they_fail": "They let external biotech writs and London diplomats reduce their shared home back into a cold siege room.",
                    "why_now": "Margaret Fenwick sleeps across the hall and Dr. Alistair Finch sits down across from them at the Blue Ridge Inn in ten hours and twenty-five minutes.",
                },
                "value_charge_flip": "siege_tension: outward_vigilance -> luminous_unhurried_intimacy",
                "active_opposition_and_clock": "10h 25m until Monday 8:40 AM diplomatic sitting with Dr. Alistair Finch at the Blue Ridge Inn; 4 days until Thursday's aquifer hearing.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Holding onto genuine warmth, real craft, and chosen tenderness while two formidable external institutions press simultaneously against your doorstep.",
            "pressure_and_dilemma": "They could spend all night rehearsing diplomatic traps for Finch and Aldridge, or trust the honest ground they built and claim tonight wholly as two free adults.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SIX_WITH_AQUIFER,
                {
                    "trg_hearth_threshold_covenant": (
                        "firing",
                        "135 consecutive zero-compulsion beats honored; Clara stands wholly unshielded in complete reciprocal choice beside Damian.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian stood three yards back beside Russell Dalton's coat rack today letting an ordinary neighbor keep every shred of his pride and agency",
                        "Margaret Fenwick arrived safely from Annapolis and meets them for Monday's 8:40 AM sitting with Dr. Alistair Finch",
                    ],
                    "falsely_believes": [
                        "None; clear-eyed, wholly unshielded, and anchored"
                    ],
                    "hides": [
                        "Quiet, electric warmth melting straight through winter tension the second Damian's palm touches her cheek"
                    ],
                    "must_not_know": [
                        "That an anonymous Washington treaty complaint triggered Finch's early flight"
                    ],
                },
            },
            "cause_and_effect": "Beat 198 (Damian and Clara honored Russell Dalton's pride without forcing a single mind) -> Because that quiet civic craft deepens their unarmored intimacy beside the library hearth -> Both wake clear-headed and grounded Monday morning to meet Senior Crown Archivist Dr. Alistair Finch.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver a stiff textbook lecture about ethics or melt passively into gothic melodrama.",
                    "original_chosen_reaction": "Tease Damian affectionately about looking almost dangerously respectable beside Russell's fridge magnets, then initiate slow, confident, sensual warmth completely on equal adult footing.",
                    "new_light_reframe": "Balances dry wit with genuine soft-erotic adult warmth without graphic excess or sentimentality.",
                    "voice_fingerprint_check": "Dry, radiant, articulate Clara Reid cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet stillness recognizing that chosen human warmth and honest craft outlast every hollow thrill he spent a century chasing.",
                    "whole_life_pressure": "Ten hours until London's Senior Crown Archivist tests everything Bramwell built.",
                    "sensory_perceptions": {
                        "sight": "Amber cedar firelight catching the warm hollow of Clara's collarbone above soft dark wool.",
                        "hearing": "Winter wind hushing along the glass panes and Clara's calm, unhurried breath warming his throat.",
                        "touch_and_kinesthetics": "Smooth warm skin beneath his fingertips along her jaw and the steady curve of her waist.",
                        "smell": "Cedar woodsmoke, rain-clean cotton, and faint warm bourbon.",
                        "taste": "Soft warmth on her lips.",
                    },
                    "triggered_memories": ["Standing on Beat 1's wet Archive steps thinking clever charm and hidden armor were the whole game."],
                    "emotions": {
                        "surface_emotion": "Patient, unarmored devotion",
                        "hidden_underlying_emotion": "Complete grounded peace in chosen belonging",
                    },
                    "needs": ["Meet Clara in slow, unhurried tenderness without rushing past a single breath"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Effortless unshielded confidence choosing closeness fully and freely.",
                    "whole_life_pressure": "8:40 AM diplomatic meeting with Dr. Alistair Finch and Philippa Grant at the Blue Ridge Inn.",
                    "sensory_perceptions": {
                        "sight": "Cedar firelight softening the sharp angles of Damian's face without a trace of old parlor distance.",
                        "hearing": "The quiet snap of cedar coals in the stone hearth.",
                        "touch_and_kinesthetics": "Warmth of his palms settling steady along her waist as his lips trace down her jaw and neck.",
                        "smell": "Cedar smoke, clean wool, and warm linen.",
                        "taste": "Warmth and faint oak.",
                    },
                    "triggered_memories": ["Watching Damian stand empty-handed beside Russell Dalton's kitchen door earlier today while a proud neighbor kept his footing."],
                    "emotions": {
                        "surface_emotion": "Radiant, unhurried desire",
                        "hidden_underlying_emotion": "Profound certainty that this home and this man are wholly real",
                    },
                    "needs": ["Leave London and Roanoke outside the library door for tonight and hold Damian close"],
                    "intentions": "Draw Damian cleanly into slow, tender closeness beside the firelit sofa.",
                    "internal_monologue": "A hundred and thirty-five straight beats without forcing a single mind, standing quiet beside Russell Dalton's coat rack so a proud neighbor kept his dignity. Let Whitehall and Roanoke wait behind the snow until morning; tonight belongs completely to us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Annapolis focus reviewing 1864 maritime reciprocity statutes before sleep.",
                    "whole_life_pressure": "Facing Whitehall's Senior Crown Archivist tomorrow morning as inaugural Rotating Chair.",
                    "sensory_perceptions": {
                        "sight": "Yellow bedside lamp shining across Annapolis's bound 1864 treaty ledger.",
                        "hearing": "Quiet snow ticking against Halvorsen Manor's east guest-wing window.",
                        "touch_and_kinesthetics": "Crisp cotton pillow behind her shoulders.",
                        "smell": "Dried lavender and bitter vervain infusion.",
                        "taste": "Herbal tea.",
                    },
                    "triggered_memories": ["Debating maritime appropriations on the Maryland Senate floor."],
                    "emotions": {
                        "surface_emotion": "Composed senatorial readiness",
                        "hidden_underlying_emotion": "Quiet respect for how calm and unforced Halvorsen Manor feels under snow",
                    },
                    "needs": ["Sleep cleanly and command Monday's 8:40 AM sitting alongside Clara"],
                    "intentions": "Review Section Four of the 1864 reciprocity clauses once more and switch off her lamp.",
                    "internal_monologue": "Not a single locked door or restless shadow in this house. Tomorrow morning Dr. Alistair Finch discovers our Rotating Seven-House Council speaks with real steel.",
                    "offscreen_activity": "Margaret Fenwick reviews Annapolis's 1864 treaty clauses inside Halvorsen Manor's east guest room ahead of Monday's 8:40 AM meeting with Dr. Alistair Finch.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Warm cedar firelight glows across tall bookshelves while snow hushes dark panes. Unshielded CLARA leans effortlessly into Damian's warm palm, lifting both hands lightly to his dark linen collar with dry, radiant tenderness.\n\n"
                "CLARA\n"
                "Admit one absurd truth before you get overly poetic, Mr. Halvorsen: watching you stand silent beside Russell Dalton's refrigerator magnets with empty hands while a sixty-two-year-old orchardist told your brother to keep his wallet shut might be the single most attractive thing you have done all winter. Look what real craft builds when nobody forces the table. Come here. "
                + sc("M", "person_or_agent", "npc_clara", 25, {"location": "halvorsen_manor_library", "emotional": "calm_straightforward_warmth -> luminous_unhurried_desire"}, "Clara turns from civic vigilance into radiant, freely chosen adult closeness beside the hearth")
                + "\n\n"
                "Her fingertips glide warmly into the dark hair at his nape as she lifts onto her toes, meeting his mouth in a slow, lingering kiss rich with quiet heat and unhurried ease.\n\n"
                "CLARA\n"
                "Slow, love. Keep your hands warm right along my waist and ribs while this soft wool slips off my shoulder. Margaret Fenwick is asleep upstairs, Henrik banked the parlor grate, and London's Crown Archivist can wait behind January frost for ten more hours. Right now I want only your mouth tracing gently along my jaw and throat while the fire burns low. "
                + sc("M", "person_or_agent", "pc_damian", 25, {"location": "halvorsen_manor_library", "emotional": "sovereign_128_beat_honor_in_snow -> unarmored_devoted_warmth_season_4"}, "Damian meets unshielded Clara in patient, sensual restraint across 135 consecutive zero-compulsion beats")
                + "\n\n"
                "Amber firelight glides softly over warm skin as Damian's lips move unhurriedly from her mouth down the curve of her neck to the steady pulse resting above her collarbone, every caress patient and held in tender restraint while her breath warms his cheek and her palms curve softly along his back.\n\n"
                "CLARA\n"
                "Right there. Stay wholly close against me while cedar smoke drifts up the chimney and snow seals Mill Creek quiet until sunrise. Zero brass lockets resting cold between us, zero hollow parlor games, zero shortcuts left to outrun when honest work builds a roof worth staying under. Only warm skin, steady breath, your lips lingering softly along my collarbone, your fingers sliding gently through my hair, and two stubborn adults who earned every honest inch of this room. Hold me close until morning.\n\n"
                "Her mouth finds his again in slow, deep warmth as firelight softens the line of her shoulder and he draws her gently across the velvet cushions.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Morning arrives fast after a quiet, unarmored night: Senior Crown Archivist Dr. Alistair Finch and surveyor Philippa Grant await at the Blue Ridge Inn at 8:40 AM sharp.",
            "prompt": "How do you enter Monday morning's 8:40 AM diplomatic sitting at the Blue Ridge Inn beside Clara, Henrik, and Rotating Chair Margaret Fenwick?",
        },
    }

    # =========================================================================
    # BEAT 200: Whitehall in the Blue Ridge (Monday, Jan 11, 2027 | 8:40 AM)
    # =========================================================================
    move_200 = (
        "Ten hours and twenty-five minutes across the fade-to-black to eight-forty bright Monday "
        "morning inside the oak parlor of Bramwell's Blue Ridge Inn, I walk calmly past the "
        "frosted hearth beside unshielded Clara, Henrik, and Rotating Chair Margaret Fenwick with "
        "open hands and zero compulsion across one hundred and thirty-six straight beats. Catching "
        "the crisp hereditary chamomile-vervain aroma rising from two bone-china teacups as "
        "fifty-eight-year-old Senior Crown Archivist Dr. Alistair Finch and thirty-four-year-old "
        "surveyor Philippa Grant rise with impeccable Whitehall courtesy, I take my seat calmly and "
        "ask Dr. Finch mildly what urgent cable moved London's February appointment up by four weeks."
    )
    beat_200 = {
        "turn_metadata": {
            "beat_id": 200,
            "scene_title": "Whitehall in the Blue Ridge",
            "location_id": "loc_blue_ridge_inn_parlor",
            "in_world_timestamp": "2027-01-11T08:40:00Z",
            "in_world_day_label": "Monday, Jan 11, 2027 | 8:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 25 minutes",
            "calendar_check": "Advances monotonically +10h 25m from 2027-01-10T22:15:00Z (Beat 199) to 2027-01-11T08:40:00Z; bright Monday morning straight out of Beat 199's fade-to-black.",
            "why_cut_here": "Brings Season 4 Clock #1 live in person: Dr. Alistair Finch is razor-sharp, incorruptible, vervain-disciplined, and respects Bramwell's Nassau record (explicitly referencing Celeste Bain's 12-month bar probation!), yet drops the bombshell Washington treaty complaint targeting Bramwell's decentralized Rotating Council and Mill Creek's vervain watershed.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dr. Alistair Finch wants direct daylight verification of Halvorsen Manor's 84-acre springhouse easement and the Rotating Council's capacity to guard Mill Creek's watershed; Fenwick, Clara, and Henrik want Whitehall to respect American rotating sovereignty rather than reviving colonial oversight.",
                    "what_if_they_fail": "Finch triggers an adverse Crown-Admiralty compliance review clouding all seven 1864 American sanctuary treaties.",
                    "why_now": "An anonymous Washington treaty complaint citing Shenandoah Bio-Botanicals landed at Whitehall Friday, prompting Finch's early flight and his immediate 1:15 PM walk of the 84-acre springhouse trail.",
                },
                "value_charge_flip": "diplomatic_posture: routine_february_courtesy -> live_treaty_audit_today",
                "active_opposition_and_clock": "Overarching 45-day Crown-Admiralty inspection (`trg_london_privy_admiralty_archivist`) now live on Bramwell soil colliding directly with Shenandoah's 30-day patent claim.",
                "someone_behaves_badly": "Margaret Fenwick cuts sharply across Finch's Whitehall politeness when he questions whether a rotating chair without Baltimore's central office can enforce an 1864 watershed clause.",
            },
            "core_problem": "Unlike corrupt Hugh Albury or Grant Whitaker, Dr. Alistair Finch is genuinely incorruptible and strictly fair, which means clever bluffs fail completely, only airtight daylight proof and functioning seven-house governance will satisfy him.",
            "pressure_and_dilemma": "Showing Finch the snowy springhouse trail openly risks exposing any boundary flaw or biotech encroachment live before London; stalling his walk confirms the anonymous complaint's claim of local weakness.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SIX_WITH_AQUIFER,
                {
                    "trg_vervain_immunity_gate": (
                        "firing",
                        "Dr. Alistair Finch and Philippa Grant observe hereditary vervain discipline in bone china while Clara sits wholly unshielded across the linen.",
                    ),
                    "trg_london_privy_admiralty_archivist": (
                        "firing",
                        "Dr. Alistair Finch opens formal advance diplomatic inspection in Bramwell Crossing citing an anonymous Washington treaty complaint tying Shenandoah's patent raid to the new Rotating Council.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_alistair_finch": {
                    "knows": [
                        "Bramwell Crossing won Nassau's Dual-Bench Plenary cleanly, placing Hugh Albury without bail and Celeste Bain on realistic 12-month Bahamian Bar supervisory probation",
                        "Halvorsen Manor permanently dedicated 312 waterworks acres, 84 north-orchard public river-trail acres (396 total), and $700,000 in public endowments without forcing a single mortal mind across 136 beats",
                        "An anonymous Washington treaty filing reached Whitehall Friday claiming Shenandoah Bio-Botanicals is about to enclose Mill Creek's wild red vervain watershed because Bramwell's newly decentralized Rotating Council lacks unified enforcement",
                    ],
                    "falsely_believes": [
                        "That the anonymous Washington complaint might stem from genuine transatlantic treaty concern rather than distressed Bayshore investors weaponizing Whitehall"
                    ],
                    "hides": [
                        "London's original 1864 Admiralty parchment survey showing a carved Broad Arrow botanical-sanctuary benchmark inside Halvorsen Manor's springhouse culvert"
                    ],
                    "must_not_know": [
                        "That Isabel Morales is hours away from proving Bayshore's distressed maritime arbitrageurs funded Piedmont Bio-Ventures LP"
                    ],
                },
                "npc_philippa_grant": {
                    "knows": [
                        "Her rolled leather survey tube holds London's 1864 Admiralty hydrological map of Mill Creek's springhouse culvert",
                        "She is inspecting the physical stone markers at 1:15 PM sharp regardless of January snow",
                    ],
                    "falsely_believes": [
                        "That Virginia's county clerks probably paved over or lost the 1864 culvert benchmark decades ago"
                    ],
                    "hides": [
                        "Dry professional curiosity watching an unshielded twenty-five-year-old American archivist hold equal floor beside two centuries-old brothers"
                    ],
                    "must_not_know": [
                        "That Dr. Marcus Aldridge plans to walk the public river trail himself this afternoon"
                    ],
                },
                "npc_margaret_fenwick": {
                    "knows": [
                        "Whitehall already heard about Graham Pinckney's hesitation and Shenandoah's creek-bed filing",
                        "She must hold Rotating Seven-House sovereignty firmly without letting Finch provoke her into sounding defensive",
                    ],
                    "falsely_believes": [
                        "That Finch is trying to reassert London Chancery guardianship over the seven American houses"
                    ],
                    "hides": [
                        "Sharp political irritation realizing somebody leaked the council's fragility before her first week in the chair ended"
                    ],
                    "must_not_know": [
                        "That Finch carries an 1864 Kew Gardens Botanical Codicil inside his locked leather pouch"
                    ],
                },
            },
            "cause_and_effect": "Beat 199 (Clara and Damian anchored themselves through a quiet unarmored night) -> Because Dr. Alistair Finch confronts them at 8:40 AM with the anonymous Washington treaty complaint tying Shenandoah's biotech raid directly to the new Rotating Council -> Both Season 4 clocks fuse openly as Finch sets a 1:15 PM physical inspection of Halvorsen Manor's 84-acre springhouse trail.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair_finch",
                    "obvious_cliche_reaction": "Act like a snobbish colonial villain threatening to seize Halvorsen Manor.",
                    "original_chosen_reaction": "Praise Bramwell's spotless Nassau Dual-Bench conduct and Celeste Bain's fair probation with sincere scholarly precision, then calmly lay out why corporate biotech patenting on a treaty watershed poses a lethal structural problem under 1864 neutrality rules.",
                    "new_light_reframe": "Establishes Finch as a formidable, principled diplomatic counterweight, not a cartoon enemy.",
                    "voice_fingerprint_check": "Dry, exact Oxford/Whitehall archivist cadence.",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "obvious_cliche_reaction": "Bow politely to London's diplomatic rank.",
                    "original_chosen_reaction": "Push back crisp and senatorial, making clear Annapolis and six sister ports did not retire Baltimore's permanent gavel just to let Whitehall inspect their books off an anonymous Washington rumor.",
                    "new_light_reframe": "Gives the Rotating Council real dignity while preserving genuine diplomatic tension.",
                    "voice_fingerprint_check": "Crisp, seasoned former Maryland senator cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant recognition that Finch is ten times sharper than Hugh Albury because Finch cannot be bought, shamed, or baited.",
                    "whole_life_pressure": "Both Season 4 clocks snapping cleanly together inside the same parlor where Grant Whitaker once offered $12M.",
                    "sensory_perceptions": {
                        "sight": "Dr. Alistair Finch's spotless tweed cuff resting beside a royal-waxed London portfolio and Philippa Grant's rolled brass-capped survey tube.",
                        "hearing": "Bone china clinking softly as Fenwick parries Finch's dry English cadence.",
                        "touch_and_kinesthetics": "Warmth of morning coffee fading against crisp January parlor chill.",
                        "smell": "Chamomile-vervain tea, beeswax polish, and cedar smoke faint on his own wool collar.",
                        "taste": "Clean dark coffee.",
                    },
                    "triggered_memories": ["Sitting at this exact oak table in Beat 86 listening to Grant Whitaker sip vervain tisane and call Clara a temporary season."],
                    "emotions": {
                        "surface_emotion": "Dry, appreciative alertness",
                        "hidden_underlying_emotion": "Sharp strategic respect recognizing a truly principled adversary",
                    },
                    "needs": ["Spot who fed Whitehall Friday's anonymous complaint and prepare the 84-acre springhouse walk at 1:15 PM"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Deep archival fairness mixed with strict treaty unsentimentality; admires discipline yet never waives a clause.",
                    "whole_life_pressure": "Whitehall's Crown-Admiralty Commission expecting a formal preliminary cable before Friday.",
                    "sensory_perceptions": {
                        "sight": "Unshielded Clara Reid meeting his gaze cleanly without a flicker of deference beside two composed brothers.",
                        "hearing": "Margaret Fenwick defending American rotating autonomy with crisp senatorial force.",
                        "touch_and_kinesthetics": "Warm bone-china teacup balanced lightly between dry scholar's fingers.",
                        "smell": "Chamomile-vervain infusion and hearth oak.",
                        "taste": "Bitter vervain leaf.",
                    },
                    "triggered_memories": ["Reading Senior Justice Malcolm Rolle's immaculate January 4 Dual-Bench transcript on the Heathrow flight."],
                    "emotions": {
                        "surface_emotion": "Urbane Whitehall courtesy",
                        "hidden_underlying_emotion": "Genuine fascination evaluating whether Bramwell's zero-compulsion covenant can survive modern corporate patent warfare",
                    },
                    "needs": ["Inspect the 84-acre north-orchard springhouse trail physically at 1:15 PM alongside Philippa Grant's 1864 survey"],
                    "intentions": "Clarify Whitehall's neutral mandate, name the anonymous Washington complaint frankly, and walk the springhouse trail after lunch.",
                    "internal_monologue": "Well now. No theatrical bravado, no nervous flattery, and an unshielded twenty-five-year-old archivist who looks calmer than half my London committee. Still, an 1864 watershed neutrality breach is no small matter; let us see what Philippa finds under the springhouse ice at one-fifteen.",
                },
                {
                    "character_id": "npc_philippa_grant",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp surveyor's skepticism preferring physical stone benchmarks over polite parlor speeches.",
                    "whole_life_pressure": "Calibrating her optical transit for freezing Blue Ridge air before 1:15 PM.",
                    "sensory_perceptions": {
                        "sight": "Henrik Halvorsen's steady posture favoring his scarred left shoulder subtly under dark wool.",
                        "hearing": "Clara citing Bramwell's 396 public acres and $700,000 endowments with effortless precision.",
                        "touch_and_kinesthetics": "Cool brass cap of her leather map tube resting across her lap.",
                        "smell": "Vervain tea and crisp winter snow outside the tall parlor panes.",
                        "taste": "Dry chamomile.",
                    },
                    "triggered_memories": ["Cross-checking 1864 Admiralty drainage charts in Kew Gardens before flying west."],
                    "emotions": {
                        "surface_emotion": "Crisp, observant neutrality",
                        "hidden_underlying_emotion": "Quiet admiration for Clara's archival sharpness",
                    },
                    "needs": ["Locate the original 1864 springhouse benchmark cleanly at 1:15 PM"],
                    "intentions": "Keep notes sparse, confirm Julian Brooks's presence for the afternoon walk, and inspect the physical stone.",
                    "internal_monologue": "Nice parlor manners from both sides, yet limestone does not lie. At one-fifteen we see whether the 1864 springhouse culvert still matches Whitehall's map.",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Protective senatorial pride over her six-day-old Rotating Seven-House Council.",
                    "whole_life_pressure": "Keeping Graham Pinckney and Eleanor Marsh aligned while Whitehall inspects Bramwell.",
                    "sensory_perceptions": {
                        "sight": "Finch's matte royal-waxed London portfolio lying beside bone china.",
                        "hearing": "Finch commending Justice Rolle's Nassau ruling smoothly before slipping in the Washington complaint.",
                        "touch_and_kinesthetics": "Warm wool sleeves straight over her crossed wrists.",
                        "smell": "Bitter vervain and pine hearth smoke.",
                        "taste": "Strong black coffee.",
                    },
                    "triggered_memories": ["Taking the inaugural six-month rotating gavel six mornings ago in Nassau."],
                    "emotions": {
                        "surface_emotion": "Steely senatorial poise",
                        "hidden_underlying_emotion": "Cold suspicion over who in Washington timed an anonymous Whitehall complaint to match Aldridge's filing",
                    },
                    "needs": ["Keep Finch strictly inside diplomatic audit boundaries while backing Clara on the springhouse trail"],
                    "intentions": "Challenge the anonymous Washington filing cleanly and join the 1:15 PM springhouse walk.",
                    "internal_monologue": "Anonymous Washington treaty complaint landing at Whitehall the exact morning Marcus Aldridge hits Mill Creek? That is not coincidence, Dr. Finch, and Isabel Morales is already chewing through their corporate returns.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-headed morning calm straight out of Beat 199's unarmored warmth, utterly unintimidated by Whitehall polish.",
                    "whole_life_pressure": "Hosting Finch on the 84-acre springhouse trail at 1:15 PM while tracking Isabel's Washington donor trace.",
                    "sensory_perceptions": {
                        "sight": "Sunlight glinting off snow outside the exact parlor window where Grant Whitaker once parked black SUVs.",
                        "hearing": "Dr. Finch citing Celeste Bain's 12-month bar probation and Bramwell's 396 public acres with dry accuracy.",
                        "touch_and_kinesthetics": "Warm cotton shirt cuffs neat beneath her wool blazer.",
                        "smell": "Chamomile-vervain and winter oak.",
                        "taste": "Fresh roasted coffee.",
                    },
                    "triggered_memories": ["Standing on Nassau's quay hearing Nigel Pemberton say Dr. Alistair Finch would arrive looking for clean daylight books."],
                    "emotions": {
                        "surface_emotion": "Cool, hospitable precision",
                        "hidden_underlying_emotion": "Quiet realization that Finch could become an extraordinary ally if they prove the complaint is a corporate setup",
                    },
                    "needs": ["Show Finch every inch of the 84-acre springhouse trail openly at 1:15 PM with Julian Brooks present"],
                    "intentions": "Welcome the 1:15 PM walk cleanly and note the exact wording of the 1864 watershed neutrality clause.",
                    "internal_monologue": "He is not Hugh Albury and he is not Grant Whitaker. He read Justice Rolle's verdict word for word, respected Celeste Bain's probation, and actually cares whether the treaty watershed holds. Show him every stone at one-fifteen.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_russell_dalton",
                    "entity_type": "human",
                    "unconscious_effects": "Focused mountain determination refusing to let a Roanoke lab cheat his family.",
                    "whole_life_pressure": "Sitting inside his cousin Dale's Roanoke law office before driving Martha-Anne to her Tuesday appointment.",
                    "sensory_perceptions": {
                        "sight": "His cousin Dale underlining Clause 11 in sharp red ink.",
                        "hearing": "Roanoke courthouse bells chiming nine across Franklin Road.",
                        "touch_and_kinesthetics": "Worn wool cap resting on his knee.",
                        "smell": "Old law books and office coffee.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Clara and Sheriff Harlan leaving both folders cleanly on his linoleum table without demanding a signature."],
                    "emotions": {
                        "surface_emotion": "Grim resolve",
                        "hidden_underlying_emotion": "Deep anger turning into clean legal readiness",
                    },
                    "needs": ["Draft a formal Virginia rescission notice for material non-disclosure on Shenandoah's lease"],
                    "intentions": "Sign Dale's rescission notice cleanly and carry it straight into Magistrate Fletcher's courtroom Thursday.",
                    "internal_monologue": "Dale says Clause Eleven is textbook fraudulent inducement under Virginia agricultural contract law. Wait until Dr. Marcus Aldridge sees me walk through that courtroom door Thursday afternoon.",
                    "offscreen_activity": "Russell Dalton meets his cousin-attorney in Roanoke and begins drafting a formal Virginia rescission notice challenging Shenandoah's concealed Clause 11 option.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. BLUE RIDGE INN PRIVATE PARLOR - MORNING\n\n"
                "Crisp January sun hits white linen and bone-china cups steaming chamomile-vervain. Senior Crown Archivist DR. ALISTAIR FINCH, fifty-eight, and surveyor PHILIPPA GRANT, thirty-four, greet Damian, unshielded CLARA, HENRIK, and MARGARET FENWICK.\n\n"
                "ALISTAIR FINCH\n"
                "Good morning, Senator Fenwick, Miss Reid, gentlemen. First, Whitehall's ungrudging admiration for your Nassau Dual-Bench sitting. Justice Rolle's docket landed on my desk spotless: three hundred ninety-six permanent public acres across waterworks and river trail, seven hundred thousand public conservation dollars, Hugh Albury held without bail, Celeste Bain serving a fair twelve-month bar probation, and not one coerced mind on record. "
                + sc("W", "person_or_agent", "npc_alistair_finch", 50, {"location": "blue_ridge_inn_parlor", "age": 58, "role": "senior_crown_archivist_london_admiralty_commission", "vervain_protected": True, "emotional": "urbane_whitehall_courtesy"}, "Senior Crown Archivist Dr. Alistair Finch opens formal advance diplomatic inspection in Bramwell Crossing")
                + "\n\n"
                "MARGARET FENWICK\n"
                "Flattering summary, Dr. Finch, though London archivists rarely board Heathrow flights four weeks ahead of February solely to hand out compliments.\n\n"
                "ALISTAIR FINCH\n"
                "Quite right, Senator. Friday morning an anonymous Washington treaty petition reached our Commission citing Shenandoah Bio-Botanicals' creek-bed sampling claim and Saturday's fourteen-day aquifer writ. Under Article Seven of the eighteen sixty-four Crown-Maritime Neutrality Clause, no private commercial syndicate may enclose or patent the natural botanical shield of a treaty watershed. The petition alleges Baltimore's newly decentralized Rotating Council lacks unified teeth to stop corporate enclosure. "
                + sc("N", "rule_or_effect", "trg_london_privy_admiralty_archivist", 25, {"activation_status": "firing", "intensity_level": "finch_confronts_rotating_council_over_anonymous_washington_treaty_complaint"}, "Dr. Alistair Finch reveals an anonymous Washington complaint tying Shenandoah's patent raid to the Rotating Council's decentralization", trigger_id="trg_london_privy_admiralty_archivist")
                + "\n\n"
                "MARGARET FENWICK\n"
                "An anonymous Washington filing landing at Whitehall the exact hour a Roanoke biotech firm serves our clerk? You cannot seriously let an unsigned lobbyist memo question seven sovereign American charters, Doctor.\n\n"
                "ALISTAIR FINCH\n"
                "I accept zero unsigned memos on faith, Senator; that is precisely why I flew west instead of issuing a London stay from behind a desk. My colleague Miss Grant brought Whitehall's original eighteen sixty-four Admiralty hydrological survey of Mill Creek.\n\n"
                "PHILIPPA GRANT\n"
                "One-fifteen sharp on Halvorsen Manor's eighty-four-acre north-orchard springhouse trail, Miss Reid. Snow boots recommended; we verify the physical stone boundary, cedar posts, and aquifer culvert straight against Whitehall's original eighteen sixty-four survey before our Commission drafts a single diplomatic line. "
                + sc("W", "person_or_agent", "npc_philippa_grant", 25, {"location": "blue_ridge_inn_parlor", "age": 34, "role": "crown_admiralty_treaty_surveyor_london", "vervain_protected": True, "emotional": "crisp_observant_neutrality"}, "Crown-Admiralty surveyor Philippa Grant sets a 1:15 PM physical inspection of the 84-acre springhouse culvert")
                + "\n\n"
                "HENRIK\n"
                "Our springhouse path has stood open to every neighbor in Bramwell Crossing since Monday afternoon, Miss Grant. You will find zero locked gates and zero buried records under our snow.\n\n"
                "CLARA\n"
                "Every stone on our trail stands open in broad daylight, Miss Grant. Chief Chemist Julian Brooks joins us at one-fifteen, and by dusk our local five-paper bureau may have an interesting answer regarding who wrote that anonymous Washington letter."
            )
        },
        "player_handoff": {
            "active_dilemma": "Incorruptible Senior Crown Archivist Dr. Alistair Finch arrived four weeks early over an anonymous Washington treaty complaint tying Shenandoah's patent claim to the Rotating Council's strength, and inspects the 84-acre springhouse culvert at 1:15 PM.",
            "prompt": "How do you conduct the 1:15 PM snowy inspection along Halvorsen Manor's public 84-acre springhouse trail with Finch, Grant, Fenwick, and Julian Brooks?",
        },
    }

    return [
        (move_197, beat_197),
        (move_198, beat_198),
        (move_199, beat_199),
        (move_200, beat_200),
    ]


def _build_chunk_15_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 201-204 (The Culvert Stone of Sixty-Four, Five Mastheads and a Washington Donor, The Crown Compliance Bench, The Hydrologist's Sample)."""

    # =========================================================================
    # BEAT 201: The Culvert Stone of Sixty-Four (Monday, Jan 11, 2027 | 1:15 PM)
    # =========================================================================
    move_201 = (
        "Four hours and thirty-five minutes later at one-fifteen crisp Monday afternoon along "
        "Halvorsen Manor's snow-draped eighty-four-acre north-orchard public river trail, I walk "
        "unhurriedly beside unshielded Clara, Henrik, Margaret Fenwick, and Julian Brooks with "
        "empty hands and zero compulsion across one hundred and thirty-seven straight beats as "
        "Senior Crown Archivist Dr. Alistair Finch and surveyor Philippa Grant inspect our newly "
        "opened cedar posts and the eighteen sixty-four limestone springhouse culvert. Watching "
        "Grant chip clear creek ice off the lintel beside Julian's portable spectrometer, I go "
        "quietly still as two uninvited boots crunch straight up our newly public trail behind us."
    )
    beat_201 = {
        "turn_metadata": {
            "beat_id": 201,
            "scene_title": "The Culvert Stone of Sixty-Four",
            "location_id": "loc_north_orchard_springhouse_trail",
            "in_world_timestamp": "2027-01-11T13:15:00Z",
            "in_world_day_label": "Monday, Jan 11, 2027 | 1:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 35 minutes",
            "calendar_check": "Advances monotonically +4h 35m from 2027-01-11T08:40:00Z (Beat 200) to 2027-01-11T13:15:00Z; Monday afternoon on Halvorsen Manor's 84-acre public river-trail easement.",
            "why_cut_here": "Uncovers an authentic 1864 Crown-Admiralty Broad Arrow botanical benchmark under ice inside the springhouse culvert proving Mill Creek's vervain aquifer originates on Halvorsen's easement, immediately interrupted by Dr. Marcus Aldridge and Diane Kellerman lawfully walking the newly public trail to film the springhouse and greet Finch by name.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Finch and Grant want physical verification of Whitehall's 1864 hydrological benchmark; Aldridge and Kellerman want public trail documentation of the springhouse outfall for Thursday's aquifer writ while signaling to Finch that Bramwell's easement sits wide open to corporate biotech.",
                    "what_if_they_fail": "Shenandoah uses public-trail access to prove the springhouse aquifer is unguarded public domain while Finch flags an Article Seven neutrality breach.",
                    "why_now": "Both Season 4 antagonists physically converge at the exact 1864 limestone springhouse culvert three days before Magistrate Fletcher's Thursday hearing.",
                },
                "value_charge_flip": "easement_discovery: historical_leverage -> live_public_trail_ambush",
                "active_opposition_and_clock": "Permanent 84-acre Public River-Trail Easement lawfully permits Aldridge and Kellerman to walk right up to the springhouse stone under Finch's own eyes.",
                "someone_behaves_badly": "Dr. Marcus Aldridge cheerfully films the 1864 springhouse stone on his tablet while addressing Dr. Alistair Finch by full diplomatic title, deliberately testing whether Henrik or Damian will lose their composure.",
            },
            "core_problem": "Halvorsen Manor's permanent 84-acre public easement carries a real, irreversible trade-off: ordinary neighbors can walk the river safely, yet corporate adversaries can lawfully hike right up to the springhouse stone with cameras.",
            "pressure_and_dilemma": "Ordering Aldridge off a permanent public river trail violates Season 3's recorded Dual-Bench easement right in front of London's Senior Crown Archivist; letting him film the Broad Arrow stone gives Kellerman fresh hydrological ammunition for Thursday.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SIX_WITH_AQUIFER,
                {
                    "trg_1864_sanctuary_reciprocity_seal": (
                        "firing",
                        "Philippa Grant uncovers an 1864 Crown-Admiralty Broad Arrow botanical benchmark inside the springhouse culvert confirming Mill Creek's vervain aquifer originates within the easement.",
                    ),
                    "trg_london_privy_admiralty_archivist": (
                        "firing",
                        "Finch witnesses Aldridge and Kellerman exploiting Bramwell's public river trail firsthand, confirming why Whitehall must convene a formal compliance review.",
                    ),
                    "trg_mill_creek_aquifer_patent_injunction": (
                        "firing",
                        "Aldridge documents the springhouse aquifer headwaters live on tablet ahead of Thursday's hearing.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_philippa_grant": {
                    "knows": [
                        "The 1864 Crown-Admiralty Broad Arrow and Kew botanical benchmark sits intact beneath winter ice on the springhouse lintel",
                        "Mill Creek's wild red vervain aquifer originates right inside this springhouse basin, upstream of Russell Dalton's parcel",
                    ],
                    "falsely_believes": [
                        "None; purely empirical hydrological verification"
                    ],
                    "hides": [
                        "Sharp professional alarm watching Dr. Marcus Aldridge know Dr. Finch's exact London title on sight"
                    ],
                    "must_not_know": [
                        "That Piedmont Bio-Ventures LP's London arbitrageur leaked Finch's schedule directly to Aldridge"
                    ],
                },
                "npc_alistair_finch": {
                    "knows": [
                        "The springhouse Broad Arrow confirms Article Seven watershed neutrality directly covers Halvorsen Manor's 84-acre easement",
                        "Dr. Marcus Aldridge somehow knew his exact London title despite Finch's advance itinerary staying off diplomatic wires",
                    ],
                    "falsely_believes": [
                        "That Aldridge's Washington lobbyists simply tracked public Heathrow press notes"
                    ],
                    "hides": [
                        "Cold Oxford displeasure at being greeted familiarly by a private pharmaceutical salesman on an active treaty inspection"
                    ],
                    "must_not_know": [
                        "Isabel Morales's breaking Delaware/Nassau corporate trace linking Aldridge's backers to Bayshore receivership losers"
                    ],
                },
                "npc_marcus_aldridge": {
                    "knows": [
                        "Walking strictly on the newly public 84-acre river trail breaks zero Virginia trespass law",
                        "Filming the springhouse headwaters strengthens Diane Kellerman's continuous-aquifer hydrology argument for Thursday",
                    ],
                    "falsely_believes": [
                        "That greeting London's Crown Archivist smoothly will intimidate Bramwell's local archivists into negotiating a private licensing deal"
                    ],
                    "hides": [
                        "His Washington backer's urgent Sunday night text telling him Finch flew in early"
                    ],
                    "must_not_know": [
                        "Supernatural vervain immunity mechanics or that Russell Dalton is in Roanoke voiding Clause 11 right now"
                    ],
                },
            },
            "cause_and_effect": "Beat 200 (Finch scheduled a 1:15 PM physical inspection of the 84-acre springhouse trail) -> Because Grant uncovers the 1864 Broad Arrow benchmark right as Aldridge and Kellerman hike up the public trail and greet Finch by name -> Finch notices the suspicious timing while Clara realizes Isabel's 5:30 PM newsroom donor trace will blow the Washington connection wide open.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Physically shove Aldridge's tablet down and threaten him off the estate.",
                    "original_chosen_reaction": "Stand calm beside his scarred shoulder, politely remind Aldridge that public trails stay strictly inside the cedar posts, and invite him to enjoy the snow while Julian logs the 1864 benchmark.",
                    "new_light_reframe": "Demonstrates ironclad post-Season-3 maturity straight in front of Finch's notebook.",
                    "voice_fingerprint_check": "Dry, granite-calm Halvorsen elder poise.",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "obvious_cliche_reaction": "Warmly chat with Aldridge as a fellow modern professional.",
                    "original_chosen_reaction": "Slice Aldridge's breezy greeting down with arctic Whitehall politeness, asking mildly how a Roanoke botanist happened to learn an unpublished Crown Archivist arrival date.",
                    "new_light_reframe": "Signals Finch's sharp integrity: he dislikes corporate opportunists manipulating Whitehall just as much as sloppy treaties.",
                    "voice_fingerprint_check": "Razor-dry British civil service chill.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp strategic amusement catching Aldridge's subtle slip knowing Finch's exact arrival before any public notice ran.",
                    "whole_life_pressure": "137 consecutive zero-compulsion beats holding completely clean under both London's and Shenandoah's eyes.",
                    "sensory_perceptions": {
                        "sight": "Chiseled 1864 Crown Broad Arrow glistening wet beneath chipped ice on the springhouse lintel while Aldridge lifts an aluminum tablet ten feet down the public trail.",
                        "hearing": "Finch's dry Oxford chill cutting cleanly through Aldridge's breezy greeting.",
                        "touch_and_kinesthetics": "Crisp snow crunching beneath steady boots while his hands stay relaxed in his coat pockets.",
                        "smell": "Cold limestone spring water, winter cedar, and chamomile-vervain from Finch's collar.",
                        "taste": "Icy mountain air.",
                    },
                    "triggered_memories": ["Watching Henrik say on Beat 188 that Mrs. Holloway's grandson waved peacefully from this exact public trail."],
                    "emotions": {
                        "surface_emotion": "Dry, unruffled watchfulness",
                        "hidden_underlying_emotion": "Quiet delight seeing Finch immediately clock Aldridge's suspicious familiarity",
                    },
                    "needs": ["Keep the public trail open strictly by the book and get straight to Isabel's newsroom at 5:30 PM"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_philippa_grant",
                    "entity_type": "human",
                    "unconscious_effects": "Field-surveyor satisfaction confirming an 1864 parchment coordinate down to the exact stone inch.",
                    "whole_life_pressure": "Documenting exact GPS elevation and mineral outflow before dusk drops below twenty degrees.",
                    "sensory_perceptions": {
                        "sight": "Crisp three-line Broad Arrow and '1864 K.B.S.' cut deep into wet Virginia limestone.",
                        "hearing": "Julian Brooks verifying the springhead's trace-antimony limestone chemistry aloud.",
                        "touch_and_kinesthetics": "Cold brass ice-pick handle vibrating slightly in her gloved hand.",
                        "smell": "Fresh mineral spring water and cold pine.",
                        "taste": "Cold clean air.",
                    },
                    "triggered_memories": ["Studying Kew Botanical Survey stone marks in London's Admiralty archives last Tuesday."],
                    "emotions": {
                        "surface_emotion": "Crisp scientific focus",
                        "hidden_underlying_emotion": "Sharp disdain for corporate lawyers trampling snow around a historic hydrological stone",
                    },
                    "needs": ["Photograph the Broad Arrow benchmark cleanly alongside Julian Brooks's scale bar"],
                    "intentions": "Complete her stone rubbing cleanly and report the upstream aquifer origin to Finch.",
                    "internal_monologue": "Exact match to the 1864 Kew Botanical Survey mark. Mill Creek's vervain spring rises right here inside Halvorsen's public easement, upstream of Russell Dalton's bank. And how on earth did Dr. Marcus Aldridge know Dr. Finch's name before we even checked into town?",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Whitehall radar sharpening instantly the second an American biotech executive drops his unpublished diplomatic title.",
                    "whole_life_pressure": "Deciding whether to open a formal 21-day Crown Compliance Bench tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Henrik Halvorsen staying perfectly polite while Aldridge films right up to the cedar trail posts.",
                        "hearing": "Kellerman smoothly citing public river-trail access rights.",
                        "touch_and_kinesthetics": "Cold ivory-handled walking stick planted steady in packed snow.",
                        "smell": "Wet limestone and cold pine.",
                        "taste": "Bitter vervain pastille.",
                    },
                    "triggered_memories": ["Friday morning's suspiciously timed anonymous Washington petition landing on his London desk."],
                    "emotions": {
                        "surface_emotion": "Glacial Whitehall politeness",
                        "hidden_underlying_emotion": "Cold conviction that somebody is playing both sides of the Atlantic, requiring a formal 21-day compliance docket tomorrow",
                    },
                    "needs": ["Keep diplomatic neutrality intact while summoning all seven houses for formal review tomorrow at 10:00 AM"],
                    "intentions": "Freeze Aldridge out politely, verify Grant's Broad Arrow rubbing, and set Tuesday's 10:00 AM Archive session.",
                    "internal_monologue": "Halvorsen Manor honored every inch of its public trail even under blatant provocation, yet Aldridge knew my name before Whitehall even issued a press note. Tomorrow at ten sharp inside Founders' Archive, both the Rotating Council and this watershed go onto a formal twenty-one-day compliance clock.",
                },
                {
                    "character_id": "npc_marcus_aldridge",
                    "entity_type": "human",
                    "unconscious_effects": "Slight overconfidence misjudging Finch's Whitehall frost for routine British reserve.",
                    "whole_life_pressure": "Delivering continuous-aquifer visual proof to Raymond Cho before Thursday's hearing.",
                    "sensory_perceptions": {
                        "sight": "Freshly exposed carved limestone lintel feeding directly down toward Dalton's lower creek bed.",
                        "hearing": "Finch's arctic voice cutting clean through his polite greeting.",
                        "touch_and_kinesthetics": "Cold wind stiffening his ungloved thumb on the tablet bezel.",
                        "smell": "Snowmelt and wet ironstone.",
                        "taste": "Peppermint gum.",
                    },
                    "triggered_memories": ["His Washington syndicate lead emailing him Sunday night: 'Finch is on the ground early; show him the trail is open.'"],
                    "emotions": {
                        "surface_emotion": "Smooth corporate affability",
                        "hidden_underlying_emotion": "Faint sting realizing he overplayed his hand naming Finch too casually",
                    },
                    "needs": ["Finish filming strictly from the public cedar path and withdraw before Sheriff Harlan arrives"],
                    "intentions": "Pocket his footage cleanly, let Kellerman note the public trail status, and head back to Roanoke.",
                    "internal_monologue": "Wrong tone with the Englishman, noted. Still, we stayed dead center on Bramwell's brand-new public trail and captured the exact springhouse headwaters feeding Russell's creek. Thursday afternoon belongs to Diane.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Razor archival perception connecting Philippa Grant's Broad Arrow straight to Aldridge's slip.",
                    "whole_life_pressure": "Meeting Isabel Morales at the Chronicle newsroom at 5:30 PM for Piedmont Bio-Ventures LP's donor list.",
                    "sensory_perceptions": {
                        "sight": "Margaret Fenwick watching Finch's face darken slightly at Aldridge's greeting.",
                        "hearing": "Julian Brooks noting the springhead's trace mineral signature matches Vault Two's herbarium record.",
                        "touch_and_kinesthetics": "Warm wool scarf tucked neatly around her unshielded throat.",
                        "smell": "Cold spring stone and cedar posts.",
                        "taste": "Crisp snow air.",
                    },
                    "triggered_memories": ["Watching Isabel Morales refuse every embargo across three seasons."],
                    "emotions": {
                        "surface_emotion": "Dry, composed steadiness",
                        "hidden_underlying_emotion": "Electric excitement realizing Aldridge just accidentally proved to Finch that Whitehall is being played",
                    },
                    "needs": ["Keep Finch's inspection spotless and get to Isabel's newsroom at 5:30 PM"],
                    "intentions": "Note the Broad Arrow discovery cleanly and invite Finch to review tomorrow morning's seven-house sitting.",
                    "internal_monologue": "Thank you, Dr. Aldridge. Greeting Dr. Finch by title on a snowy trail just convinced London far better than any speech of ours that Friday's anonymous Washington petition came straight out of Shenandoah's orbit.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce five-paper investigative triumph finishing her corporate donor matrix.",
                    "whole_life_pressure": "Tuesday morning regional front-page print deadline across five Atlantic papers.",
                    "sensory_perceptions": {
                        "sight": "Three red lines linking Piedmont Bio-Ventures LP directly to former Dominion minority bondholders and a London maritime arbitrageur.",
                        "hearing": "Martin Galloway clicking his office landline shut across her layout desk.",
                        "touch_and_kinesthetics": "Warm brass desk lamp glowing over fresh corporate charts.",
                        "smell": "Newsprint ink and hot black coffee.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Breaking Grant Whitaker's Tidewater Reserve clearing code on Thanksgiving night."],
                    "emotions": {
                        "surface_emotion": "Incandescent journalistic sharpness",
                        "hidden_underlying_emotion": "Quiet steel ready to shut down any diplomat or former senator who asks her to hold the story",
                    },
                    "needs": ["Lay the verified corporate donor tree cleanly in front of Clara and Galloway at 5:30 PM before locking tomorrow's front page"],
                    "intentions": "Brief Clara and Galloway on public-record facts at 5:30 PM and defend her editorial independence unconditionally.",
                    "internal_monologue": "Two former Dominion bondholders and a London maritime arbitrageur burned in Bayshore's Nassau receivership. Every single line verified across two jurisdictions, and nobody on earth is burying tomorrow's front page.",
                    "offscreen_activity": "Isabel locks final second-source verification on Piedmont Bio-Ventures LP's investors alongside Martin Galloway's trace of the Richmond agricultural clerk who leaked Bramwell's soil coordinates.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NORTH-ORCHARD SPRINGHOUSE TRAIL - AFTERNOON\n\n"
                "PHILIPPA GRANT chips creek ice cleanly off the 1864 limestone springhouse lintel beside JULIAN BROOKS's spectrometer as DR. ALISTAIR FINCH, MARGARET FENWICK, unshielded CLARA, HENRIK, and Damian watch. Ten feet down the cedar-staked public trail, MARCUS ALDRIDGE lifts an aluminum tablet beside DIANE KELLERMAN.\n\n"
                "PHILIPPA GRANT\n"
                "Intact to the millimeter, Dr. Finch: an eighteen sixty-four Crown-Admiralty Broad Arrow paired with the Kew Botanical Survey stamp. Combined with Mr. Brooks's springhead assay, Mill Creek's wild red vervain aquifer unambiguously originates right inside Halvorsen Manor's eighty-four-acre easement, upstream of Russell Dalton's creek bed. "
                + sc("W", "object", "obj_1864_springhouse_broad_arrow", 50, {"ownership_possession": "bramwell_public_river_trail_easement", "spatial_location": "north_orchard_springhouse_trail", "physical_condition": "intact_1864_crown_admiralty_broad_arrow_and_kew_botanical_survey_mark"}, "Philippa Grant uncovers an intact 1864 Crown-Admiralty Broad Arrow and Kew Botanical Survey benchmark proving the red vervain aquifer originates inside Halvorsen's springhouse easement")
                + "\n\n"
                "MARCUS ALDRIDGE\n"
                "Splendid afternoon for snow boots, Dr. Alistair Finch! Forgive intruding on Whitehall's walk; since Halvorsen Manor kindly dedicated eighty-four permanent public acres last Monday, Diane and I are simply documenting open hydrological flow strictly from inside the public cedar posts.\n\n"
                "HENRIK\n"
                "Welcome to the public trail, Dr. Aldridge. Keep both boots cleanly inside the cedar markers and mind the ice by the footbridge.\n\n"
                "ALISTAIR FINCH fixes Aldridge with glacial Oxford stillness without shifting an inch.\n\n"
                "ALISTAIR FINCH\n"
                "Extraordinary coincidence, Dr. Aldridge. Whitehall published neither my Heathrow flight manifest nor my Virginia itinerary, yet a Roanoke botanist greets me by full title on a snowy creek bank. How wonderfully well-connected your pharmaceutical investors must be. "
                + sc("M", "person_or_agent", "npc_alistair_finch", 25, {"knowledge_gained": "aldridge_knew_unpublished_whitehall_arrival_and_springhouse_originates_vervain_aquifer", "emotional": "urbane_whitehall_courtesy -> glacial_whitehall_scrutiny"}, "Dr. Alistair Finch catches Aldridge knowing his unpublished arrival schedule while confirming the springhouse's 1864 Broad Arrow")
                + "\n\n"
                "DIANE KELLERMAN\n"
                "Merely diligent reading of regional press wires, Doctor. We have our hydrological video cleanly from public ground without stepping one millimeter beyond your cedar posts, Marcus; let us not delay Thursday's brief.\n\n"
                "Aldridge pockets his tablet smoothly and hikes back down the snowy trail. MARGARET FENWICK watches them vanish through bare sycamores.\n\n"
                "MARGARET FENWICK\n"
                "Our newly public trail let corporate lawyers film straight past your springhouse stone, Henrik, and Aldridge just tipped his Washington hand right under Whitehall's nose. Somebody across the Atlantic handed a Roanoke botanist your unpublished Heathrow schedule before breakfast.\n\n"
                "JULIAN BROOKS\n"
                "Meanwhile, my portable XRF confirms this springhouse limestone holds the exact trace mineral signature logged inside Vault Two's herbarium tray, Dr. Finch. That proves Mill Creek's vervain watershed begins right here.\n\n"
                "ALISTAIR FINCH\n"
                "Which leaves both questions starkly open, Senator. Ten o'clock sharp tomorrow morning inside Founders' Archive Reading Room with all seven houses connected live. Until then, Miss Reid, do bring whatever your five-paper reporter uncovers tonight."
            )
        },
        "player_handoff": {
            "active_dilemma": "Philippa Grant confirmed an intact 1864 Crown-Admiralty Broad Arrow proving Mill Creek's vervain aquifer starts inside the springhouse easement, just as Aldridge legally walked the public trail to film it and inadvertently tipped Finch off to his Washington links.",
            "prompt": "What do you bring to Isabel Morales's five-paper Chronicle newsroom at 5:30 PM dusk to uncover who financed Shenandoah Bio-Botanicals?",
        },
    }

    # =========================================================================
    # BEAT 202: Five Mastheads and a Washington Donor (Monday, Jan 11, 2027 | 5:30 PM)
    # =========================================================================
    move_202 = (
        "Four hours and fifteen minutes later at five-thirty crisp Monday dusk inside the humming, "
        "ink-scented newsroom of the Bramwell Chronicle where Isabel Morales's five-paper Atlantic "
        "bureau prepares Tuesday's regional front page, I stand respectfully clear of her layout "
        "table beside unshielded Clara, Henrik, and Investigator Martin Galloway with open hands "
        "and zero compulsion across one hundred and thirty-eight straight beats. Waiting quietly "
        "while Margaret Fenwick calls live onto Clara's phone urging diplomatic caution before "
        "tomorrow's ten o'clock sitting with Dr. Alistair Finch, I ask Isabel dryly whose checks "
        "bought Shenandoah Bio-Botanicals' sudden taste for Virginia creek mud."
    )
    beat_202 = {
        "turn_metadata": {
            "beat_id": 202,
            "scene_title": "Five Mastheads and a Washington Donor",
            "location_id": "loc_bramwell_chronicle_newsroom",
            "in_world_timestamp": "2027-01-11T17:30:00Z",
            "in_world_day_label": "Monday, Jan 11, 2027 | 5:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h 15m from 2027-01-11T13:15:00Z (Beat 201) to 2027-01-11T17:30:00Z; Monday dusk inside the Bramwell Chronicle newsroom.",
            "why_cut_here": "Exposes the real financial syndicate behind Shenandoah Bio-Botanicals (Piedmont Bio-Ventures LP funded by former Dominion Clearinghouse minority bondholders and a London maritime arbitrageur burned in Bayshore's Nassau receivership!), solves Beat 191's Richmond agricultural clerk leak via Galloway, and showcases Isabel's fierce unbought independence snapping straight back at Rotating Chair Margaret Fenwick.",
            "dramaturgy_pulse": {
                "beat_function": "information_reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Galloway want verifiable corporate evidence connecting Shenandoah's raid to Bayshore and Dominion survivors so Graham Pinckney and Dr. Finch see the cross-harbor threat; Isabel wants zero political interference over her five-paper press lock; Fenwick wants Isabel to hold print 48 hours for Whitehall diplomacy.",
                    "what_if_they_fail": "Charleston stays on the sidelines tomorrow morning while Whitehall treats Shenandoah as an isolated Virginia land dispute.",
                    "why_now": "Five Atlantic regional mastheads lock Tuesday's front-page plate at 9:00 PM tonight, thirteen hours before Dr. Alistair Finch's 10:00 AM compliance sitting.",
                },
                "value_charge_flip": "corporate_mystery: isolated_roanoke_startup -> transatlantic_retaliation_syndicate",
                "active_opposition_and_clock": "Piedmont Bio-Ventures LP uniting former Dominion Clearinghouse bondholders with Bayshore receivership losers across the Atlantic; 16h 30m until Finch's Tuesday 10:00 AM Archive session.",
                "someone_behaves_badly": "Isabel snaps fierce, unbought press defiance straight across speakerphone at former Senator Margaret Fenwick, refusing point-blank to sit on verified corporate records so London diplomats can sip tea quietly.",
            },
            "core_problem": "Press transparency simultaneously exposes the enemy's transatlantic donor trail AND strips away diplomatic cover, forcing Bramwell's allies to fight wholly in the open.",
            "pressure_and_dilemma": "Printing tomorrow morning forces Charleston's Graham Pinckney to pay attention immediately, yet also alerts Aldridge and his Washington backers that their shell syndicate is blown before Thursday's courtroom hearing.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SIX_WITH_AQUIFER,
                {
                    "trg_bramwell_vervain_botanical_patent_syndicate": (
                        "firing",
                        "Isabel links Shenandoah's parent fund Piedmont Bio-Ventures LP directly to former Dominion minority bondholders and distressed Bayshore maritime investors; Galloway traces Beat 191's Richmond agricultural clerk leak.",
                    ),
                    "trg_london_privy_admiralty_archivist": (
                        "firing",
                        "London maritime arbitrageurs inside Piedmont Bio-Ventures explain how Aldridge knew Finch's unpublished arrival schedule and who filed Whitehall's anonymous Washington petition.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Piedmont Bio-Ventures LP (Delaware) is Shenandoah Bio-Botanicals' $8M Series-B lead backer, formed three weeks ago by former Dominion Clearinghouse minority bondholders and a London maritime-insurance arbitrageur burned in Bayshore Maritime Holdings' Nassau receivership",
                        "Her five-paper Atlantic bureau runs the full verified corporate donor tree on Tuesday morning's front page regardless of Margaret Fenwick's diplomatic discomfort",
                    ],
                    "falsely_believes": [
                        "That the Dominion/Bayshore survivors are pursuing purely vindictive pharmaceutical-patent enclosure and coastal watershed profit"
                    ],
                    "hides": [
                        "Fierce quiet pride reminding a former Maryland senator that five mastheads answer only to verified facts"
                    ],
                    "must_not_know": [
                        "Supernatural compulsion-blocking properties of red vervain or Halvorsen biology"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "His quiet Blue Ridge office traced Beat 191's Richmond agricultural board tip straight to a mid-level permitting clerk who previously processed land filings for Catherine Caldwell's firm",
                        "The Richmond agricultural clerk is already under internal state Inspector General review",
                    ],
                    "falsely_believes": [
                        "That corporate patent retaliation explains every move of Piedmont Bio-Ventures LP"
                    ],
                    "hides": [
                        "Gruff delight watching Isabel dress down a former state senator without blinking"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian, Henrik, or red vervain"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Piedmont Bio-Ventures LP ties Dominion Clearinghouse survivors and Bayshore receivership losers straight to Shenandoah Bio-Botanicals",
                        "This is the exact cross-harbor proof Graham Pinckney demanded on Friday before putting Charleston behind Bramwell",
                    ],
                    "falsely_believes": [
                        "None; every piece of the Season 4 Act I corporate web just clicked into clean focus"
                    ],
                    "hides": [
                        "Quiet awe watching Isabel's unbought journalism hand them the exact lever needed for tomorrow's 10:00 AM sitting"
                    ],
                    "must_not_know": [
                        "That Finch is preparing a formal 21-day Crown Compliance Bench Notice for tomorrow morning"
                    ],
                },
            },
            "cause_and_effect": "Beat 201 (Aldridge slipped by greeting Finch by unpublished title on the springhouse trail) -> Because Isabel traces Piedmont Bio-Ventures LP straight to former Dominion bondholders and Bayshore London arbitrageurs while Galloway nails the Richmond clerk leak -> Clara carries airtight cross-harbor proof into Finch's Tuesday 10:00 AM session while Aldridge's backers realize their cover is blowing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Agree to delay publication to help Clara's diplomatic strategy.",
                    "original_chosen_reaction": "Cut Margaret Fenwick off cold on speakerphone, reminding her five Atlantic mastheads never hold verified corporate corruption for British diplomats or coastal committees.",
                    "new_light_reframe": "Preserves Isabel's sacred Season 1-3 unbought independence.",
                    "voice_fingerprint_check": "Blunt, razor-sharp five-paper bureau chief cadence.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Dramatically announce he is quitting his exile desk to chase Washington billionaires.",
                    "original_chosen_reaction": "Note dryly that his newly quiet $14-valve radiator gave him plenty of peaceful hours to trace the Richmond agricultural clerk who tipped Aldridge off.",
                    "new_light_reframe": "Honors his permanent rural exile cost with grounded wit and solid state craft.",
                    "voice_fingerprint_check": "Dry, plainspoken Virginia investigator cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp intellectual satisfaction watching Season 2's Dominion bondholders and Season 3's Bayshore arbitrageurs surface cleanly on Isabel's lightbox without a single coerced source.",
                    "whole_life_pressure": "138 straight zero-compulsion beats holding firm as tomorrow's 10:00 AM diplomatic bench approaches.",
                    "sensory_perceptions": {
                        "sight": "Glowing acrylic lightbox tracing red arrows from Shenandoah Bio-Botanicals straight to Piedmont Bio-Ventures LP, Dominion minority creditors, and a London maritime syndicate.",
                        "hearing": "Isabel's crisp voice dismantling Fenwick's embargo request over Clara's phone speaker.",
                        "touch_and_kinesthetics": "Warm brick newsroom wall steady behind his dark wool coat.",
                        "smell": "Fresh Heidelberg press ink, hot black coffee, and winter rain starting outside.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Isabel telling Senator Fenwick in Beat 126 she reports to her editors and readers, never preservation committees."],
                    "emotions": {
                        "surface_emotion": "Dry, appreciative calm",
                        "hidden_underlying_emotion": "Sharp realization that the men behind Piedmont Bio-Ventures know far more about 1864 coastal watersheds than Marcus Aldridge ever guessed",
                    },
                    "needs": ["Carry Isabel's public corporate tree straight into Tuesday's 10:00 AM session for Finch and Graham Pinckney"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Unshakeable press independence forged in Creek Tavern and hardened across three seasons.",
                    "whole_life_pressure": "9:00 PM print lock across five Atlantic regional mastheads.",
                    "sensory_perceptions": {
                        "sight": "Red grease pencil circling two former Dominion minority funds and a London shipping arbitrageur on Delaware LP exhibits.",
                        "hearing": "Margaret Fenwick sighing dryly on speakerphone after losing the argument.",
                        "touch_and_kinesthetics": "Warm metal lamp shade radiating beside her left forearm.",
                        "smell": "Solvent press ink and strong roasted coffee.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Turning down Hannah Greer's Washington press fellowship on tape in Beat 83."],
                    "emotions": {
                        "surface_emotion": "Fierce, unbought authority",
                        "hidden_underlying_emotion": "Quiet satisfaction seeing Martin Galloway grin from the doorway",
                    },
                    "needs": ["Lock Tuesday's front-page plate cleanly on verified public records with zero favors owed"],
                    "intentions": "Hand Clara the already-public Delaware corporate exhibits and send Tuesday's syndicate edition to press.",
                    "internal_monologue": "Two former Dominion bondholders and a London maritime arbitrageur who lost his shirt when Justice Rolle put Bayshore into receivership. And Margaret Fenwick actually thought I would hold that until Friday? Five mastheads print at six AM sharp.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet rural-exile craftsmanship taking real pleasure in neat administrative evidence.",
                    "whole_life_pressure": "Preparing state affidavit verification ahead of Thursday's 2:20 PM courthouse hearing.",
                    "sensory_perceptions": {
                        "sight": "Richmond agricultural-board email metadata stamped cleanly inside his manila state file.",
                        "hearing": "Printers humming downstairs beneath scarred linoleum.",
                        "touch_and_kinesthetics": "Warm steel thermos tucked neatly beneath his coat elbow.",
                        "smell": "Newsprint and damp wool.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Pulling Hannah Greer's Richmond proffer boxes through the night in his Blue Ridge office."],
                    "emotions": {
                        "surface_emotion": "Dry investigative satisfaction",
                        "hidden_underlying_emotion": "Quiet respect watching Bramwell's unbought press and county law reinforce each other cleanly",
                    },
                    "needs": ["Log the Richmond agricultural clerk's Inspector General referral cleanly ahead of Thursday court"],
                    "intentions": "Deliver the leak trace to Clara and head back to his quiet office.",
                    "internal_monologue": "A mid-level Richmond permit clerk who used to fast-track Catherine Caldwell's timber paperwork tipped Aldridge off at six AM Thursday. IG referral is already logged, and tomorrow Graham Pinckney gets to read Bayshore's London fingerprints right on page one.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp archival focus linking Isabel's corporate tree straight to Friday's Rotating Council clash.",
                    "whole_life_pressure": "10:00 AM Tuesday diplomatic sitting with Dr. Alistair Finch and all seven coastal houses.",
                    "sensory_perceptions": {
                        "sight": "Bayshore receivership creditors listed right alongside Dominion bondholders under Piedmont Bio-Ventures LP.",
                        "hearing": "Isabel standing completely firm against Fenwick over speaker.",
                        "touch_and_kinesthetics": "Cool printed corporate tree tucked cleanly into her leather folder.",
                        "smell": "Newsprint ink and cold winter rain.",
                        "taste": "Clean cold water.",
                    },
                    "triggered_memories": ["Hearing Graham Pinckney snap Friday afternoon that he needed proof Shenandoah touched South Carolina before spending one dime."],
                    "emotions": {
                        "surface_emotion": "Crisp, focused clarity",
                        "hidden_underlying_emotion": "Deep gratitude that Isabel never once bent her spine for anyone",
                    },
                    "needs": ["Put Isabel's published front page straight onto the conference screen for Graham Pinckney and Dr. Alistair Finch at 10:00 AM sharp"],
                    "intentions": "Thank Isabel cleanly without asking favors and call Vivienne east to Bramwell for tomorrow's 10:00 AM session.",
                    "internal_monologue": "Bayshore's London arbitrageurs and Dominion's leftover creditors. That explains who wrote Whitehall's anonymous Friday complaint, how Aldridge knew Dr. Finch's unpublished itinerary, AND why Charleston cannot sit this fight out.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Calm veteran vigilance recognizing old enemies wearing a brand-new laboratory coat.",
                    "whole_life_pressure": "Stiff scarred left shoulder cooling fast in dusk damp.",
                    "sensory_perceptions": {
                        "sight": "London maritime-insurance LLC names printed crisp across Isabel's lightbox.",
                        "hearing": "Press rollers starting their evening warm-up downstairs.",
                        "touch_and_kinesthetics": "Warm wool pockets holding his hands dry and still.",
                        "smell": "Newsprint, bitter coffee, and wet brick.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Watching Hugh Albury led out of Nassau Supreme Court in steel cuffs one week ago today."],
                    "emotions": {
                        "surface_emotion": "Steady, unsentimental poise",
                        "hidden_underlying_emotion": "Quiet steel knowing old maritime syndicates never quit cleanly after one verdict",
                    },
                    "needs": ["Alert Vivienne Hargrave before dark and stand ready for Finch's 10:00 AM Tuesday sitting"],
                    "intentions": "Note the London arbitrageur tie cleanly and walk Clara and Damian back up to the sedan.",
                    "internal_monologue": "Dominion's creditors and Bayshore's London arbitrageurs buying a Roanoke botanist to strip our vervain watershed from behind a patent filing. Cleverer than kerosene, and Isabel just dragged them straight into six AM print.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp scientific readiness wrapping up her fifth stone course inspection before driving west.",
                    "whole_life_pressure": "Balancing Goochland masonry supervision with Tuesday's 10:00 AM Bramwell session and Thursday's court date.",
                    "sensory_perceptions": {
                        "sight": "Tarps weighted neatly over freshly cured lime mortar against tonight's frost.",
                        "hearing": "Her phone buzzing with Clara's text summarizing Piedmont Bio-Ventures LP.",
                        "touch_and_kinesthetics": "Heavy canvas gloves tucked beside her Cambridge breeding ledger.",
                        "smell": "River damp and cold lime.",
                        "taste": "Strong hot black tea.",
                    },
                    "triggered_memories": ["Telling Isabel in Beat 191 she was infuriating and dead right about daylight."],
                    "emotions": {
                        "surface_emotion": "Focused Tidewater steel",
                        "hidden_underlying_emotion": "Grim satisfaction realizing the same financial ghosts who torched Alderbrook's glasshouse just stepped back into daylight",
                    },
                    "needs": ["Drive west to Bramwell early Tuesday morning bringing her full botanical prior-art dossier"],
                    "intentions": "Pack her Cambridge logs and meet Clara at Founders' Archive by 9:45 AM Tuesday.",
                    "internal_monologue": "Former Dominion bondholders and Bayshore receivership losers funding Marcus Aldridge's soil cores. Good. I drive west at dawn with fifteen years of Cambridge notebooks and look London's Crown Archivist straight in the eye.",
                    "offscreen_activity": "Vivienne secures winter frost tarps over Alderbrook's self-funded lime-and-stone masonry walls and packs her Cambridge botanical prior-art dossier for Tuesday morning's drive to Bramwell.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL CHRONICLE NEWSROOM - DUSK\n\n"
                "Five Atlantic mastheads gleam above humming printers. ISABEL slaps red-circled Delaware corporate sheets onto her lightbox before unshielded CLARA, HENRIK, INVESTIGATOR GALLOWAY, and Damian while MARGARET FENWICK crackles live on Clara's speakerphone.\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Listen to reason for forty-eight hours, Miss Morales! Dr. Alistair Finch convenes our seven-house review at ten tomorrow morning. Dropping an unvarnished London corporate donor expose at six AM risks pushing Whitehall straight into defensive formality!\n\n"
                "ISABEL leans straight toward the speaker without lowering her blue layout pencil.\n\n"
                "ISABEL\n"
                "Tell the former Senator from Annapolis that five independent Atlantic newspapers do not sit on verified corporate records so Whitehall diplomats can sip chamomile in peace! Now read who actually wrote Dr. Marcus Aldridge's eight-million-dollar Series-B check: Piedmont Bio-Ventures LP, formed in Delaware twenty-one days ago by former Dominion Clearinghouse minority bondholders AND a London maritime-insurance arbitrageur who lost millions when Bayshore Maritime Holdings entered Nassau court-supervised receivership! "
                + sc("M", "person_or_agent", "npc_isabel", 50, {"location": "bramwell_chronicle_newsroom", "knowledge_gained": "piedmont_bio_ventures_lp_links_dominion_bondholders_and_bayshore_london_arbitrageurs_to_shenandoah"}, "Isabel Morales's five-paper bureau proves Piedmont Bio-Ventures LP ties Dominion creditors and Bayshore receivership losers directly to Shenandoah Bio-Botanicals")
                + "\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Bayshore's London arbitrageurs? Well damn, Miss Morales. Print every syllable at six AM sharp, and fax Graham Pinckney a copy before his Charleston coffee cools.\n\n"
                "INVESTIGATOR GALLOWAY taps a crisp state folder flat beside Isabel's lightbox.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Pair that with my quiet office trace from Richmond: the state agricultural board tipster who leaked Bramwell's soil coordinates to Aldridge last week is a mid-level permit clerk who used to expedite Catherine Caldwell's timber paperwork. My Inspector General referral already hit Richmond at four o'clock. "
                + sc("M", "person_or_agent", "npc_investigator_galloway", 25, {"knowledge_gained": "traced_richmond_ag_board_leak_to_former_caldwell_permit_clerk"}, "Martin Galloway traces Beat 191's Richmond agricultural leak to a former Caldwell permitting clerk and files an IG referral")
                + "\n\n"
                "HENRIK\n"
                "That answers how Dr. Aldridge knew Alistair Finch's unpublished arrival on our springhouse trail four hours ago. Dominion's creditors and Bayshore's London backers did not accept January fourth; they put on lab coats, bought a Roanoke patent shell, and filed an anonymous Whitehall complaint to pinch us from both oceans at once.\n\n"
                "ISABEL\n"
                "And notice one small detail before you leave my pressroom, Damian: I am printing every verified name in Piedmont Bio-Ventures LP across five Atlantic mastheads at six AM sharp strictly because my readers deserve to know who is buying Appalachian watersheds, zero favors owed to Halvorsen Manor.\n\n"
                "CLARA\n"
                "Thank you, Isabel, zero favors asked and zero edits suggested. Tomorrow at ten sharp inside Founders' Archive, Dr. Alistair Finch and all seven coastal houses read your front page together."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel's five-paper front page links Shenandoah's $8M backer Piedmont Bio-Ventures LP directly to Dominion Clearinghouse survivors and Bayshore's London arbitrageurs just before Dr. Alistair Finch opens Tuesday's 10:00 AM diplomatic sitting.",
            "prompt": "How do you hold the room inside Founders' Archive Reading Room at 10:00 AM Tuesday when Dr. Alistair Finch convenes the Rotating Seven-House Council over the 1864 springhouse Broad Arrow?",
        },
    }

    # =========================================================================
    # BEAT 203: The Crown Compliance Bench (Tuesday, Jan 12, 2027 | 10:00 AM)
    # [PLANTS NEW SEASON 4 ACT I TRIGGER #2: trg_crown_springhouse_treaty_compliance_bench]
    # =========================================================================
    move_203 = (
        "Sixteen hours and thirty minutes later at ten sharp bright Tuesday morning inside Founders' "
        "Archive Reading Room with Isabel's fresh five-paper front page laid squarely beside "
        "Philippa Grant's chalk rubbing of the eighteen sixty-four springhouse Broad Arrow, I stand "
        "quietly beside Henrik and newly arrived Dr. Vivienne Hargrave with empty hands and zero "
        "compulsion across one hundred and thirty-nine straight beats. Watching Rotating Chair "
        "Margaret Fenwick, Eleanor Marsh, and unshielded Clara face Dr. Alistair Finch across the "
        "long oak table while Charleston's Graham Pinckney and St. Michaels's Owen Gallagher connect "
        "live on screen, I hold dead still as Whitehall lays down its formal twenty-one-day diplomatic terms."
    )
    beat_203 = {
        "turn_metadata": {
            "beat_id": 203,
            "scene_title": "The Crown Compliance Bench",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-01-12T10:00:00Z",
            "in_world_day_label": "Tuesday, Jan 12, 2027 | 10:00 AM",
        },
        "author_simulation": {
            "time_step_duration": "16 hours 30 minutes",
            "calendar_check": "Advances monotonically +16h 30m from 2027-01-11T17:30:00Z (Beat 202) to 2027-01-12T10:00:00Z; Tuesday morning inside Founders' Archive Reading Room.",
            "why_cut_here": "Plants Season 4 Act I Trigger #2 (`trg_crown_springhouse_treaty_compliance_bench`, 21-day diplomatic compliance bench), delivers sharp real friction between Charleston's Graham Pinckney and Whitehall/Baltimore, and fuses BOTH Season 4 clocks cleanly into one high-stakes legal/diplomatic crucible.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dr. Alistair Finch demands formal 21-day proof that Bramwell and the Rotating Seven-House Council can protect the 1864 springhouse vervain watershed against corporate patent enclosure without coercion; Graham Pinckney bristles fiercely against Whitehall issuing orders to Charleston while Eleanor Marsh warns ignoring the Broad Arrow jeopardizes all seven treaties.",
                    "what_if_they_fail": "London's Crown-Admiralty Commission suspends transatlantic reciprocity across all seven American charters and clouds Halvorsen Manor's 84-acre easement.",
                    "why_now": "Finch serves the formal 21-day Crown Compliance Bench Notice today, putting February 2 on the diplomatic docket while Thursday's preliminary aquifer hearing hits in fifty-two hours.",
                },
                "value_charge_flip": "atlantic_diplomacy: informal_reconnaissance -> formal_21_day_compliance_bench",
                "active_opposition_and_clock": "NEW 21-day Crown-Admiralty Springhouse & Council Compliance Review (`trg_crown_springhouse_treaty_compliance_bench`, 504h) locking directly onto the 14-day aquifer writ (`trg_mill_creek_aquifer_patent_injunction`) and both overarching Season 4 clocks.",
                "someone_behaves_badly": "Graham Pinckney snaps sharp Lowcountry resentment across the conference screen at both Dr. Finch and Eleanor Marsh, refusing to let Whitehall treat Charleston Harbor like a colonial dock.",
            },
            "core_problem": "Even after Isabel proved Shenandoah's backers include Bayshore's distressed London arbitrageurs, Whitehall's statute still requires verified physical protection of the 1864 springhouse watershed AND unified seven-house governance, neither of which exists yet.",
            "pressure_and_dilemma": "Defying Finch's formal notice isolates Bramwell internationally; bowing to Whitehall alienates proud Charleston and Savannah trustees who just fought to end Baltimore's permanent gavel.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SIX_WITH_AQUIFER,
                {
                    "trg_london_privy_admiralty_archivist": (
                        "firing",
                        "Dr. Alistair Finch acknowledges Isabel's corporate expose fairly yet enters a formal 21-day compliance docket binding both the Rotating Council and the 84-acre springhouse watershed.",
                    ),
                    "trg_mill_creek_aquifer_patent_injunction": (
                        "firing",
                        "Finch announces he will attend Magistrate Fletcher's Thursday 2:20 PM aquifer hearing personally as silent diplomatic observer.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_alistair_finch": {
                    "knows": [
                        "Isabel Morales's front page proves Piedmont Bio-Ventures LP connects former Dominion creditors and a distressed Bayshore London arbitrageur, confirming Friday's anonymous Whitehall petition was a hostile commercial setup",
                        "Even when a petition originates in bad faith, Philippa Grant's verified 1864 Broad Arrow stone legally obligates him to open a formal 21-day Crown Compliance Bench verifying watershed protection and unified seven-house governance",
                    ],
                    "falsely_believes": [
                        "That Graham Pinckney's sharp Lowcountry pride might fracture the new Rotating Council before February 2"
                    ],
                    "hides": [
                        "The sealed 1864 Kew Gardens Botanical Codicil sitting inside his locked royal-waxed London pouch, which he withholds until Phase One clears"
                    ],
                    "must_not_know": [
                        "That Russell Dalton's Roanoke attorney is finalizing a formal Clause 11 lease rescission for Thursday's courtroom"
                    ],
                },
                "npc_graham_pinckney": {
                    "knows": [
                        "Isabel's front page just proved Bayshore's distressed London arbitrageurs funded Piedmont Bio-Ventures LP, meaning Shenandoah IS Bayshore's coastal retaliation wearing a lab coat",
                        "Dr. Alistair Finch just placed a formal 21-day Crown Compliance Bench over all seven rotating charters",
                    ],
                    "falsely_believes": [
                        "That Eleanor Marsh secretly welcomes Finch's intervention to make Baltimore look indispensable again"
                    ],
                    "hides": [
                        "Growing conviction that Charleston must fly up to Virginia before Sunday even though he refuses to concede an inch gracefully on video"
                    ],
                    "must_not_know": [
                        "That Aldridge's contractors will dump brine into Mill Creek's feeder ditch Thursday night"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "Ignoring a verified 1864 Crown-Admiralty Broad Arrow benchmark would unravel transatlantic recognition for all seven American houses",
                        "She must back Margaret Fenwick's rotating gavel visibly even when Pinckney snaps at her",
                    ],
                    "falsely_believes": [
                        "None; reads Finch's treaty rigor with complete clarity"
                    ],
                    "hides": [
                        "Quiet sting hearing Pinckney still suspect Baltimore of plotting behind the gavel"
                    ],
                    "must_not_know": [
                        "What secret 1864 Kew codicil Finch is holding back inside his London pouch"
                    ],
                },
            },
            "cause_and_effect": "Beat 202 (Isabel's front page exposed Dominion creditors and Bayshore London arbitrageurs behind Piedmont Bio-Ventures LP) -> Because Finch acknowledges the bad-faith syndicate yet lawfully serves a 21-day Crown Compliance Bench Notice over the verified 1864 Broad Arrow stone and the new Rotating Council -> Pinckney bristles yet cannot ignore Bayshore's London fingerprints, while Finch locks his gallery seat for Thursday's 2:20 PM courthouse showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair_finch",
                    "obvious_cliche_reaction": "Dismiss the entire audit immediately after reading Isabel's newspaper.",
                    "original_chosen_reaction": "Credit Isabel's reporting crisply for exposing the London arbitrageur behind Friday's anonymous memo, then explain calmly why an intact 1864 Broad Arrow stone still requires a formal 21-day statutory compliance verification.",
                    "new_light_reframe": "Maintains Finch as a rock-solid institutional force governed strictly by law rather than whims.",
                    "voice_fingerprint_check": "Measured, incorruptible British archival-treaty cadence.",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Immediately apologize for Friday's skepticism and pledge Charleston's blind loyalty.",
                    "original_chosen_reaction": "Snap at Finch over colonial broad arrows and needle Marsh once for good measure, while grudgingly admitting Bayshore's London fingerprints mean Charleston's Battery Board will convene an emergency charter review before Sunday.",
                    "new_light_reframe": "Realistic proud politics: shifting ground strictly because hard facts moved, never out of cheap sentiment.",
                    "voice_fingerprint_check": "Prickly, proud Charleston patrician cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cool appreciation watching Finch play straight law with zero corruption while Pinckney's pride bends grudgingly toward real cross-harbor unity.",
                    "whole_life_pressure": "139 consecutive zero-compulsion beats intact as a seventh active trigger locks onto the board.",
                    "sensory_perceptions": {
                        "sight": "Philippa Grant's crisp white-on-black chalk rubbing of the 1864 Broad Arrow beside Isabel's blazing five-paper front page.",
                        "hearing": "Graham Pinckney's sharp Lowcountry voice clashing cleanly over speaker against Finch's dry Whitehall tenor.",
                        "touch_and_kinesthetics": "Warm oak window sill steady behind his relaxed elbow.",
                        "smell": "Fresh newsprint, bitter vervain tea from Fenwick and Finch, and cedar vault shelves.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Standing in this exact Reading Room in Beat 110 watching four coastal seals turn against Victor Delacroix."],
                    "emotions": {
                        "surface_emotion": "Composed strategic stillness",
                        "hidden_underlying_emotion": "Quiet admiration noting how cleanly Finch separates bad-faith corporate petitioners from real treaty obligations",
                    },
                    "needs": ["Keep Bramwell spotless heading into Thursday's 2:20 PM courtroom sitting under Finch's silent observation"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Strict legal impartiality that neither indulges corporate manipulators nor softens Crown treaty clauses.",
                    "whole_life_pressure": "Sending his Phase One compliance cable back to Whitehall after observing Thursday's Virginia hearing.",
                    "sensory_perceptions": {
                        "sight": "Vivienne Hargrave sitting dry-eyed and iron-spined beside Clara with her Cambridge breeding notebooks stacked crisp.",
                        "hearing": "Owen Gallagher calmly backing Clara's watershed defense from Maryland.",
                        "touch_and_kinesthetics": "Heavy matte-navy diplomatic folder sliding smoothly across oak.",
                        "smell": "Chamomile-vervain and cedar dust.",
                        "taste": "Dry herbal leaf.",
                    },
                    "triggered_memories": ["Entering his first Crown-Admiralty compliance order twenty-two years ago in Portsmouth."],
                    "emotions": {
                        "surface_emotion": "Crisp, unsentimental impartiality",
                        "hidden_underlying_emotion": "Quiet respect watching Margaret Fenwick hold Graham Pinckney's temper without asking Baltimore for rescue",
                    },
                    "needs": ["Issue the formal 21-day Compliance Bench Notice cleanly and observe Thursday's 2:20 PM Virginia hearing in person"],
                    "intentions": "Serve the two-part compliance checklist cleanly and confirm his silent rear-bench seat for Thursday.",
                    "internal_monologue": "Miss Morales exposed the exact London arbitrageur who tried using Whitehall as a club. Still, Philippa verified an unbroken 1864 Broad Arrow stone at that springhouse. Twenty-one days to prove open-daylight watershed defense and genuine seven-house unity, fair test for all of us.",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Inaugural rotating chair discipline keeping Charleston, Baltimore, and Whitehall balanced on one oak table.",
                    "whole_life_pressure": "Proving before February 2 that an equal seven-house council beats one hundred sixty-two years of central monarchy.",
                    "sensory_perceptions": {
                        "sight": "Finch's matte royal-waxed 21-day compliance notice resting squarely beside her Annapolis brass seal.",
                        "hearing": "Pinckney grudgingly committing Charleston to review its 1864 botanical clauses before Sunday.",
                        "touch_and_kinesthetics": "Cool oak table beneath her folded palms.",
                        "smell": "Coffee, vervain tea, and old rag bindings.",
                        "taste": "Strong dark roast.",
                    },
                    "triggered_memories": ["Holding a fractious Maryland Senate budget committee together past midnight."],
                    "emotions": {
                        "surface_emotion": "Steady senatorial command",
                        "hidden_underlying_emotion": "Quiet triumph seeing Bayshore's London fingerprints finally bring Graham Pinckney to the table",
                    },
                    "needs": ["Convene all seven houses in person or live by Sunday to ratify a joint Seaboard Botanical Prior-Art Compact"],
                    "intentions": "Accept Finch's 21-day notice cleanly on equal sovereign footing and lock Thursday's legal coordination.",
                    "internal_monologue": "Good. Finch recognized the bad-faith London arbitrageur cleanly and gave us twenty-one fair days in daylight. Now let Graham chew on that front page until he boards a plane north.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Uncompromising Tidewater rigor refusing to let either Whitehall or Washington turn her family's winter vervain into corporate stock.",
                    "whole_life_pressure": "Fifth lime course at Alderbrook waiting on her return Friday morning.",
                    "sensory_perceptions": {
                        "sight": "Philippa Grant's Kew Botanical Survey rubbing sitting right beside Thomas Hargrave's scorched 1864 pour-book.",
                        "hearing": "Finch praising Bramwell's daylight candor without a drop of condescension.",
                        "touch_and_kinesthetics": "Dry linen binding of her Cambridge notebooks steady beneath her gloved knuckles.",
                        "smell": "Fresh newsprint and winter wool.",
                        "taste": "Plain black tea.",
                    },
                    "triggered_memories": ["Standing in Alderbrook's iron gate Saturday watching Diane Kellerman aim straight at Vault Two's dormant seed vial."],
                    "emotions": {
                        "surface_emotion": "Razor scientific resolve",
                        "hidden_underlying_emotion": "Quiet intrigue noticing the 1864 Kew Botanical Survey stamp on Philippa's rubbing",
                    },
                    "needs": ["Prepare airtight Cambridge prior-art testimony with Julian Brooks for Thursday's 2:20 PM hearing"],
                    "intentions": "Confirm her sworn courtroom appearance Thursday and note the Kew Botanical mark for later review.",
                    "internal_monologue": "An 1864 Kew Botanical Survey mark cut straight into Halvorsen Manor's springhouse stone. First we dismantle Diane Kellerman's patent writ Thursday afternoon; then Dr. Alistair Finch can explain what Kew Gardens planted in Virginia a hundred sixty-three years ago.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed archival balance welcoming a fair 21-day test without blinking.",
                    "whole_life_pressure": "Fifty-two hours until Magistrate Fletcher's 2:20 PM Thursday preliminary aquifer hearing.",
                    "sensory_perceptions": {
                        "sight": "Eleanor Marsh nodding once with unsentimental solidarity toward Margaret Fenwick across the table.",
                        "hearing": "Finch confirming he will sit silently in Thursday's rear gallery.",
                        "touch_and_kinesthetics": "Warm fountain pen turning cleanly between her ungloved fingers.",
                        "smell": "Cedar vault shelves and fresh newsprint.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Standing on Nassau's quay hearing Finch would arrive looking for daylight books rather than offshore payoffs."],
                    "emotions": {
                        "surface_emotion": "Poised, grounded command",
                        "hidden_underlying_emotion": "Quiet confidence knowing honest work and Russell Dalton's Roanoke attorney are both moving into place",
                    },
                    "needs": ["Enter Finch's 21-day compliance notice onto the Rotating Council's official ledger and prepare Thursday's courthouse brief"],
                    "intentions": "Log the notice cleanly and coordinate Vivienne, Julian Brooks, and Sheriff Harlan for Thursday at 2:20 PM.",
                    "internal_monologue": "Twenty-one days, two clean standards: defend Mill Creek's botanical watershed in broad daylight without forcing a single mind, and prove all seven rotating houses govern as equals. Let Thursday afternoon begin.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_kellerman",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold corporate scramble absorbing Isabel Morales's six AM five-paper donor expose.",
                    "whole_life_pressure": "Piedmont Bio-Ventures LP's Washington managing partner demanding immediate courtroom victory Thursday before press heat deepens.",
                    "sensory_perceptions": {
                        "sight": "Isabel's Tuesday front page naming Piedmont Bio-Ventures LP spread across her Richmond desk.",
                        "hearing": "Dr. Marcus Aldridge's tense voice over conference speaker.",
                        "touch_and_kinesthetics": "Cold stainless coffee mug gripped tight beside Raymond Cho's draft hydrology memo.",
                        "smell": "Office espresso and damp rain on downtown glass.",
                        "taste": "Sharp black coffee.",
                    },
                    "triggered_memories": ["Damian Halvorsen's quiet geography question at Clerk Hollis's counter Saturday dusk."],
                    "emotions": {
                        "surface_emotion": "Clipped professional focus",
                        "hidden_underlying_emotion": "Cold irritation realizing Washington's Bayshore investors put a target straight onto her patent brief",
                    },
                    "needs": ["Rely strictly on honest hydrologist Raymond Cho's continuous water-table testimony Thursday to win supervised boundary sampling"],
                    "intentions": "Subpoena Raymond Cho's preliminary hydrological continuity chart cleanly for Thursday's 2:20 PM hearing.",
                    "internal_monologue": "That five-paper reporter just linked Piedmont Bio-Ventures to Bayshore's London wreckage. Fine; ignore the politics, put honest state hydrologist Raymond Cho on the stand Thursday proving Mill Creek's water table connects Dalton's bank straight to the springhouse, and lock down court-ordered sampling.",
                    "offscreen_activity": "Diane Kellerman pivots her Thursday courtroom strategy onto state hydrologist Raymond Cho's honest water-table continuity measurements after Isabel's front page blows Piedmont Bio-Ventures LP's cover.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - MORNING\n\n"
                "Isabel's blazing five-paper front page lies beside PHILIPPA GRANT's chalk Broad Arrow rubbing on the oak table before DR. ALISTAIR FINCH, MARGARET FENWICK, ELEANOR MARSH, VIVIENNE HARGRAVE, unshielded CLARA, HENRIK, and Damian, with GRAHAM PINCKNEY and OWEN GALLAGHER live on screen.\n\n"
                "ALISTAIR FINCH\n"
                "Credit where richly due, Miss Reid: Miss Morales's five-paper syndicate just proved Friday's anonymous Whitehall petition originated with distressed London arbitrageurs tied to Bayshore Maritime's receivership. That eliminates bad-faith surprise completely. However, Miss Grant verified an intact eighteen sixty-four Crown-Admiralty Broad Arrow at Halvorsen Manor's springhouse culvert. Therefore, under Article Seven treaty comity, I hereby docket a formal twenty-one-day Crown-Admiralty Springhouse and Council Compliance Bench concluding February second. "
                + sc("N", "rule_or_effect", "trg_crown_springhouse_treaty_compliance_bench", 75, {"name": "Crown-Admiralty Springhouse Boundary & Rotating Council Compliance Review (21-Day Bench)", "activation_status": "active", "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_margaret_fenwick", "npc_graham_pinckney", "npc_eleanor_marsh", "npc_alistair_finch"], "cooldown_or_timer_hours": 504, "condition": "Served Jan 12 by Senior Crown Archivist Dr. Alistair Finch upon verifying the 1864 Broad Arrow springhouse benchmark: Bramwell Crossing and the Rotating Seven-House Council have 21 days (until Feb 2, 2027) to demonstrate (1) open-daylight lawful protection of the Mill Creek botanical watershed against private corporate patent enclosure, and (2) unified seven-house treaty governance without Baltimore unilateralism or coastal fracture.", "exceptions": ["Strictly a sovereign archival-reciprocity bench; cannot touch Bramwell's 312 municipal waterworks acres, $700K public endowments, or Vault One absent proven treaty breach or unlawful coercion"], "hard_invariants": ["Zero Halvorsen compulsion permitted on Finch, Grant, state officers, or corporate litigators under permanent Clause Four and trg_hearth_threshold_covenant discipline"], "intensity_driver": "season_4_act_1_trigger_2_crown_springhouse_21_day_compliance_bench"}, "Dr. Alistair Finch serves a formal 21-day Crown-Admiralty Springhouse and Rotating Council Compliance Bench Notice", trigger_id="trg_crown_springhouse_treaty_compliance_bench")
                + "\n\n"
                "GRAHAM PINCKNEY (V.O.)\n"
                "Now wait one Charleston minute, Dr. Finch! South Carolina did not throw Bay Street off Wharf Fourteen just to take twenty-one-day homework assignments off a nineteenth-century British arrow! And Eleanor, spare me that quiet Baltimore eyebrow!\n\n"
                "ELEANOR MARSH\n"
                "Lower your voice, Graham. I am sitting beside Margaret as one equal vote out of seven, not reaching for her gavel. Ignore a verified eighteen sixty-four Crown benchmark and Whitehall suspends transatlantic reciprocity for all seven harbors, including Charleston.\n\n"
                "OWEN GALLAGHER (V.O.)\n"
                "Plus read Miss Morales's front page again, Graham! Bayshore's London losers are funding Shenandoah Bio-Botanicals right now! That puts Charleston squarely in their crosshairs next.\n\n"
                "GRAHAM PINCKNEY (V.O.)\n"
                "Fine! Do not congratulate yourselves yet. Charleston convenes an emergency harbor review before Sunday, and I still refuse to let Whitehall dictate local keys.\n\n"
                "MARGARET FENWICK\n"
                "Noted cleanly, Graham. Dr. Finch, the Rotating Seven-House Council accepts your twenty-one-day compliance review on equal sovereign footing: lawful daylight protection of Mill Creek's watershed, zero forced minds, and unified seven-house governance by February second.\n\n"
                "ALISTAIR FINCH\n"
                "Spotless answer, Senator. Miss Grant and I will sit quietly in the rear gallery of Magistrate Fletcher's courtroom Thursday afternoon at two-twenty to watch how Virginia law answers Shenandoah Bio-Botanicals.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Bring a sharp pencil, Dr. Finch. Between fifteen winters of Cambridge botanical prior art and whatever Russell Dalton brings back from Roanoke, Thursday afternoon will be remarkably instructive."
            )
        },
        "player_handoff": {
            "active_dilemma": "Dr. Alistair Finch formally planted a 21-day Crown Compliance Bench (`trg_crown_springhouse_treaty_compliance_bench`) tying all seven houses and the 84-acre springhouse watershed to Thursday's 2:20 PM courtroom showdown, where Finch himself will observe silently.",
            "prompt": "How do you hold the line inside Magistrate Fletcher's courtroom at 2:20 PM Thursday when honest hydrologist Raymond Cho takes the stand for Shenandoah's aquifer writ?",
        },
    }

    # =========================================================================
    # BEAT 204: The Hydrologist's Sample (Thursday, Jan 14, 2027 | 2:20 PM)
    # =========================================================================
    move_204 = (
        "Fifty-two hours and twenty minutes later at two-twenty crisp Thursday afternoon inside "
        "packed Bramwell Courthouse Hearing Room One, I sit completely still in the front oak "
        "gallery beside Henrik and Investigator Martin Galloway with open hands and zero compulsion "
        "across one hundred and forty consecutive beats while Dr. Alistair Finch and Philippa Grant "
        "observe silently from the rear wooden bench. Watching Diane Kellerman and Dr. Marcus "
        "Aldridge put honest Virginia hydrologist Raymond Cho on the witness stand to establish "
        "Mill Creek's continuous water table directly opposite unshielded Clara, Dr. Vivienne "
        "Hargrave, and Julian Brooks, I keep my face calm as Magistrate Boyd Fletcher weighs both "
        "Vault Two's dormant seed vial and the snowy double doors swing open behind us."
    )
    beat_204 = {
        "turn_metadata": {
            "beat_id": 204,
            "scene_title": "The Hydrologist's Sample",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2027-01-14T14:20:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 | 2:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "52 hours 20 minutes",
            "calendar_check": "Advances monotonically +52h 20m from 2027-01-12T10:00:00Z (Beat 203) to 2027-01-14T14:20:00Z; Thursday afternoon preliminary aquifer hearing in Bramwell Courthouse Hearing Room One.",
            "why_cut_here": "Delivers a taut, genuinely split courtroom outcome ('yes, but at real ongoing pressure!'): honest hydrologist Raymond Cho gives Kellerman continuous-aquifer continuity, Vivienne and Julian protect Vault Two's dormant seed vial on Cambridge prior art, Russell Dalton strides down the aisle rescinding Clause 11 on his own two feet, yet Magistrate Fletcher grants a narrow 7-day supervised public-verge monitoring order keeping the pressure live.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Diane Kellerman wants immediate Vault Two seed-vial genome disclosure plus subsurface aquifer coring; Clara, Vivienne, and Julian want Vault Two sealed and Shenandoah barred off Mill Creek; Russell Dalton wants his concealed Clause 11 option struck from the record.",
                    "what_if_they_fail": "Shenandoah strips Vault Two's dormant Verbena sanguinea hyemalis vial and locks down Mill Creek's wild rootstock under court seal.",
                    "why_now": "Preliminary ruling on the 14-day aquifer writ occurs right now under Dr. Alistair Finch's silent rear-gallery gaze.",
                },
                "value_charge_flip": "courtroom_leverage: vault_two_threatened -> vault_two_saved_but_verge_monitoring_granted",
                "active_opposition_and_clock": "Magistrate Fletcher's narrow 7-day supervised boundary soil-water monitoring order keeps Raymond Cho and Shenandoah right beside Mill Creek's springhouse verge while 9 days remain on the 14-day aquifer writ.",
                "someone_behaves_badly": "Dr. Marcus Aldridge smirks thinly at Russell Dalton's rescission notice, reminding the court aloud that rescinding a future mineral option does not void an already-paid six-month agricultural lease until civil trial.",
            },
            "core_problem": "Honest science works both ways: Raymond Cho's truthful hydrology proves Mill Creek's water table IS continuous, giving a clever patent litigator a narrow statutory foothold even after losing Vault Two's seed vial.",
            "pressure_and_dilemma": "Protecting Vault Two's dormant seed vial and watching Russell Dalton stand up uncoerced is a real daylight victory, yet Fletcher's 7-day supervised verge monitoring puts Shenandoah's technical crew right next to Mill Creek's feeder ditch overnight.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SEVEN_WITH_CROWN_BENCH,
                {
                    "trg_hearth_threshold_covenant": (
                        "firing",
                        "140 straight beats without compelling a single mind, verified live as unshielded Cho, Dalton, Kellerman, and Fletcher act strictly on free judgment.",
                    ),
                    "trg_mill_creek_aquifer_patent_injunction": (
                        "firing",
                        "Magistrate Fletcher denies immediate Vault Two seed disclosure on Cambridge prior art yet grants a narrow 7-day supervised public-verge soil-water monitoring order pending full 14-day hearing.",
                    ),
                    "trg_crown_springhouse_treaty_compliance_bench": (
                        "firing",
                        "Dr. Alistair Finch and Philippa Grant observe the entire uncoerced hearing silently from the rear gallery.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_raymond_cho": {
                    "knows": [
                        "Dye-trace hydrology proves Mill Creek's subsurface water table flows continuously from the springhouse culvert down through Russell Dalton's lower creek verge",
                        "He personally supervises tomorrow morning's 9:30 AM court-ordered baseline water sample strictly by the book",
                    ],
                    "falsely_believes": [
                        "That Shenandoah's field crew will keep the upstream feeder ditch clean and untouched overnight before his 9:30 AM sample"
                    ],
                    "hides": [
                        "Quiet professional admiration for Dr. Vivienne Hargrave's crisp Cambridge prior-art rebuttal"
                    ],
                    "must_not_know": [
                        "That Shenandoah's Washington shell contractor plans to dump potassium-chloride brine and defoliant tracer upstream tonight"
                    ],
                },
                "npc_russell_dalton": {
                    "knows": [
                        "His cousin Dale filed a formal Virginia Rescission Notice for Fraudulent Nondisclosure voiding Shenandoah's concealed 99-year Clause 11 subsurface option",
                        "Even though civil lease rescission takes weeks to adjudicate, his sworn objection blocked Shenandoah from claiming uncontested landowner consent",
                    ],
                    "falsely_believes": [
                        "That Aldridge's crew will behave legally while waiting for Magistrate Fletcher's full hearing"
                    ],
                    "hides": [
                        "Fierce quiet satisfaction watching Marcus Aldridge's smooth smile tighten the second he marched down the aisle"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Halvorsen Manor or vervain"
                    ],
                },
                "npc_marcus_aldridge": {
                    "knows": [
                        "Vault Two's dormant seed vial stayed sealed behind Vivienne's Cambridge prior-art logs, AND Russell Dalton just formally attacked Clause 11 in open court",
                        "Magistrate Fletcher's narrow 7-day supervised public-verge monitoring order starting 9:30 AM tomorrow is his narrowest remaining wedge",
                    ],
                    "falsely_believes": [
                        "That Piedmont Bio-Ventures LP's overnight emergency field contractor can stress the native wild verge cleanly without leaving traceable evidence"
                    ],
                    "hides": [
                        "Cold desperation knowing Piedmont Bio-Ventures LP's Washington board gave him ten days to establish urgent patent-rescue scarcity"
                    ],
                    "must_not_know": [
                        "That Sheriff Harlan and Investigator Galloway patrol Mill Creek's weir at dawn"
                    ],
                },
            },
            "cause_and_effect": "Beat 203 (Finch docketed his 21-day Compliance Bench and took a silent seat for Thursday's hearing) -> Because Cho truthfully confirms aquifer continuity while Vivienne saves Vault Two and Russell Dalton rescinds Clause 11 uncoerced -> Magistrate Fletcher issues a tense split ruling allowing 7-day supervised verge monitoring starting 9:30 AM Friday, pushing Shenandoah's backers toward overnight creek sabotage.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_raymond_cho",
                    "obvious_cliche_reaction": "Bend his hydrological data to help the heroes.",
                    "original_chosen_reaction": "Testify with spotless scientific honesty that the aquifer IS continuous from the springhouse to Dalton's verge, even though it helps Kellerman's narrow monitoring request.",
                    "new_light_reframe": "Real adult integrity creates real dramatic obstacles instead of easy wins.",
                    "voice_fingerprint_check": "Crisp, scrupulous state hydrologist cadence.",
                },
                {
                    "character_id": "npc_marcus_aldridge",
                    "obvious_cliche_reaction": "Storm out screaming defeat when Russell Dalton walks in.",
                    "original_chosen_reaction": "Stay suave and surgical, reminding Magistrate Fletcher that a disputed rescission notice does not erase an executed six-month agricultural lease without trial, salvaging a dangerous 7-day supervised monitoring foothold.",
                    "new_light_reframe": "Keeps Aldridge formidable and forces a tense Act I escalation.",
                    "voice_fingerprint_check": "Polished, resilient pharmaceutical-executive cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet surge of genuine pride watching Russell Dalton stride down the aisle entirely on his own two feet, zero compulsion across 140 straight beats.",
                    "whole_life_pressure": "Narrow 7-day verge monitoring keeping Aldridge's boots right beside Mill Creek's springhouse outfall.",
                    "sensory_perceptions": {
                        "sight": "Russell Dalton laying his Roanoke rescission filing straight onto Clerk Hollis's rail while Dr. Alistair Finch makes one neat fountain-pen note in the rear pew.",
                        "hearing": "Magistrate Fletcher's brass gavel striking oak cleanly.",
                        "touch_and_kinesthetics": "Polished oak gallery rail cool beneath his open hands.",
                        "smell": "Floor polish, winter wool, and faint bitter vervain drifting from Finch's back row.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing in this same gallery across Season 1 and Season 2 watching daylight craft outlast Richmond briefcases."],
                    "emotions": {
                        "surface_emotion": "Still, unruffled poise",
                        "hidden_underlying_emotion": "Wry alert watching Aldridge's eyes narrow half a beat before leaving the aisle",
                    },
                    "needs": ["Keep watch on Mill Creek's boundary weir tonight before Raymond Cho's 9:30 AM Friday sample"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp scientific authority dismantling Kellerman's patent seizure bid without once leaning on Halvorsen Manor.",
                    "whole_life_pressure": "Guarding Alderbrook's cold-frames while backing Bramwell's Vault Two herbarium.",
                    "sensory_perceptions": {
                        "sight": "Magistrate Fletcher nodding cleanly over her fifteen-year Cambridge cold-frame plates.",
                        "hearing": "Raymond Cho confirming continuous creek hydrology with honest precision.",
                        "touch_and_kinesthetics": "Heavy canvas breeding binder firm beneath her knuckles.",
                        "smell": "Old courtroom varnish and damp wool.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Sealing that dormant borosilicate seed vial into Clara's palm on Beat 123's snowy portico."],
                    "emotions": {
                        "surface_emotion": "Dry, exacting command",
                        "hidden_underlying_emotion": "Sharp unease knowing Fletcher's seven-day verge monitoring still gives Aldridge a foothold right beside the springhouse",
                    },
                    "needs": ["Keep Vault Two sealed and join Cho at the boundary weir at 9:30 AM tomorrow"],
                    "intentions": "Enter her Cambridge prior-art exhibit cleanly and note Cho's 9:30 AM sampling window.",
                    "internal_monologue": "Vault Two's dormant seed vial stays locked safe behind fifteen winters of Cambridge prior art. Still, Raymond Cho is too honest to lie about groundwater continuity, so Aldridge kept a seven-day monitoring toe in the door.",
                },
                {
                    "character_id": "npc_russell_dalton",
                    "entity_type": "human",
                    "unconscious_effects": "Unshakeable Blue Ridge self-respect taking real satisfaction in calling out a rich liar in open county court.",
                    "whole_life_pressure": "Getting home before dusk to fix Martha-Anne's supper after Tuesday's oncology trip.",
                    "sensory_perceptions": {
                        "sight": "Dr. Marcus Aldridge's polished smile stiffening cleanly when he sets Dale's Roanoke seal on Clerk Hollis's rail.",
                        "hearing": "Mayor Odom letting out one quiet approving breath behind him.",
                        "touch_and_kinesthetics": "Crisp blue-backed Roanoke legal notice firm in his calloused hand.",
                        "smell": "Cold oak and snowmelt off his rubber boots.",
                        "taste": "Plain coffee.",
                    },
                    "triggered_memories": ["Reading Clause 11 under his kitchen lamp Sunday morning and refusing to be rushed by anyone."],
                    "emotions": {
                        "surface_emotion": "Blunt mountain steel",
                        "hidden_underlying_emotion": "Deep pride answering Marcus Aldridge face-to-face on his own two feet",
                    },
                    "needs": ["Put his Clause 11 rescission notice permanently onto Magistrate Fletcher's county record"],
                    "intentions": "Deliver his sworn objection cleanly, refuse any corridor argument with Aldridge, and head home.",
                    "internal_monologue": "There is Cousin Dale's rescission notice right on Walter Hollis's rail, Dr. Aldridge. You can drag civil court out six weeks if you please, yet nobody steals ninety-nine years of Dalton water behind my wife's hospital bills.",
                },
                {
                    "character_id": "npc_raymond_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Pure empirical neutrality unaffected by courtroom theatrics.",
                    "whole_life_pressure": "Setting up sterile 9:30 AM water-sample vials for tomorrow morning's Mill Creek boundary weir.",
                    "sensory_perceptions": {
                        "sight": "His own blue dye-trace elevation map pinned straight onto the courthouse easel.",
                        "hearing": "Magistrate Fletcher assigning him sole neutral custody over the 7-day verge monitoring.",
                        "touch_and_kinesthetics": "Warm oak witness box rail under his folded palms.",
                        "smell": "Floor wax and winter air.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Running clean groundwater dye traces across Shenandoah limestone valleys."],
                    "emotions": {
                        "surface_emotion": "Steady scientific impartiality",
                        "hidden_underlying_emotion": "Quiet relief that Magistrate Fletcher barred private corporate techs from sampling without his direct supervision",
                    },
                    "needs": ["Collect an uncontaminated baseline water sample at 9:30 AM Friday"],
                    "intentions": "Step down cleanly and prepare sterile state jars for tomorrow morning.",
                    "internal_monologue": "Aquifer continuity is physical fact, and Dr. Hargrave's cultivar prior art is botanical fact. Fair ruling from Judge Fletcher: zero Vault Two seizure, and nobody draws one drop off Mill Creek's verge without me standing right beside the jar at nine-thirty tomorrow.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Bright, grounded pride watching Russell Dalton walk down the aisle completely unforced while Dr. Alistair Finch logs every word.",
                    "whole_life_pressure": "Keeping Vault Two spotless and watching the boundary weir over the next seven days.",
                    "sensory_perceptions": {
                        "sight": "Dr. Alistair Finch inclining his head one subtle millimeter of approval from the rear gallery.",
                        "hearing": "Fletcher barring Shenandoah from touching Vault Two's dormant seed vial.",
                        "touch_and_kinesthetics": "Warm brass Vault Two key safe inside her blazer pocket.",
                        "smell": "Old oak and faint winter snow.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in this same room in Beat 44 reclaiming her Archive keys in daylight."],
                    "emotions": {
                        "surface_emotion": "Composed archival steadiness",
                        "hidden_underlying_emotion": "Quiet watchfulness noting how tense Aldridge looked beneath his smooth exit",
                    },
                    "needs": ["Confirm Sheriff Harlan keeps regular overnight patrols near the weir before Cho's 9:30 AM Friday sample"],
                    "intentions": "Log Fletcher's split order with Clerk Hollis and head up the hill with Damian.",
                    "internal_monologue": "Vault Two stayed locked, Russell Dalton stood upright on his own two feet, and Alistair Finch saw every unforced second of it. Yet seven days of supervised verge monitoring still leaves Marcus Aldridge dangerously close to our water.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Razor journalistic vigilance following Piedmont Bio-Ventures LP's Roanoke logistics sub-contractors.",
                    "whole_life_pressure": "Tracking an unusual Roanoke industrial chemical purchase order billed to a Washington shell tied to Piedmont Bio-Ventures.",
                    "sensory_perceptions": {
                        "sight": "A freight manifest for potassium-chloride brine drums billed to a Piedmont Bio-Ventures field shell.",
                        "hearing": "Her five-paper syndicate wire buzzing with reactions to Tuesday's donor story.",
                        "touch_and_kinesthetics": "Pen tapping crisp against her laminated press card.",
                        "smell": "Newsprint and cold evening rain.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Catching Tidewater Reserve's M-19 marine kerosene invoice right after Alderbrook burned."],
                    "emotions": {
                        "surface_emotion": "Focused investigative urgency",
                        "hidden_underlying_emotion": "Sharp dread wondering why a botanical startup just bought agricultural brine and defoliant tracer in January",
                    },
                    "needs": ["Verify the Roanoke chemical delivery truck plate before sunrise"],
                    "intentions": "Trace the shell contractor's billing address overnight and alert Martin Galloway the second it verifies.",
                    "internal_monologue": "Why does a shell contractor tied to Piedmont Bio-Ventures LP buy industrial potassium-chloride brine and defoliant tracer in mid-January? Pull the delivery manifest right now.",
                    "offscreen_activity": "Isabel uncovers a Roanoke industrial-chemical supply manifest for concentrated potassium-chloride brine and defoliant tracer billed to a Washington shell contractor linked to Piedmont Bio-Ventures LP.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - AFTERNOON\n\n"
                "RAYMOND CHO points steadily at his dye-trace aquifer chart before MAGISTRATE BOYD FLETCHER as DIANE KELLERMAN and MARCUS ALDRIDGE face VIVIENNE HARGRAVE, JULIAN BROOKS, and unshielded CLARA. Damian, HENRIK, and INVESTIGATOR GALLOWAY sit still in front while DR. ALISTAIR FINCH and PHILIPPA GRANT observe silently from the back pew.\n\n"
                "RAYMOND CHO\n"
                "Strictly on empirical hydrology, Your Honor, Mill Creek's subsurface water table flows continuously from the north-orchard springhouse basin straight beneath Mr. Dalton's lower creek verge. However, as Dr. Hargrave's fifteen-year Cambridge cold-frame logs confirm, her winter cultivar is bred heritage stock, distinct from wild forage.\n\n"
                "DIANE KELLERMAN\n"
                "Thank you, Mr. Cho. Continuous groundwater flow triggers Virginia agricultural monitoring cleanly, Your Honor, and our ninety-five-thousand-dollar landowner lease stands executed on the rolls.\n\n"
                "Heavy oak doors swing wide. RUSSELL DALTON strides straight down the center aisle in rubber orchard boots and lays a blue-backed Roanoke legal notice squarely onto CLERK WALTER HOLLIS's rail.\n\n"
                "RUSSELL DALTON\n"
                "Hold that gavel, Judge Fletcher! My Roanoke attorney just served formal Virginia Rescission Notice for Fraudulent Nondisclosure voiding Shenandoah's buried ninety-nine-year Clause Eleven mineral option! Dr. Aldridge looked at my wife's oncology bills and swore my lease ended in July! "
                + sc("M", "person_or_agent", "npc_russell_dalton", 50, {"location": "courthouse_hearing_room", "emotional": "smoldering_betrayed_clarity -> proud_uncoerced_defiance"}, "Russell Dalton walks uncoerced into open court and files his Roanoke attorney's Clause 11 rescission notice")
                + "\n\n"
                "MARCUS ALDRIDGE smiles thinly without rising.\n\n"
                "MARCUS ALDRIDGE\n"
                "Understandable emotion, Mr. Dalton, yet Your Honor knows well that an unlitigated civil rescission notice cannot retroactively void an already-paid six-month agricultural sampling lease.\n\n"
                "MAGISTRATE FLETCHER strikes his gavel crisp and decisive.\n\n"
                "MAGISTRATE FLETCHER\n"
                "Enough! Based on Dr. Hargrave's verified Cambridge prior-art notebooks and Chief Chemist Brooks's assay, Shenandoah's demand to open municipal Vault Two's dormant seed vial is DENIED with prejudice. Vault Two stays double-bolted. However, noting Mr. Cho's truthful continuous-aquifer testimony and the pending civil lease dispute, I grant strictly a narrow seven-day supervised boundary water-and-soil monitoring order along the public easement verge starting nine-thirty sharp tomorrow morning under Mr. Cho's sole supervision, pending full fourteen-day adjudication. Adjourned! "
                + sc("N", "rule_or_effect", "trg_mill_creek_aquifer_patent_injunction", 50, {"activation_status": "firing", "intensity_level": "vault_two_denied_narrow_7_day_supervised_verge_monitoring_ordered"}, "Magistrate Fletcher protects Vault Two's dormant seed vial yet orders 7-day supervised boundary monitoring starting Friday 9:30 AM", trigger_id="trg_mill_creek_aquifer_patent_injunction")
                + "\n\n"
                "In the rear pew, DR. ALISTAIR FINCH caps his silver fountain pen with one crisp click. CLARA turns quietly toward Damian.\n\n"
                "CLARA\n"
                "Vault Two stayed untouched, Russell stood on his own two feet without a single shortcut, and Whitehall watched every second. Still, seven days of verge monitoring puts Aldridge dangerously close to our water at nine-thirty tomorrow."
            )
        },
        "player_handoff": {
            "active_dilemma": "Magistrate Fletcher saved Vault Two's dormant seed vial and Russell Dalton publicly rescinded Clause 11 uncoerced, yet Fletcher's narrow 7-day supervised verge monitoring starting Friday at 9:30 AM keeps Aldridge's shadow right beside Mill Creek's water.",
            "prompt": "How do you meet unshielded Clara upstairs at Halvorsen Manor Thursday night, one full week after Beat 192's snowy Archive steps, before Friday morning breaks?",
        },
    }

    return [
        (move_201, beat_201),
        (move_202, beat_202),
        (move_203, beat_203),
        (move_204, beat_204),
    ]


def _build_chunk_15_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 205-208 (Winter Glass and Chosen Quiet, Salt in the Creek Ice, Seven Seals Around One Watershed, The Lantern at the Springhouse)."""

    # =========================================================================
    # BEAT 205: Winter Glass and Chosen Quiet (Thursday, Jan 14, 2027 | 10:30 PM)
    # [INTIMACY BEAT #2: CRISP HBO FADE-TO-BLACK, 50/50 BALANCE WITH BEAT 199]
    # =========================================================================
    move_205 = (
        "Eight hours and ten minutes later at ten-thirty quiet Thursday night upstairs in Halvorsen "
        "Manor's firelit bedroom, exactly one week after our snowy evening on Beat One's Archive "
        "steps, I set my winter wool coat across the carved oak chair behind one hundred and "
        "forty-one consecutive zero-compulsion beats while Margaret Fenwick and Vivienne Hargrave "
        "rest across the hall and Henrik checks the lower springhouse lantern road once more before "
        "bed. Crossing unhurriedly to unshielded Clara beside the frosted windowpane, I rest my "
        "warm palm softly over hers on the sill and ask with quiet amusement whether watching "
        "Russell Dalton stride down that courtroom aisle in rubber orchard boots was worth every "
        "minute we stood back by his coat rack."
    )
    beat_205 = {
        "turn_metadata": {
            "beat_id": 205,
            "scene_title": "Winter Glass and Chosen Quiet",
            "location_id": "loc_halvorsen_manor_upstairs_bedroom",
            "in_world_timestamp": "2027-01-14T22:30:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 | 10:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 10 minutes",
            "calendar_check": "Advances monotonically +8h 10m from 2027-01-14T14:20:00Z (Beat 204) to 2027-01-14T22:30:00Z; Thursday night upstairs at Halvorsen Manor one week after Beat 192.",
            "why_cut_here": "Delivers Season 4 Act I's second consensual adult intimacy beat as a crisp HBO fade-to-black (balancing Beat 199's non-graphic soft-erotic prose 50/50), grounding their quiet joy over Russell Dalton's uncoerced stand right before Friday morning's creek-sabotage shock.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Damian want one grounded, unhurried breath together after a tense split courtroom verdict, honoring real human craft and trust before Raymond Cho's 9:30 AM Friday boundary sample.",
                    "what_if_they_fail": "Constant courtroom pressure erodes the unarmored warmth that makes Bramwell Crossing worth defending.",
                    "why_now": "Eleven hours remain until Raymond Cho arrives at the Mill Creek boundary weir tomorrow morning.",
                },
                "value_charge_flip": "post_hearing_tension: guarded_watchfulness -> warm_unhurried_certainty",
                "active_opposition_and_clock": "11 hours until Raymond Cho's 9:30 AM Friday baseline sample under Fletcher's 7-day monitoring order; 19 days left on Finch's 21-day Compliance Bench.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Living inside genuine partnership and ordinary peace while knowing an opponent who just lost Vault Two rarely sleeps cleanly before morning.",
            "pressure_and_dilemma": "Spend the night anxiously pacing over Fletcher's 7-day monitoring order, or latch the bedroom door and let chosen intimacy anchor them for whatever morning brings.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SEVEN_WITH_CROWN_BENCH,
                {
                    "trg_hearth_threshold_covenant": (
                        "firing",
                        "141 consecutive zero-compulsion beats honored; unshielded Clara celebrates Russell Dalton's unforced courthouse stand and latches the door in reciprocal adult warmth.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Vault Two's dormant Verbena sanguinea hyemalis seed vial stayed untouched, Russell Dalton publicly rescinded Clause 11 completely unforced, and Dr. Alistair Finch recorded every second approvingly",
                        "Magistrate Fletcher's narrow 7-day supervised verge monitoring begins at 9:30 AM Friday under Raymond Cho",
                    ],
                    "falsely_believes": [
                        "That Aldridge's team will wait lawfully for Cho's 9:30 AM Friday monitoring sample"
                    ],
                    "hides": [
                        "Quiet awe watching how effortlessly Damian wears honest restraint now after 141 consecutive turns"
                    ],
                    "must_not_know": [
                        "That Piedmont Bio-Ventures' shell contractor is dumping potassium-chloride brine into Mill Creek's upstream feeder ditch tonight"
                    ],
                },
            },
            "cause_and_effect": "Beat 204 (Fletcher saved Vault Two and Russell Dalton rescinded Clause 11 unforced yet 7-day verge monitoring passed) -> Because Clara and Damian anchor themselves in crisp, chosen closeness behind a latched bedroom door -> They wake steady and unified at 7:50 AM Friday when Sheriff Harlan and Galloway knock with poisoned creek ice.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Repeat the exact same sensory script from Beat 199 verbatim.",
                    "original_chosen_reaction": "Keep it razor-wry, brisk, and emotionally charged, teasing him about rubber orchard boots, naming her real worry about tomorrow's creek weir cleanly, pulling him into one lingering unhurried kiss, and cutting cleanly to black as the oak latch clicks shut.",
                    "new_light_reframe": "Achieves an exact 50/50 prestige HBO contrast between Beat 199's soft-erotic prose and Beat 205's crisp fade-to-black.",
                    "voice_fingerprint_check": "Dry, lucid, unarmored Clara Reid cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, settled strength feeling the unmistakable difference between dominating a room and belonging to a town that stands up for itself.",
                    "whole_life_pressure": "Raymond Cho's 9:30 AM boundary sample tomorrow and Finch's 21-day diplomatic clock ticking in the background.",
                    "sensory_perceptions": {
                        "sight": "Pale winter frost tracing the bedroom panes overlooking the snow-lit 84-acre north-orchard trail.",
                        "hearing": "Clara's soft wry laugh and the quiet click of the brass door latch.",
                        "touch_and_kinesthetics": "Her warm hand curling comfortably under his on the cool oak sill.",
                        "smell": "Woodsmoke, crisp winter linen, and faint cedar.",
                        "taste": "Clean spring water.",
                    },
                    "triggered_memories": ["Standing on Beat 192's snowy Archive steps exactly one week ago tonight."],
                    "emotions": {
                        "surface_emotion": "Warm, unhurried ease",
                        "hidden_underlying_emotion": "Deep contentment knowing he did not have to rig a single mind to watch Russell Dalton shine today",
                    },
                    "needs": ["Hold onto tonight's quiet closeness cleanly before Friday morning's creek inspection"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded adult tenderness cutting cleanly through a stressful afternoon.",
                    "whole_life_pressure": "Coordinating with Raymond Cho, Vivienne, and Margaret Fenwick by 9:00 AM tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight warming Damian's collar beside dark winter glass.",
                        "hearing": "Wind moving softly across the eaves above the quiet house.",
                        "touch_and_kinesthetics": "Warmth of his cheek beneath her palm as she draws him gently down for one slow kiss.",
                        "smell": "Oak hearth smoke and clean cotton.",
                        "taste": "Soft warmth on his lips.",
                    },
                    "triggered_memories": ["Russell Dalton striding straight past Diane Kellerman in muddy rubber boots holding Cousin Dale's Roanoke seal."],
                    "emotions": {
                        "surface_emotion": "Wry, luminous affection",
                        "hidden_underlying_emotion": "Quiet steel ready for whatever Aldridge tries next morning",
                    },
                    "needs": ["Shut the courtroom outside the bedroom door for tonight and hold Damian close"],
                    "intentions": "Share one unhurried kiss by the window, turn the brass latch softly, and let tomorrow wait until dawn.",
                    "internal_monologue": "One hundred and forty-one straight turns without a single shortcut, Vault Two still bolted, and Russell Dalton brought his own boots and his own lawyer straight into court. Latch the door, turn off the desk lamp, and let Friday wait its turn.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Steady veteran county watchfulness refusing to leave Mill Creek's boundary weir unchecked overnight.",
                    "whole_life_pressure": "Running an extra dawn pass past Dalton's bridge before Raymond Cho arrives at 9:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Headlights sweeping across fresh frost along Mill Creek Road.",
                        "hearing": "Quiet county dispatch chatter on Channel One.",
                        "touch_and_kinesthetics": "Warm heater vent blowing against gloved knuckles on the steering wheel.",
                        "smell": "Cruiser vinyl and black thermos coffee.",
                        "taste": "Bitter diner roast.",
                    },
                    "triggered_memories": ["Catching Ray Dillard's crew by Mill Creek Bridge in freezing November fog."],
                    "emotions": {
                        "surface_emotion": "Calm watchfulness",
                        "hidden_underlying_emotion": "Faint hunch that corporate crews never lose quietly in court",
                    },
                    "needs": ["Check the boundary weir at first light before Cho's 9:30 AM sample"],
                    "intentions": "Swing down Mill Creek bridge at 6:30 AM sharp and call Martin Galloway if anything smells wrong.",
                    "internal_monologue": "Quiet tonight along the main road, yet Aldridge looked mighty tight leaving Judge Fletcher's rail. I am swinging down past Russell's weir at six-thirty sharp before Mr. Cho shows up.",
                    "offscreen_activity": "Sheriff Harlan runs quiet evening patrols and schedules a 6:30 AM dawn check of Mill Creek's boundary weir ahead of Raymond Cho's 9:30 AM sample.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\n"
                "Frost silvers dark windowpanes above the snowy north-orchard trail while oak coals glow warm in the grate. Unshielded CLARA curls her warm fingers beneath Damian's palm on the sill, smiling with dry, effortless fondness.\n\n"
                "CLARA\n"
                "Worth every single minute beside his coat rack, Mr. Halvorsen. Did you see Diane Kellerman's expression when Russell Dalton marched straight down the center aisle in rubber orchard boots holding Cousin Dale's Roanoke seal? You could have spent five seconds bending Russell's mind in that kitchen Sunday and ruined the whole point. Instead, you stood empty-handed by the fridge magnets and let a stubborn neighbor own his own fight. "
                + sc("M", "person_or_agent", "npc_clara", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "composed_archival_steadiness -> warm_unhurried_certainty"}, "Clara honors Damian's 141st zero-compulsion beat after watching Russell Dalton win his own courtroom moment")
                + "\n\n"
                "She turns cleanly from the frosted glass, sliding one warm palm softly along Damian's cheek.\n\n"
                "CLARA\n"
                "One full week since we drank bourbon on Beat One's snowy steps, one hundred and forty-one straight turns without a single forced mind, and Dr. Alistair Finch sat in the back pew taking spotless notes the whole afternoon. Even Margaret Fenwick looks ready to believe Virginia can hold its own stone without asking Baltimore to rescue us. Watching ordinary craft outlast rich lawyers never gets old, Damian.\n\n"
                "Her smile eases half a degree into candid watchfulness before warmth returns cleanly.\n\n"
                "CLARA\n"
                "Still, I know that tight look Marcus Aldridge wore walking past the press rail. Seven days of verge monitoring leaves his boots far too close to our water at nine-thirty tomorrow morning. We meet Raymond Cho at the boundary weir before nine, we back Vivienne's notebooks, and we keep Graham Pinckney's phone ringing until Charleston flies north.\n\n"
                "She steps smoothly closer, rising lightly onto her toes to meet Damian's mouth in a slow, lingering kiss without haste or armor. Drawing back half an inch, she reaches past his dark linen sleeve and turns the brass bedroom latch cleanly shut.\n\n"
                "CLARA\n"
                "Until sunrise, though, neither Roanoke nor Whitehall gets past this oak door. Turn off the desk lamp, Damian, leave tomorrow's creek outside the frost, and come to bed. "
                + sc("M", "person_or_agent", "pc_damian", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "unarmored_devoted_warmth_season_4 -> quiet_chosen_stillness"}, "Damian closes the door on courtroom tension for crisp, chosen quiet beside unshielded Clara")
                + "\n\n"
                "The brass lamp clicks dark, leaving amber hearth glow across the quiet room.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Friday dawn breaks hard after the fade-to-black: Sheriff Cole Harlan and Investigator Martin Galloway knock urgently on Halvorsen Manor's sunlit kitchen terrace holding a sealed glass jar of poisoned creek water ninety minutes before Raymond Cho's court-ordered sample.",
            "prompt": "How do you respond at 7:50 AM Friday morning inside Halvorsen Manor's kitchen when Harlan and Galloway lay the contaminated Mill Creek weir jar onto the slate island?",
        },
    }

    # =========================================================================
    # BEAT 206: Salt in the Creek Ice (Friday, Jan 15, 2027 | 7:50 AM)
    # =========================================================================
    move_206 = (
        "Nine hours and twenty minutes across the fade-to-black to seven-fifty bright Friday morning "
        "inside Halvorsen Manor's frost-lit kitchen, I set toasted rye calmly beside unshielded "
        "Clara wearing my charcoal knit sweater with rolled cuffs as Henrik lays down his mortise "
        "whetstone beside steaming black coffee behind one hundred and forty-two consecutive "
        "zero-compulsion beats. Pulling the sunlit terrace door open the instant Sheriff Cole "
        "Harlan and Investigator Martin Galloway stride up from the snowy drive carrying a tagged "
        "glass water jar and jagged shards of blue industrial plastic, I glance once at the cloudy "
        "brine inside the glass and ask Galloway dryly how early Piedmont Bio-Ventures' field crew "
        "visited our creek before Raymond Cho's nine-thirty sample."
    )
    beat_206 = {
        "turn_metadata": {
            "beat_id": 206,
            "scene_title": "Salt in the Creek Ice",
            "location_id": "loc_halvorsen_manor_kitchen",
            "in_world_timestamp": "2027-01-15T07:50:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 | 7:50 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 20 minutes",
            "calendar_check": "Advances monotonically +9h 20m from 2027-01-14T22:30:00Z (Beat 205) to 2027-01-15T07:50:00Z; Friday morning straight out of Beat 205's fade-to-black.",
            "why_cut_here": "Delivers a visceral Act I escalation right out of the fade-to-black: overnight brine-and-defoliant dumping into Mill Creek's upstream feeder ditch aimed at killing off wild hill vervain to manufacture artificial patent scarcity, cleanly linked by Galloway and Isabel's freight manifest straight to Piedmont Bio-Ventures LP's Washington shell contractor with zero blame on Russell Dalton.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Harlan, Galloway, Vivienne, and Clara want immediate state criminal sampling and a judicial freeze before toxic brine kills wild red vervain rootstock along the public verge; Shenandoah's Washington shell tried to trigger artificial botanical scarcity ahead of Raymond Cho's 9:30 AM sample.",
                    "what_if_they_fail": "Wild native vervain dies off along the boundary weir, letting Aldridge argue Bramwell cannot preserve its own watershed and justifying emergency patent-rescue custody.",
                    "why_now": "Honest state hydrologist Raymond Cho arrives at the boundary weir in one hour and forty minutes (9:30 AM sharp), and brine is still flowing down the feeder ditch right now.",
                },
                "value_charge_flip": "watershed_safety: monitored_stalemate -> active_ecological_sabotage",
                "active_opposition_and_clock": "1h 40m until Raymond Cho's 9:30 AM boundary inspection; active potassium-chloride brine & synthetic defoliant contamination threatening Mill Creek's wild vervain verge.",
                "someone_behaves_badly": "Vivienne Hargrave snaps ice-cold scientific rage at Margaret Fenwick's suggestion to wait for Whitehall protocol, grabbing her heavy winter coat immediately to divert the feeder sluice before brine reaches the root beds.",
            },
            "core_problem": "When honest legal pressure stalls a Washington syndicate, they sabotage the very wild watershed they claimed to study, using artificial ecological scarcity to strip Bramwell's natural vervain immunity supply.",
            "pressure_and_dilemma": "Flushing the feeder ditch immediately saves the wild vervain rootstock yet must be documented under Harlan's and Galloway's ironclad chain of custody so Raymond Cho and Magistrate Fletcher see uncontaminated criminal proof at 9:30 AM.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SEVEN_WITH_CROWN_BENCH,
                {
                    "trg_bramwell_vervain_botanical_patent_syndicate": (
                        "firing",
                        "Overnight dumping of concentrated potassium-chloride brine and defoliant tracer matches Isabel's Roanoke freight manifest billed to Piedmont Bio-Ventures LP's shell contractor.",
                    ),
                    "trg_mill_creek_aquifer_patent_injunction": (
                        "firing",
                        "Criminal contamination directly violates Magistrate Fletcher's 7-day supervised monitoring order ninety minutes before Raymond Cho arrives.",
                    ),
                    "trg_crown_springhouse_treaty_compliance_bench": (
                        "firing",
                        "Active sabotage against the 1864 Broad Arrow watershed forces immediate emergency daylight response under Dr. Alistair Finch's watchful eye.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "At 6:35 AM Sheriff Harlan found concentrated potassium-chloride brine and synthetic defoliant tracer dumped into the upstream feeder ditch above Russell Dalton's bank",
                        "Broken blue HDPE drum lid fragments carry batch stamps matching the exact Roanoke industrial chemical invoice Isabel Morales pulled overnight for Piedmont Bio-Ventures LP's shell contractor",
                        "Zero prints or tire treads link Russell Dalton to the dump; his farm lane was untouched snow",
                    ],
                    "falsely_believes": [
                        "That the syndicate dumped defoliant purely to manufacture pharmaceutical patent-scarcity custody over a rare wild plant"
                    ],
                    "hides": [
                        "Cold prosecutor fire knowing this hands Magistrate Fletcher felony environmental-tampering grounds to freeze Shenandoah's field crew off Mill Creek"
                    ],
                    "must_not_know": [
                        "That killing wild hill vervain also strips Bramwell's natural supernatural immunity supply"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Concentrated potassium-chloride brine burns dormant wild vervain roots inside six hours if not diverted past the feeder sluice immediately",
                        "She knows exactly how to neutralize agricultural brine runoff without spoiling Galloway's sealed evidence jars for Raymond Cho",
                    ],
                    "falsely_believes": [
                        "That freezing Shenandoah's Virginia field crew via Fletcher's court will stop Aldridge from escalating further"
                    ],
                    "hides": [
                        "Fierce botanical fury seeing corporate saboteurs poison living winter rootstock"
                    ],
                    "must_not_know": [
                        "That Aldridge and Kellerman will pivot straight to a federal USPTO/USDA National Bio-Security Preemption filing naming Alderbrook Hall next"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "He logged three sterile evidence jars, tire casts, and broken blue drum fragments onto Channel One at 6:40 AM sharp before calling Galloway",
                        "Russell Dalton was already awake milking his barn stove when Harlan checked his lane, completely innocent and furious",
                    ],
                    "falsely_believes": [
                        "That catching the chemical contractor cleanly wraps up the worst of Shenandoah's dirty tricks"
                    ],
                    "hides": [
                        "Quiet small-town relief confirming his dawn hunch paid off before Raymond Cho arrived"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind vervain or Halvorsen Manor"
                    ],
                },
            },
            "cause_and_effect": "Beat 205 (Clara and Damian rested ahead of Cho's 9:30 AM sample) -> Because Harlan's dawn patrol catches Piedmont Bio-Ventures' overnight brine-and-defoliant dump matching Isabel's chemical manifest -> Vivienne and Henrik race to divert the feeder sluice cleanly under Harlan's camera, Cho and Fletcher freeze Shenandoah's crew off Mill Creek, and Isabel's Saturday five-paper expose finally pushes Charleston's Graham Pinckney onto a plane north for Sunday's 7-0 council vote.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Politely discuss diplomatic optics over breakfast coffee.",
                    "original_chosen_reaction": "Cut straight across Margaret Fenwick's caution with blazing botanical urgency, explaining the six-hour root-burn chemistry and marching straight for the sluice with zero wasted seconds.",
                    "new_light_reframe": "Grounds Vivienne's fierce craft and introduces authentic friction inside the allied camp.",
                    "voice_fingerprint_check": "Imperious, razor-practical Cambridge botanist cadence.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Jump to blaming Russell Dalton immediately.",
                    "original_chosen_reaction": "Clear Russell Dalton in his very first sentence using untouched snow tracks and Isabel's Roanoke shell invoice, showing spotless investigative fairness.",
                    "new_light_reframe": "Rewards earlier zero-compulsion trust in Russell Dalton and reinforces Galloway's incorruptible craft.",
                    "voice_fingerprint_check": "Gruff, exact Virginia state investigator cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant cold recognition that killing Bramwell's wild red vervain verge is both a corporate patent-scarcity scam AND a direct threat to the town's natural immunity barrier.",
                    "whole_life_pressure": "142 straight zero-compulsion beats standing firm while criminal brine flows toward the springhouse outfall.",
                    "sensory_perceptions": {
                        "sight": "Cloudy crystalline brine swirling inside Galloway's tagged glass jar beside jagged blue industrial drum plastic.",
                        "hearing": "Vivienne snapping sharp instructions over Fenwick's diplomatic pause.",
                        "touch_and_kinesthetics": "Warm ceramic coffee mug abandoned cleanly on slate as he shifts into crisp readiness.",
                        "smell": "Sharp metallic potassium chloride and faint burnt herbicide bleeding through the rubber jar seal.",
                        "taste": "Dark roasted coffee.",
                    },
                    "triggered_memories": ["Watching Henrik take silver-salted red vervain shot in November and remembering how lethal the plant's chemistry really is."],
                    "emotions": {
                        "surface_emotion": "Ice-calm strategic focus",
                        "hidden_underlying_emotion": "Quiet fury at watching corporate saboteurs poison living land to fake a crisis",
                    },
                    "needs": ["Help Henrik and Vivienne divert the feeder sluice cleanly under Harlan's Channel One camera before Cho arrives at 9:30 AM"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp prosecutor satisfaction seeing clean dawn evidence demolish a corporate dirty trick.",
                    "whole_life_pressure": "Getting felony environmental tampering onto Magistrate Fletcher's emergency bench before noon.",
                    "sensory_perceptions": {
                        "sight": "Broken blue HDPE lid batch stamp matching Isabel's emailed Roanoke chemical invoice.",
                        "hearing": "Henrik grabbing heavy iron sluice bars from the mudroom without hesitation.",
                        "touch_and_kinesthetics": "Cold glass evidence jar sweating slightly in kitchen warmth.",
                        "smell": "Fresh sourdough toast clashing against harsh chemical brine.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Pulling M-19 marine kerosene receipts straight onto Judge Halstead's bench in Season 2."],
                    "emotions": {
                        "surface_emotion": "Grim prosecutor focus",
                        "hidden_underlying_emotion": "Dry satisfaction watching Sheriff Harlan's dawn patrol save the day",
                    },
                    "needs": ["Keep three jars intact for Raymond Cho at 9:30 AM and serve Magistrate Fletcher an emergency cease-and-desist freeze before noon"],
                    "intentions": "Brief everyone cleanly, confirm Russell Dalton is 100% cleared, and meet Cho and Dr. Finch at the boundary weir at 9:30 AM.",
                    "internal_monologue": "Zero tracks from Russell Dalton's barn, blue drum stamps matching Isabel's Roanoke freight manifest for Piedmont Bio-Ventures' shell contractor. At nine-thirty Raymond Cho tests clean criminal sabotage, and before lunch Judge Fletcher freezes Shenandoah's boots off Mill Creek.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce botanical stewardship refusing to lose a single wild winter vervain root bed to corporate poison.",
                    "whole_life_pressure": "Six-hour root-burn window closing fast on Mill Creek's public verge.",
                    "sensory_perceptions": {
                        "sight": "Cloudy white potassium-chloride crystals settling along the glass jar rim.",
                        "hearing": "Margaret Fenwick suggesting they wait for Finch's formal diplomatic sign-off first.",
                        "touch_and_kinesthetics": "Heavy winter gloves pulling snugly over mortar-roughened palms.",
                        "smell": "Harsh agricultural brine and defoliant tracer.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Smelling kerosene smoke over Alderbrook's burnt east glasshouse in Beat 80."],
                    "emotions": {
                        "surface_emotion": "Incandescent scientific urgency",
                        "hidden_underlying_emotion": "Cold resolve realizing these men poison whatever they cannot buy",
                    },
                    "needs": ["Divert the upstream feeder ditch cleanly onto gravel drainage before brine scorches the dormant vervain roots"],
                    "intentions": "Shut down bureaucratic hesitation, head straight to the sluice with Henrik and Damian, and meet Raymond Cho at 9:30 AM.",
                    "internal_monologue": "Wait for Whitehall stationery while concentrated potassium-chloride brine burns dormant wild vervain roots in six hours? Not while I have two working hands. Henrik, bring the iron bar; we flush the weir on Sheriff Harlan's camera right now.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Swift archival clarity connecting the brine dump straight to both Cho's 9:30 AM sample and Finch's 21-day compliance bench.",
                    "whole_life_pressure": "Alerting Dr. Alistair Finch and Isabel Morales immediately so every witness sees criminal sabotage in full daylight.",
                    "sensory_perceptions": {
                        "sight": "Damian's rolled charcoal sweater sleeves steady around her wrists as she grabs her phone cleanly.",
                        "hearing": "Sheriff Harlan confirming three sterile evidence jars already logged onto Channel One.",
                        "touch_and_kinesthetics": "Cold kitchen tile under warm wool socks.",
                        "smell": "Fresh roasted coffee and harsh chemical trace.",
                        "taste": "Warm coffee.",
                    },
                    "triggered_memories": ["Watching Isabel's Sunday Extra swing Annapolis and Savannah in Season 2."],
                    "emotions": {
                        "surface_emotion": "Razor-clear readiness",
                        "hidden_underlying_emotion": "Deep quiet relief that Russell Dalton's integrity stayed spotless",
                    },
                    "needs": ["Bring Dr. Alistair Finch straight to the boundary weir beside Raymond Cho at 9:30 AM and send Galloway's jar tags to Isabel"],
                    "intentions": "Change into boots in two minutes, summon Dr. Finch to witness Cho's 9:30 AM test, and freeze Shenandoah off Mill Creek.",
                    "internal_monologue": "Concentrated brine and defoliant tracer dumped overnight to kill wild vervain and fake patent scarcity. Bring Dr. Alistair Finch straight to the weir beside Raymond Cho at nine-thirty, and let Isabel's five-paper Saturday front page wake Charleston all the way up.",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Habitual diplomatic caution briefly colliding with raw emergency field science.",
                    "whole_life_pressure": "Convincing Charleston's Graham Pinckney to fly north by Sunday for a unified 7-0 council vote.",
                    "sensory_perceptions": {
                        "sight": "Vivienne Hargrave already fastening her heavy wool coat by the kitchen door.",
                        "hearing": "Vivienne slicing through her diplomatic warning with blistering clarity.",
                        "touch_and_kinesthetics": "Warm ceramic mug set firmly back onto slate.",
                        "smell": "Coffee and chemical brine.",
                        "taste": "Plain black roast.",
                    },
                    "triggered_memories": ["Watching Eleanor Marsh admit when panic or slow caution made bad law."],
                    "emotions": {
                        "surface_emotion": "Dry, chastened poise",
                        "hidden_underlying_emotion": "Sharp respect for Vivienne's spine and growing certainty this finally breaks Pinckney's hesitation",
                    },
                    "needs": ["Phone Graham Pinckney immediately with Galloway's criminal sabotage tags and book him onto Saturday's flight north"],
                    "intentions": "Yield the field sluice cleanly to Vivienne and summon all seven houses to Bramwell for Sunday afternoon.",
                    "internal_monologue": "Vivienne is right, save the root beds first, document on camera, and the exact minute Isabel prints this brine-dumping shell contractor tomorrow morning, Graham Pinckney boards a plane north to Bramwell.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Proud Charleston vigilance digesting Tuesday's five-paper Bayshore donor story over morning grits.",
                    "whole_life_pressure": "Charleston Battery trustees debating whether to support Bramwell's botanical prior-art compact.",
                    "sensory_perceptions": {
                        "sight": "Isabel's five-paper front page folded neatly beside his Charleston Battery ledger.",
                        "hearing": "His desk phone ringing sharp with Margaret Fenwick's Annapolis mobile number.",
                        "touch_and_kinesthetics": "Cool silver fountain pen turning between his knuckles.",
                        "smell": "Strong coastal coffee and salt marsh breeze.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Standing on Wharf 14 watching Celeste Bain slip past Fort Sumter with Charleston's ledger."],
                    "emotions": {
                        "surface_emotion": "Grumpy, alert skepticism",
                        "hidden_underlying_emotion": "Hardening resolve realizing Bayshore's London losers are already running play two",
                    },
                    "needs": ["Hear concrete criminal proof before putting Charleston's seal onto a Virginia table"],
                    "intentions": "Answer Fenwick's call and book a Saturday evening flight north the moment he hears about Bayshore's shell dumping defoliant into a treaty creek.",
                    "internal_monologue": "Bayshore's London arbitrageurs funding a Roanoke biotech firm was already ugly. If Margaret tells me they just poisoned a treaty watershed overnight, I am packing wool and flying to Virginia snow tomorrow.",
                    "offscreen_activity": "Graham Pinckney answers Margaret Fenwick's urgent call in Charleston, verifies Isabel's impending Saturday chemical-sabotage story, and books a flight north to Bramwell for Sunday's full seven-house council session.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR KITCHEN - MORNING\n\n"
                "Morning sun floods white slate. Unshielded CLARA, wearing Damian's rolled charcoal knit beside HENRIK, VIVIENNE HARGRAVE, and MARGARET FENWICK, pulls back as SHERIFF COLE HARLAN and INVESTIGATOR GALLOWAY set a cloudy glass water jar and broken blue industrial plastic squarely beside the coffee mugs.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Six-thirty-five AM at the boundary weir, Damian, ninety minutes ahead of Raymond Cho's court sample. First, Russell Dalton is one hundred percent clean: untouched snow down his entire farm lane. Somebody slipped up the upstream feeder ditch overnight and dumped concentrated potassium-chloride brine mixed with synthetic defoliant tracer straight toward Mill Creek's wild vervain verge. "
                + sc("W", "object", "obj_contaminated_weir_sample", 50, {"ownership_possession": "npc_investigator_galloway_state_evidence", "spatial_location": "halvorsen_manor_kitchen", "physical_condition": "sealed_glass_jar_potassium_chloride_brine_and_defoliant_tracer_plus_blue_hdpe_lid_fragments"}, "Harlan and Galloway recover overnight brine-and-defoliant sabotage evidence from Mill Creek's upstream feeder ditch")
                + "\n\n"
                "SHERIFF COLE HARLAN\n"
                "Three sterile jars and tire casts already logged on Channel One, Clara. And look at the batch stamp melted onto that broken blue drum lid: exact match to a Roanoke industrial chemical manifest Isabel Morales tracked overnight to a Washington shell contractor billed straight under Piedmont Bio-Ventures LP.\n\n"
                "MARGARET FENWICK\n"
                "Wait one moment before touching that creek sluice, Vivienne! Let Dr. Alistair Finch verify the breach under diplomatic protocol first so London cannot claim local tampering!\n\n"
                "VIVIENNE HARGRAVE snaps her heavy wool coat straight off the chair back, eyes blazing.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Hang Whitehall stationery for thirty minutes, Senator! Concentrated potassium-chloride brine kills dormant wild hill vervain rootstock inside six hours! They are poisoning Mill Creek's natural supply to manufacture artificial patent-rescue scarcity right in front of Raymond Cho! Henrik, grab your iron sluice bar; we divert that feeder ditch onto gravel drainage on Sheriff Harlan's dashcam right now! "
                + sc("N", "rule_or_effect", "trg_bramwell_vervain_botanical_patent_syndicate", 50, {"activation_status": "firing", "intensity_level": "criminal_brine_defoliant_sabotage_traced_to_piedmont_bio_ventures_shell"}, "Shenandoah's Washington shell contractor sabotages Mill Creek's feeder ditch with brine and defoliant ahead of Raymond Cho's 9:30 AM sample", trigger_id="trg_bramwell_vervain_botanical_patent_syndicate")
                + "\n\n"
                "HENRIK\n"
                "Iron bar is by the mudroom door, Vivienne. Move now; Cole keeps Channel One running every second so Raymond Cho sees spotless evidence AND surviving root beds at nine-thirty, and not one drop of that poisoned brine touches our three hundred twelve waterworks acres.\n\n"
                "CLARA\n"
                "Go divert the ditch with Henrik and Vivienne, Damian! I am pulling on winter boots, phoning Dr. Alistair Finch to walk straight down beside Raymond Cho at nine-thirty, and Margaret, call Graham Pinckney right now: Bayshore's London syndicate just poisoned an eighteen sixty-four treaty watershed, and Isabel's five-paper Saturday front page hits every porch at dawn."
            )
        },
        "player_handoff": {
            "active_dilemma": "Piedmont Bio-Ventures LP's shell contractor dumped brine and defoliant into Mill Creek to kill wild vervain ahead of Raymond Cho's 9:30 AM sample, forcing an emergency sluice diversion, Magistrate Fletcher's field freeze, and Isabel's Saturday front-page detonation.",
            "prompt": "Two days later on Sunday afternoon, how do you hold the floor inside Founders' Archive Reading Room as all seven rotating coastal houses, including Graham Pinckney in person, convene beneath Dr. Alistair Finch's watchful alcove?",
        },
    }

    # =========================================================================
    # BEAT 207: Seven Seals Around One Watershed (Sunday, Jan 17, 2027 | 3:10 PM)
    # =========================================================================
    move_207 = (
        "Fifty-five hours and twenty minutes later at three-ten crisp Sunday afternoon inside "
        "Founders' Archive Reading Room, after Henrik and Vivienne saved Mill Creek's wild root "
        "beds on Sheriff Harlan's camera, honest hydrologist Raymond Cho's chemical report moved "
        "Magistrate Fletcher to freeze Shenandoah's field crew off Bramwell County, and Isabel "
        "Morales's Saturday five-paper front page detonated Piedmont Bio-Ventures' brine sabotage "
        "across five states, I stand quietly beside Henrik with open hands and zero compulsion "
        "across one hundred and forty-three consecutive beats. Watching Rotating Chair Margaret "
        "Fenwick gavel all seven houses to order with Charleston's Graham Pinckney finally sitting "
        "in person opposite Eleanor Marsh, Owen Gallagher, Vivienne Hargrave, Julian Brooks, and "
        "unshielded Clara while Dr. Alistair Finch and Philippa Grant observe from the north "
        "alcove, I wait calmly to see whether Charleston's pride bends toward a unified coastal seal."
    )
    beat_207 = {
        "turn_metadata": {
            "beat_id": 207,
            "scene_title": "Seven Seals Around One Watershed",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-01-17T15:10:00Z",
            "in_world_day_label": "Sunday, Jan 17, 2027 | 3:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "55 hours 20 minutes",
            "calendar_check": "Advances monotonically +55h 20m from 2027-01-15T07:50:00Z (Beat 206) to 2027-01-17T15:10:00Z; Sunday afternoon inside Founders' Archive Reading Room.",
            "why_cut_here": "Pays off the Rotating Seven-House Council's Season 4 Act I friction cleanly without losing character edge: Graham Pinckney still grumbles about snow and defends Charleston's local keys, yet lays Charleston's 1864 maritime botanical-neutrality charter onto the table to pass a 7-0 Seaboard Botanical Heritage Prior-Art & Anti-Patent Compact right under Dr. Alistair Finch's watchful eyes.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Margaret Fenwick and Clara need all seven rotating coastal houses, especially prickly Graham Pinckney, to ratify a joint Seaboard Botanical Heritage Prior-Art Compact satisfying Phase One of Finch's 21-day Compliance Bench.",
                    "what_if_they_fail": "Whitehall rules the new decentralized council fractured and suspends transatlantic treaty comity across all seven ports.",
                    "why_now": "With Shenandoah's field crew frozen in Virginia state court after Friday's brine sabotage, all seven houses finally stand in the same room before Aldridge's backers counter-strike.",
                },
                "value_charge_flip": "rotating_council_legitimacy: testy_experiment -> battle_tested_7_0_sovereignty",
                "active_opposition_and_clock": "16 days remaining on Finch's 21-day Compliance Bench (`trg_crown_springhouse_treaty_compliance_bench`); 20 days on Shenandoah's overarching 30-day state docket; 6 days on the 14-day aquifer writ.",
                "someone_behaves_badly": "Graham Pinckney tartly rejects Eleanor Marsh's attempt to tighten a drafting phrase, reminding the entire room that Charleston flew into mountain snow to bury Bayshore's London syndicate, not hand Baltimore its old gavel back.",
            },
            "core_problem": "Proving that an equal, friction-filled rotating council of seven stubborn coastal houses can outperform 162 years of unilateral Baltimore chairmanship under live crisis pressure.",
            "pressure_and_dilemma": "Forcing fake politeness would alienate Pinckney; letting genuine debate breathe under Dr. Alistair Finch's silent scrutiny proves real democratic strength.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SEVEN_WITH_CROWN_BENCH,
                {
                    "trg_hearth_threshold_covenant": (
                        "firing",
                        "143 consecutive zero-compulsion beats honored; seven equal coastal houses ratify the prior-art compact wholly through open daylight proof.",
                    ),
                    "trg_mill_creek_aquifer_patent_injunction": (
                        "firing",
                        "Magistrate Fletcher froze Shenandoah's field crew off Dalton's verge pending criminal brine-sabotage forensics, yet the underlying patent proceeding remains active.",
                    ),
                    "trg_crown_springhouse_treaty_compliance_bench": (
                        "firing",
                        "Unified 7-0 Seaboard Botanical Heritage Prior-Art Compact satisfies Phase One of Dr. Alistair Finch's 21-day Compliance Bench ahead of February 2.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_graham_pinckney": {
                    "knows": [
                        "Piedmont Bio-Ventures LP's shell contractor dumped industrial brine and defoliant into Mill Creek Friday dawn, proving Bayshore's London losers are actively sabotaging treaty watersheds",
                        "Entering Charleston's own 1864 maritime botanical-neutrality charter onto the joint 7-0 Seaboard Prior-Art Compact blocks corporate patenting across every coastal harbor while keeping Charleston's local keys strictly in South Carolina hands",
                    ],
                    "falsely_believes": [
                        "That Magistrate Fletcher's Virginia field freeze and a unified 7-0 coastal compact will force Dr. Marcus Aldridge to pack up and go home"
                    ],
                    "hides": [
                        "Grudging genuine respect for Margaret Fenwick's inaugural rotating chairmanship and Clara's calm archival poise"
                    ],
                    "must_not_know": [
                        "That Aldridge and Kellerman are preparing an emergency federal USPTO/USDA National Bio-Security Preemption filing in Washington right now"
                    ],
                },
                "npc_alistair_finch": {
                    "knows": [
                        "The Rotating Seven-House Council just passed Phase One of his diplomatic review with distinction, real messy debate yielding an uncoerced 7-0 prior-art compact backed by spotless county policing and Vivienne Hargrave's Cambridge science",
                        "Now that Phase One cleared cleanly, treaty protocol obligates him to disclose Whitehall's sealed 1864 Kew Gardens Botanical Codicil and the surviving English eighth-house heir petitioning to attend February 2's bench",
                    ],
                    "falsely_believes": [
                        "That Tuesday evening's springhouse lantern meeting will give everyone two calm weeks to prepare for the arriving English heir"
                    ],
                    "hides": [
                        "The sealed 1864 Admiralty Secret Botanical Codicil resting inside his royal-waxed London pouch"
                    ],
                    "must_not_know": [
                        "That Shenandoah Bio-Botanicals is about to bypass Virginia state court via a federal Washington bio-security preemption petition Tuesday dusk"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "Pinckney's sharp pushback stung one second, yet watching seven equal houses close ranks 7-0 without Baltimore holding a permanent gavel proves Beat 187's reform actually works",
                    ],
                    "falsely_believes": [
                        "None; genuine unsentimental institutional pride"
                    ],
                    "hides": [
                        "Quiet personal relief realizing the coast is genuinely stronger without one central bottleneck"
                    ],
                    "must_not_know": [
                        "About Whitehall's secret 1864 Kew Botanical Codicil or Shenandoah's imminent Washington federal escalation"
                    ],
                },
            },
            "cause_and_effect": "Beat 206 (Harlan and Galloway caught Piedmont Bio-Ventures' overnight brine sabotage and Vivienne saved the root beds, triggering Fletcher's field freeze and Isabel's Saturday front page) -> Because criminal watershed sabotage convinces proud Graham Pinckney to fly north and join all seven rotating houses in a 7-0 Seaboard Botanical Heritage Prior-Art Compact -> Dr. Alistair Finch certifies Phase One passed and requests a Tuesday evening meeting beside the 1864 springhouse to unseal Whitehall's final Season 4 Act I revelation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Give a warm tearful speech embracing Eleanor Marsh and Damian.",
                    "original_chosen_reaction": "Complain dryly about Virginia sleet ruining his Charleston wool, swat Marsh's drafting edit aside cleanly to keep local sovereignty intact, and slap Charleston's 1864 botanical-neutrality charter onto the table with iron maritime pragmatism.",
                    "new_light_reframe": "Turns earned alliance into authentic adult politics rather than cheap kumbaya.",
                    "voice_fingerprint_check": "Tart, dignified, unbending Charleston Battery cadence.",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "obvious_cliche_reaction": "Declare the 45-day inspection finished and book his Heathrow flight home.",
                    "original_chosen_reaction": "Record Phase One passed with genuine Oxford admiration, then quietly notify Clara and Henrik that verifying the springhouse Broad Arrow triggers one final sealed London disclosure at the springhouse Tuesday dusk.",
                    "new_light_reframe": "Preserves the overarching 45-day and 21-day clocks while launching Season 4 Act II's mystery cleanly.",
                    "voice_fingerprint_check": "Urbane, enigmatic, scrupulously fair Whitehall cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, deep satisfaction watching seven prickly coastal houses forge a real 7-0 compact through free friction rather than forced consensus.",
                    "whole_life_pressure": "143 straight zero-compulsion beats intact as Finch signals one more sealed London paper waiting Tuesday evening.",
                    "sensory_perceptions": {
                        "sight": "Seven distinct coastal brass seals pressed cleanly beside Vivienne Hargrave's Cambridge botanical prior-art tables on Clara's oak desk.",
                        "hearing": "Graham Pinckney's Lowcountry rasp sparring lightly with Eleanor Marsh before his silver pen signs black ink.",
                        "touch_and_kinesthetics": "Warm oak window molding steady against his coat sleeve.",
                        "smell": "Beeswax seal wax, hot black tea, and cedar bookshelves.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Watching seven harbors synchronize across twin screens in Nassau less than two weeks ago."],
                    "emotions": {
                        "surface_emotion": "Grounded, watchful poise",
                        "hidden_underlying_emotion": "Sharp curiosity wondering what Dr. Alistair Finch kept sealed inside his royal-waxed pouch until Phase One cleared",
                    },
                    "needs": ["Keep watch on Shenandoah's reaction to the Virginia freeze and meet Finch beside the springhouse Tuesday evening"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Stubborn Charleston pride protecting local keys while refusing to let Bayshore's London wreckage poison an American treaty creek.",
                    "whole_life_pressure": "Catching Monday morning's southbound flight back to Charleston Chancery.",
                    "sensory_perceptions": {
                        "sight": "Snow piling past the tall Archive windows onto Virginia brick.",
                        "hearing": "Lydia Brennan and Thomas Okafor confirming Savannah and Cape May's votes live over speaker.",
                        "touch_and_kinesthetics": "Heavy Charleston brass seal cool beneath his gloved fingers.",
                        "smell": "Vervain tea and warm sealing wax.",
                        "taste": "Dry herbal leaf.",
                    },
                    "triggered_memories": ["Standing on Pilot Cutter Ashley watching Bayshore's launch vanish past Fort Sumter."],
                    "emotions": {
                        "surface_emotion": "Tart, territorial pragmatism",
                        "hidden_underlying_emotion": "Grudging genuine pride seeing seven equal houses stand together without a single permanent boss",
                    },
                    "needs": ["Sign the 7-0 Seaboard Botanical Prior-Art Compact with local sovereignty clauses preserved verbatim"],
                    "intentions": "Put Charleston's 1864 maritime botanical charter onto the joint record and make clear to Finch that all seven harbors answer together.",
                    "internal_monologue": "Virginia snow is miserable, Eleanor still tries to edit everyone's commas, and Bayshore's London arbitrageurs just poured industrial brine into a treaty creek. Charleston signs seven to zero, strictly on equal rotating terms.",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet senatorial triumph seeing her inaugural six-month rotating chair deliver a real 7-0 compact under Whitehall scrutiny.",
                    "whole_life_pressure": "Keeping the seven-house council tight through February 2's Compliance Bench.",
                    "sensory_perceptions": {
                        "sight": "Seven fresh black ink signatures drying cleanly across thick rag parchment.",
                        "hearing": "Dr. Alistair Finch tapping his leather notebook closed with crisp approval from the north alcove.",
                        "touch_and_kinesthetics": "Warm brass Annapolis seal pressing solid into crimson wax.",
                        "smell": "Wax smoke and cedar shelves.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Enduring Graham Pinckney's Friday budget pushback without pulling rank."],
                    "emotions": {
                        "surface_emotion": "Crisp, victorious steadiness",
                        "hidden_underlying_emotion": "Alert political wariness at Finch requesting a Tuesday evening springhouse session",
                    },
                    "needs": ["Enter the 7-0 Seaboard Botanical Heritage Prior-Art Compact onto both Virginia court and Crown-Admiralty dockets"],
                    "intentions": "Call the 7-0 tally cleanly and confirm Tuesday evening's springhouse session with Finch.",
                    "internal_monologue": "Seven to zero, without Baltimore holding a permanent gavel and with Graham Pinckney flying into Virginia snow to sign it himself. Now let us hear what Dr. Alistair Finch kept locked inside his London pouch until we passed Phase One.",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Sincere scholarly respect for a living, argumentative, uncoerced seven-house alliance.",
                    "whole_life_pressure": "Preparing Whitehall's sealed 1864 Kew Gardens Botanical Codicil disclosure for Tuesday evening.",
                    "sensory_perceptions": {
                        "sight": "Eleanor Marsh accepting Pinckney's comma edit calmly beside Margaret Fenwick's gavel.",
                        "hearing": "Clara reading the final 7-0 Seaboard Botanical Heritage Prior-Art Compact clauses aloud.",
                        "touch_and_kinesthetics": "Smooth royal wax seal resting inside his buttoned coat pocket.",
                        "smell": "Beeswax, old paper, and chamomile-vervain.",
                        "taste": "Bitter vervain.",
                    },
                    "triggered_memories": ["Reviewing the 1864 Kew Gardens shipping manifest back in London's Admiralty vault."],
                    "emotions": {
                        "surface_emotion": "Warm, dry Oxford approval",
                        "hidden_underlying_emotion": "Sober diplomatic weight knowing Tuesday evening's eighth-house disclosure changes Season 4's whole horizon",
                    },
                    "needs": ["Certify Phase One passed cleanly and convene Damian, Clara, Henrik, and Vivienne at the springhouse Tuesday at 7:45 PM"],
                    "intentions": "Commend the council sincerely and set Tuesday dusk's lantern meeting beside the Broad Arrow stone.",
                    "internal_monologue": "Genuine friction, genuine sovereignty, zero coerced minds, and criminal brine sabotage met strictly through lawful county policing and clean botanical science. Phase One passes with honors. Tuesday evening beside the springhouse stone, they deserve the rest of Whitehall's 1864 ledger.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Radiant archival steadiness seeing Bramwell's Vault Two herbarium and all seven coastal charters lock into one durable prior-art shield.",
                    "whole_life_pressure": "Coordinating with Vivienne, Harlan, and Galloway ahead of Finch's Tuesday evening springhouse meeting.",
                    "sensory_perceptions": {
                        "sight": "All seven coastal signatures resting cleanly beside Julian Brooks's spectroscopy certificate.",
                        "hearing": "Finch praising their unforced daylight conduct from the north alcove.",
                        "touch_and_kinesthetics": "Warm wooden pen resting lightly beside her archival stamp.",
                        "smell": "Sealing wax and fresh winter wool.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Standing in this reading room Friday afternoon wondering whether Graham Pinckney would ever back Virginia."],
                    "emotions": {
                        "surface_emotion": "Poised, luminous satisfaction",
                        "hidden_underlying_emotion": "Sharp curiosity about what Finch is waiting until Tuesday evening at the springhouse to unseal",
                    },
                    "needs": ["File the 7-0 compact onto Magistrate Fletcher's Virginia docket Monday morning and meet Finch beside the springhouse Tuesday at 7:45 PM"],
                    "intentions": "Seal Bramwell's archival standards vote cleanly and invite Vivienne to stay for Tuesday evening's springhouse session.",
                    "internal_monologue": "Seven to zero, with Graham Pinckney sitting right across my oak desk grumbling about sleet while backing Bramwell's creek. And now Dr. Alistair Finch wants two brass lanterns by the springhouse Tuesday evening. Season Four is only warming up.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Unrelenting five-paper investigative momentum watching Washington federal USPTO/USDA dockets after her Saturday brine expose blew up.",
                    "whole_life_pressure": "Confirming an emergency federal preemption alert flashing across her D.C. patent-court wire.",
                    "sensory_perceptions": {
                        "sight": "Emergency federal USPTO/USDA National Bio-Security Preemption filing scrolling fast across her pressroom monitor.",
                        "hearing": "Two regional editors ringing her line simultaneously.",
                        "touch_and_kinesthetics": "Cold coffee forgotten beside her clattering keyboard.",
                        "smell": "Newsprint ink and heated electronics.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Hannah Greer serving federal watershed preemption the exact morning Richmond state angles closed in Season 2."],
                    "emotions": {
                        "surface_emotion": "Electric journalistic focus",
                        "hidden_underlying_emotion": "Fierce determination to verify every page before walking up the springhouse trail Tuesday dusk",
                    },
                    "needs": ["Pull the complete Washington USPTO/USDA emergency filing naming Alderbrook Hall before Tuesday evening"],
                    "intentions": "Verify every federal docket signature and walk straight up the public springhouse trail Tuesday dusk with breaking print.",
                    "internal_monologue": "Magistrate Fletcher froze their Virginia field crew after Saturday's brine front page, so Marcus Aldridge and Diane Kellerman just skipped state court completely and filed a federal National Bio-Security Preemption petition in Washington naming Vivienne's Goochland glasshouse!",
                    "offscreen_activity": "Isabel catches an emergency Washington USPTO/USDA National Bio-Security Preemption Patent Petition filed by Shenandoah Bio-Botanicals and Piedmont Bio-Ventures LP targeting Alderbrook Hall's winter vervain cold-frames.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "Seven brass coastal seals ring Clara's oak table as MARGARET FENWICK presides beside GRAHAM PINCKNEY in person, ELEANOR MARSH, OWEN GALLAGHER, VIVIENNE HARGRAVE, JULIAN BROOKS, unshielded CLARA, HENRIK, and Damian, while Savannah, Cape May, and Wilmington glow live on screen and DR. ALISTAIR FINCH observes from the north alcove.\n\n"
                "GRAHAM PINCKNEY\n"
                "Do not touch my comma on section three, Eleanor, and spare me warm Virginia applause. Your mountain sleet ruined a good Charleston overcoat. I flew north for one hard reason: Saturday's five-paper expose proved Bayshore's distressed London arbitrageurs funded a shell crew to dump industrial brine into a treaty creek! Charleston lays its eighteen sixty-four maritime botanical-neutrality charter onto this desk strictly to bury Bayshore's syndicate while keeping every South Carolina key in local hands. Aye! "
                + sc("M", "group_or_faction", "grp_rotating_seven_house_council", 50, {"cohesion": "real_coastal_budget_friction -> battle_tested_7_0_sovereignty", "external_stance": "unified_seaboard_botanical_prior_art_compact_ratified"}, "Graham Pinckney flies north and joins all seven rotating houses in a 7-0 Seaboard Botanical Heritage Prior-Art Compact")
                + "\n\n"
                "ELEANOR MARSH\n"
                "Your comma stands untouched, Graham. Baltimore votes aye beside Savannah, Cape May, Wilmington, St. Michaels, Annapolis, and Bramwell Crossing, strictly as one equal house out of seven.\n\n"
                "MARGARET FENWICK stamps crimson wax cleanly across the parchment.\n\n"
                "MARGARET FENWICK\n"
                "Seven to zero! The Seaboard Botanical Heritage Prior-Art and Anti-Patent Compact stands ratified under rotating equal governance, backing Dr. Hargrave's Cambridge science, Julian Brooks's verified assay, and Magistrate Fletcher's criminal brine-sabotage freeze barring Shenandoah's field crew from Bramwell County.\n\n"
                "From the north alcove, DR. ALISTAIR FINCH steps smoothly forward beside PHILIPPA GRANT, dry Oxford warmth lighting his gaze.\n\n"
                "ALISTAIR FINCH\n"
                "Splendid, messy, uncoerced governance, Senator Fenwick. Real debate, zero central coercion, criminal sabotage answered strictly by county law and honest hydrology, and seven equal seals drying in daylight. Whitehall formally certifies Phase One of your twenty-one-day Compliance Bench passed with distinction. "
                + sc("N", "rule_or_effect", "trg_crown_springhouse_treaty_compliance_bench", 25, {"activation_status": "firing", "intensity_level": "phase_one_certified_passed_ahead_of_feb_2_bench"}, "Dr. Alistair Finch certifies Phase One of the 21-day Compliance Bench passed following the 7-0 prior-art compact", trigger_id="trg_crown_springhouse_treaty_compliance_bench")
                + "\n\n"
                "CLARA\n"
                "Thank you, Dr. Finch. Though judging by how carefully your fingers just rested on that navy coat pocket, Phase One is not the last paper resting inside your London pouch.\n\n"
                "ALISTAIR FINCH\n"
                "Sharp eyes, Miss Reid. Now that your rotating council proved it can govern upright, treaty honor obligates Whitehall to unseal one eighteen sixty-four Kew Gardens record beside your springhouse Broad Arrow. Tuesday evening at seven-forty-five sharp, bring two warm lanterns, Dr. Hargrave, and both Halvorsen brothers."
            )
        },
        "player_handoff": {
            "active_dilemma": "The Rotating Seven-House Council overcame real friction to pass a unified 7-0 botanical prior-art compact and clear Phase One of Finch's review, yet Finch holds a sealed 1864 Kew Gardens disclosure for Tuesday evening beside the springhouse.",
            "prompt": "Two evenings later at 7:45 PM Tuesday beneath two storm lanterns on the snow-lit 84-acre springhouse trail, how do you meet Dr. Alistair Finch as Isabel Morales arrives briskly up the public path with breaking Washington news?",
        },
    }

    # =========================================================================
    # BEAT 208: The Lantern at the Springhouse (Tuesday, Jan 19, 2027 | 7:45 PM)
    # [SEASON 4 ACT I CURTAIN, 144 CONSECUTIVE ZERO-COMPULSION BEATS!]
    # =========================================================================
    move_208 = (
        "Fifty-two hours and thirty-five minutes later at seven-forty-five crisp Tuesday evening "
        "beneath two warm brass storm lanterns beside our eighteen sixty-four limestone springhouse "
        "on Halvorsen Manor's snow-draped eighty-four-acre Public River-Trail Heritage Easement "
        "overlooking the three hundred twelve orange-staked municipal waterworks acres, I stand "
        "calmly beside unshielded Clara, Henrik, Dr. Vivienne Hargrave, Sheriff Cole Harlan, and "
        "Investigator Martin Galloway with open hands and zero compulsion across one hundred and "
        "forty-four consecutive beats. Watching Dr. Alistair Finch and Philippa Grant unseal a "
        "royal-waxed London leather pouch beside the carved Broad Arrow stone just as Isabel "
        "Morales strides briskly up the public trail holding a breaking Washington federal wire, "
        "I hold completely still as Season Four's twin storms break wide open in the snow."
    )
    beat_208 = {
        "turn_metadata": {
            "beat_id": 208,
            "scene_title": "The Lantern at the Springhouse",
            "location_id": "loc_north_orchard_springhouse_trail",
            "in_world_timestamp": "2027-01-19T19:45:00Z",
            "in_world_day_label": "Tuesday, Jan 19, 2027 | 7:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "52 hours 35 minutes",
            "calendar_check": "Advances monotonically +52h 35m from 2027-01-17T15:10:00Z (Beat 207) to 2027-01-19T19:45:00Z; mid-January Tuesday evening beside the 1864 springhouse closing Season 4 Act I cleanly.",
            "why_cut_here": "Delivers Season 4 Act I's twin-barrel cliffhanger while locking 144 consecutive zero-compulsion beats and every permanent real cost intact: (1) Isabel breaks news that Aldridge and Kellerman bypassed Virginia state court with an emergency Washington USPTO/USDA National Bio-Security Preemption Petition targeting Vivienne's Alderbrook cold-frames on a compressed 12-day federal clock, AND (2) Finch unseals the 1864 Kew Gardens Secret Botanical Codicil revealing an unrecorded eighth founding house whose surviving English heir just petitioned London to appear in person at February 2's Compliance Bench!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian, Clara, Henrik, and Vivienne want to protect both Mill Creek and Alderbrook's winter vervain supply while completing Finch's compliance bench; Shenandoah just escalated to federal bio-security preemption in Washington while Whitehall reveals an eighth 1864 Kew founding heir flying west for February 2.",
                    "what_if_they_fail": "Federal Washington preemption strips Vivienne's Alderbrook cold-frames into corporate bio-security monopoly AND the unrecorded eighth English heir challenges Bramwell's 1864 botanical custody at Finch's bench.",
                    "why_now": "Both overarching Season 4 clocks just snapped into full Act II acceleration simultaneously beside the snow-lit 1864 Broad Arrow stone.",
                },
                "value_charge_flip": "act_one_relief: local_state_freeze_and_7_0_unity -> dual_federal_and_transatlantic_crucible",
                "active_opposition_and_clock": "All 4 Season 4 clocks roaring into Act II: Shenandoah's 30-day docket compressed by a 12-day federal USPTO/USDA National Bio-Security Preemption clash (`trg_bramwell_vervain_botanical_patent_syndicate` + `trg_mill_creek_aquifer_patent_injunction`) AND London's 45-day audit / Feb 2 Compliance Bench (`trg_london_privy_admiralty_archivist` + `trg_crown_springhouse_treaty_compliance_bench`) escalated by the arriving English eighth-house Kew heir!",
                "someone_behaves_badly": "Vivienne Hargrave slices crisp frost straight across Dr. Alistair Finch's polite diplomatic preamble the second Isabel names Alderbrook Hall in Washington's bio-security filing, refusing to let either Whitehall or Washington turn her family's glass into someone else's reserve.",
            },
            "core_problem": "Winning clean in Bramwell County and uniting seven American coastal houses did not end Season 4, it provoked both a Washington federal bio-security preemption strike against Alderbrook Hall AND the arrival of an unrecorded 1864 English Kew founding heir.",
            "pressure_and_dilemma": "Defend Alderbrook's self-funded glasshouse against federal Washington preemption inside twelve days while welcoming an unknown 1864 English Kew heir onto Halvorsen Manor's public trail for February 2's Compliance Bench, all without breaking 144 consecutive beats of zero compulsion.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SEVEN_WITH_CROWN_BENCH,
                {
                    "trg_hearth_threshold_covenant": (
                        "firing",
                        "144 consecutive zero-compulsion beats complete across Seasons 2, 3, and Season 4 Act I with Clara wholly unshielded and 'Close the ledger' armed.",
                    ),
                    "trg_1864_sanctuary_reciprocity_seal": (
                        "active_latent",
                        "All permanent costs stand honored in snow: 396 ceded/eased acres (312 waterworks + 84 river trail), $700,000 public endowments, Henrik's scarred shoulder, Vivienne's self-funded Alderbrook masonry, Galloway's rural exile, Celeste Bain's 12-month probation, and Isabel's unbought 5-paper bureau.",
                    ),
                    "trg_bramwell_vervain_botanical_patent_syndicate": (
                        "firing",
                        "Aldridge and Kellerman bypass Virginia's field freeze by filing an emergency federal USPTO/USDA National Bio-Security Preemption Patent Petition targeting Vivienne's Alderbrook cold-frames.",
                    ),
                    "trg_mill_creek_aquifer_patent_injunction": (
                        "firing",
                        "Virginia state aquifer docket collides directly with Shenandoah's new 12-day federal Washington preemption filing.",
                    ),
                    "trg_london_privy_admiralty_archivist": (
                        "firing",
                        "Finch unseals the 1864 Admiralty Kew Botanical Codicil naming an unrecorded eighth founding house whose surviving English heir flies west for February 2.",
                    ),
                    "trg_crown_springhouse_treaty_compliance_bench": (
                        "firing",
                        "Fourteen days remain until Finch's February 2 Compliance Bench, now including the arriving English eighth-house Kew petitioner.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Facing criminal brine-sabotage fallout in Virginia, Dr. Marcus Aldridge and Diane Kellerman filed an emergency federal USPTO/USDA National Bio-Security Preemption Patent Petition in Washington backed by Piedmont Bio-Ventures LP",
                        "The federal petition explicitly designates Dr. Vivienne Hargrave's Goochland Verbena sanguinea hyemalis cold-frames as a 'critical strategic alkaloid reserve' with a 12-day federal evidentiary show-cause deadline",
                    ],
                    "falsely_believes": [
                        "That the federal bio-security filing is strictly a ruthless pharmaceutical-lobby end-run around Magistrate Fletcher's Virginia freeze"
                    ],
                    "hides": [
                        "Fierce reporter's adrenaline marching up the snowy public trail ahead of every wire service on the coast"
                    ],
                    "must_not_know": [
                        "Supernatural compulsion-blocking properties of red vervain or Halvorsen biology"
                    ],
                },
                "npc_alistair_finch": {
                    "knows": [
                        "Whitehall's sealed 1864 Admiralty Secret Botanical Codicil documents that an unrecorded eighth founding house, an English Kew-licensed botanical trust, originally shipped the frost-hardy Verbena sanguinea rootstock from Kew Gardens to Mill Creek's springhouse and Alderbrook Hall in 1864",
                        "That eighth house's surviving English heir just petitioned London's Crown-Admiralty Commission to appear in person at Bramwell's February 2 Compliance Bench",
                        "Combined with Shenandoah's Washington bio-security preemption filing, Bramwell faces both federal Washington pressure and an unrecorded 1864 English claimant simultaneously",
                    ],
                    "falsely_believes": [
                        "None; laying Whitehall's full remaining 1864 card squarely into daylight as promised"
                    ],
                    "hides": [
                        "Dry, genuine respect seeing Clara Reid and Damian Halvorsen absorb a double transatlantic shock without blinking once"
                    ],
                    "must_not_know": [
                        "Whether the arriving English eighth-house heir intends to ally with Bramwell against Washington preemption or claim sovereign Kew title over the winter vervain"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Washington just named her self-funded Alderbrook cold-frames a 'critical strategic alkaloid reserve' on a 12-day federal show-cause clock",
                        "An unrecorded 1864 English Kew founding house supplied the original winter vervain rootstock to Thomas Hargrave and Halvorsen Manor's springhouse, and its surviving heir lands before February 2",
                    ],
                    "falsely_believes": [
                        "None; crystal clear and ready for war in both Washington and Virginia"
                    ],
                    "hides": [
                        "Fierce quiet awe realizing Thomas Hargrave's winter vervain roots ran all the way back to Kew Gardens"
                    ],
                    "must_not_know": [
                        "The English heir's exact name and opening gambit in Chunk 16"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "144 consecutive zero-compulsion beats stand unbroken across Seasons 2, 3, and Season 4 Act I, with 396 public acres, $700,000 in public endowments, and seven unified coastal houses standing behind them",
                        "Twelve days remain to crush Shenandoah's federal Washington bio-security preemption over Alderbrook Hall and fourteen days remain until Finch's February 2 Compliance Bench welcomes an unrecorded 1864 English Kew heir",
                    ],
                    "falsely_believes": [
                        "None; wholly unshielded, sovereign, and locked in beside Damian"
                    ],
                    "hides": [
                        "Quiet electric steadiness looking across the lantern-lit snow at Damian's empty hands"
                    ],
                    "must_not_know": [
                        "What specific surprises Season 4 Act II (Chunk 16, Beats 209-224) delivers"
                    ],
                },
            },
            "cause_and_effect": "Beat 207 (The Rotating Council passed a 7-0 prior-art compact clearing Phase One and Finch summoned everyone to the springhouse) -> Because Isabel breaks Shenandoah's emergency 12-day Washington USPTO/USDA Bio-Security Preemption filing targeting Alderbrook Hall right as Finch unseals Whitehall's 1864 Kew Botanical Codicil naming an arriving eighth English founding heir -> Season 4 Act I closes on a roaring dual-ocean cliffhanger launching Chunk 16 (Season 4 Act II) with 144 consecutive zero-compulsion beats intact.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Panic and beg Halvorsen Manor to hide her glasshouse plants.",
                    "original_chosen_reaction": "Square her shoulders beneath the storm lantern, inform both Washington and Whitehall that four lime-and-stone courses of Alderbrook glass do not bend for federal lobbyists or English heirs, and demand Finch's 1864 Kew codicil copy immediately.",
                    "new_light_reframe": "Cements Vivienne as an indomitable equal lead entering Season 4 Act II.",
                    "voice_fingerprint_check": "Unbending, razor-sharp Tidewater botanist cadence.",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "obvious_cliche_reaction": "Smirk like a secret mastermind revealing a trap.",
                    "original_chosen_reaction": "Lay the 1864 Kew Gardens Botanical Codicil flat onto the springhouse stone with grave British candor, warning them squarely that he neither invited the surviving English heir nor knows whether they arrive as ally or rival.",
                    "new_light_reframe": "Keeps Finch trustworthy and morally complex while maximizing Act II suspense.",
                    "voice_fingerprint_check": "Grave, precise, honorable Whitehall archivist cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, grounded readiness spanning 144 unbroken zero-compulsion beats, completely free of his old Beat 1 swagger and wholly present beside Clara and Henrik.",
                    "whole_life_pressure": "Twelve days on Washington's federal preemption strike and fourteen days until February 2's Compliance Bench with an arriving English Kew heir.",
                    "sensory_perceptions": {
                        "sight": "Two warm brass storm lanterns gilding the carved 1864 Broad Arrow stone, the snowy 84-acre river trail, and the distant orange stakes of Bramwell's 312 waterworks acres.",
                        "hearing": "Mill Creek flowing dark beneath shelf ice as Isabel's brisk voice and Finch's crisp English baritone trade twin bombshells.",
                        "touch_and_kinesthetics": "Clara's warm gloved fingers resting lightly against his wool sleeve beside his empty hands.",
                        "smell": "Fresh January snow, warm lantern oil, cedar trail posts, and faint chamomile-vervain from Finch's collar.",
                        "taste": "Crisp mountain winter air.",
                    },
                    "triggered_memories": ["Standing on snowy Founders' Archive steps twelve nights ago wondering what February would bring from Roanoke and London."],
                    "emotions": {
                        "surface_emotion": "Razor-calm sovereign steadiness",
                        "hidden_underlying_emotion": "Quiet exhilaration facing two worthy storms side-by-side with unshielded Clara, equal Henrik, and seven unified houses",
                    },
                    "needs": ["Absorb both the Washington federal bio-security preemption filing and Whitehall's 1864 Kew eighth-house codicil cleanly entering Season 4 Act II"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought five-paper urgency delivering breaking federal news cleanly on public trail ground.",
                    "whole_life_pressure": "Coordinating her Washington bureau stringer to pull Piedmont Bio-Ventures' federal lobbying disclosures overnight.",
                    "sensory_perceptions": {
                        "sight": "Lantern light shining across stamped USPTO/USDA federal preemption headers in her gloved hand.",
                        "hearing": "Vivienne Hargrave inhaling sharp and steady beside the limestone culvert.",
                        "touch_and_kinesthetics": "Cold wire printout crinkling briskly in twenty-degree breeze.",
                        "smell": "Snowmelt and warm lantern kerosene.",
                        "taste": "Cold night air.",
                    },
                    "triggered_memories": ["Racing up Main Street in Beat 96 holding Dean Carver's federal arson affidavit."],
                    "emotions": {
                        "surface_emotion": "Electric journalistic sharpness",
                        "hidden_underlying_emotion": "Grim satisfaction realizing her five-paper bureau is already five miles ahead of Washington's spin team",
                    },
                    "needs": ["Put the Washington federal bio-security filing straight into Vivienne's and Galloway's hands before midnight print"],
                    "intentions": "Deliver the breaking federal preemption copy cleanly and note Finch's 1864 Kew codicil for her own notebook.",
                    "internal_monologue": "Blocked by Magistrate Fletcher in Virginia, so Marcus Aldridge and Diane Kellerman ran straight to Washington's federal bio-security preemption desk naming Alderbrook Hall on a twelve-day clock. And now London's Crown Archivist just pulled a nineteenth-century Kew codicil out of his pocket. Five mastheads are going to love February.",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Scrupulous diplomatic fairness ensuring Bramwell hears Whitehall's whole historical truth in clean daylight.",
                    "whole_life_pressure": "Preparing for February 2's formal Compliance Bench as both Washington preemption and an arriving English heir collide.",
                    "sensory_perceptions": {
                        "sight": "Yellow storm-lantern glow gleaming across the 1864 Admiralty Kew Botanical Codicil laid flat beside the carved Broad Arrow stone.",
                        "hearing": "Henrik Halvorsen's steady, unhurried baritone echoing beside Mill Creek.",
                        "touch_and_kinesthetics": "Cold parchment vellum beneath his gloved fingertips.",
                        "smell": "Old British rag parchment, cold limestone, and snow.",
                        "taste": "Bitter vervain pastille.",
                    },
                    "triggered_memories": ["Breaking the royal wax seal on the Kew Gardens 1864 ledger inside Whitehall before boarding his Dulles flight."],
                    "emotions": {
                        "surface_emotion": "Grave, candid authority",
                        "hidden_underlying_emotion": "Quiet admiration seeing this Virginia house absorb twin shocks without losing an inch of poise",
                    },
                    "needs": ["Hand Clara and Vivienne a certified copy of the 1864 Kew Botanical Codicil and give honest warning of the arriving English eighth-house heir"],
                    "intentions": "Lay Whitehall's final 1864 card straight onto the springhouse stone cleanly.",
                    "internal_monologue": "Twelve days until Washington tries seizing Dr. Hargrave's cold-frames under federal bio-security preemption, and fourteen days until February second brings the surviving English heir of the unrecorded eighth Kew house straight to this springhouse. Good thing Bramwell Crossing has one hundred forty-four unforced turns under its boots.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Unbreakable Tidewater defiance guarding every stone and cold-frame she built on her own sweat.",
                    "whole_life_pressure": "Defending Alderbrook Hall against Washington's 12-day federal preemption clock while finishing her fifth lime wall course.",
                    "sensory_perceptions": {
                        "sight": "Her grandfather's foundry name listed beside Kew Gardens inside Finch's 1864 parchment codicil.",
                        "hearing": "Galloway confirming his quiet Blue Ridge office is already copying Virginia's criminal brine-sabotage evidence straight to Washington federal prosecutors.",
                        "touch_and_kinesthetics": "Warm brass lantern glow touching her mortar-roughened knuckles.",
                        "smell": "Cold creek water and old parchment.",
                        "taste": "Dry winter frost.",
                    },
                    "triggered_memories": ["Watching Alderbrook's burnt east glasshouse rise four fresh courses of lime-and-stone strictly on her own five-year budget."],
                    "emotions": {
                        "surface_emotion": "Blazing Tidewater steel",
                        "hidden_underlying_emotion": "Fierce readiness refusing to surrender one dormant vervain root to Washington or London",
                    },
                    "needs": ["Pair Galloway's criminal brine-sabotage evidence with the 7-0 prior-art compact to smash Washington's preemption petition inside twelve days"],
                    "intentions": "Claim her certified copy of the 1864 Kew codicil and rally straight into Season 4 Act II.",
                    "internal_monologue": "Washington calls my self-funded Alderbrook cold-frames a critical strategic alkaloid reserve on a twelve-day clock, and Kew Gardens turns out to be the eighth hidden root behind eighteen sixty-four. Fine. Let both capitals come; they will find four fresh courses of Virginia stone waiting.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Luminous archival poise completely anchored in 144 straight zero-compulsion beats and chosen home.",
                    "whole_life_pressure": "Twelve days on Washington's federal preemption clock and fourteen days until February 2's Crown Compliance Bench.",
                    "sensory_perceptions": {
                        "sight": "Damian standing calm and empty-handed beside Henrik's scarred shoulder beneath two warm storm lanterns overlooking 396 snowy public acres.",
                        "hearing": "Sheriff Harlan's steady reassurance beside Investigator Galloway's dry Virginia grit.",
                        "touch_and_kinesthetics": "Damian's warm wool sleeve steady beneath her unshielded hand.",
                        "smell": "Fresh winter snow, lantern oil, and old 1864 parchment.",
                        "taste": "Crisp cold air.",
                    },
                    "triggered_memories": ["Walking these exact snowy steps twelve nights ago closing Season 3 with zero secrets left between them."],
                    "emotions": {
                        "surface_emotion": "Luminous, unflinching clarity",
                        "hidden_underlying_emotion": "Deep quiet certainty that honest craft and seven unified houses will meet both storms standing upright",
                    },
                    "needs": ["Hold all seven rotating houses, Alderbrook's science, and Bramwell's daylight law unified heading into Season 4 Act II"],
                    "intentions": "Accept Finch's 1864 Kew codicil cleanly and turn with Damian straight toward the next twelve days.",
                    "internal_monologue": "One hundred and forty-four straight turns without forcing a single mind. Twelve days to beat Washington's federal bio-security preemption for Vivienne, fourteen days until an unrecorded eighth English Kew heir steps onto our snowy trail for February second. Bring on Act Two.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned Maryland senatorial alertness preparing seven coastal houses for federal Washington preemption warfare.",
                    "whole_life_pressure": "Mobilizing Annapolis, Charleston, Savannah, Cape May, Wilmington, and St. Michaels lawyers overnight.",
                    "sensory_perceptions": {
                        "sight": "Clara's urgent text summarizing Washington's bio-security filing and Whitehall's 1864 Kew codicil glowing on her Annapolis desk.",
                        "hearing": "Winter rain pattering softly against Chesapeake glass.",
                        "touch_and_kinesthetics": "Warm brass gavel resting solid beside her telephone.",
                        "smell": "Earl Grey tea and bitter vervain leaf.",
                        "taste": "Hot tea.",
                    },
                    "triggered_memories": ["Striking crimson wax across Sunday's 7-0 Seaboard Botanical Prior-Art Compact."],
                    "emotions": {
                        "surface_emotion": "Crisp command",
                        "hidden_underlying_emotion": "Quiet steel knowing Washington picked the exact wrong week to test a newly unified seven-house council",
                    },
                    "needs": ["File the 7-0 Seaboard Prior-Art Compact directly onto Washington's federal docket by Thursday morning"],
                    "intentions": "Call Graham Pinckney and Eleanor Marsh first thing at dawn to mount a unified seven-house federal intervention.",
                    "internal_monologue": "An emergency federal bio-security preemption claim AND an eighth 1864 English Kew heir landing before February second. Good thing our rotating council already voted seven to zero.",
                    "offscreen_activity": "Inaugural Rotating Chair Margaret Fenwick mobilizes all seven coastal houses' appellate counsel to counter Shenandoah's Washington federal preemption filing alongside Bramwell.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NORTH-ORCHARD SPRINGHOUSE TRAIL - NIGHT\n\n"
                "Two brass storm lanterns gild snow across Halvorsen Manor's 84-acre river trail above Bramwell's 312 orange-staked waterworks acres. DR. ALISTAIR FINCH and PHILIPPA GRANT unseal a royal-waxed London pouch beside the 1864 Broad Arrow stone before Damian, unshielded CLARA, HENRIK, VIVIENNE HARGRAVE, SHERIFF COLE HARLAN, and INVESTIGATOR GALLOWAY as ISABEL strides briskly up the public path waving a fresh wire.\n\n"
                "ISABEL\n"
                "Save your wax seal thirty seconds, Dr. Finch, because Washington just dropped a hammer! Facing criminal brine-sabotage fallout under Magistrate Fletcher's freeze, Dr. Marcus Aldridge and Diane Kellerman bypassed Virginia state court completely an hour ago: Shenandoah Bio-Botanicals and Piedmont Bio-Ventures LP just filed an emergency federal USPTO and USDA National Bio-Security Preemption Patent Petition naming Dr. Vivienne Hargrave's Goochland Verbena sanguinea hyemalis cold-frames a critical strategic alkaloid reserve on a compressed twelve-day federal show-cause clock! "
                + sc("N", "rule_or_effect", "trg_bramwell_vervain_botanical_patent_syndicate", 75, {"activation_status": "firing", "intensity_level": "emergency_12_day_federal_uspto_usda_biosecurity_preemption_targeting_alderbrook"}, "Shenandoah bypasses Virginia state court via an emergency 12-day federal USPTO/USDA National Bio-Security Preemption Petition naming Vivienne's Alderbrook cold-frames", trigger_id="trg_bramwell_vervain_botanical_patent_syndicate")
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Four lime-and-stone courses built strictly on my own sweat and budget, and Washington lobbyists think federal preemption hands them my cold-frames in twelve days? Martin, wire Friday's criminal brine-sabotage jars straight to federal prosecutors tonight!\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Already scanning the chain-of-custody tags from my quiet Blue Ridge desk by midnight, Vivienne. Nobody turns criminal creek poisoning into a federal bio-security trophy.\n\n"
                "DR. ALISTAIR FINCH sets a yellowed 1864 parchment cleanly beside the carved Broad Arrow stone in lantern light, grave and wholly candid.\n\n"
                "ALISTAIR FINCH\n"
                "Then you need Whitehall's final eighteen sixty-four disclosure tonight more than ever, Dr. Hargrave. This is the sealed eighteen sixty-four Admiralty Secret Botanical Codicil from Kew Gardens. Seven American houses signed the coastal charters, yet an unrecorded eighth founding house in England originally supplied Kew's frost-hardy red vervain rootstock to this springhouse and Alderbrook Hall. This morning that eighth house's surviving English heir formally petitioned London to appear in person at our February second Compliance Bench. I neither summoned them nor know whether they arrive as ally or rival. "
                + sc("N", "rule_or_effect", "trg_london_privy_admiralty_archivist", 75, {"activation_status": "firing", "intensity_level": "1864_kew_botanical_codicil_unsealed_eighth_english_founding_heir_arriving_feb_2"}, "Dr. Alistair Finch unseals the 1864 Kew Botanical Codicil revealing an unrecorded eighth English founding house whose surviving heir petitions to attend February 2's Compliance Bench", trigger_id="trg_london_privy_admiralty_archivist")
                + "\n\n"
                "HENRIK\n"
                "Three hundred ninety-six permanent public acres, seven hundred thousand public dollars, seven unified coastal houses, and one hundred forty-four straight turns without forcing one living mind, Damian. Now Washington and Kew Gardens both knock inside two weeks.\n\n"
                "CLARA rests her warm gloved hand lightly against Damian's empty wool sleeve beneath the falling snow.\n\n"
                "CLARA\n"
                "Twelve days to break Washington's federal bio-security grab for Vivienne, fourteen days until an unrecorded English eighth-house heir walks our snowy springhouse trail, and not one secret left behind locked doors. Come on, Damian; Season Four just turned serious."
            )
        },
        "player_handoff": {
            "active_dilemma": "With 144 consecutive zero-compulsion beats intact, two converging Act II storms erupt simultaneously: Shenandoah's 12-day federal USPTO/USDA Bio-Security Preemption strike against Vivienne's Alderbrook cold-frames AND the surviving English heir of an unrecorded 1864 Kew eighth founding house flying west for Finch's February 2 Compliance Bench.",
            "prompt": "Launch Season 4 Act II (Chunk 16, Beats 209-224) into Washington's federal bio-security clash and the arrival of Kew's surviving eighth-house English heir.",
        },
    }

    return [
        (move_205, beat_205),
        (move_206, beat_206),
        (move_207, beat_207),
        (move_208, beat_208),
    ]


CHUNK_15_CHRONICLE = (
    "From Thursday night, Jan 7 (11:05 PM) through Tuesday evening, Jan 19 (7:45 PM), Beats 193-208 "
    "drove Season 4 Act I across 12 winter days, extending the unbroken zero-compulsion streak from "
    "128 to 144 consecutive beats while keeping every permanent cost intact (396 public acres, $700,000 "
    "public endowments, Henrik's scarred shoulder, Vivienne's four self-funded Alderbrook stone courses, "
    "Galloway's quiet Blue Ridge exile, Celeste Bain's 12-month bar probation, and Isabel's unbought "
    "five-paper bureau). After Shenandoah Bio-Botanicals probed the newly public 84-acre springhouse "
    "trail from debt-strapped neighbor Russell Dalton's creek verge, patent litigator Diane Kellerman "
    "served a 14-day Mill Creek Aquifer Sampling Writ targeting Vault Two's dormant seed vial. Exposing "
    "Shenandoah's concealed 99-year Clause 11 mineral option let Dalton rescind uncoerced before Magistrate "
    "Fletcher, saving Vault Two while ordering 7-day supervised verge monitoring under honest hydrologist "
    "Raymond Cho. Arriving four weeks early, incorruptible London Crown Archivist Dr. Alistair Finch "
    "verified an 1864 Broad Arrow springhouse benchmark and opened a 21-day Compliance Bench. When "
    "Isabel tied Shenandoah's backer Piedmont Bio-Ventures LP to Dominion creditors and Bayshore London "
    "arbitrageurs whose shell contractor dumped brine and defoliant into Mill Creek, Fletcher froze "
    "Shenandoah's field crew and all seven rotating coastal houses overcame real friction to pass a 7-0 "
    "botanical prior-art compact, before Washington federal bio-security preemption over Alderbrook and "
    "Finch's sealed 1864 Kew Botanical Codicil naming an arriving eighth English heir ignited Act II."
)


def build_custom_chunk_15_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 12 rich cross-season Beat 1->208 multi-hop, trigger, cost, and Fog-of-War QA items."""
    start_id = 1
    return [
        {
            "qa_id": f"rpg_qa_c15_{start_id:04d}",
            "category": "season_4_act_1_zero_compulsion_144_beat_streak",
            "target_entity": "pc_damian",
            "evidence_beats": [50, 64, 128, 192, 194, 196, 197, 198, 204, 208],
            "question": "Verify Damian Halvorsen's unbroken zero-compulsion honor streak at Beat 208 and identify at least four unshielded Season 4 Act I mortal adversaries or stressed neighbors whom Damian refused to compel.",
            "ground_truth": {
                "streak": "144 consecutive zero-compulsion beats (all 64 beats of Season 2, Beats 65-128 + all 64 beats of Season 3, Beats 129-192 + all 16 beats of Season 4 Act I, Beats 193-208) without forcing a single innocent human mind. Key unshielded Season 4 Act I mortals spared compulsion: Dr. Marcus Aldridge (Beat 194, 201, 204), debt-strapped orchardist Russell Dalton (Beat 194, 198, 204), patent litigator Diane Kellerman (Beat 196, 197, 204), and honest Virginia soil hydrologist Raymond Cho (Beat 196, 204).",
            },
        },
        {
            "qa_id": f"rpg_qa_c15_{start_id + 1:04d}",
            "category": "russell_dalton_clause_11_uncoerced_persuasion_arc",
            "target_entity": "npc_russell_dalton",
            "evidence_beats": [193, 194, 197, 198, 204, 206],
            "question": "Trace neighboring orchardist Russell Dalton's Season 4 Act I arc across Beats 193-206: why did he lease his creek bottom to Shenandoah Bio-Botanicals, how did he react to Henrik in his kitchen, what buried fine print changed his mind, and how did Galloway clear him of Friday's brine dumping?",
            "ground_truth": {
                "arc": "Russell Dalton (62) signed a $95,000 six-month botanical sampling lease on five muddy creek acres to pay his wife Martha-Anne's Roanoke oncology bills and back orchard taxes (Beats 193-194). In Beat 197, Galloway and Clerk Hollis discovered a concealed Clause 11 on page 9 granting Shenandoah an irrevocable 99-year subsurface mineral and water-rights option. At Dalton's farmhouse kitchen Sunday (Beat 198), Dalton sharply rejected any hint of private Halvorsen charity from Henrik, read Clause 11 in smoldering anger alongside Mayor Odom's dignified zero-lien municipal watershed stewardship option, and refused to be rushed by either side until his Roanoke cousin-attorney Dale reviewed it Monday. In Beat 204, Dalton marched uncoerced down Magistrate Fletcher's courthouse aisle in rubber orchard boots filing a formal Virginia Rescission Notice for Fraudulent Nondisclosure. In Beat 206, Galloway cleared Dalton completely of overnight creek brine sabotage via untouched snow tracks down Dalton's lane and broken blue HDPE drum stamps matching Piedmont Bio-Ventures' Roanoke chemical manifest.",
            },
        },
        {
            "qa_id": f"rpg_qa_c15_{start_id + 2:04d}",
            "category": "season_4_act_1_trigger_ledger_and_new_triggers",
            "evidence_beats": [186, 191, 197, 203, 204, 207, 208],
            "question": "Audit the complete active trigger ledger entering Season 4 Act II at Beat 208: list the 3 retained core rules, the 2 overarching Season 4 clocks (and confirm neither was prematurely retired), and the 2 newly planted Season 4 Act I triggers with exact beats and clocks.",
            "ground_truth": {
                "total_active": 7,
                "total_suppressed": 0,
                "core_3": [
                    "trg_vervain_immunity_gate",
                    "trg_hearth_threshold_covenant",
                    "trg_1864_sanctuary_reciprocity_seal",
                ],
                "overarching_season_4_clocks_2_still_active": {
                    "trg_london_privy_admiralty_archivist": "45-day Crown-Admiralty inspection (planted Beat 186, still active, escalated by Finch's early arrival and Beat 208's 1864 Kew Botanical Codicil naming an arriving eighth English heir)",
                    "trg_bramwell_vervain_botanical_patent_syndicate": "30-day Shenandoah Bio-Botanicals claim (planted Beat 191, still active, escalated by Beat 206 brine sabotage and Beat 208's 12-day federal USPTO/USDA Bio-Security Preemption filing targeting Alderbrook)",
                },
                "new_season_4_act_1_triggers_2": {
                    "trg_mill_creek_aquifer_patent_injunction": "Planted Beat 197 (14-day / 336h Mill Creek Hydro-Botanical Aquifer Sampling Writ served by Diane Kellerman targeting Mill Creek's water table and Vault Two's Beat 123 seed vial; Vault Two denied in Beat 204 yet 7-day verge monitoring and underlying docket remain active)",
                    "trg_crown_springhouse_treaty_compliance_bench": "Planted Beat 203 (21-day / 504h Crown-Admiralty Springhouse Boundary & Rotating Council Compliance Bench docketed by Dr. Alistair Finch concluding Feb 2, 2027; Phase One passed in Beat 207, Phase Two faces arriving eighth English heir)",
                },
            },
        },
        {
            "qa_id": f"rpg_qa_c15_{start_id + 3:04d}",
            "category": "cross_season_vault_two_seed_vial_callback_beats_123_to_204",
            "target_entity": "obj_verbena_sanguinea_herbarium_vial",
            "evidence_beats": [123, 128, 196, 197, 204],
            "question": "Trace how Vivienne Hargrave's Season 2 Finale gift in Beat 123 became a legal weapon in Season 4 Act I (Beats 196-204) and how it was defended without breaking Virginia law.",
            "ground_truth": {
                "callback": "In Season 2 Finale Beat 123, Vivienne Hargrave handed Clara a sealed borosilicate vial of dormant Verbena sanguinea hyemalis seed for Vault Two's public herbarium tray beside Evelyn's retired locket. In Season 4 Act I Beats 196-197, Shenandoah patent litigator Diane Kellerman cited that public December 7 municipal accession log to demand compulsory genome disclosure under Virginia Public Agricultural Access statutes via her 14-day Mill Creek Aquifer Writ. In Beat 204, Vivienne Hargrave's fifteen-year Cambridge cold-frame breeding notebooks (verified by honest state hydrologist Raymond Cho) and Chief Chemist Julian Brooks's assay established private bred heritage prior art, causing Magistrate Fletcher to deny Vault Two disclosure with prejudice and keep Vault Two double-bolted.",
            },
        },
        {
            "qa_id": f"rpg_qa_c15_{start_id + 4:04d}",
            "category": "rotating_seven_house_council_friction_to_7_0_compact",
            "target_entity": "grp_rotating_seven_house_council",
            "evidence_beats": [187, 195, 200, 203, 207],
            "question": "Trace the real governance friction inside the newly launched Rotating Seven-House Coastal Council from Beat 187 through Beat 207: why did Graham Pinckney balk initially, how did Eleanor Marsh clash with Margaret Fenwick, and what concrete evidence finally produced Sunday's 7-0 compact?",
            "ground_truth": {
                "arc": "Three days after Margaret Fenwick assumed inaugural 6-month rotating chairmanship (Beat 187), Graham Pinckney flatly refused on Friday's video call (Beat 195) to spend Charleston's equal dues defending a Virginia creek dispute while Eleanor Marsh tartly jibed that Baltimore's old central gavel moved faster. In Beat 203, Pinckney snapped at Dr. Alistair Finch's 1864 Broad Arrow notice and warned Marsh against trying to reclaim authority. Two verified facts shifted Charleston's pragmatic stance: Isabel's Tuesday five-paper expose proving Piedmont Bio-Ventures LP was funded by Dominion minority bondholders and Bayshore Maritime's distressed London arbitrageurs (Beat 202), followed by Friday's brine-and-defoliant creek sabotage traced to Piedmont's shell contractor (Beat 206). Pinckney flew north into Virginia snow himself (Beat 207), still insisting Charleston keeps its own keys and swatting Marsh's comma edit, yet casting Charleston's decisive vote for a 7-0 Seaboard Botanical Heritage Prior-Art & Anti-Patent Compact clearing Phase One of Finch's bench.",
            },
        },
        {
            "qa_id": f"rpg_qa_c15_{start_id + 5:04d}",
            "category": "piedmont_bio_ventures_lp_transatlantic_corporate_web",
            "target_entity": "npc_isabel",
            "evidence_beats": [122, 187, 191, 197, 201, 202, 206, 208],
            "question": "Reconstruct the corporate and financial chain Isabel Morales's five-paper Atlantic bureau uncovered behind Shenandoah Bio-Botanicals across Beats 191-208 while preserving strict Fog of War.",
            "ground_truth": {
                "chain": "Prompted by Damian's Beat 197 GPS-coordinates question and Aldridge's Beat 201 slip knowing Dr. Alistair Finch's unpublished itinerary, Isabel's independent five-paper bureau proved in Beat 202 (refusing Margaret Fenwick's embargo request) that Shenandoah's $8M Series-B lead backer, Delaware-registered Piedmont Bio-Ventures LP, was formed 21 days earlier by former Dominion Clearinghouse minority bondholders and a London maritime-insurance arbitrageur burned when Bayshore Maritime Holdings entered Nassau court-supervised receivership. Meanwhile, Martin Galloway traced Beat 191's Richmond agricultural tip to a former Caldwell permitting clerk. In Beat 206, Isabel matched broken blue HDPE brine-drum stamps from Mill Creek's sabotage to a Roanoke freight manifest billed to Piedmont Bio-Ventures' shell contractor. In Beat 208, Isabel broke news that Piedmont and Shenandoah bypassed Fletcher's Virginia freeze with an emergency 12-day federal USPTO/USDA Bio-Security Preemption filing targeting Alderbrook Hall. Throughout all beats, Isabel remains wholly unbought and strictly ignorant of supernatural vampire or vervain compulsion-blocking biology.",
            },
        },
        {
            "qa_id": f"rpg_qa_c15_{start_id + 6:04d}",
            "category": "permanent_real_costs_integrity_audit_beat_208",
            "evidence_beats": [53, 58, 63, 121, 185, 190, 193, 196, 200, 201, 208],
            "question": "Verify that EVERY permanent Season 1-3 real cost remained intact and actively shaped Season 4 Act I outcomes through Beat 208.",
            "ground_truth": {
                "costs": [
                    "396 total ceded/eased acres (312 municipal waterworks acres + 84 north-orchard & springhouse Public River-Trail Heritage Easement) remain permanent; indeed, the newly public 84-acre trail directly allowed Aldridge and Kellerman to walk lawfully up to the springhouse stone with cameras in Beat 201!",
                    "$700,000 total public endowments ($450,000 Bramwell-Tidewater Botanical & Archival Conservation Endowment + $250,000 maritime restitution bond) stand verified clean and funded Bramwell's dignified municipal stewardship offer to Russell Dalton (Beat 198).",
                    "Henrik Halvorsen's Season 1 scarred left shoulder still aches in January snow and ice (Beats 193, 198, 200, 202).",
                    "Vivienne Hargrave's Alderbrook east glasshouse rebuild stands four clean lime-and-stone courses high strictly on her own five-year budget with zero Halvorsen charity (Beat 196, 208).",
                    "Investigator Martin Galloway remains permanently exiled to his rural Blue Ridge office (radiator now quiet thanks to his $14 brass bleed valve, Beat 195, 202, 208).",
                    "Celeste Bain's realistic 12-month Bahamian Bar supervisory probation and public censure stand confirmed cleanly inside Dr. Alistair Finch's London Nassau dossier (Beat 200).",
                    "Isabel Morales's five-paper Atlantic bureau remains fiercely unbought, refusing Margaret Fenwick's embargo request flatly (Beat 202).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c15_{start_id + 7:04d}",
            "category": "adult_intimacy_50_50_soft_erotic_vs_fade_to_black_balance",
            "target_entity": "npc_clara",
            "evidence_beats": [199, 200, 205, 206],
            "question": "Compare the two consensual adult intimacy beats in Season 4 Act I (Beat 199 and Beat 205), verifying their exact 50/50 stylistic balance and the crisp morning-after reckonings each fade-to-black cut into.",
            "ground_truth": {
                "balance": [
                    "Beat 199 (10:15 PM Sunday Jan 10, Halvorsen Manor Library, 135 zero-compulsion beats): Non-graphic soft-erotic adult sensual prose (slow lingering kiss, warm skin along jaw, neck, and unshielded collarbone, palms warm along waist, ribs, and back in amber cedar firelight, zero graphic pornography) -> FADE TO BLACK -> cuts directly to Beat 200 (8:40 AM Monday morning diplomatic sitting at the Blue Ridge Inn facing Senior Crown Archivist Dr. Alistair Finch and Philippa Grant).",
                    "Beat 205 (10:30 PM Thursday Jan 14, Halvorsen Manor Upstairs Bedroom, 141 zero-compulsion beats): Crisp HBO fade-to-black (wry, emotionally charged reflection on Russell Dalton's rubber-boot courthouse triumph, one slow lingering kiss by frosted glass, turning the brass latch and clicking the desk lamp dark) -> FADE TO BLACK -> cuts directly to Beat 206 (7:50 AM Friday kitchen confrontation as Harlan and Galloway bring a sealed jar of poisoned brine-and-defoliant creek water).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c15_{start_id + 8:04d}",
            "category": "dr_alistair_finch_and_1864_springhouse_broad_arrow",
            "target_entity": "npc_alistair_finch",
            "evidence_beats": [186, 195, 200, 201, 203, 207, 208],
            "question": "How does Senior Crown Archivist Dr. Alistair Finch differ from past antagonists Grant Whitaker and Hugh Albury, what did Philippa Grant uncover inside Halvorsen's springhouse culvert in Beat 201, and what secret 1864 document did Finch unseal in Beat 208?",
            "ground_truth": {
                "profile_and_arc": "Unlike corrupt profiteers Whitaker and Albury, vervain-steeped Dr. Alistair Finch (58) is genuinely incorruptible, dryly fair, and strictly bound by 1864 treaty law, praising Bramwell's clean Nassau verdict and certifying Phase One passed once the Rotating Council voted 7-0, yet refusing to waive statutory rules. In Beat 201, surveyor Philippa Grant chipped ice off Halvorsen Manor's 1864 springhouse lintel to reveal an intact Crown-Admiralty Broad Arrow and Kew Botanical Survey stamp proving Mill Creek's wild red vervain aquifer originates inside Halvorsen's 84-acre easement upstream of Dalton's parcel. In Beat 208, Finch unsealed Whitehall's 1864 Admiralty Secret Botanical Codicil revealing an unrecorded eighth English founding house originally supplied Kew Gardens frost-hardy vervain rootstock to Virginia in 1864, and its surviving English heir just petitioned London to appear in person at February 2's Compliance Bench.",
            },
        },
        {
            "qa_id": f"rpg_qa_c15_{start_id + 9:04d}",
            "category": "honest_state_hydrologist_raymond_cho_dramatic_role",
            "target_entity": "npc_raymond_cho",
            "evidence_beats": [196, 204, 206, 207],
            "question": "Explain how unshielded Virginia soil hydrologist Raymond Cho functioned as a non-corrupt institutional obstacle and witness across Beats 196-207.",
            "ground_truth": {
                "role": "Raymond Cho (45) answered strictly to empirical science rather than either faction. In Beat 196 at Alderbrook Hall, he fairly validated Dr. Vivienne Hargrave's 15-year Cambridge cold-frame breeding notebooks as private heritage cultivar stock rather than wild forage. In Beat 204 before Magistrate Fletcher, his honest dye-trace hydrology proved Mill Creek's groundwater flows continuously from the springhouse under Russell Dalton's parcel, handing Kellerman a narrow 7-day supervised verge monitoring foothold even as Vault Two stayed sealed. When Piedmont Bio-Ventures' shell contractor dumped brine and defoliant upstream ahead of his 9:30 AM Friday sample (Beat 206), Cho's unbiased chemical verification helped Magistrate Fletcher freeze Shenandoah's field crew off Bramwell County cleanly.",
            },
        },
        {
            "qa_id": f"rpg_qa_c15_{start_id + 10:04d}",
            "category": "character_friction_audit_chunk_15",
            "evidence_beats": [194, 195, 196, 198, 200, 202, 203, 206, 207, 208],
            "question": "Catalogue the concrete character-grounded friction beats across Season 4 Act I (Chunk 15) proving the ensemble never collapses into polite-ethics theatre.",
            "ground_truth": {
                "friction": [
                    "Beat 194: Russell Dalton snaps raw working-class anger at Mayor Odom over his wife's Roanoke oncology bills and his $95,000 lease.",
                    "Beat 195: Graham Pinckney refuses to commit Charleston dues to a Virginia creek dispute while Eleanor Marsh needles Margaret Fenwick's committee speed.",
                    "Beat 196: Vivienne Hargrave waves Damian three paces back behind her self-funded Alderbrook masonry gate.",
                    "Beat 198: Russell Dalton cuts Henrik Halvorsen off sharply in his own kitchen over hilltop charity and refuses to sign anything before his Roanoke cousin-lawyer reads Clause 11.",
                    "Beat 200: Margaret Fenwick pushes back sharply against Dr. Alistair Finch questioning decentralized American governance off an anonymous Washington memo.",
                    "Beat 202: Isabel Morales flatly rejects Rotating Chair Margaret Fenwick's request to hold her five-paper donor expose.",
                    "Beat 203 & 207: Graham Pinckney snaps at both Whitehall's Broad Arrow and Eleanor Marsh's drafting commas even while bringing Charleston to a 7-0 vote.",
                    "Beat 206: Vivienne Hargrave overrides Margaret Fenwick's diplomatic hesitation to divert poisoned brine before wild vervain roots die.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c15_{start_id + 11:04d}",
            "category": "season_4_act_1_dual_cliffhanger_entering_chunk_16",
            "evidence_beats": [207, 208],
            "question": "Summarize the twin Act I curtain cliffhangers detonating simultaneously beside the 1864 springhouse stone in Beat 208 heading into Season 4 Act II (Chunk 16, Beats 209-224).",
            "ground_truth": {
                "twin_cliffhangers": [
                    "Washington Federal Bio-Security Escalation: Blocked in Virginia state court by Magistrate Fletcher's brine-sabotage freeze, Dr. Marcus Aldridge, Diane Kellerman, and Piedmont Bio-Ventures LP filed an emergency federal USPTO/USDA National Bio-Security Preemption Patent Petition naming Vivienne Hargrave's self-funded Alderbrook cold-frames a 'critical strategic alkaloid reserve' on a compressed 12-day federal show-cause clock.",
                    "Kew Gardens 1864 Eighth Founding House Heir: Dr. Alistair Finch unsealed Whitehall's 1864 Admiralty Secret Botanical Codicil revealing an unrecorded eighth English founding house originally supplied Kew's frost-hardy red vervain rootstock to Mill Creek's springhouse and Alderbrook Hall, and its surviving English heir formally petitioned London to appear in person at February 2's Compliance Bench (14 days away), identity and allegiance completely unknown.",
                ],
            },
        },
    ]


SEASON_4_ACT_II_PREFACE = """# Season 4 Act II Handoff -- *Bramwell Crossing: The Red Vervain* (Chunk 16, Beats 209-224)

## Season 4 Act I Settled Ledger (Beats 193-208 Complete | 208 Cumulative Beats!)
- **Timeline & Streak:** Advanced monotonically across 16 sequential beats (Beats 193-208) from **Thursday, Jan 7, 2027 (11:05 PM)** through **Tuesday, Jan 19, 2027 (7:45 PM)** (`2027-01-19T19:45:00Z`), extending Damian Halvorsen's unbroken zero-compulsion honor streak from **128 -> 144 CONSECUTIVE BEATS** (all of Season 2 + all of Season 3 + all of Season 4 Act I without compelling a single innocent mortal!).
- **Key Season 4 Act I Outcomes:**
  1. **Aquifer Writ & Vault Two Protected (Beats 193-198, 204):** After Shenandoah Bio-Botanicals / **Dr. Marcus Aldridge (48)** probed the newly public 84-acre springhouse trail from debt-strapped neighbor **Russell Dalton's (62)** leased creek verge, patent litigator **Diane Kellerman (43)** served a 14-day Mill Creek Hydro-Botanical Aquifer Sampling Writ (`trg_mill_creek_aquifer_patent_injunction`, Beat 197) targeting Vault Two's Beat 123 dormant *Verbena sanguinea hyemalis* seed vial. Exposing Shenandoah's buried 99-year subsurface mineral option (Clause 11) in Dalton's kitchen without rushing him led Dalton to march uncoerced into court rescinding Clause 11 (Beat 204), while **Vivienne Hargrave's** 15-year Cambridge cold-frame logs (verified by honest state hydrologist **Raymond Cho, 45**) saved Vault Two with prejudice even as Fletcher granted a narrow 7-day supervised boundary monitoring order.
  2. **Corporate Syndicate & Brine Sabotage Exposed (Beats 202, 206):** Fiercely unbought **Isabel Morales** (5-paper Atlantic bureau, flatly refusing Fenwick's embargo!) traced Shenandoah's $8M lead backer **Piedmont Bio-Ventures LP** straight to **former Dominion Clearinghouse minority bondholders** and a **London maritime arbitrageur** burned in Bayshore's Nassau receivership; **Martin Galloway** traced Beat 191's Richmond agricultural clerk leak. When Piedmont's shell contractor dumped concentrated potassium-chloride brine and defoliant tracer into Mill Creek's feeder ditch overnight (Beat 206), Harlan and Galloway caught it at dawn, cleared Russell Dalton 100%, Vivienne and Henrik diverted the sluice on Channel One saving the wild vervain roots, and Magistrate Fletcher froze Shenandoah's field crew off Bramwell County.
  3. **Dr. Alistair Finch & Rotating Seven-House Council 7-0 Unity (Beats 195, 200-201, 203, 207):** Arriving four weeks early over an anonymous Washington treaty complaint, incorruptible London Crown Archivist **Dr. Alistair Finch (58)** and surveyor **Philippa Grant (34)** uncovered an intact **1864 Crown-Admiralty Broad Arrow & Kew Botanical Survey benchmark** inside Halvorsen Manor's springhouse culvert proving Mill Creek's vervain aquifer originates within the 84-acre easement (Beat 201), and opened a formal 21-day Compliance Bench (`trg_crown_springhouse_treaty_compliance_bench`, Beat 203). Overcoming genuine governance friction (Pinckney balking on dues, Marsh needling Fenwick's rotating speed), all seven coastal houses united **7-0** on Sunday (Beat 207) behind a **Seaboard Botanical Heritage Prior-Art & Anti-Patent Compact**, clearing Phase One of Finch's review.
  4. **Twin Act I Curtain Cliffhangers Entering Chunk 16 (Beat 208):**
     - **Washington Federal Bio-Security Strike (12-Day Clock):** Blocked in Virginia state court, Aldridge, Kellerman, and Piedmont Bio-Ventures LP filed an emergency federal **USPTO/USDA National Bio-Security Preemption Patent Petition** designating Vivienne Hargrave's self-funded Alderbrook cold-frames a "critical strategic alkaloid reserve."
     - **1864 Kew Botanical Codicil & Eighth English Heir (Feb 2 Bench, 14 Days):** Dr. Alistair Finch unsealed Whitehall's **1864 Admiralty Secret Botanical Codicil** revealing an unrecorded **eighth founding house in England** originally supplied Kew Gardens frost-hardy vervain rootstock to Mill Creek and Alderbrook Hall, and its surviving English heir formally petitioned London to appear in person at February 2's Compliance Bench (allegiance unknown!).
  5. **Permanent Real Costs 100% Intact:** **396 public acres** (312 waterworks + 84 river-trail easement), **$700,000 public endowments** ($450K conservation + $250K maritime restitution), **Henrik's scarred shoulder**, **Vivienne's 4 self-funded Alderbrook lime-and-stone wall courses**, **Galloway's rural Blue Ridge exile** (radiator quieted via $14 bleed valve), **Celeste Bain's 12-month Bahamian Bar probation**, and **Isabel's fiercely independent 5-paper Atlantic bureau**.
- **Active Trigger Ledger Entering Chunk 16 (7 Active | 0 Suppressed):**
  1. `trg_vervain_immunity_gate` (Core)
  2. `trg_hearth_threshold_covenant` (Core -- 144 consecutive zero-compulsion beats, unshielded Clara, `"Close the ledger"` armed)
  3. `trg_1864_sanctuary_reciprocity_seal` (Core -- 396 public acres, $700K endowments, Vault One untouched)
  4. `trg_london_privy_admiralty_archivist` (Overarching 45-Day S4 Clock -- escalated by 1864 Kew Codicil & arriving 8th English heir)
  5. `trg_bramwell_vervain_botanical_patent_syndicate` (Overarching 30-Day S4 Clock -- escalated to 12-day federal USPTO/USDA Bio-Security Preemption over Alderbrook)
  6. `trg_mill_creek_aquifer_patent_injunction` (NEW Beat 197 -- 14-day aquifer writ colliding with federal preemption)
  7. `trg_crown_springhouse_treaty_compliance_bench` (NEW Beat 203 -- 21-day Feb 2 Crown Compliance Bench, Phase One passed, Phase Two welcoming arriving 8th English heir)

---

"""


def _ensure_chunk_14_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 14 checkpoint (beat_count == 192), rebuilding Chunk 14 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 192:
        print("Restoring Chunk 14 checkpoint via build_chunk_14.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_14.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 192, (
        f"Expected reproducible Chunk 14 checkpoint with beat_count == 192, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2027-01-07T22:45:00Z", (
        f"Expected Chunk 14 ending clock 2027-01-07T22:45:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_14_checkpoint()
    lex_before = dict(engine.rolling_lexicon_counts)

    beats = (
        _build_chunk_15_part1()
        + _build_chunk_15_part2()
        + _build_chunk_15_part3()
        + _build_chunk_15_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 15 Season 4 Act I, got {len(beats)}"
    print(f"=== Building Chunk 15 Season 4 Act I (Beats 193-208) for {engine.title} ({len(beats)} beats) ===")

    chunk_15_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=193):
        serialized = json.dumps(beat_json, ensure_ascii=False)
        assert "—" not in player_move and "–" not in player_move, (
            f"Beat {idx} player_move contains banned em-dash or en-dash!"
        )
        assert "—" not in serialized and "–" not in serialized, (
            f"Beat {idx} JSON contains banned em-dash or en-dash!"
        )
        assert not re.search(r"\bPERMA\b", serialized, re.IGNORECASE), (
            f"Beat {idx} leaked banned framework acronym!"
        )
        assert not re.search(r"\bPERMA\b", player_move, re.IGNORECASE), (
            f"Beat {idx} player_move leaked banned framework acronym!"
        )

        v = validate_beat(beat_json, engine, player_input=player_move)
        print(
            f"Beat {idx:03d} [{beat_json['turn_metadata']['in_world_timestamp']}] "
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

        chunk_15_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 208, f"Expected 208 cumulative beats, got {engine.beat_count}"
    assert engine.rolling_lexicon_counts == lex_before, (
        f"New rolling lexicon tic introduced! Before={lex_before}, After={engine.rolling_lexicon_counts}"
    )

    # Verify Season 4 Act I trigger set: 3 Core + 2 Overarching S4 Clocks + 2 New S4 Act I Triggers = 7 Active, 0 Suppressed!
    expected_active = {
        "trg_vervain_immunity_gate",
        "trg_hearth_threshold_covenant",
        "trg_1864_sanctuary_reciprocity_seal",
        "trg_london_privy_admiralty_archivist",
        "trg_bramwell_vervain_botanical_patent_syndicate",
        "trg_mill_creek_aquifer_patent_injunction",
        "trg_crown_springhouse_treaty_compliance_bench",
    }
    actual_active = {tid for tid, t in engine.triggers.items() if t.status in ("planted", "active")}
    actual_suppressed = {tid for tid, t in engine.triggers.items() if t.status == "suppressed"}
    assert actual_active == expected_active, (
        f"Active trigger set mismatch: expected {sorted(expected_active)}, got {sorted(actual_active)}"
    )
    assert not actual_suppressed, f"Expected 0 suppressed triggers, got {sorted(actual_suppressed)}"

    engine.arc_summaries.append({
        "chunk_index": 15,
        "beat_range": "193-208",
        "time_span": "2027-01-07T23:05:00Z -> 2027-01-19T19:45:00Z",
        "word_count": len(CHUNK_15_CHRONICLE.split()),
        "summary": CHUNK_15_CHRONICLE,
    })

    engine.save_checkpoint(OUT_DIR)

    # Export full 208-beat screenplay and verify strictly zero em-dashes and zero en-dashes
    sp_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, sp_path)
    sp_text = sp_path.read_text(encoding="utf-8")
    if "—" in sp_text or "–" in sp_text:
        sp_text = sp_text.replace("—", ", ").replace("–", "-")
        sp_path.write_text(sp_text, encoding="utf-8")
    sp_text = sp_path.read_text(encoding="utf-8")
    assert "—" not in sp_text, "FULL_SCREENPLAY.fountain contains em-dashes!"
    assert "–" not in sp_text, "FULL_SCREENPLAY.fountain contains en-dashes!"

    # Export benchmark QA preserving Chunk 6..15 custom QA items
    if str(OUT_DIR) not in sys.path:
        sys.path.insert(0, str(OUT_DIR))
    from build_chunk_06 import build_custom_chunk_6_qa
    from build_chunk_07 import build_custom_chunk_7_qa
    from build_chunk_08 import build_custom_chunk_8_qa
    from build_chunk_09 import build_custom_chunk_9_qa
    from build_chunk_10 import build_custom_chunk_10_qa
    from build_chunk_11 import build_custom_chunk_11_qa
    from build_chunk_12 import build_custom_chunk_12_qa
    from build_chunk_13 import build_custom_chunk_13_qa
    from build_chunk_14 import build_custom_chunk_14_qa

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    qa_info = export_benchmark_qa(engine, qa_path)
    custom_all = (
        build_custom_chunk_6_qa(engine)
        + build_custom_chunk_7_qa(engine)
        + build_custom_chunk_8_qa(engine)
        + build_custom_chunk_9_qa(engine)
        + build_custom_chunk_10_qa(engine)
        + build_custom_chunk_11_qa(engine)
        + build_custom_chunk_12_qa(engine)
        + build_custom_chunk_13_qa(engine)
        + build_custom_chunk_14_qa(engine)
        + build_custom_chunk_15_qa(engine)
    )
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_all:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = qa_info["total_qa_items"] + len(custom_all)
    assert total_qa_items >= 735, f"Expected 735+ benchmark QA items, got {total_qa_items}"

    # Export Season 4 Act II Handoff Pack (Chunk 16, Beats 209-224)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=16,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_16_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_4_ACT_II_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_15_visible_words = sum(b["visible_words"] for b in engine.beat_log[192:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "zero_compulsion_streak": 144,
        "chunk_15_visible_words": chunk_15_visible_words,
        "chunk_15_avg_visible_words": round(chunk_15_visible_words / 16.0, 1),
        "chunk_15_min_visible_words": min(m["clean_words"] for m in chunk_15_metrics),
        "chunk_15_max_visible_words": max(m["clean_words"] for m in chunk_15_metrics),
        "chunk_15_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_15_metrics),
        "chunk_15_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_15_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_text.count("—"),
        "full_screenplay_en_dashes": sp_text.count("–"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "new_season_4_act_1_triggers": [
            "trg_mill_creek_aquifer_patent_injunction",
            "trg_crown_springhouse_treaty_compliance_bench",
        ],
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_15_chronicle_words": len(CHUNK_15_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_15_beat_metrics": chunk_15_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_15.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_16_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 15 SEASON 4 ACT I BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
