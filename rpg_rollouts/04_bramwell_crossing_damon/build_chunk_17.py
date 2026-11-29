"""Build Chunk 17 -- Season 4 Act III: The Open-Prior-Art Strike & The Coastal Deadlock (Beats 225-240)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 16 Season 4 Act II checkpoint
(`beat_count == 224` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 16 if needed), advances 16 sequential beats
(Beats 225-240) monotonically from Thursday, Jan 28, 2027 (5:45 AM) through
Tuesday, Feb 2, 2027 (7:45 AM) right on the threshold of Season 4 Finale's
10:00 AM Crown Compliance Bench, validates every beat with zero errors, zero
warnings, 350-500 visible screenplay words, and >=0.80 dialogue ratio, folds
world/mind/narrative state deterministically, extends the unbroken zero-compulsion
honor streak from 160 to 176 consecutive beats across Seasons 2, 3, and Season 4
Acts I-III, preserves all permanent costs intact (396 public acres, $700,000 public
endowments, Henrik's scarred shoulder, Vivienne's four self-funded Alderbrook stone
courses, Galloway's rural Blue Ridge exile with his $14 brass bleed valve, Celeste
Bain's 12-month Bahamian Bar probation, Isabel's fiercely unbought 5-paper Atlantic
bureau, and Beatrice Ashworth's real £420,000 Kent glasshouse roof matching gap),
crushes Kellerman and Pritchard's 48-hour Maryland seed-transfer strike (`27-BS-14-M2`),
executes Friday's Richmond DOJ felony arrest warrants against Simon Pritchard and
Dr. Marcus Aldridge, cleanly resolves and expires `trg_federal_alderbrook_biosecurity_preemption`
on-screen by Sunday Jan 31 at 4:45 PM as Examiner Patricia Lindholm enters the
irrevocable USPTO Section 102 Transatlantic Open-Prior-Art Botanical Commons and
lifts Alderbrook's USDA quarantine, plants 2 tightly plotted Season 4 Act III
conditional triggers (`trg_charleston_coastal_veto_walkout_ultimatum`, Beat 234;
`trg_whitehall_feb2_unanimous_ratification_seal`, Beat 238) leading directly into
Season 4 Finale (Chunk 18, Beats 241-256), appends a Season 4 Act III chronicle
summary to `engine.arc_summaries`, and exports:
  - world_state.json (240 cumulative beats)
  - beats.jsonl (240 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 240 beats, zero em-dashes, zero en-dashes)
  - benchmark_qa.jsonl (cumulative auto + Chunk 6-17 cross-season QA items)
  - chunk_18_handoff.md (Season 4 Finale handoff brief for Beats 241-256)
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
            "Whitehall diplomats, Beatrice Ashworth, rotating coastal custodians, and Vivienne Hargrave maintain hereditary vervain discipline while Clara stands wholly unshielded and corporate/federal mortals remain unshielded.",
        ),
        "trg_hearth_threshold_covenant": (
            ["pc_damian", "npc_clara", "npc_henrik"],
            "firing",
            "Damian maintains unbroken zero compulsion across every unshielded mortal (Examiner Lindholm, Arthur Keegan, Sergeant Moss, Kellerman, Pritchard, Aldridge, Isabel Morales) with Clara's 'Close the ledger' live.",
        ),
        "trg_1864_sanctuary_reciprocity_seal": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
            "active_latent",
            "Vault One, 312 municipal waterworks acres, 84 north-orchard public river-trail easement acres, and $700,000 in public endowments stand permanently recorded under Virginia law.",
        ),
        "trg_london_privy_admiralty_archivist": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_margaret_fenwick", "npc_vivienne_hargrave"],
            "firing",
            "45-day Crown-Admiralty Transatlantic Archive inspection led by Dr. Alistair Finch now pressed by Westminster Parliamentary Heritage scrutiny ahead of Tuesday, Feb 2's Compliance Bench.",
        ),
        "trg_bramwell_vervain_botanical_patent_syndicate": (
            ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_isabel", "npc_deputy_harlan", "npc_investigator_galloway"],
            "firing",
            "30-day Shenandoah Bio-Botanicals / Piedmont Bio-Ventures LP patent campaign escalating through Maryland transfer trucks, Friday DOJ felony arrests, and surviving Thames & Solent London partner countermeasures.",
        ),
        "trg_crown_springhouse_treaty_compliance_bench": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_margaret_fenwick", "npc_graham_pinckney", "npc_eleanor_marsh", "npc_alistair_finch"],
            "firing",
            "21-day Crown-Admiralty Springhouse Boundary and Rotating Council Compliance Bench culminating Tuesday, Feb 2, 2027 at 10:00 AM.",
        ),
        "trg_federal_alderbrook_biosecurity_preemption": (
            ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_diane_kellerman", "npc_marcus_aldridge", "npc_patricia_lindholm"],
            "firing",
            "USPTO/USDA Show-Cause Order 27-BS-14 and Emergency Transfer Motion 27-BS-14-M2 pressing Alderbrook's quarantined cold-frames ahead of Sunday, Jan 31 at 5:00 PM.",
        ),
        "trg_1864_kew_eighth_house_reversion_claim": (
            ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_beatrice_ashworth", "npc_alistair_finch", "npc_margaret_fenwick", "npc_graham_pinckney"],
            "firing",
            "1864 Kew Gardens Clause Nine Eighth-House Reversion & Co-Custodianship Petition conditioned on resolving Kent's equal transatlantic parity cleanly by Feb 2 without halving Beatrice's real £420,000 roof eligibility.",
        ),
        "trg_charleston_coastal_veto_walkout_ultimatum": (
            ["pc_damian", "npc_clara", "npc_graham_pinckney", "npc_margaret_fenwick", "npc_eleanor_marsh", "npc_owen_gallagher", "npc_beatrice_ashworth"],
            "firing",
            "Charleston Article Eleven Coastal Sovereignty Ultimatum blocking American unanimity unless an ironclad Dual-Chamber Firewall bars British votes over American municipal harbors while preserving Kent's botanical parity.",
        ),
        "trg_whitehall_feb2_unanimous_ratification_seal": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_alistair_finch", "npc_margaret_fenwick", "npc_graham_pinckney", "npc_beatrice_ashworth"],
            "firing",
            "Westminster Parliamentary Tribunal Protocol mandating unified 7+1 Dual-Chamber ratification, certified Open-Prior-Art receipts, and unbought Kent matching-grant verification by Feb 2 at 4:00 PM.",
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


EIGHT_START = [
    "trg_vervain_immunity_gate",
    "trg_hearth_threshold_covenant",
    "trg_1864_sanctuary_reciprocity_seal",
    "trg_london_privy_admiralty_archivist",
    "trg_bramwell_vervain_botanical_patent_syndicate",
    "trg_crown_springhouse_treaty_compliance_bench",
    "trg_federal_alderbrook_biosecurity_preemption",
    "trg_1864_kew_eighth_house_reversion_claim",
]

NINE_WITH_CHARLESTON = EIGHT_START + ["trg_charleston_coastal_veto_walkout_ultimatum"]

EIGHT_AFTER_FEDERAL = [
    t for t in NINE_WITH_CHARLESTON if t != "trg_federal_alderbrook_biosecurity_preemption"
]

NINE_FINALE_LAUNCHPAD = EIGHT_AFTER_FEDERAL + ["trg_whitehall_feb2_unanimous_ratification_seal"]


def _build_chunk_17_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 225-228 (Before the Trucks Roll, Motion Twenty-Seven-B-S-Fourteen-M-Two, Section One-Zero-Two on the Bench, Beltsville Glass and Kent Rain)."""

    # =========================================================================
    # BEAT 225: Before the Trucks Roll (Thursday, Jan 28, 2027 | 5:45 AM)
    # =========================================================================
    move_225 = (
        "Eight hours and five minutes after Beat 224's portico alarms, I step out of our sedan "
        "into sleet-glazed pre-dawn at Alderbrook Hall's wrought-iron gate beside unshielded Clara, "
        "Henrik, Vivienne Hargrave, and Beatrice Ashworth with open hands and zero compulsion "
        "across one hundred and sixty-one consecutive beats. Spotting two white refrigerated "
        "Maryland bio-transport box trucks idling opposite Virginia State Police Sergeant Rayford "
        "Moss while unshielded contractor director Arthur Keegan waves Diane Kellerman's overnight "
        "transfer motion beneath the floodlamps, I keep my eyes lowered cleanly off both mortals "
        "and let Clara hold Isabel's six-AM five-paper front-page PDF straight into the beam."
    )
    beat_225 = {
        "turn_metadata": {
            "beat_id": 225,
            "scene_title": "Before the Trucks Roll",
            "location_id": "loc_alderbrook_hall_conservatory_ruins",
            "in_world_timestamp": "2027-01-28T05:45:00Z",
            "in_world_day_label": "Thursday, Jan 28, 2027 | 5:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 5 minutes",
            "calendar_check": "Advances monotonically +8h5m from 2027-01-27T21:40:00Z (Beat 224) to 2027-01-28T05:45:00Z; grounded at Alderbrook Hall's iron gate before dawn.",
            "why_cut_here": "Pays off Beat 224's 48-hour Maryland seed-transfer strike immediately as ex-Dominion logistics director Arthur Keegan attempts a pre-dawn bluff at Alderbrook's iron gate before Alexandria's 9:30 AM hearing.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Arthur Keegan wants Virginia State Police Sergeant Rayford Moss to unlock Alderbrook's quarantined cold-frames before dawn; Vivienne, Beatrice, and Clara want Moss to enforce black-letter court custody until Examiner Lindholm hears oral argument at 9:30 AM.",
                    "what_if_they_fail": "Vivienne's fifteen-year frost-hardy rootstock disappears into a former Dominion Clearinghouse Maryland vault before Friday DOJ warrants land.",
                    "why_now": "Two refrigerated Maryland box trucks are idling twenty feet from Alderbrook's four self-funded lime-and-stone courses three hours and forty-five minutes before court.",
                },
                "value_charge_flip": "custody: threatened -> held_until_gavel",
                "active_opposition_and_clock": "Emergency Transfer Motion 27-BS-14-M2 (9:30 AM Alexandria oral argument, 3h 45m away) and Jan 31 5:00 PM USDA quarantine cutoff.",
                "someone_behaves_badly": "Vivienne snaps sharply at Beatrice when Beatrice leans over her cold-frame thermometer latch without asking, before both botanists pivot unified against Keegan.",
            },
            "core_problem": "Holding Alderbrook's physical rootstock strictly through lawful police procedure without compelling unshielded Sergeant Moss or Arthur Keegan.",
            "pressure_and_dilemma": "Forcing Keegan's crew back privately violates USDA quarantine custody and hands Kellerman contempt sanctions in Alexandria; letting them inside loses fifteen winters of breeding stock before sunrise.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_START),
            "who_knows_what": {
                "npc_arthur_keegan": {
                    "knows": [
                        "Diane Kellerman filed Emergency Transfer Motion 27-BS-14-M2 at 4:50 PM yesterday citing thermal failure risk at Alderbrook's unroofed east wall",
                        "If he talks a rural state trooper into allowing pre-hearing staging inside the iron gate, Chesapeake Cold-Chain Bio-Logistics secures the rootstock before Alexandria hears rebuttal",
                    ],
                    "falsely_believes": [
                        "That nobody in Goochland knows he previously served as senior logistics director for Dominion Clearinghouse",
                    ],
                    "hides": [
                        "Sharp alarm realizing a local five-paper investigative syndicate already put his Dominion Clearinghouse employment history on the 6:00 AM front page",
                    ],
                    "must_not_know": [
                        "Vampire biology or hereditary vervain lore",
                    ],
                },
                "npc_rayford_moss": {
                    "knows": [
                        "Sheriff Cole Harlan logged Alderbrook's iron gate onto joint Virginia State Police watch last night",
                        "An ungranted emergency motion is NOT a signed federal bench order from Senior Examiner Patricia Lindholm",
                    ],
                    "falsely_believes": [
                        "This is strictly a high-stakes corporate pharmaceutical patent and agricultural custody dispute",
                    ],
                    "hides": [
                        "Dry professional disgust watching a Maryland contractor wave an unruled motion like a warrant in freezing sleet",
                    ],
                    "must_not_know": [
                        "Anything supernatural about Damian, Henrik, or vervain",
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Yellow USDA quarantine tags still seal her iron gate until Examiner Lindholm rules",
                        "Her initialed Open-Prior-Art Botanical Commons paired with Beatrice's 1864 Kew Sheet rides to Alexandria at 9:30 AM",
                    ],
                    "falsely_believes": [
                        "That stopping Keegan's trucks at the gate practically finishes Diane Kellerman's courtroom leverage today",
                    ],
                    "hides": [
                        "Brief possessive bristle seeing Beatrice check her cold-frame thermometer sash without permission",
                    ],
                    "must_not_know": [
                        "That Kellerman plans a 72-hour USDA Beltsville germination verification hold even if Maryland trucks are denied",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "She carries 1864 Kew Herbarium Sheet K-1864-VIII sealed cleanly for Alexandria's 9:30 AM bench",
                        "Helping Vivienne crush Maryland's trucks does not waive Kent's Eighth-Seat condition for February 2",
                    ],
                    "falsely_believes": [
                        "That Vivienne's snap over the thermometer was distrust rather than exhaustion from defending her four self-funded stone courses",
                    ],
                    "hides": [
                        "Quiet satisfaction seeing Vivienne's heated beds holding steady at thirty-eight degrees through sleet",
                    ],
                    "must_not_know": [
                        "That Simon Pritchard's London partners are preparing a Whitehall parliamentary query against Dr. Finch",
                    ],
                },
            },
            "cause_and_effect": "Beat 224 (Isabel exposed Kellerman's 48-hour Maryland transfer motion and ex-Dominion contractor link) -> Because Clara, Vivienne, and Beatrice intercept Keegan's refrigerated trucks beside State Police Sergeant Moss with Isabel's front-page PDF -> Moss locks Keegan outside the iron gate until Examiner Lindholm rules at 9:30 AM in Alexandria.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_arthur_keegan",
                    "obvious_cliche_reaction": "Shouting threats and ordering his drivers to ram the wrought-iron gate.",
                    "original_chosen_reaction": "Keeping sleek corporate-logistics polish, insisting his staging permit saves frost-threatened stock, then retreating coldly the instant Moss cites trespass and Isabel's front page exposes his Dominion past.",
                    "new_light_reframe": "Shows a realistic private federal contractor who operates on procedural bluff rather than cartoon thuggery.",
                    "voice_fingerprint_check": "Clipped cold-chain logistics terminology ('thermal-excursion staging', 'manifest custody', 'USDA contractor bond').",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Gushing gratitude toward Beatrice for waking up before dawn.",
                    "original_chosen_reaction": "Snapping sharply when Beatrice checks her sash gauge uninvited, then backing Beatrice cleanly on the science against Keegan.",
                    "new_light_reframe": "Preserves authentic prickly craft parity between two stubborn botanists.",
                    "voice_fingerprint_check": "Crisp Tidewater horticultural precision and fierce self-funded pride.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "161 consecutive zero-compulsion turns steady as breath; quiet protective alertness watching unshielded Arthur Keegan and Sergeant Moss.",
                    "whole_life_pressure": "Three-hour icy drive up to Alexandria ahead of a 9:30 AM federal docket.",
                    "sensory_perceptions": {
                        "sight": "Yellow USDA quarantine plastic snapping in sleet above four crisp pale courses of Vivienne's self-funded lime stone.",
                        "hearing": "Twin refrigerated truck diesels thumping heavy beside Sergeant Moss's idling cruiser.",
                        "touch_and_kinesthetics": "Cold wool pockets keeping both hands visibly empty and relaxed.",
                        "smell": "Diesel exhaust, wet lime dust, and faint greenhouse steam.",
                        "taste": "Sharp pre-dawn frost.",
                    },
                    "triggered_memories": ["Standing silent by Russell Dalton's fridge magnets while ordinary courage beat corporate lawyers."],
                    "emotions": {
                        "surface_emotion": "Still, unhurried calm",
                        "hidden_underlying_emotion": "Dry amusement watching Isabel's six-AM front page strip a Dominion veteran's bluff in ten seconds",
                    },
                    "needs": ["Keep Keegan outside the gate strictly under State Police authority and get Vivienne and Beatrice to Alexandria on time"],
                    "intentions": "Stand back clear of both unshielded mortals while Clara and Sergeant Moss finish locking the gate.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_arthur_keegan",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran corporate-logistics arrogance assuming small-county troopers fold when handed federal agency stationery.",
                    "whole_life_pressure": "Diane Kellerman promised a triple-rate bonus if the trays sit inside Maryland climate bays before noon.",
                    "sensory_perceptions": {
                        "sight": "His own photograph and former Dominion Clearinghouse title glowing sharp on Clara Reid's tablet screen.",
                        "hearing": "Sergeant Moss's cruiser dashcam clicking into active log.",
                        "touch_and_kinesthetics": "Freezing sleet stinging bare fingers gripping a damp clipboard.",
                        "smell": "Wet gravel and diesel smoke.",
                        "taste": "Bitter highway coffee.",
                    },
                    "triggered_memories": ["Clearing out his Richmond Dominion office box the week Grant Whitaker was denied bail."],
                    "emotions": {
                        "surface_emotion": "Brisk bureaucratic urgency",
                        "hidden_underlying_emotion": "Sudden cold sting seeing his old Dominion job title already typeset for five states",
                    },
                    "needs": ["Avoid a Virginia trespass citation while preserving Kellerman's transfer option for 9:30 AM"],
                    "intentions": "Pull his trucks back to the state highway shoulder cleanly without handing Sergeant Moss an arrest.",
                    "internal_monologue": "How in hell did a mountain newspaper pull my Dominion Clearinghouse payroll record overnight? Pull the reefers back off the apron before this trooper writes a felony obstruction tag; Diane can fight this at nine-thirty.",
                },
                {
                    "character_id": "npc_rayford_moss",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-two-year Virginia State Police discipline intolerant of out-of-state contractors waving unruled paperwork before sunrise.",
                    "whole_life_pressure": "Sleet turning Route Six bridges slick ahead of morning commuter shift.",
                    "sensory_perceptions": {
                        "sight": "Two white Maryland reefer trucks blocking half of Alderbrook's gravel apron.",
                        "hearing": "Vivienne Hargrave citing her exact soil-bed temperature calmly.",
                        "touch_and_kinesthetics": "Heavy wet Stetson rim dripping down his slicker collar.",
                        "smell": "Cold river air and cruiser heater.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": ["Sheriff Cole Harlan's clean Channel One watch log arriving at midnight."],
                    "emotions": {
                        "surface_emotion": "Flat, unhurried authority",
                        "hidden_underlying_emotion": "Quiet satisfaction enforcing plain Virginia statute against a slick Maryland bluff",
                    },
                    "needs": ["Keep Alderbrook's USDA quarantine seals undisturbed until Alexandria issues a signed bench order"],
                    "intentions": "Order Keegan's trucks off private gravel onto public shoulder and hold the gate until court rules.",
                    "internal_monologue": "An ungranted motion is worth exactly zero keys at five-forty-five in the morning. Those Maryland trucks move fifty yards back right now, and nobody touches Dr. Hargrave's sash until a federal examiner puts wet ink on paper.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce craft protectiveness flaring at both Keegan's trucks and anyone touching her cold-frame gauges uninvited.",
                    "whole_life_pressure": "Checking her propane reserve before leaving Alderbrook for six hours in Alexandria.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Ashworth peering closely at the brass cold-frame thermostat.",
                        "hearing": "Keegan's reefer trucks grinding back into reverse.",
                        "touch_and_kinesthetics": "Canvas work coat stiff with freezing drizzle.",
                        "smell": "Warm soil steam rising under glass.",
                        "taste": "Strong black tea.",
                    },
                    "triggered_memories": ["Clearing charred east-wing iron ribs alone in December frost."],
                    "emotions": {
                        "surface_emotion": "Prickly, coiled steel",
                        "hidden_underlying_emotion": "Sharp relief seeing State Police hold her iron gate cleanly",
                    },
                    "needs": ["Keep her rootstock untouched inside Alderbrook and reach Alexandria by nine-thirty"],
                    "intentions": "Check Beatrice's intrusion briskly, thank Sergeant Moss plainly, and board the sedan north.",
                    "internal_monologue": "Nobody touches my thermostat gauge without asking, Kew Fellow or not. Still, she drove through sleet at five in the morning carrying her ancestor's folio to kill those trucks. Keep focus on Alexandria.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Forty-year botanical habit inspecting glasshouse thermal gauges automatically; hereditary Kent vervain calm.",
                    "whole_life_pressure": "Her £420,000 Kent glasshouse roof matching deadline sits nine weeks away.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's crisp pale lime courses holding steady against sleet.",
                        "hearing": "Vivienne's sharp rebuke over the brass sash gauge.",
                        "touch_and_kinesthetics": "Leather Kew Herbarium case tucked snug under her tweed elbow.",
                        "smell": "Cold damp clay and faint vervain leaf.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Storm gusts rattling her own 1840s Kent glass panes last November."],
                    "emotions": {
                        "surface_emotion": "Crisp, unapologetic poise",
                        "hidden_underlying_emotion": "Dry amusement recognizing her own stubbornness staring right back from Vivienne",
                    },
                    "needs": ["File 1864 Kew Sheet K-1864-VIII beside Vivienne's commons at 9:30 AM and crush Kellerman's motion"],
                    "intentions": "Step back cleanly from the gauge, expose Keegan's thermal excuse as botanical nonsense, and ride north.",
                    "internal_monologue": "Thirty-eight degrees inside hand-glazed sash, and that Maryland hauler claims thermal failure risk? Ridiculous. And Dr. Hargrave guards her gauges like a badger; I almost like her for it.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded morning clarity anchored by Damian's steady stillness beside her.",
                    "whole_life_pressure": "Getting all five signed copies of the Transatlantic Open-Prior-Art Botanical Commons stamped at Alexandria's clerk desk before 9:30.",
                    "sensory_perceptions": {
                        "sight": "Arthur Keegan's expression hardening as he reads Isabel's front-page PDF.",
                        "hearing": "Henrik checking the rear sedan tires quietly behind them.",
                        "touch_and_kinesthetics": "Cold phone glass steady inside wool gloves.",
                        "smell": "Sleet, pine, and diesel.",
                        "taste": "Hot coffee from the thermos.",
                    },
                    "triggered_memories": ["Standing beside Clerk Hollis rolling County Asset Tag 409 into snow before sunrise."],
                    "emotions": {
                        "surface_emotion": "Cool archival command",
                        "hidden_underlying_emotion": "Quiet pride seeing two stubborn botanists stand shoulder to shoulder before dawn",
                    },
                    "needs": ["Put Keegan's Dominion link directly onto Sergeant Moss's log and depart immediately for Alexandria"],
                    "intentions": "Hand Moss the certified PDF reference and rally everyone into the sedan for I-95.",
                    "internal_monologue": "Not one forced word, not one broken seal, and Isabel's six-AM front page just chased two Maryland reefer trucks straight off Alderbrook's gravel. Now three hours north to Examiner Lindholm.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce unbought press adrenaline locking five regional front pages before six AM.",
                    "whole_life_pressure": "Driving straight up to Alexandria's press rail right after morning editions hit newsstands.",
                    "sensory_perceptions": {
                        "sight": "Heidelberg presses rolling crisp headline ink naming Arthur Keegan and Dominion Clearinghouse.",
                        "hearing": "Bundles thumping onto the loading dock.",
                        "touch_and_kinesthetics": "Warm paper edge and cold steering wheel waiting outside.",
                        "smell": "Fresh ink and bitter diner roast.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Hannah Greer trying to buy her silence with a Washington fellowship."],
                    "emotions": {
                        "surface_emotion": "Razor-bright journalistic satisfaction",
                        "hidden_underlying_emotion": "Quiet alert instinct wondering what Pritchard's London partners do next",
                    },
                    "needs": ["Reach Alexandria Hearing Room Four by 9:15 AM with fresh printed copies in hand"],
                    "intentions": "Drop print copies on the press rail before Diane Kellerman even opens her briefcase.",
                    "internal_monologue": "Let Diane Kellerman explain to a federal examiner why her neutral Maryland cold-chain vendor used to haul files for Dominion Clearinghouse. Five states read it over toast in fifteen minutes.",
                    "offscreen_activity": "Isabel Morales locks her 6:00 AM five-paper front page exposing Arthur Keegan's former Dominion Clearinghouse title and heads straight north to Alexandria.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ALDERBROOK HALL CONSERVATORY RUINS - PRE-DAWN\n\n"
                "Sleet slashes floodlamps above yellow USDA tags and four pale lime stone courses. ARTHUR KEEGAN, fifty-two, waves a damp federal motion at State Police SERGEANT RAYFORD MOSS, forty-nine, beside two idling Maryland reefer trucks as Damian, unshielded CLARA, HENRIK, VIVIENNE HARGRAVE, and BEATRICE ASHWORTH approach.\n\n"
                "ARTHUR KEEGAN\n"
                "Read the docket header, Sergeant. Chesapeake Cold-Chain Bio-Logistics holds an active USDA thermal-excursion staging contract. Motion Twenty-Seven-B-S-Fourteen-M-Two cites acute frost danger to quarantined strategic rootstock inside an unroofed wing. Unlock that chain so my crew can stage climate racks before nine-thirty.\n\n"
                "BEATRICE ASHWORTH steps briskly beside the heated glass sash, tilting her penlight onto the brass thermometer.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Hands off my sash latch, Dr. Ashworth! Ask before hovering over my gauges! Though since you already looked, tell this Maryland hauler what my beds read.\n\n"
                "BEATRICE ASHWORTH\n"
                "Thirty-eight point four degrees Fahrenheit under freezing sleet, tidy propane manifold, zero thermal excursion risk. Your emergency affidavit is botanical fiction, Mr. Keegan. And forgive my fingers, Dr. Hargrave; old greenhouse habit.\n\n"
                "CLARA tilts her lit phone straight into the floodbeam beside Sergeant Moss's clipboard.\n\n"
                "CLARA\n"
                "Before you move an inch toward that padlock, Sergeant Moss, log the six-AM front page of five Atlantic newspapers hitting newsstands in fifteen minutes. Chesapeake Cold-Chain's managing director, Mr. Arthur Keegan, spent nine years as senior logistics director for Dominion Clearinghouse, whose chairman sits without bail in Richmond federal custody. "
                + sc("W", "person_or_agent", "npc_arthur_keegan", 50, {"emotional": "brisk_bureaucratic_bluff -> exposed_retreat", "knowledge_gained": "five_paper_bureau_exposed_his_dominion_clearinghouse_past_at_6am"}, "Clara shows Sergeant Moss Isabel's 6 AM five-paper front-page PDF linking Arthur Keegan directly to Dominion Clearinghouse")
                + "\n\n"
                "SERGEANT RAYFORD MOSS\n"
                "Unruled motion, zero wet judicial signature from Examiner Lindholm, and an undisclosed prior-litigation conflict. Back both Maryland box trucks fifty yards onto state shoulder right now, Mr. Keegan, or I cite you for criminal trespass on dashcam. Nobody crosses Dr. Hargrave's iron gate until Alexandria rules at nine-thirty. "
                + sc("W", "location", "loc_alderbrook_hall_conservatory_ruins", 25, {"access_security": "state_police_enforced_quarantine_hold_blocking_maryland_trucks"}, "Sergeant Rayford Moss enforces black-letter Virginia law keeping Maryland transfer trucks off Alderbrook's gravel")
                + "\n\n"
                "ARTHUR KEEGAN\n"
                "No need for roadside theatre, Sergeant; my drivers will stage cleanly off the apron and await Examiner Lindholm's nine-thirty order. Enjoy your drive north, ladies.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Tell Diane Kellerman my four self-funded stone courses survived December arson and January sleet without her help, and my cold-frames do not cross a state line into an ex-Dominion warehouse.\n\n"
                "HENRIK\n"
                "Keep two State Police cruisers on this gate until noon, Sergeant, and thank you. Sedan is warm, Vivienne; three hours and forty minutes to Alexandria, and both botanists ride together."
            )
        },
        "player_handoff": {
            "active_dilemma": "Sergeant Rayford Moss forced Arthur Keegan's Maryland bio-transport trucks back off Alderbrook's gravel until court, yet Kellerman's Emergency Transfer Motion 27-BS-14-M2 goes live before Examiner Patricia Lindholm at 9:30 AM.",
            "prompt": "Arrive inside Alexandria's Federal USPTO/USDA Interagency Hearing Room at 9:30 AM beside unshielded Clara, Henrik, Vivienne Hargrave, Beatrice Ashworth, Julian Brooks, and Margaret Fenwick to answer Motion 27-BS-14-M2 with your Transatlantic Open-Prior-Art Botanical Commons.",
        },
    }

    # =========================================================================
    # BEAT 226: Motion Twenty-Seven-B-S-Fourteen-M-Two (Thursday, Jan 28, 2027 | 9:30 AM)
    # =========================================================================
    move_226 = (
        "Three hours and forty-five minutes later at nine-thirty sharp Thursday morning inside "
        "Alexandria's steel-and-oak USPTO and USDA Interagency Hearing Room, I take my seat "
        "motionless in row one beside Henrik with both hands flat on my knees and zero compulsion "
        "across one hundred and sixty-two consecutive beats while Isabel Morales sets fresh "
        "copies of her blazing six-AM five-paper front page onto the press rail. Watching "
        "unshielded Senior Interagency Examiner Patricia Lindholm open emergency argument on "
        "Motion Twenty-Seven-B-S-Fourteen-M-Two opposite Diane Kellerman, Dr. Marcus Aldridge, "
        "and Simon Pritchard while Dr. Alistair Finch observes from the rear pew, I stay silent "
        "as Vivienne Hargrave and Beatrice Ashworth step up to the lectern together carrying our "
        "irrevocable Transatlantic Open-Prior-Art Botanical Commons."
    )
    beat_226 = {
        "turn_metadata": {
            "beat_id": 226,
            "scene_title": "Motion Twenty-Seven-B-S-Fourteen-M-Two",
            "location_id": "loc_alexandria_federal_hearing_room",
            "in_world_timestamp": "2027-01-28T09:30:00Z",
            "in_world_day_label": "Thursday, Jan 28, 2027 | 9:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h45m from 2027-01-28T05:45:00Z (Beat 225) to 2027-01-28T09:30:00Z; grounded inside Alexandria Federal Hearing Room Four.",
            "why_cut_here": "Brings Kellerman's undisclosed Dominion-contractor conflict straight under Examiner Patricia Lindholm's gavel and debuts the jointly initialed USPTO Section 102 Transatlantic Open-Prior-Art Botanical Commons live on the federal docket.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne, Beatrice, and Clara want Examiner Lindholm to crush Kellerman's Maryland transfer motion and accept their Section 102 Open-Prior-Art Botanical Commons; Kellerman wants to survive Isabel's Dominion-contractor ambush without losing federal quarantine leverage.",
                    "what_if_they_fail": "Alderbrook's cold-frames get hauled across state lines or held indefinitely under Rule 14-C.",
                    "why_now": "Oral argument on 27-BS-14-M2 is live right now while two Maryland trucks idle on Route Six.",
                },
                "value_charge_flip": "federal_leverage: piedmont_offense -> piedmont_cornered",
                "active_opposition_and_clock": "Motion 27-BS-14-M2 live on bench; Jan 31 5:00 PM USDA quarantine cutoff (3d 7h 30m left).",
                "someone_behaves_badly": "Examiner Lindholm cuts Diane Kellerman off midsentence with surgical judicial frost over hiding Arthur Keegan's Dominion Clearinghouse past.",
            },
            "core_problem": "Deploying Vivienne and Beatrice's joint Open-Prior-Art Botanical Commons to kill both Maryland's trucks and every corporate patent claim cleanly without forcing unshielded Examiner Lindholm.",
            "pressure_and_dilemma": "Even with Kellerman exposed on Keegan's conflict, Lindholm still demands strict statutory verification before releasing USDA Rule 14-C custody.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_START),
            "who_knows_what": {
                "npc_patricia_lindholm": {
                    "knows": [
                        "Isabel Morales's 6:00 AM five-paper front page proves Chesapeake Cold-Chain Bio-Logistics is directed by former Dominion Clearinghouse officer Arthur Keegan",
                        "Vivienne Hargrave and Beatrice Ashworth just filed an executed USPTO Section 102 Transatlantic Open-Prior-Art Botanical Commons paired with 1864 Kew Sheet K-1864-VIII",
                    ],
                    "falsely_believes": [
                        "That Diane Kellerman may have been kept partially in the dark by Simon Pritchard about Keegan's old Dominion job",
                    ],
                    "hides": [
                        "Icy federal fury at being fed a second material omission inside one week by the same Washington patent counsel",
                    ],
                    "must_not_know": [
                        "Vampire biology or hereditary vervain lore",
                    ],
                },
                "npc_diane_kellerman": {
                    "knows": [
                        "Chesapeake Cold-Chain Bio-Logistics is dead the instant Lindholm reads Isabel's front page",
                        "Her only surviving procedural play is withdrawing Keegan's vendor cleanly and invoking USDA's mandatory 72-hour Beltsville viability check on Vivienne's open germplasm deposit",
                    ],
                    "falsely_believes": [
                        "That Richmond DOJ warrants will not clear before Sunday afternoon",
                    ],
                    "hides": [
                        "Burning professional anger at Simon Pritchard for handing her an ex-Dominion vendor without warning her",
                    ],
                    "must_not_know": [
                        "That Galloway's Roanoke freight driver already flipped and named Dr. Marcus Aldridge for Friday 8:30 AM warrants",
                    ],
                },
                "npc_simon_pritchard": {
                    "knows": [
                        "Beatrice Ashworth just stood beside Vivienne Hargrave and placed 1864 Kew Sheet K-1864-VIII into an irrevocable open public commons, destroying Piedmont's exclusive patent model forever",
                    ],
                    "falsely_believes": [
                        "That his London partners' overnight Parliamentary Heritage Query against Dr. Finch and a Beltsville verification delay can still freeze Feb 2 and force a private settlement",
                    ],
                    "hides": [
                        "Cold calculating alarm watching Marcus Aldridge go pale beside him at the counsel rail",
                    ],
                    "must_not_know": [
                        "That Richmond DOJ forensics certified his Thames & Solent Washington escrow wire match yesterday evening",
                    ],
                },
            },
            "cause_and_effect": "Beat 225 (Sergeant Moss blocked Keegan's trucks at Alderbrook's gate) -> Because Vivienne and Beatrice file their joint Section 102 Open-Prior-Art Botanical Commons beside Isabel's front page -> Examiner Lindholm skewers Kellerman's Dominion conflict and forces Piedmont onto its last procedural ledge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_patricia_lindholm",
                    "obvious_cliche_reaction": "Instantly throwing Kellerman in jail and cheering for Vivienne.",
                    "original_chosen_reaction": "Dissecting Kellerman's omission with freezing federal precision while checking every statutory comma of Vivienne and Beatrice's Section 102 filing.",
                    "new_light_reframe": "Keeps Lindholm razor-sharp, impartial, and thoroughly realistic.",
                    "voice_fingerprint_check": "Clipped federal administrative-law diction ('material non-disclosure', 'Title 35 Section 102 prior art', 'germplasm accession').",
                },
                {
                    "character_id": "npc_simon_pritchard",
                    "obvious_cliche_reaction": "Standing up and screaming in courtroom panic.",
                    "original_chosen_reaction": "Remaining utterly smooth and quiet beside Aldridge while slipping Kellerman a one-line folded note pivoting straight to statutory verification.",
                    "new_light_reframe": "Makes Pritchard a genuinely formidable City-of-London adversary even while losing ground.",
                    "voice_fingerprint_check": "Cool British financial understatement masking ruthless legal reflexes.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "162 unbroken zero-compulsion turns; calm watchful stillness in row one.",
                    "whole_life_pressure": "Tracking both Kellerman's legal pivot and Beatrice's unyielding posture beside Vivienne.",
                    "sensory_perceptions": {
                        "sight": "Vivienne and Beatrice standing shoulder to shoulder at the federal lectern.",
                        "hearing": "Examiner Lindholm snapping Isabel's front page flat onto oak.",
                        "touch_and_kinesthetics": "Warm polished bench wood under resting palms.",
                        "smell": "Floor wax, fresh newsprint, and cold corridor rain.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Watching Senior Judge Halstead overrule Nigel Pemberton cleanly over Asset Tag 409."],
                    "emotions": {
                        "surface_emotion": "Composed stillness",
                        "hidden_underlying_emotion": "Quiet admiration watching Vivienne turn fifteen years of lonely notebooks into permanent open law",
                    },
                    "needs": ["See Motion 27-BS-14-M2 crushed cleanly and watch what counter-move Kellerman tries next"],
                    "intentions": "Remain utterly motionless in row one with zero compulsion while open science speaks.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_patricia_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded twenty-five-year federal examiner pride offended deeply by deceptive filings.",
                    "whole_life_pressure": "Three back-to-back afternoon interagency patent dockets waiting behind this emergency motion.",
                    "sensory_perceptions": {
                        "sight": "Fifteen worn Cambridge notebooks stacked directly beside 1864 Kew Sheet K-1864-VIII.",
                        "hearing": "Diane Kellerman dropping her Maryland contractor instantly to save her bar ticket.",
                        "touch_and_kinesthetics": "Heavy red fountain pen steady between fingers.",
                        "smell": "Vellum paper and toner.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Her Monday rebuke when Kellerman omitted Magistrate Fletcher's Virginia brine order."],
                    "emotions": {
                        "surface_emotion": "Surgical judicial frost",
                        "hidden_underlying_emotion": "Genuine professional respect for the elegance of Clara and Vivienne's Section 102 prior-art deposit",
                    },
                    "needs": ["Shut down Kellerman's conflicted transfer motion while upholding black-letter USDA deposit verification"],
                    "intentions": "Cross-examine Kellerman hard on Arthur Keegan, then review the Section 102 filing line by line.",
                    "internal_monologue": "Twice in four days Counselor Kellerman walked into my room concealing a primary conflict. Yet Dr. Hargrave and Dr. Ashworth just handed me a textbook Section 102 open public deposit that extinguishes private patent bottlenecks permanently.",
                },
                {
                    "character_id": "npc_diane_kellerman",
                    "entity_type": "human",
                    "unconscious_effects": "Survival-honed Washington patent litigator instinct jettisoning dead cargo in two seconds flat.",
                    "whole_life_pressure": "Protecting her D.C. Bar license while Simon Pritchard demands she keep Alderbrook locked through Sunday.",
                    "sensory_perceptions": {
                        "sight": "Isabel Morales watching from the press rail with her pen flying.",
                        "hearing": "Lindholm reading Arthur Keegan's Dominion Clearinghouse title aloud.",
                        "touch_and_kinesthetics": "Cold brass clasp on her leather briefcase.",
                        "smell": "Polished oak and faint rain.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Warning Simon Pritchard Tuesday night that Virginia press checks every LLC agent."],
                    "emotions": {
                        "surface_emotion": "Ice-smooth legal agility",
                        "hidden_underlying_emotion": "Fierce resentment toward Pritchard for handing her a poisoned vendor",
                    },
                    "needs": ["Withdraw Keegan's vault cleanly before sanctions hit and invoke USDA's 72-hour viability verification rule"],
                    "intentions": "Concede the vendor error immediately and challenge live germination viability on the Section 102 deposit.",
                    "internal_monologue": "Drop Keegan overboard right now before Lindholm refers my bar number. If they are filing Section 102 open prior art, USDA statute still mandates seventy-two hours of Beltsville germination verification before quarantine lifts.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Steely Tidewater resolve placing fifteen winters of craft into permanent public trust rather than corporate hands.",
                    "whole_life_pressure": "Four courses of lime stone waiting unroofed back in Goochland.",
                    "sensory_perceptions": {
                        "sight": "Marcus Aldridge staring flatly at the open Section 102 accession cover sheet.",
                        "hearing": "Beatrice Ashworth backing her Cambridge lineage without a single hedge.",
                        "touch_and_kinesthetics": "Silver fountain pen warm inside her blazer pocket.",
                        "smell": "Old notebook linen and cedar.",
                        "taste": "Clear water.",
                    },
                    "triggered_memories": ["Deciding Tuesday night that open science beats guarding a private lockbox."],
                    "emotions": {
                        "surface_emotion": "Commanding scientific calm",
                        "hidden_underlying_emotion": "Quiet exaltation realizing no pharmaceutical syndicate can ever own her cultivar again",
                    },
                    "needs": ["Enter the Transatlantic Open-Prior-Art Botanical Commons permanently onto the federal record"],
                    "intentions": "Present the joint deposit cleanly alongside Beatrice and Julian Brooks.",
                    "internal_monologue": "Look at Marcus Aldridge's face. Forty million dollars of industrial synthesis just turned into worthless paper because Beatrice and I opened the greenhouse doors to the whole world.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Linnean Society scholarly pride defending her ancestor's 1864 Kew rootstock in open federal court.",
                    "whole_life_pressure": "Knowing her UK Heritage roof panel will scrutinize today's exact accession certificate.",
                    "sensory_perceptions": {
                        "sight": "Examiner Lindholm examining Sheet K-1864-VIII with genuine care.",
                        "hearing": "Simon Pritchard staying dead silent behind Kellerman.",
                        "touch_and_kinesthetics": "Plain silver Kent vervain tin cold inside tweed.",
                        "smell": "Archival rag paper and oak.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Sliding Pritchard's £1.2 million cheque straight back across white linen."],
                    "emotions": {
                        "surface_emotion": "Crisp English rigor",
                        "hidden_underlying_emotion": "Real thrill watching Kew and Alderbrook dismantle Piedmont together",
                    },
                    "needs": ["Secure official USPTO/USDA accession recognition for the joint commons"],
                    "intentions": "Certify 1864 Kew Sheet K-1864-VIII live onto the federal prior-art docket.",
                    "internal_monologue": "Dr. Edmund Ashworth shipped live rhizomes across an ocean in eighteen sixty-four so no tyrant could monopolize the leaf. One hundred sixty-three years later, two stubborn women just sealed his work in federal concrete.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded clear-eyed focus tracking every procedural hinge on Lindholm's desk.",
                    "whole_life_pressure": "Keeping the seven-house rotating council aligned once today's hearing ends.",
                    "sensory_perceptions": {
                        "sight": "Julian Brooks setting USDA National Plant Germplasm accession forms beside Lindholm's clerk.",
                        "hearing": "Margaret Fenwick nodding firmly from counsel bench.",
                        "touch_and_kinesthetics": "Archival binder steady beneath her palm.",
                        "smell": "Ink and rain-damp wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Reading Examiner Lindholm's exact third sentence Monday afternoon."],
                    "emotions": {
                        "surface_emotion": "Steady archival precision",
                        "hidden_underlying_emotion": "Sharp alertness watching Kellerman reach into her statutory binder for a fallback rule",
                    },
                    "needs": ["Keep Lindholm focused on denying 27-BS-14-M2 immediately"],
                    "intentions": "Enter Julian Brooks's dual assay and Sergeant Moss's 5:45 AM temperature log alongside the commons.",
                    "internal_monologue": "Kellerman is not screaming; she is already flipping to another USDA subsection. Good thing Vivienne, Beatrice, and Julian locked every single technical attachment before nine-thirty.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental prosecutor's grit finalizing tomorrow morning's federal warrant package.",
                    "whole_life_pressure": "Waiting on Richmond's federal magistrate to sign the arrest warrants for Aldridge and Pritchard.",
                    "sensory_perceptions": {
                        "sight": "Roanoke freight invoice R-4418 clipped directly beside the flipped driver's sworn statement.",
                        "hearing": "His bled $14 radiator humming peacefully in his Blue Ridge office.",
                        "touch_and_kinesthetics": "Heavy steel thermos warm in his left hand.",
                        "smell": "Black coffee and wet slate.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Russell Dalton setting Cousin Dale's notarized affidavit onto his scarred desk."],
                    "emotions": {
                        "surface_emotion": "Quiet rural-exile patience",
                        "hidden_underlying_emotion": "Grim anticipation for Friday 8:30 AM",
                    },
                    "needs": ["Lock down Richmond DOJ's magistrate signatures before Pritchard boards a London flight"],
                    "intentions": "Coordinate with AUSA Kenneth Delgado and Sheriff Harlan on Friday morning's warrant execution.",
                    "internal_monologue": "Let Kellerman dance in Alexandria today. Tomorrow at eight-thirty AM, federal marshals walk in with Roanoke invoice R-4418 and a flipped freight driver.",
                    "offscreen_activity": "In his quiet Blue Ridge office, Investigator Martin Galloway finalizes the Richmond DOJ felony warrant packet with AUSA Kenneth Delgado targeting Aldridge and Pritchard for Friday morning.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. ALEXANDRIA FEDERAL HEARING ROOM - MORNING\n\n"
                "ISABEL sets her blazing six-AM five-paper front page onto the press rail. Unshielded Examiner PATRICIA LINDHOLM fixes icy eyes on DIANE KELLERMAN beside MARCUS ALDRIDGE and SIMON PRITCHARD, opposite VIVIENNE HARGRAVE, BEATRICE ASHWORTH, unshielded CLARA, JULIAN BROOKS, and MARGARET FENWICK while Damian and HENRIK sit motionless ahead of DR. ALISTAIR FINCH.\n\n"
                "PATRICIA LINDHOLM\n"
                "Twice in four days, Counselor Kellerman! Monday you omitted a Virginia magistrate's criminal brine-sabotage order. Today you file an emergency forty-eight-hour relocation motion naming a private Maryland cold-chain vendor whose managing director spent nine years running logistics for Dominion Clearinghouse, AND whose trucks showed up at Dr. Hargrave's gate before dawn without my signature!\n\n"
                "DIANE KELLERMAN\n"
                "Examiner, I learned of Mr. Keegan's prior corporate employment off Miss Morales's front page an hour ago. To keep this docket spotless, Piedmont withdraws Chesapeake Cold-Chain as proposed custodian immediately.\n\n"
                "VIVIENNE HARGRAVE steps squarely beside BEATRICE ASHWORTH at the lectern, laying fifteen worn notebooks beside 1864 Kew Sheet K-1864-VIII.\n\n"
                "VIVIENNE HARGRAVE\n"
                "With respect, Examiner, you do not need a backup contractor either. Pursuant to your Monday order and Title Thirty-Five Section One-Zero-Two, Dr. Ashworth and I hereby file our executed, irrevocable Transatlantic Open-Prior-Art Botanical Commons, placing my fifteen-year Cambridge frost lineage and Kew Herbarium Sheet K-eighteen-sixty-four-Eight permanently into the public USDA National Plant Germplasm System and Kew Gardens. "
                + sc("W", "object", "obj_transatlantic_open_prior_art_commons", 75, {"functional_or_digital_state": "formally_filed_on_uspto_usda_docket_27_bs_14_with_1864_kew_sheet"}, "Vivienne Hargrave and Beatrice Ashworth formally file their irrevocable USPTO Section 102 Transatlantic Open-Prior-Art Botanical Commons in Alexandria federal court")
                + "\n\n"
                "BEATRICE ASHWORTH\n"
                "Certified under Linnean Society and Ashworth Herbarium seal, Examiner. Paired with Chief Chemist Brooks's dual chromatograph and Virginia State Police's five-forty-five AM gauge log showing thirty-eight point four degrees inside Dr. Hargrave's beds, zero private bottleneck exists and zero pharmaceutical syndicate can ever patent Verbena sanguinea hyemalis.\n\n"
                "SIMON PRITCHARD slides one folded blue line silently beneath Kellerman's thumb without changing expression. Kellerman pivots smoothly, flipping open a tabbed USDA binder.\n\n"
                "DIANE KELLERMAN\n"
                "Admirable public spirit, ladies, which extinguishes private patent standing cleanly. Yet turn to USDA Continuity Rule Fourteen-C subsection four, Examiner: an open public germplasm deposit cannot lift custodial quarantine until federal Beltsville botanists verify seventy-two-hour live alkaloid germination viability on physical split cuttings. Until Beltsville certifies living stock, quarantine stands! "
                + sc("M", "person_or_agent", "npc_patricia_lindholm", 25, {"emotional": "surgical_judicial_frost -> exacting_statutory_weighing", "knowledge_gained": "open_prior_art_commons_filed_and_kellerman_invoked_72h_beltsville_viability_check"}, "Examiner Patricia Lindholm weighs Kellerman's withdrawal of Maryland trucks against the statutory 72-hour Beltsville germination rule")
                + "\n\n"
                "CLARA\n"
                "Read subsection four to the end, Counselor: Beltsville verification uses neutral USDA couriers, not private Maryland contractors, and Dr. Hargrave's beds stay right where her four stone courses sit. We will cut fresh split stems under Mr. Raymond Cho's seal this afternoon!"
            )
        },
        "player_handoff": {
            "active_dilemma": "Vivienne and Beatrice filed the irrevocable Section 102 Transatlantic Open-Prior-Art Botanical Commons and forced Kellerman to drop Arthur Keegan's ex-Dominion vendor, yet Kellerman invoked USDA's 72-hour Beltsville viability check trying to keep quarantine locked through Sunday.",
            "prompt": "Remain motionless in row one as Examiner Patricia Lindholm delivers her binding ruling on Motion 27-BS-14-M2, Kellerman's undisclosed conflict, and the 72-hour Beltsville verification timetable.",
        },
    }

    # =========================================================================
    # BEAT 227: Section One-Zero-Two on the Bench (Thursday, Jan 28, 2027 | 10:20 AM)
    # =========================================================================
    move_227 = (
        "Fifty minutes later at ten-twenty Thursday morning inside hushed Alexandria Hearing "
        "Room Four after Examiner Patricia Lindholm verifies Julian Brooks's USDA National Plant "
        "Germplasm pre-accession receipt and Raymond Cho's state seal line by line, I remain "
        "completely still in row one beside Henrik with empty hands and zero compulsion across "
        "one hundred and sixty-three consecutive beats. Meeting Simon Pritchard's icy, unshielded "
        "gaze across the mahogany aisle without a trace of triumph as Lindholm lifts her red "
        "fountain pen over Motion Twenty-Seven-B-S-Fourteen-M-Two, I watch federal statute crush "
        "Maryland's trucks dead while locking the final seventy-two-hour countdown straight into "
        "Sunday at five o'clock."
    )
    beat_227 = {
        "turn_metadata": {
            "beat_id": 227,
            "scene_title": "Section One-Zero-Two on the Bench",
            "location_id": "loc_alexandria_federal_hearing_room",
            "in_world_timestamp": "2027-01-28T10:20:00Z",
            "in_world_day_label": "Thursday, Jan 28, 2027 | 10:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "50 minutes",
            "calendar_check": "Advances monotonically +50m from 2027-01-28T09:30:00Z (Beat 226) to 2027-01-28T10:20:00Z; continuous inside Alexandria Federal Hearing Room Four.",
            "why_cut_here": "Delivers a crisp 'yes, but with real institutional grit' ruling: Motion 27-BS-14-M2 is denied with prejudice, Maryland trucks are ordered off Alderbrook's road, Kellerman faces an ethics inquiry, YET Beltsville's 72-hour viability clock holds through Sunday 5:00 PM.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Examiner Lindholm wants clean statutory compliance and zero deceptive contractors; Pritchard wants to keep both Alderbrook and Kent boxed inside regulatory delay while his London partners hit Whitehall.",
                    "what_if_they_fail": "Any botanical viability flaw or DOJ delay leaves Alderbrook locked past Sunday and gives Whitehall pretext to trigger Kew reversion.",
                    "why_now": "Lindholm's interim gavel sets the exact terms for the final 78 hours until Sunday 5:00 PM.",
                },
                "value_charge_flip": "maryland_strike: imminent -> crushed_with_prejudice",
                "active_opposition_and_clock": "72-hour USDA Beltsville Viability Verification clock culminating Sun Jan 31 at 5:00 PM; Feb 2 Crown Bench 5 days away.",
                "someone_behaves_badly": "Simon Pritchard delivers a smooth, surgical parting barb straight to Beatrice Ashworth in the center aisle reminding her April rain is still falling on Kent's rafters.",
            },
            "core_problem": "Crushing the Maryland transfer strike without relaxing into premature celebration while Pritchard pivots quietly toward London.",
            "pressure_and_dilemma": "Piedmont's patent dream is dying on federal paper, yet Beltsville's 72-hour window and Pritchard's unseen Whitehall move keep both sides on a knife-edge.",
            "active_triggers_and_rules_audit": _audit_triggers(
                EIGHT_START,
                {
                    "trg_federal_alderbrook_biosecurity_preemption": (
                        "firing",
                        "Motion 27-BS-14-M2 DENIED with prejudice; Maryland trucks ordered off Route Six; strict 72-hour Beltsville viability check set through Sun Jan 31 5:00 PM.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_patricia_lindholm": {
                    "knows": [
                        "Motion 27-BS-14-M2 is denied with prejudice and Chesapeake Cold-Chain's trucks must vacate Goochland immediately",
                        "Counselor Kellerman's undisclosed Dominion-contractor conflict goes to the USPTO Office of Enrollment and Discipline",
                        "Beltsville USDA Germplasm Lab will certify split-cutting viability by Sunday Jan 31 at 4:45 PM ahead of her 5:00 PM final order",
                    ],
                    "falsely_believes": [
                        "That Piedmont Bio-Ventures LP will spend the next seventy-two hours simply contesting Beltsville's technical protocol",
                    ],
                    "hides": [
                        "Dry federal satisfaction shutting down a deceptive relocation ambush cleanly by the book",
                    ],
                    "must_not_know": [
                        "Vampire biology or hereditary vervain lore",
                    ],
                },
                "npc_simon_pritchard": {
                    "knows": [
                        "Piedmont's corporate patent exclusivity is dead the minute Section 102 certifies Sunday",
                        "He has a Friday 11:45 AM Heathrow flight booked and plans one last Bramwell Inn visit to confront Finch and Beatrice with London's Parliamentary Query before flying home",
                    ],
                    "falsely_believes": [
                        "That he can walk out of Virginia tomorrow morning on his British passport before DOJ labs ever clear an indictment",
                    ],
                    "hides": [
                        "His London partners' overnight Parliamentary Heritage Query targeting Dr. Alistair Finch's mandate",
                    ],
                    "must_not_know": [
                        "That Richmond DOJ already certified his Thames & Solent escrow wire match and will execute his arrest warrant at 8:45 AM Friday",
                    ],
                },
                "npc_marcus_aldridge": {
                    "knows": [
                        "With Section 102 prior art entered, his forty-million-dollar industrial synthesis model is commercially worthless",
                    ],
                    "falsely_believes": [
                        "That staying quiet beside Kellerman insulates him from Friday's brine-drum inquiry",
                    ],
                    "hides": [
                        "Sick, hollow dread remembering the Roanoke freight driver on invoice R-4418",
                    ],
                    "must_not_know": [
                        "That Virginia State Police already flipped that driver last night and federal marshals arrive in Roanoke tomorrow morning",
                    ],
                },
            },
            "cause_and_effect": "Beat 226 (Vivienne and Beatrice filed the Section 102 Open-Prior-Art Commons and exposed Keegan) -> Because Lindholm denies 27-BS-14-M2 with prejudice and sets a strict 72-hour Beltsville check -> Maryland's trucks leave Alderbrook empty-handed while Pritchard quietly prepares his last Bramwell/London counterstroke.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcus_aldridge",
                    "obvious_cliche_reaction": "Exploding in villainous rage and confessing to the brine dump.",
                    "original_chosen_reaction": "Folding his lab slides quietly without looking at Vivienne, retreating into chilly pharmaceutical detachment to hide rising dread over Roanoke.",
                    "new_light_reframe": "Makes his upcoming Friday morning arrest land with grounded HBO realism.",
                    "voice_fingerprint_check": "Quiet, clipped scientific withdrawal ('commercial utility', 'assay parameters').",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Getting flustered and snapping emotionally at Pritchard's roof jab.",
                    "original_chosen_reaction": "Answering Pritchard's parting jab with bone-dry English understatement that reminds him open-commons accession just unlocked honest UK Heritage standing.",
                    "new_light_reframe": "Turns Pritchard's jab straight back against him while preserving the real £420,000 stakes.",
                    "voice_fingerprint_check": "Brisk Kent botanical crispness with understated British bite.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "163 straight zero-compulsion turns; calm eye clocking Pritchard's overly relaxed exit.",
                    "whole_life_pressure": "Getting split cuttings sealed cleanly for Beltsville before driving west to Galloway's office tonight.",
                    "sensory_perceptions": {
                        "sight": "Simon Pritchard buttoning his Savile Row coat cleanly despite losing his transfer motion.",
                        "hearing": "Lindholm's gavel cracking decisive across oak.",
                        "touch_and_kinesthetics": "Henrik's calm elbow resting steady beside his sleeve.",
                        "smell": "Floor polish and cold corridor air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Grant Whitaker staying cool in the Blue Ridge Inn right before springing his three-judge panel."],
                    "emotions": {
                        "surface_emotion": "Dry, alert stillness",
                        "hidden_underlying_emotion": "Sharp suspicion noting Pritchard did not flinch over losing Maryland's trucks",
                    },
                    "needs": ["Watch where Pritchard heads next and lock Beltsville's split sample cleanly"],
                    "intentions": "Let Lindholm's order land cleanly and follow Clara to Beltsville intake.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_patricia_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Strict interagency statutory neutrality paired with zero patience for deceptive lawyers.",
                    "whole_life_pressure": "Drafting the USPTO ethics referral memo before lunch.",
                    "sensory_perceptions": {
                        "sight": "Diane Kellerman absorbing her ethics referral notice with rigid professional stillness.",
                        "hearing": "Vivienne and Beatrice agreeing immediately to neutral USDA split sampling.",
                        "touch_and_kinesthetics": "Heavy wooden gavel solid in her palm.",
                        "smell": "Ink stamp pad.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Twenty years of patent litigators trying to game emergency continuity rules."],
                    "emotions": {
                        "surface_emotion": "Commanding administrative crispness",
                        "hidden_underlying_emotion": "Quiet satisfaction setting up a clean Sunday 5:00 PM final resolution",
                    },
                    "needs": ["Ensure neutral Beltsville verification runs spotless through Sunday"],
                    "intentions": "Issue the denial with prejudice, refer Kellerman's non-disclosure, and recess until Sunday 4:45 PM.",
                    "internal_monologue": "Maryland's trucks go home empty today. Give Beltsville seventy-two hours to verify live germination, let Richmond DOJ put whatever criminal warrant it holds onto my Sunday docket, and by five o'clock January thirty-first this file closes clean.",
                },
                {
                    "character_id": "npc_simon_pritchard",
                    "entity_type": "human",
                    "unconscious_effects": "City-of-London crisis poise shifting smoothly from Washington patent play to Westminster political leverage.",
                    "whole_life_pressure": "His 11:45 AM Friday Dulles-to-Heathrow flight leaves him exactly one morning window in Bramwell Crossing.",
                    "sensory_perceptions": {
                        "sight": "Dr. Alistair Finch watching him closely from the rear pew.",
                        "hearing": "Beatrice answering his Kent roof jab without losing half a step.",
                        "touch_and_kinesthetics": "Leather passport wallet snug inside his wool breast pocket.",
                        "smell": "Fine wool and bergamot.",
                        "taste": "Dry composure.",
                    },
                    "triggered_memories": ["His London junior partner confirming Westminster's Parliamentary Query drafts overnight."],
                    "emotions": {
                        "surface_emotion": "Urbane British irony",
                        "hidden_underlying_emotion": "Cold urgency to rattle Finch at the Blue Ridge Inn tomorrow morning before catching Heathrow",
                    },
                    "needs": ["Leave Alexandria without triggering alarms and drive down to Bramwell tonight"],
                    "intentions": "Deliver one dry needle to Beatrice and depart cleanly ahead of Marcus Aldridge.",
                    "internal_monologue": "Washington patent exclusivity is finished, fine. Yet London's Parliamentary Heritage Query lands on Alistair Finch's desk by breakfast tomorrow, and I will sit across from him in Bramwell's parlor before boarding Heathrow at noon.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought Kent backbone paired with realistic awareness of her £420,000 matching deadline.",
                    "whole_life_pressure": "Two opposing fronts: Beltsville cuttings today, and the 3-3 American council deadlock tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Simon Pritchard's manicured cuff brushing the aisle pew.",
                        "hearing": "Vivienne exhaling once beside her as Maryland's motion dies with prejudice.",
                        "touch_and_kinesthetics": "Kew Herbarium folio firm beneath her arm.",
                        "smell": "Dry leather and winter wool.",
                        "taste": "Crisp resolve.",
                    },
                    "triggered_memories": ["The UK National Heritage grant officer explaining that permanent transatlantic commons standing unlocks matching funds."],
                    "emotions": {
                        "surface_emotion": "Dry, cutting composure",
                        "hidden_underlying_emotion": "Real urgency knowing her Eighth Seat battle with Charleston starts the second they step into the hall",
                    },
                    "needs": ["Answer Pritchard cleanly and see where Margaret Fenwick's coastal straw poll stands"],
                    "intentions": "Brush Pritchard off with scholarly steel and accompany Julian and Vivienne to Beltsville intake.",
                    "internal_monologue": "Maryland's trucks are dead, thank heaven. Now comes the harder fight: convincing three stubborn American coastal houses that Kent deserves a real permanent seat rather than a polite thank-you note.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded tactical sharpness catching Margaret Fenwick's grim expression as she reads a fresh coastal text.",
                    "whole_life_pressure": "Three days to Sunday 5:00 PM federal closeout and five days to Tuesday Feb 2's Crown Bench.",
                    "sensory_perceptions": {
                        "sight": "Margaret Fenwick stepping quickly toward the marble corridor holding her buzzing phone.",
                        "hearing": "Examiner Lindholm dismissing Motion 27-BS-14-M2 with prejudice.",
                        "touch_and_kinesthetics": "Damian's steady shoulder just behind her elbow.",
                        "smell": "Warm wood and winter sleet.",
                        "taste": "Clean relief.",
                    },
                    "triggered_memories": ["Watching Graham Pinckney slam Charleston's brass seal onto oak Saturday."],
                    "emotions": {
                        "surface_emotion": "Clear-eyed steadiness",
                        "hidden_underlying_emotion": "Sharp concern spotting Fenwick's tightened posture over the 3-3 coastal tie",
                    },
                    "needs": ["Seal Beltsville's split cuttings cleanly and address the 3-3 coastal deadlock right away"],
                    "intentions": "Confirm Lindholm's Sunday 4:45 PM final docket and join Margaret Fenwick in the corridor.",
                    "internal_monologue": "Maryland's trucks just died with prejudice, and Kellerman caught an ethics inquiry. Still, look at Margaret Fenwick's face staring at her phone: the coastal deadlock just bit harder.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Lowcountry political steel hammered by anxious Charleston Battery trustees.",
                    "whole_life_pressure": "Local trustees threatening to withhold Charleston's rotating dues if an English house gains voting rights over American harbors.",
                    "sensory_perceptions": {
                        "sight": "A tense signed memo from four Battery trustees lying across his Charleston desk.",
                        "hearing": "Owen Gallagher confirming St. Michaels also stands Nay on a British voting seat.",
                        "touch_and_kinesthetics": "Silver cane head cold against his knuckles.",
                        "smell": "Salt harbor mist and cedar.",
                        "taste": "Strong black coffee.",
                    },
                    "triggered_memories": ["Tearing Bay Street's foreign padlock off Wharf Fourteen five weeks ago."],
                    "emotions": {
                        "surface_emotion": "Stubborn Charleston defiance",
                        "hidden_underlying_emotion": "Genuine political bind trying to respect Beatrice's integrity without letting his own board revolt",
                    },
                    "needs": ["Hold Charleston's local harbor sovereignty completely firewalled from English voting power"],
                    "intentions": "Message Margaret Fenwick that Charleston, Savannah, and St. Michaels hold firm at three Nays until Saturday's caucus.",
                    "internal_monologue": "Owen Gallagher nearly lost St. Michaels's seawall to Bay Street last month; of course he will not hand England a voting gavel either. Tell Margaret our three Nays stay carved in stone until Bramwell puts a real firewall on paper.",
                    "offscreen_activity": "From Charleston, Graham Pinckney locks a firm three-vote Nay bloc alongside Owen Gallagher and Savannah's nervous board and texts Rotating Chair Margaret Fenwick refusing any British seat without a harbor firewall.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. ALEXANDRIA FEDERAL HEARING ROOM - CONTINUOUS\n\n"
                "PATRICIA LINDHOLM stamps her crimson order crisp across the mahogany bench before VIVIENNE HARGRAVE, BEATRICE ASHWORTH, unshielded CLARA, JULIAN BROOKS, MARGARET FENWICK, DIANE KELLERMAN, MARCUS ALDRIDGE, and SIMON PRITCHARD while Damian and HENRIK sit motionless in row one.\n\n"
                "PATRICIA LINDHOLM\n"
                "Ruling on Motion Twenty-Seven-B-S-Fourteen-M-Two. First: Piedmont Bio-Ventures' emergency Maryland relocation request is DENIED WITH PREJUDICE. Chesapeake Cold-Chain trucks will vacate Route Six outside Alderbrook Hall within sixty minutes under Virginia State Police log. Second: Counselor Kellerman's failure to disclose Mr. Keegan's prior Dominion Clearinghouse executive role is referred to the USPTO Office of Enrollment and Discipline. "
                + sc("N", "rule_or_effect", "trg_federal_alderbrook_biosecurity_preemption", 50, {"intensity_level": "maryland_transfer_denied_with_prejudice_72h_beltsville_viability_hold_to_jan_31"}, "Examiner Patricia Lindholm denies Motion 27-BS-14-M2 with prejudice, expels Maryland's trucks, and sets a 72-hour Beltsville viability check through Jan 31", trigger_id="trg_federal_alderbrook_biosecurity_preemption")
                + "\n\n"
                "DIANE KELLERMAN\n"
                "Noted cleanly for the record, Examiner. Piedmont respects the court's order and withdraws all claim to private physical relocation.\n\n"
                "PATRICIA LINDHOLM\n"
                "Third: I admit Dr. Hargrave and Dr. Ashworth's irrevocable USPTO Section One-Zero-Two Transatlantic Open-Prior-Art Botanical Commons provisionally onto the federal roll. Pursuant to Rule Fourteen-C subsection four, neutral USDA Beltsville botanists have seventy-two hours to certify live frost-alkaloid germination viability on split cuttings taken today under Mr. Raymond Cho's seal. Alderbrook's beds stay untouched on Dr. Hargrave's own stone, and final federal closeout convenes Sunday, January thirty-first at four-forty-five PM sharp. Adjourned!\n\n"
                "MARCUS ALDRIDGE snaps his silent laptop shut without meeting Vivienne's eye and exits quickly. In the center aisle, SIMON PRITCHARD pauses half a beat beside BEATRICE ASHWORTH.\n\n"
                "SIMON PRITCHARD\n"
                "Admirably theatrical morning, Beatrice. Still, seventy-two hours of federal laboratory plumbing keeps Virginia sealed through Sunday, and April rain still sits nine weeks off your Kent rafters. Do give Dr. Finch my regards; I am sure Westminster will read Tuesday's docket with lively curiosity. "
                + sc("M", "person_or_agent", "npc_simon_pritchard", 25, {"emotional": "urbane_amused_detachment -> cold_westminster_pivot", "knowledge_gained": "section_102_commons_killed_corporate_patent_exclusivity"}, "Simon Pritchard pivots smoothly from his crushed Maryland transfer strike toward his London partners' Whitehall parliamentary pressure")
                + "\n\n"
                "BEATRICE ASHWORTH\n"
                "My Kent rafters will survive seventy-two hours of honest botany far better than your London investors will survive an open federal accession number, Mr. Pritchard. Mind the ice on the steps.\n\n"
                "CLARA watches Pritchard glide out, glancing straight toward MARGARET FENWICK's taut face beside the tall corridor doors.\n\n"
                "CLARA\n"
                "Maryland's trucks are dead, Vivienne, and Beltsville gets clean live cuttings this afternoon. Though judging by Senator Fenwick's face out by that door, Charleston just answered our straw poll."
            )
        },
        "player_handoff": {
            "active_dilemma": "Examiner Lindholm crushed Kellerman's Maryland transfer motion with prejudice and locked a 72-hour Beltsville check through Sunday 5:00 PM, yet Simon Pritchard left weirdly unruffled and Margaret Fenwick just received a hard answer from Charleston's bloc.",
            "prompt": "Step into the sunlit Alexandria Federal Annex corridor at 2:40 PM after Julian Brooks, Vivienne, and Beatrice seal Beltsville's split cuttings under Raymond Cho's witness to confront Margaret Fenwick's hardened 3-3 coastal deadlock.",
        },
    }

    # =========================================================================
    # BEAT 228: Beltsville Glass and Kent Rain (Thursday, Jan 28, 2027 | 2:40 PM)
    # =========================================================================
    move_228 = (
        "Four hours and twenty minutes later at two-forty Thursday afternoon inside the glass-lit "
        "marble corridor of Alexandria's federal annex, right after Julian Brooks, Vivienne "
        "Hargrave, and Beatrice Ashworth finish sealing neutral USDA Beltsville split cuttings "
        "under Raymond Cho's state counter-witness, I lean quietly against the limestone pilaster "
        "beside Henrik with open hands and zero compulsion across one hundred and sixty-four "
        "consecutive beats. Listening calmly as Rotating Chair Margaret Fenwick hangs up on "
        "Charleston and St. Michaels beside unshielded Clara and Dr. Alistair Finch, I ask "
        "Fenwick mildly which three coastal houses just locked their doors against Kent's "
        "Eighth Seat."
    )
    beat_228 = {
        "turn_metadata": {
            "beat_id": 228,
            "scene_title": "Beltsville Glass and Kent Rain",
            "location_id": "loc_alexandria_courthouse_corridor",
            "in_world_timestamp": "2027-01-28T14:40:00Z",
            "in_world_day_label": "Thursday, Jan 28, 2027 | 2:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 20 minutes",
            "calendar_check": "Advances monotonically +4h20m from 2027-01-28T10:20:00Z (Beat 227) to 2027-01-28T14:40:00Z; grounded inside Alexandria Federal Annex Corridor after Beltsville intake.",
            "why_cut_here": "Shifts cleanly from the crushed Maryland transfer strike into the thorny 3-3 transatlantic governance deadlock, exposing Owen Gallagher's understandable post-Nassau fear AND Beatrice's real £420,000 UK Heritage matching constraint.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Margaret Fenwick wants Beatrice Ashworth to accept an honorary non-voting botanical chair to break the 3-3 American deadlock; Beatrice wants real permanent treaty parity so UK National Heritage approves her £420,000 Kent roof matching grant cleanly.",
                    "what_if_they_fail": "The Rotating Council fractures 3-3 (or 4-3 with Charleston walking out) on February 2, triggering Kew's Clause Nine reversion and Whitehall suspension.",
                    "why_now": "Only five days remain until Tuesday, February 2's Crown Compliance Bench, and Charleston plus St. Michaels just locked in three firm Nays.",
                },
                "value_charge_flip": "transatlantic_unity: hopeful -> deadlocked_hard",
                "active_opposition_and_clock": "Feb 2 Crown Compliance Bench (4 days 19 hours left); April 1 UK National Heritage £420,000 Kent roof matching deadline; Jan 31 Beltsville check.",
                "someone_behaves_badly": "Vivienne snaps impatiently that American coastal harbors are not Kent's heritage fundraising committee, then catches herself sharply remembering Beatrice turned down £1.2M dirty money for that exact roof.",
            },
            "core_problem": "Honoring both American local harbor sovereignty (after Nassau's Bay Street trauma) and Kent's earned equal parity (tied to Beatrice's real £420,000 conservatory roof) without patronizing either side.",
            "pressure_and_dilemma": "If Clara casts Bramwell's seventh voice purely for Kent on a 4-3 split, Charleston and Savannah threaten a coastal walkout; if she votes Nay, Beatrice cannot unlock UK Heritage matching grants cleanly and Clause Nine stays armed.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_START),
            "who_knows_what": {
                "npc_margaret_fenwick": {
                    "knows": [
                        "The six other coastal seats are deadlocked 3-3: Annapolis, Baltimore, and Cape May vote Aye; Charleston (Pinckney), Savannah (Brennan's cautious trustees), and St. Michaels (Owen Gallagher) vote Nay",
                        "Owen Gallagher is not acting out of spite; he is genuinely scarred from nearly losing St. Michaels's seawall to foreign Bay Street control one month ago",
                    ],
                    "falsely_believes": [
                        "That offering Beatrice a prestigious non-voting advisory seat might satisfy Kew Gardens and appease Charleston",
                    ],
                    "hides": [
                        "Real frustration realizing her first major rotating-chair crisis pits two honest wounds against each other",
                    ],
                    "must_not_know": [
                        "That Simon Pritchard is driving straight down to Bramwell Crossing tonight ahead of his Friday morning Heathrow flight",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Beltsville USDA logged her 1864 Kew Sheet digital plate and Vivienne's split cuttings cleanly under neutral custody",
                        "UK National Heritage's £420,000 matching grant panel requires verified permanent institutional co-governance, rejecting honorary non-voting guest seats as tokenism",
                    ],
                    "falsely_believes": [
                        "That Graham Pinckney is simply repeating colonial slogans rather than fighting an actual trustee revolt at home",
                    ],
                    "hides": [
                        "Quiet vulnerability admitting aloud how close April 1 sits for her storm-damaged 1840s Kent glasshouse",
                    ],
                    "must_not_know": [
                        "That Thames & Solent's London partners are lobbying Whitehall's Parliamentary Heritage Committee against Dr. Finch right now",
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Her split live cuttings are sealed safely inside neutral USDA Beltsville custody under Julian Brooks and Raymond Cho",
                        "Her brief snap at Beatrice stung because she knows how terrifying losing an 1840s conservatory roof actually feels",
                    ],
                    "falsely_believes": [
                        "That once Friday's DOJ warrants hit Aldridge and Pritchard, the worst pressure fades",
                    ],
                    "hides": [
                        "Fierce respect for Beatrice's refusal to accept charity or token status",
                    ],
                    "must_not_know": [
                        "That Clara is already sketching a Dual-Chamber structure separating American harbor deeds from Transatlantic Botanical parity",
                    ],
                },
                "npc_alistair_finch": {
                    "knows": [
                        "He cannot tip the council ballot either way under Whitehall neutrality",
                        "Simon Pritchard's parting reference to 'Westminster' sounded far too specific to be empty bluster",
                    ],
                    "falsely_believes": [
                        "That Whitehall will give him clean diplomatic latitude through Tuesday's bench",
                    ],
                    "hides": [
                        "Sharp alertness checking his encrypted London inbox every fifteen minutes",
                    ],
                    "must_not_know": [
                        "That Thames & Solent's City-of-London solicitor already filed a formal Parliamentary Heritage Query against his mandate",
                    ],
                },
            },
            "cause_and_effect": "Beat 227 (Lindholm crushed Maryland's transfer motion and set a 72-hour Beltsville check) -> Because Beltsville cuttings seal cleanly while Fenwick reveals the hardened 3-3 American split -> Both Vivienne and Beatrice confront the true human stakes behind Owen Gallagher's fear and Kent's £420,000 roof shortfall ahead of Saturday's caucus.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Immediately promising to rally everyone warmly behind Beatrice's seat.",
                    "original_chosen_reaction": "Snapping bluntly that American harbors aren't Kent's roof-grant committee, catching her own harshness one beat later, and admitting she owes Beatrice better than that.",
                    "new_light_reframe": "Creates real, messy human friction followed by earned self-correction without sappy apologies.",
                    "voice_fingerprint_check": "Tart, unvarnished Tidewater candor grounded in stone and glass.",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "obvious_cliche_reaction": "Calling Pinckney and Gallagher stubborn fools.",
                    "original_chosen_reaction": "Defending Owen Gallagher's genuine Bay Street trauma honestly while refusing to bully Charleston into a fake vote.",
                    "new_light_reframe": "Elevates Fenwick as a principled rotating chair who actually respects decentralized governance.",
                    "voice_fingerprint_check": "Seasoned Maryland legislative pragmatism ('counting noses', 'binding charter floor').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "164 consecutive zero-compulsion turns; strategic mind spotting the exact institutional seam between harbor sovereignty and botanical parity.",
                    "whole_life_pressure": "Getting back west to Bramwell by eight PM for Martin Galloway's DOJ warrant update.",
                    "sensory_perceptions": {
                        "sight": "Pale winter sun striking tall marble columns beside Beatrice's leather Kew case.",
                        "hearing": "Vivienne checking her own sharp snap mid-breath.",
                        "touch_and_kinesthetics": "Cold marble cool through his wool shoulder.",
                        "smell": "Floor polish and damp wool.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Listening to Owen Gallagher in Nassau confess how Bay Street nearly foreclosed his seawall."],
                    "emotions": {
                        "surface_emotion": "Quiet analytical focus",
                        "hidden_underlying_emotion": "Warm respect seeing Clara treat both Owen Gallagher's wound and Beatrice's roof gap seriously",
                    },
                    "needs": ["Keep everyone talking honestly rather than splitting into camps before Saturday's caucus"],
                    "intentions": "Listen cleanly, let the real friction air out, and drive everyone west to Galloway's office tonight.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Former senator's vote-counting realism refusing to paper over a genuine 3-3 split.",
                    "whole_life_pressure": "Flying Eleanor Marsh and Graham Pinckney into Bramwell by Saturday morning.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Ashworth stiffening at the words 'honorary botanical chair.'",
                        "hearing": "Distant courtroom doors closing down the marble hall.",
                        "touch_and_kinesthetics": "Warm cell phone buzzing with Eleanor Marsh's follow-up text.",
                        "smell": "Coffee steam and wet coats.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Earning the rotating gavel in Nassau by swearing no house gets steamrolled again."],
                    "emotions": {
                        "surface_emotion": "Blunt senatorial pragmatism",
                        "hidden_underlying_emotion": "Genuine worry that a 4-3 forced vote breaks the council permanently",
                    },
                    "needs": ["Find a charter structure both Charleston and Kent can sign without losing face"],
                    "intentions": "Lay out the exact 3-3 vote roster and summon an in-person Saturday morning caucus in Bramwell.",
                    "internal_monologue": "Annapolis, Baltimore, and Cape May sit Aye; Charleston, Savannah, and St. Michaels sit Nay. Owen Gallagher is not playing petty politics; Bay Street terrified him. If Clara forces a four-to-three tiebreak, Charleston walks.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental Kent survival instinct refusing patronizing 'honorary' titles that fail UK Heritage review.",
                    "whole_life_pressure": "£420,000 matching roof deadline on April 1 staring straight at her.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's jaw tightening then easing as she recalls Kent's roof.",
                        "hearing": "Fenwick naming St. Michaels's Bay Street wound.",
                        "touch_and_kinesthetics": "Silver specimen tin steady inside her coat pocket.",
                        "smell": "Cold rain and cedar case.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Standing beneath dripping 1840s iron trusses in Kent with tarpaulins taped over her herbarium shelves."],
                    "emotions": {
                        "surface_emotion": "Crisp, flinty candor",
                        "hidden_underlying_emotion": "Real sting at Vivienne's snap, eased slightly when Vivienne owns it immediately",
                    },
                    "needs": ["Make clear why honorary status fails UK Heritage scrutiny and why Kent never wanted American wharves"],
                    "intentions": "Reject non-voting tokenism flatly while affirming zero interest in American harbor deeds.",
                    "internal_monologue": "Honorary guest chair? UK National Heritage's matching committee laughs ceremonial letters straight into the bin. Yet listen to what Senator Fenwick just said about St. Michaels: they are terrified I want a vote over their docks. I do not want their docks.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Exhausted post-hearing nerves tripping into bluntness before Tidewater fairness pulls her straight.",
                    "whole_life_pressure": "Four self-funded stone courses waiting back in Goochland while USDA seals stay on until Sunday.",
                    "sensory_perceptions": {
                        "sight": "Beatrice standing iron-straight beside her leather Kew case.",
                        "hearing": "Her own clipped voice echoing slightly too loud against marble.",
                        "touch_and_kinesthetics": "Cold notebook leather clutched under her arm.",
                        "smell": "Damp wool and corridor stone.",
                        "taste": "Dry mouth from three hours of court.",
                    },
                    "triggered_memories": ["Looking up through blackened rafters at Alderbrook knowing nobody was coming to pay her mortgage."],
                    "emotions": {
                        "surface_emotion": "Bristling impatience turning to crisp honesty",
                        "hidden_underlying_emotion": "Genuine shame for snapping at the one woman who refused £1.2M to stand beside her today",
                    },
                    "needs": ["Retract her unfair snap cleanly without getting sentimental and help Clara solve the structure"],
                    "intentions": "Own her bluntness plainly and point out that Kent never asked to vote on American harbors.",
                    "internal_monologue": "That was cheap, Vivienne. She drove through sleet at five AM, stood beside you at that lectern, and turned down one point two million pounds while her own Victorian roof leaks. Own the slip and look at the actual charter problem.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded archival architecture instinct spotting how separating two chambers resolves both wounds cleanly.",
                    "whole_life_pressure": "Bramwell Crossing holds the deciding seventh voice and cannot waste it on a brittle 4-3 split.",
                    "sensory_perceptions": {
                        "sight": "Dr. Alistair Finch watching the exchange with quiet, measured focus.",
                        "hearing": "Beatrice stating flatly she wants zero vote over American wharves.",
                        "touch_and_kinesthetics": "Warm pen clicking lightly against her palm.",
                        "smell": "Cold air drifting from the annex vestibule.",
                        "taste": "Clean focus.",
                    },
                    "triggered_memories": ["Drafting Bramwell's municipal waterworks firewall so no coastal crisis could ever touch town land."],
                    "emotions": {
                        "surface_emotion": "Calm archival clarity",
                        "hidden_underlying_emotion": "First spark of a Dual-Chamber solution forming behind her eyes",
                    },
                    "needs": ["Keep Saturday's caucus open to a real constitutional bridge rather than a binary yes/no vote"],
                    "intentions": "Confirm Bramwell refuses a forced 4-3 split and promise both Fenwick and Beatrice a clean structural draft by Saturday.",
                    "internal_monologue": "Owen Gallagher does not hate Kent; he hates foreign votes over Maryland seawalls. Beatrice does not want Maryland seawalls; she wants real equal treaty standing over the Botanical Commons. Nobody has tried splitting the gavel cleanly yet.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical conservation-chemist pride verifying every Beltsville cold-chain tag.",
                    "whole_life_pressure": "Ensuring zero shipping delay between Alexandria and USDA Beltsville's cryo-botany wing.",
                    "sensory_perceptions": {
                        "sight": "Six numbered glass vials of Alderbrook split cuttings sealed beside Raymond Cho's stamp.",
                        "hearing": "Neutral USDA courier vans locking refrigerated doors.",
                        "touch_and_kinesthetics": "Nitrile gloves snapping clean off his wrists.",
                        "smell": "Ethanol wipe and cold winter air.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Running Thanksgiving's blind XRF assay until 3:15 AM."],
                    "emotions": {
                        "surface_emotion": "Quiet professional assurance",
                        "hidden_underlying_emotion": "Confidence that Vivienne's frost proteins will pass Beltsville with flying colors",
                    },
                    "needs": ["Deliver Beltsville's official intake timestamp straight to Clara and Vivienne tonight"],
                    "intentions": "Sign Cho's chain-of-custody counter-receipt and drive west to Bramwell ahead of Saturday's caucus.",
                    "internal_monologue": "Every split cutting is alive, tagged under Raymond Cho's state wax, and riding straight into Beltsville's neutral lab. Sunday at four-forty-five, pure chemistry finishes Diane Kellerman's delay.",
                    "offscreen_activity": "At the Beltsville USDA courier dock, Julian Brooks and Raymond Cho finish sealing Vivienne's split winter vervain cuttings into neutral federal custody for the 72-hour viability clock.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. ALEXANDRIA FEDERAL ANNEX CORRIDOR - AFTERNOON\n\n"
                "Pale sun cuts across marble columns. MARGARET FENWICK slips her phone into her wool coat opposite unshielded CLARA, VIVIENNE HARGRAVE, BEATRICE ASHWORTH, DR. ALISTAIR FINCH, HENRIK, and Damian.\n\n"
                "MARGARET FENWICK\n"
                "Three to three, hard concrete, Damian. Annapolis, Baltimore, and Cape May vote Aye on admitting Ashworth Herbarium of Kent. Charleston, Savannah's nervous board, and St. Michaels's Owen Gallagher sit locked at Nay. Before anyone caricatures Owen, remember Hugh Albury nearly foreclosed St. Michaels's seawall from offshore thirty days ago. He is not voting out of spite; he refuses to hand any foreign trustee voting power over Maryland docks.\n\n"
                "MARGARET FENWICK\n"
                "Dr. Ashworth, accept an honorary, permanent non-voting Botanical Chair until next year's review. That keeps American harbors calm and lets us beat February second cleanly.\n\n"
                "BEATRICE ASHWORTH\n"
                "No, Senator. Honorary non-voting chairs are polite mantelpiece trophies. UK National Heritage's April first matching panel reviewing my four-hundred-twenty-thousand-pound Kent roof shortfall requires verified, equal treaty governance on the Open-Prior-Art Commons, not a guest pass. "
                + sc("M", "person_or_agent", "npc_beatrice_ashworth", 25, {"emotional": "crisp_english_rigor -> flinty_unyielding_candor", "knowledge_gained": "st_michaels_owen_gallagher_joined_charleston_nay_bloc_out_of_post_nassau_fear"}, "Beatrice Ashworth rejects an honorary non-voting seat because UK National Heritage requires real treaty parity to unlock Kent's £420,000 roof match")
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Seven American coastal harbors are not Kent's heritage fundraising committee, Beatrice! Wait. Stop. Strike that. That was cheap and unfair after you drove through five-AM sleet and turned down one point two million pounds to stand beside me at that lectern. My apologies.\n\n"
                "BEATRICE ASHWORTH\n"
                "Accepted cleanly, Vivienne; exhaustion makes sharp tongues on both sides of the water. Hear me plain, Senator Fenwick: I have zero desire to vote on Charleston's wharves or St. Michaels's seawall. I want equal voting parity over our shared Botanical Commons.\n\n"
                "ALISTAIR FINCH\n"
                "Note one grave warning from Whitehall neutrality, Senator: forcing a four-to-three tiebreak with Charleston walking out will NOT satisfy February second's Compliance Bench. And Mr. Pritchard's parting mention of Westminster sounded far too calm for a man who just lost in court.\n\n"
                "CLARA\n"
                "Bramwell Crossing will NOT break a three-to-three tie by shoving Charleston out the door, Margaret. Call every house into my Reading Room Saturday morning at ten-thirty; give me thirty-six hours to draft a charter firewall neither Owen Gallagher nor Beatrice has to swallow blind. Right now, Martin Galloway texted from Bramwell: Richmond DOJ just signed tomorrow morning's felony warrants."
            )
        },
        "player_handoff": {
            "active_dilemma": "While Beltsville's neutral cuttings are locked in, the American council stands deadlocked 3-3 (with Owen Gallagher genuinely fearing foreign votes over St. Michaels's docks and Beatrice needing real parity for UK National Heritage's £420,000 roof match), and Martin Galloway just signaled Richmond DOJ signed Friday's felony warrants.",
            "prompt": "Drive back west to Investigator Martin Galloway's quiet Blue Ridge field office at 8:15 PM Thursday night beside unshielded Clara, Henrik, Vivienne, Sheriff Cole Harlan, and Isabel Morales to review Friday morning's DOJ felony arrest warrants.",
        },
    }

    return [
        (move_225, beat_225),
        (move_226, beat_226),
        (move_227, beat_227),
        (move_228, beat_228),
    ]


def _build_chunk_17_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 229-232 (Roanoke Freight and Richmond Seals, Breakfast Before Heathrow, Counselor Kellerman's Exit, The Parliamentary Cable)."""

    # =========================================================================
    # BEAT 229: Roanoke Freight and Richmond Seals (Thursday, Jan 28, 2027 | 8:15 PM)
    # =========================================================================
    move_229 = (
        "Five hours and thirty-five minutes later at eight-fifteen crisp Thursday night back west "
        "inside Investigator Martin Galloway's rural Blue Ridge field office where his bled "
        "fourteen-dollar radiator hums quiet beneath falling snow, I lean calmly by the frosted "
        "doorjamb beside Henrik with empty hands and zero compulsion across one hundred and "
        "sixty-five consecutive beats. Listening closely beside unshielded Clara, Vivienne "
        "Hargrave, Sheriff Cole Harlan, and Isabel Morales as Assistant U.S. Attorney Kenneth "
        "Delgado confirms tomorrow morning's federal felony arrest warrants over speakerphone, "
        "I ask Galloway dryly whether Simon Pritchard actually plans on sitting still until "
        "eight-thirty tomorrow morning."
    )
    beat_229 = {
        "turn_metadata": {
            "beat_id": 229,
            "scene_title": "Roanoke Freight and Richmond Seals",
            "location_id": "loc_galloway_field_office",
            "in_world_timestamp": "2027-01-28T20:15:00Z",
            "in_world_day_label": "Thursday, Jan 28, 2027 | 8:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 35 minutes",
            "calendar_check": "Advances monotonically +5h35m from 2027-01-28T14:40:00Z (Beat 228) to 2027-01-28T20:15:00Z; grounded back inside Galloway's Blue Ridge field office.",
            "why_cut_here": "Locks in Friday morning's twin federal DOJ felony arrest warrants for Marcus Aldridge and Simon Pritchard while revealing Pritchard just checked back into Bramwell's Blue Ridge Inn ahead of an 11:45 AM Heathrow flight AND London partners filed a Westminster query.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Galloway, Harlan, and AUSA Kenneth Delgado want clean, airtight simultaneous Friday 8:30 AM arrests before Pritchard clears Dulles customs for Heathrow; Isabel wants verified London corporate sourcing before touching her print plate.",
                    "what_if_they_fail": "Simon Pritchard boards his 11:45 AM British Airways flight and directs Thames & Solent's Westminster parliamentary assault from London beyond U.S. marshals.",
                    "why_now": "Pritchard just checked back into the Blue Ridge Inn for one final 8:30 AM breakfast ambush against Finch and Beatrice before driving straight to Dulles.",
                },
                "value_charge_flip": "criminal_accountability: pending -> locked_for_dawn",
                "active_opposition_and_clock": "Friday 8:30 AM DOJ warrants vs. Pritchard's 11:45 AM Dulles Heathrow departure; 72-hour Beltsville viability hold; 5 days to Feb 2 Crown Bench.",
                "someone_behaves_badly": "Isabel refuses to hand AUSA Delgado her London parliamentary stringer's unverified notes on speakerphone, reminding Richmond DOJ bluntly that a five-paper bureau is not a federal tip line.",
            },
            "core_problem": "Executing Friday's twin federal felony arrests cleanly without tipping Pritchard off or letting Westminster's sudden political interference blindside Dr. Alistair Finch.",
            "pressure_and_dilemma": "Even putting cuffs on Simon Pritchard and Marcus Aldridge tomorrow morning will not dissolve the Parliamentary Heritage Query Thames & Solent's London partners are already filing at Westminster.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_START),
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Richmond U.S. Magistrate signed federal felony arrest warrants for Dr. Marcus Aldridge (Roanoke lab) and Simon Pritchard (Thames & Solent brine wire + false agency omission) effective Friday 8:30 AM",
                        "Sheriff Cole Harlan logged Simon Pritchard's silver rental sedan checking back into Bramwell's Blue Ridge Inn thirty minutes ago ahead of an 11:45 AM Dulles Heathrow booking",
                    ],
                    "falsely_believes": [
                        "That arresting both principals tomorrow morning will instantly collapse every London corporate obstacle ahead of February 2",
                    ],
                    "hides": [
                        "Quiet pride that his exiled rural office and $14 radiator valve just put a third syndicate onto federal felony dockets",
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik",
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Her London financial stringer confirmed Thames & Solent's remaining senior partners retained a City-of-London parliamentary solicitor to lodge an emergency Westminster Heritage Query attacking Dr. Alistair Finch's impartiality",
                        "She refuses to turn over unverified journalist notes to AUSA Kenneth Delgado before print verification",
                    ],
                    "falsely_believes": [
                        "That Diane Kellerman will keep fighting blindly in Alexandria rather than cutting her losses tomorrow",
                    ],
                    "hides": [
                        "Sharp professional adrenaline realizing Season 4's story just crossed back into Westminster",
                    ],
                    "must_not_know": [
                        "Vampire biology or hereditary vervain lore",
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "Simon Pritchard's rental sedan parked neatly behind the Blue Ridge Inn at 7:45 PM with two leather flight bags visible on the back seat",
                        "Federal Deputy Marshals arrive at Bramwell County line at 8:15 AM sharp tomorrow to execute Pritchard's warrant cleanly on Main Street",
                    ],
                    "falsely_believes": [
                        "This is strictly a clean multi-state environmental and corporate fraud takedown",
                    ],
                    "hides": [
                        "Dry satisfaction coordinating federal marshals on his spotless Channel One log",
                    ],
                    "must_not_know": [
                        "Vampire biology or hereditary vervain lore",
                    ],
                },
            },
            "cause_and_effect": "Beat 228 (Fenwick revealed the hardened 3-3 coastal tie after Beltsville intake) -> Because AUSA Kenneth Delgado signs Friday 8:30 AM felony warrants right as Sheriff Harlan logs Pritchard back at the Blue Ridge Inn and Isabel flags Thames & Solent's London Parliamentary Query -> Tomorrow morning's Inn parlor becomes a double collision between federal cuffs and Westminster politics.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Happily emailing all her confidential London notes straight to the federal prosecutor.",
                    "original_chosen_reaction": "Cutting AUSA Delgado off cleanly on speakerphone to protect her London stringer while still giving the room the verified corporate outline.",
                    "new_light_reframe": "Reinforces Isabel's fiercely unbought five-paper journalistic ethic against even friendly federal prosecutors.",
                    "voice_fingerprint_check": "Brisk newsroom edge ('shield statute', 'five mastheads', 'public filing').",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Boasting grandly about defeating every villain in Virginia.",
                    "original_chosen_reaction": "Tapping his quiet $14 radiator valve dryly and keeping every operational detail strictly on black-letter warrant timing.",
                    "new_light_reframe": "Grounds the victory in Galloway's unsentimental rural-exile craft.",
                    "voice_fingerprint_check": "Gruff former-prosecutor brevity grounded in exhibits and statutes.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "165 consecutive zero-compulsion turns; keen eye connecting Pritchard's calm exit in Alexandria directly to his surprise Blue Ridge Inn check-in.",
                    "whole_life_pressure": "Keeping Clara rested ahead of an 8:30 AM breakfast showdown and Saturday's high-stakes coastal caucus.",
                    "sensory_perceptions": {
                        "sight": "Snow swirling past Galloway's frosted office glass beside his silent cast-iron radiator.",
                        "hearing": "AUSA Kenneth Delgado's crisp Richmond voice echoing off scarred steel filing cabinets.",
                        "touch_and_kinesthetics": "Cold painted doorjamb steady beneath his shoulder.",
                        "smell": "Stale diner coffee, damp wool, and warm iron.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing in this same cramped room when Richmond sealed Grant Whitaker's warrant until Monday."],
                    "emotions": {
                        "surface_emotion": "Dry, razor-clear alertness",
                        "hidden_underlying_emotion": "Grim satisfaction realizing Pritchard walked right back into Bramwell County thinking he had three hours to spare",
                    },
                    "needs": ["Keep tomorrow morning's arrest spotless under federal marshals without tipping Pritchard off tonight"],
                    "intentions": "Confirm breakfast timing with Dr. Finch and Beatrice tonight so Pritchard stays right in his chair until 8:45 AM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran prosecutor precision refusing a single sloppy step ahead of federal warrant execution.",
                    "whole_life_pressure": "Coordinating two simultaneous arrest teams ninety miles apart between Bramwell and Roanoke.",
                    "sensory_perceptions": {
                        "sight": "Red-stamped federal magistrate warrant copies clipped neatly beside invoice R-4418.",
                        "hearing": "His bled cast-iron radiator humming softly without a single clank.",
                        "touch_and_kinesthetics": "Brushed steel thermos warm in his palm.",
                        "smell": "Fresh toner and wet slate.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Replacing that fourteen-dollar bleed valve Tuesday night while refusing Richmond's shiny desk offer."],
                    "emotions": {
                        "surface_emotion": "Gruff, steady command",
                        "hidden_underlying_emotion": "Deep quiet pride seeing honest evidence bring down a third syndicate from mountain exile",
                    },
                    "needs": ["Execute both warrants cleanly at 8:30-8:45 AM before Pritchard leaves for Dulles"],
                    "intentions": "Lock the breakfast arrest plan cleanly with Harlan and Delgado without crossing Isabel's press boundary.",
                    "internal_monologue": "Roanoke invoice R-4418, Russell Dalton's five-thousand-dollar porch affidavit, and a flipped freight driver. Eight-forty-five sharp tomorrow morning, Simon Pritchard trades his Heathrow boarding pass for federal steel.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce five-paper independence rejecting federal prosecutor fishing expeditions automatically.",
                    "whole_life_pressure": "Verifying her London stringer's Westminster Parliamentary Query docket number before Friday's afternoon extra.",
                    "sensory_perceptions": {
                        "sight": "Her grease pencil circling Thames & Solent's senior London partners on a printed corporate tree.",
                        "hearing": "AUSA Delgado asking smoothly for her confidential London source notes.",
                        "touch_and_kinesthetics": "Warm spiral notebook gripped firmly against her hip.",
                        "smell": "Newsprint ink and snow-damp coat.",
                        "taste": "Cold diner coffee.",
                    },
                    "triggered_memories": ["Standing on Main Street telling Hannah Greer nobody buys her ink twice."],
                    "emotions": {
                        "surface_emotion": "Flinty press defiance",
                        "hidden_underlying_emotion": "Sharp concern realizing Thames & Solent's London partners are aiming straight at Dr. Alistair Finch",
                    },
                    "needs": ["Protect her London source strictly while putting Westminster's shadow on Clara's radar tonight"],
                    "intentions": "Shut down Delgado's source request cleanly and warn Clara why Pritchard returned to Bramwell.",
                    "internal_monologue": "Nice try, Assistant U.S. Attorney; my five-paper bureau does not hand unpublished stringer notebooks to Richmond any more than I hand them to Annapolis. Still, Clara needs to know Pritchard did not drive back down here for mountain scones.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Permanent county sheriff poise keeping Bramwell's streets calm and spotless on Channel One.",
                    "whole_life_pressure": "Managing icy Route Twenty-Nine curves while escorting Deputy U.S. Marshals in before dawn.",
                    "sensory_perceptions": {
                        "sight": "His logged patrol photo of Pritchard's silver rental sedan outside the Blue Ridge Inn.",
                        "hearing": "Delgado confirming synchronized Roanoke and Bramwell warrant clocks.",
                        "touch_and_kinesthetics": "Brass badge cool under his heavy winter jacket.",
                        "smell": "Wet wool and radiator heat.",
                        "taste": "Hot cider.",
                    },
                    "triggered_memories": ["Swearing his permanent oath cleanly beside Magistrate Fletcher."],
                    "emotions": {
                        "surface_emotion": "Calm Blue Ridge steadiness",
                        "hidden_underlying_emotion": "Quiet satisfaction locking down Main Street smoothly without panic",
                    },
                    "needs": ["Hold silent perimeter near the Blue Ridge Inn until Deputy U.S. Marshals arrive at 8:30 AM"],
                    "intentions": "Confirm his morning Channel One escort plan and keep Russell Dalton's lane peaceful.",
                    "internal_monologue": "Two leather flight bags in the back seat, Heathrow flight at eleven-forty-five, and he thinks he can stroll out of my county at nine-thirty. Deputy Marshals hit Main Street at eight-fifteen sharp.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded clarity linking Pritchard's return directly to Beatrice and Dr. Finch.",
                    "whole_life_pressure": "Balancing tomorrow morning's arrest with drafting Saturday's Dual-Chamber charter bridge.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's steady nod beside Henrik as Delgado reads the felony counts aloud.",
                        "hearing": "Isabel warning about Thames & Solent's London parliamentary solicitor.",
                        "touch_and_kinesthetics": "Warm coat collar pulled against January draft.",
                        "smell": "Coffee and damp cedar.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Pritchard's dry parting mention of Westminster in Alexandria's aisle six hours ago."],
                    "emotions": {
                        "surface_emotion": "Razor-sharp composure",
                        "hidden_underlying_emotion": "Urgent focus realizing arresting Pritchard is only half of stopping his London partners",
                    },
                    "needs": ["Warn Dr. Alistair Finch and Beatrice discreetly so they keep Pritchard seated at 8:30 AM without spooking him"],
                    "intentions": "Alert Finch quietly tonight and stand witness in the Inn parlor at 8:45 AM with empty hands.",
                    "internal_monologue": "That is why Pritchard smiled in Alexandria's aisle. He booked an eight-thirty breakfast with Alistair Finch to wave a London parliamentary complaint before flying home at eleven-forty-five. He has no idea federal marshals walk in fifteen minutes after his tea arrives.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simon_pritchard",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded City-of-London confidence convinced U.S. white-collar labs move too slowly to catch a Friday morning Heathrow departure.",
                    "whole_life_pressure": "Confirming his London partners' 8:00 AM GMT Westminster Heritage Query filing receipt before breakfast.",
                    "sensory_perceptions": {
                        "sight": "Encrypted London solicitor draft glowing crisp on his Blue Ridge Inn room desk.",
                        "hearing": "Winter wind brushing outside shutters.",
                        "touch_and_kinesthetics": "Crisp white dress shirt buttoned neatly for early travel.",
                        "smell": "Wood polish and mild Scotch.",
                        "taste": "Single malt.",
                    },
                    "triggered_memories": ["Seeing Beatrice slide his £1.2M grant back across this exact Inn's white linen."],
                    "emotions": {
                        "surface_emotion": "Cool aristocratic calculation",
                        "hidden_underlying_emotion": "Vindictive resolve to destabilize Finch's February 2 compliance bench before flying home",
                    },
                    "needs": ["Serve Westminster's Parliamentary Query notice cleanly over breakfast at 8:30 AM and reach Dulles by 10:45 AM"],
                    "intentions": "Meet Dr. Alistair Finch and Beatrice Ashworth in the Inn parlor at 8:30 AM sharp, then drive straight up I-66 to Heathrow.",
                    "internal_monologue": "Let Examiner Lindholm play with Beltsville cuttings through Sunday. By eight-thirty tomorrow I put Westminster's Parliamentary Query straight under Alistair Finch's teacup, watch February second freeze solid, and drink champagne over the Atlantic by noon.",
                    "offscreen_activity": "Upstairs at the Blue Ridge Inn, Simon Pritchard prints his London partners' overnight Westminster Parliamentary Heritage Query ahead of his 8:30 AM breakfast with Finch and Beatrice and his 11:45 AM Heathrow flight.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. GALLOWAY'S BLUE RIDGE FIELD OFFICE - NIGHT\n\n"
                "Galloway's bled fourteen-dollar cast-iron radiator hums silent beside steel cabinets. INVESTIGATOR GALLOWAY sets red-stamped federal copies beside Roanoke invoice R-4418 before unshielded CLARA, VIVIENNE HARGRAVE, SHERIFF COLE HARLAN, ISABEL, HENRIK, and Damian as AUSA KENNETH DELGADO speaks crisp over speakerphone.\n\n"
                "AUSA KENNETH DELGADO (V.O.)\n"
                "Federal Magistrate signed both felony arrest warrants thirty minutes ago, Martin: Dr. Marcus Aldridge for environmental watershed sabotage and witness bribery off Russell Dalton's affidavit, and Simon Pritchard for wire fraud and conspiracy tied directly to Thames and Solent's Washington escrow on invoice R-four-four-one-eight. Roanoke marshals hit Aldridge's lab at eight-thirty AM sharp tomorrow.\n\n"
                "SHERIFF COLE HARLAN\n"
                "And to answer Damian's question, Simon Pritchard is NOT sitting quietly in Alexandria. My evening cruiser logged his silver rental sedan checking right back into Bramwell's Blue Ridge Inn at seven-forty-five with two flight bags in the back seat. Airline manifest check puts him on an eleven-forty-five AM Dulles-to-Heathrow departure tomorrow. "
                + sc("W", "person_or_agent", "npc_simon_pritchard", 25, {"location": "blue_ridge_inn_guest_room", "functional_or_digital_state": "booked_1145am_dulles_to_heathrow_flight"}, "Sheriff Cole Harlan logs Simon Pritchard returning to Bramwell's Blue Ridge Inn ahead of an 11:45 AM Heathrow departure")
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Handy of him to drive straight into our lap. Deputy U.S. Marshals meet me at the county line at eight-fifteen sharp, Kenneth, so we take him cleanly before he gets within ninety miles of Dulles.\n\n"
                "AUSA KENNETH DELGADO (V.O.)\n"
                "Hold on, Miss Morales; my desk heard your London stringer pulled overnight parliamentary chatter on Thames and Solent. Email me your raw notes before midnight so my office stays ahead.\n\n"
                "ISABEL snaps her grease pencil crisp against her desk pad without blinking.\n\n"
                "ISABEL\n"
                "Not a chance, Counselor Delgado. Five independent Atlantic newspapers do not serve as unpaid evidence clerks for Richmond DOJ, and my London source stays shielded until legal clears print! What I WILL tell this room on verified corporate record is why Pritchard came back down here tonight: Thames and Solent's surviving London senior partners retained a City solicitor to lodge an emergency Parliamentary Heritage Query at Westminster attacking Dr. Alistair Finch's Virginia mandate!\n\n"
                "VIVIENNE HARGRAVE\n"
                "He plans to drop Westminster's query onto Alistair Finch's breakfast table at eight-thirty and bolt straight for Heathrow!\n\n"
                "CLARA\n"
                "Then nobody spooks him tonight, Martin. I will walk quietly down to tell Alistair and Beatrice to take his eight-thirty Earl Grey right on schedule, and at eight-forty-five sharp federal marshals walk through that parlor arch."
            )
        },
        "player_handoff": {
            "active_dilemma": "Richmond DOJ signed Friday 8:30 AM felony arrest warrants for both Dr. Marcus Aldridge and Simon Pritchard right as Pritchard returned to the Blue Ridge Inn to ambush Dr. Alistair Finch with a London Parliamentary Query ahead of his 11:45 AM Heathrow flight.",
            "prompt": "Step calmly into the Blue Ridge Inn private parlor at 8:45 AM Friday morning beside unshielded Clara, Henrik, and Vivienne with empty hands as Simon Pritchard plays his Westminster card right before Galloway, Sheriff Harlan, and Deputy U.S. Marshals walk through the arch.",
        },
    }

    # =========================================================================
    # BEAT 230: Breakfast Before Heathrow (Friday, Jan 29, 2027 | 8:45 AM)
    # =========================================================================
    move_230 = (
        "Twelve hours and thirty minutes later at eight-forty-five crisp Friday morning inside the "
        "sunlit oak parlor of Bramwell's Blue Ridge Inn, I step calmly past the tall ferns beside "
        "unshielded Clara, Henrik, and Vivienne Hargrave with empty hands and zero compulsion "
        "across one hundred and sixty-six consecutive beats just as Simon Pritchard slides his "
        "London partners' overnight Westminster Parliamentary Query beside Dr. Alistair Finch's "
        "and Beatrice Ashworth's steaming Earl Grey cups. Keeping my eyes politely clear of "
        "unshielded Pritchard without a hint of triumph as his airport town car idles beyond the "
        "frosted glass, I ask him mildly whether British Airways refunds unused first-class "
        "Heathrow tickets when Virginia State Police flip a Roanoke freight driver."
    )
    beat_230 = {
        "turn_metadata": {
            "beat_id": 230,
            "scene_title": "Breakfast Before Heathrow",
            "location_id": "loc_blue_ridge_inn_parlor",
            "in_world_timestamp": "2027-01-29T08:45:00Z",
            "in_world_day_label": "Friday, Jan 29, 2027 | 8:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 30 minutes",
            "calendar_check": "Advances monotonically +12h30m from 2027-01-28T20:15:00Z (Beat 229) to 2027-01-29T08:45:00Z; grounded inside Blue Ridge Inn private parlor.",
            "why_cut_here": "Executes Friday's simultaneous DOJ felony arrest warrants against Simon Pritchard (live in Bramwell) and Dr. Marcus Aldridge (confirmed in Roanoke on Channel One) while keeping Pritchard razor-sharp and proving his Westminster query survives his handcuffs.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simon Pritchard wants to intimidate Dr. Alistair Finch with Westminster's Parliamentary Query and leave for Heathrow before 9:00 AM; Galloway, Harlan, and Deputy U.S. Marshals want Pritchard's passport and wrists cleanly under federal felony warrant.",
                    "what_if_they_fail": "Pritchard flees across the Atlantic beyond U.S. marshals before Sunday's federal closeout.",
                    "why_now": "8:45 AM sharp: Roanoke marshals just cuffed Aldridge fifteen minutes ago, and Pritchard's Dulles car is idling outside the front stone steps.",
                },
                "value_charge_flip": "pritchard_freedom: smug_flight -> federal_custody",
                "active_opposition_and_clock": "Beltsville 72-hour verification (ends Sun Jan 31 5:00 PM); Westminster Parliamentary Heritage Query already filed at 8:00 AM GMT ahead of Feb 2 Crown Bench.",
                "someone_behaves_badly": "Even in steel cuffs, Pritchard smoothly refuses to flinch, taunting Dr. Alistair Finch that his surviving London partners already put Westminster's query onto permanent Parliamentary rolls at 8:00 AM GMT.",
            },
            "core_problem": "Arresting Simon Pritchard cleanly without assuming handcuffs erase the political and constitutional storm his London partners already launched at Whitehall.",
            "pressure_and_dilemma": "Criminal accountability lands decisively on Aldridge and Pritchard, yet Thames & Solent's surviving London directors remain unindicted across the Atlantic and have already rattled Westminster.",
            "active_triggers_and_rules_audit": _audit_triggers(
                EIGHT_START,
                {
                    "trg_bramwell_vervain_botanical_patent_syndicate": (
                        "firing",
                        "Both operational principals (Dr. Marcus Aldridge in Roanoke, Simon Pritchard in Bramwell) arrested under Richmond DOJ felony warrants; surviving Thames & Solent London partners pivot to Westminster parliamentary pressure.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_simon_pritchard": {
                    "knows": [
                        "Federal Deputy Marshals just executed his Richmond DOJ felony warrant citing Roanoke freight invoice R-4418, Russell Dalton's sworn affidavit, and a flipped freight driver naming Dr. Marcus Aldridge",
                        "His British passport is surrendered cleanly and his 11:45 AM Heathrow flight is dead",
                        "His surviving London partners ALREADY filed Thames & Solent's Parliamentary Heritage Query at Westminster at 8:00 AM GMT (three hours ago)",
                    ],
                    "falsely_believes": [
                        "That his London partners' Parliamentary Query and upcoming Charleston press leak can still break February 2's Compliance Bench and buy him leverage",
                    ],
                    "hides": [
                        "Cold, unsentimental fascination noting Damian Halvorsen broke a third syndicate across 166 turns without touching one mind",
                    ],
                    "must_not_know": [
                        "Vampire biology or hereditary vervain compulsion immunity",
                    ],
                },
                "npc_alistair_finch": {
                    "knows": [
                        "Both Marcus Aldridge and Simon Pritchard are now in federal felony custody on spotless, uncoerced evidence",
                        "Pritchard's cream London filing citing an 8:00 AM GMT Parliamentary Heritage Query at Westminster is authentic parliamentary stationery, not a bluff",
                    ],
                    "falsely_believes": [
                        "That Whitehall will dismiss the query immediately once he cables London about Pritchard's felony arrest",
                    ],
                    "hides": [
                        "Real Whitehall alarm knowing parliamentary queries take on bureaucratic life of their own even after their sponsor is arrested",
                    ],
                    "must_not_know": [
                        "That Whitehall's deputy permanent secretary is already drafting a strict unanimous-ratification cable right now",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Simon Pritchard's brine conspiracy is dead under federal indictment, confirming her refusal of his £1.2M cheque completely",
                        "Her £420,000 Kent glasshouse roof matching gap STILL depends on breaking the 3-3 American coastal deadlock by Tuesday",
                    ],
                    "falsely_believes": [
                        "That arresting Pritchard finishes Thames & Solent's reach into Kent",
                    ],
                    "hides": [
                        "Quiet fierce gratification watching federal steel close around the man who mocked her storm-damaged rafters",
                    ],
                    "must_not_know": [
                        "That Thames & Solent's London partners also quietly bought a secondary £180,000 commercial lien inside Kent's local municipal land registry",
                    ],
                },
            },
            "cause_and_effect": "Beat 229 (Delgado signed Friday's warrants and Harlan logged Pritchard back at the Blue Ridge Inn) -> Because Galloway, Harlan, and Deputy U.S. Marshals arrest Pritchard over Earl Grey right as Roanoke cuffs Aldridge -> Piedmont's criminal conspiracy shatters on-screen, yet Pritchard's 8:00 AM GMT Westminster query stays live.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simon_pritchard",
                    "obvious_cliche_reaction": "Overturning the tea table, screaming curses, and trying to wrestle a federal marshal.",
                    "original_chosen_reaction": "Setting his Earl Grey saucer down neatly, handing over his British passport without a crease, and delivering one razor-dry reminder to Finch that Westminster's 8:00 AM GMT parliamentary clock cannot be put in Virginia handcuffs.",
                    "new_light_reframe": "Preserves Pritchard as a chilled, HBO-grade City-of-London operator rather than a cartoon villain.",
                    "voice_fingerprint_check": "Dry Savile Row British composure ('eight AM Greenwich', 'solicitor', 'clean bail').",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "obvious_cliche_reaction": "Dismissing the parliamentary paper airily as nonsense.",
                    "original_chosen_reaction": "Checking the embossed Westminster registry stamp with quiet bureaucratic sobriety, recognizing instantly that London politics will still demand bloodless perfection Tuesday.",
                    "new_light_reframe": "Keeps institutional stakes genuinely tense even at the moment of criminal triumph.",
                    "voice_fingerprint_check": "Crisp Oxford Whitehall understatement ('parliamentary clerk', 'compliance record').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "166 unbroken zero-compulsion turns; calm watchful stillness watching Savile Row pride meet Virginia steel.",
                    "whole_life_pressure": "Keeping track of Diane Kellerman's next move in Alexandria and preparing for Saturday's caucus.",
                    "sensory_perceptions": {
                        "sight": "Simon Pritchard laying his navy British passport calmly beside his porcelain teacup.",
                        "hearing": "Sheriff Cole Harlan confirming Marcus Aldridge's Roanoke arrest over his quiet shoulder radio.",
                        "touch_and_kinesthetics": "Hands tucked easy inside wool pockets.",
                        "smell": "Earl Grey bergamot and winter frost off the marshals' coats.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Grant Whitaker adjusting his cufflinks in Hearing Room One before walking out in U.S. Marshal steel."],
                    "emotions": {
                        "surface_emotion": "Dry, level poise",
                        "hidden_underlying_emotion": "Sharp vigilance noticing Alistair Finch's expression darken over the Westminster registry stamp",
                    },
                    "needs": ["Watch Pritchard depart cleanly and check what Finch learns from London this afternoon"],
                    "intentions": "Accept Pritchard's dry parting line silently and step beside Clara and Vivienne.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simon_pritchard",
                    "entity_type": "human",
                    "unconscious_effects": "Lifelong City-of-London poker face refusing to show panic in front of Americans or Kent.",
                    "whole_life_pressure": "Getting his Washington white-collar defense silk to Richmond federal magistrate bail court before noon.",
                    "sensory_perceptions": {
                        "sight": "Two uniformed Deputy U.S. Marshals flanking Martin Galloway cleanly inside the parlor arch.",
                        "hearing": "Damian Halvorsen dryly naming the flipped Roanoke freight driver off invoice R-4418.",
                        "touch_and_kinesthetics": "Cold steel cuffs clicking neat around Savile Row French cuffs.",
                        "smell": "Bergamot tea and polished oak.",
                        "taste": "Dry Earl Grey.",
                    },
                    "triggered_memories": ["Signing off on that Roanoke vendor wire assuming rural Virginia never checks freight shells."],
                    "emotions": {
                        "surface_emotion": "Ice-smooth Savile Row detachment",
                        "hidden_underlying_emotion": "Bitter sting realizing a mountain county investigator outworked Thames & Solent",
                    },
                    "needs": ["Keep his dignity intact, invoke counsel cleanly, and remind Finch that Westminster is already awake"],
                    "intentions": "Surrender his passport smoothly, decline comment on invoice R-4418, and let his Westminster parting shot land.",
                    "internal_monologue": "Flipped the Roanoke freight driver? Well played, Galloway; my Washington counsel can fight bail by noon. Still, my London partners already logged that Parliamentary Heritage Query at eight AM Greenwich, and Alistair Finch knows Westminster never ignores a docketed question.",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty-year Whitehall civil-service radar instantly recognizing authentic Westminster parliamentary docket numbers.",
                    "whole_life_pressure": "Cabling Whitehall's Permanent Secretary immediately with Pritchard's federal arrest sheet before parliamentary clerks freeze February 2.",
                    "sensory_perceptions": {
                        "sight": "The genuine Westminster Parliamentary Heritage docket stamp embossed on Pritchard's cream memo.",
                        "hearing": "Sheriff Harlan logging Pritchard's custody cleanly onto Channel One.",
                        "touch_and_kinesthetics": "Cold china cup untouched beside his fingers.",
                        "smell": "Chamomile-vervain tea and cold air.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Two parliamentary oversight inquiries in Whitehall that stalled crown commissions for eighteen months."],
                    "emotions": {
                        "surface_emotion": "Composed Oxford gravity",
                        "hidden_underlying_emotion": "Real concern knowing London will now demand zero-fracture unanimity on Tuesday",
                    },
                    "needs": ["Cable London immediately and alert Philippa Grant to stand by for Whitehall's return dispatch"],
                    "intentions": "Thank Galloway cleanly for spotless federal law and inspect Pritchard's Westminster docket number right away.",
                    "internal_monologue": "That registry stamp is real. Even behind federal bail bars, Thames and Solent's London partners just put my February second Compliance Bench under Westminster's microscope. Anything less than airtight unanimity Tuesday will give them an opening.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental satisfaction closing another clean federal felony arrest without a single broken rule.",
                    "whole_life_pressure": "Filing the certified federal arrest return directly onto Examiner Patricia Lindholm's Sunday Alexandria docket.",
                    "sensory_perceptions": {
                        "sight": "Pritchard's British passport dropping smoothly into his clear plastic evidence sleeve.",
                        "hearing": "Roanoke State Police confirming Dr. Marcus Aldridge is in federal custody without incident.",
                        "touch_and_kinesthetics": "Heavy wool coat collar brushed dry of snow.",
                        "smell": "Inn coffee and winter wool.",
                        "taste": "Bitter thermos roast.",
                    },
                    "triggered_memories": ["Standing in this same Inn alley two months ago photographing Catherine Caldwell's banker."],
                    "emotions": {
                        "surface_emotion": "Gruff, flat professionalism",
                        "hidden_underlying_emotion": "Quiet rural-exile vindication",
                    },
                    "needs": ["Transmit both federal arrest returns straight to Examiner Lindholm and AUSA Delgado before lunch"],
                    "intentions": "Escort Pritchard cleanly to the U.S. Marshal sedan and update Clara once Richmond logs booking.",
                    "internal_monologue": "Both principals cuffed cleanly by eight-forty-five, zero force, zero shortcuts, and Examiner Lindholm gets both federal indictment returns on her desk before noon. Worth every cent of that fourteen-dollar radiator valve.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought Kent dignity watching brine-stained capital answer to daylight law.",
                    "whole_life_pressure": "Seeing Alistair Finch's sudden stillness over Westminster's stamp.",
                    "sensory_perceptions": {
                        "sight": "Simon Pritchard offering his wrists cleanly to Deputy U.S. Marshals.",
                        "hearing": "Vivienne exhaling slow beside Clara.",
                        "touch_and_kinesthetics": "Warm linen napkin folded neat beside her tea.",
                        "smell": "Earl Grey and cold stone.",
                        "taste": "Crisp tea.",
                    },
                    "triggered_memories": ["Telling Pritchard seven nights ago her Kent glasshouse had weathered one hundred eighty winters without dirty cheques."],
                    "emotions": {
                        "surface_emotion": "Unsentimental English steel",
                        "hidden_underlying_emotion": "Sharp alertness noticing Westminster just entered Tuesday's equation",
                    },
                    "needs": ["Keep Saturday's coastal caucus focused on real governance rather than letting Westminster panic anyone"],
                    "intentions": "Offer Galloway quiet respect and check Finch's parliamentary docket sheet immediately.",
                    "internal_monologue": "Both men cuffed before nine o'clock, and not one forced mind anywhere in Virginia. Yet look at Alistair's face studying that Westminster docket stamp: Simon Pritchard's partners in London are not finished yet.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_kellerman",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-sharp legal self-preservation triggered instantly the second Roanoke calls with Marcus Aldridge's federal arrest.",
                    "whole_life_pressure": "Facing both USPTO ethics review and potential federal obstruction fallout unless she withdraws cleanly today.",
                    "sensory_perceptions": {
                        "sight": "Federal arrest confirmation flashing across her car screen outside Bramwell County.",
                        "hearing": "Her Washington managing partner ordering immediate Rule 1.16 withdrawal.",
                        "touch_and_kinesthetics": "Firm leather steering wheel cold under gloved hands.",
                        "smell": "Leather upholstery and highway coffee.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Hannah Greer cutting Grant Whitaker loose inside Bramwell Hearing Room One in under fifteen seconds."],
                    "emotions": {
                        "surface_emotion": "Ice-clear pragmatic survival",
                        "hidden_underlying_emotion": "Bitter rage at Pritchard and Aldridge for hiding a criminal brine dump behind her bar license",
                    },
                    "needs": ["File Mandatory Withdrawal immediately and deliver her clean stipulation directly where five states see it"],
                    "intentions": "Drive straight to Bramwell Chronicle's newsroom at 1:20 PM to hand Isabel Morales and Clara her stamped withdrawal.",
                    "internal_monologue": "Both clients cuffed by eight-forty-five on a flipped freight driver, and neither bothered telling counsel they hired brine poisoners. Mandatory withdrawal hits Alexandria electronically at noon, and I walk straight into Isabel Morales's pressroom at one-twenty so my name exits cleanly on the record.",
                    "offscreen_activity": "Learning of Aldridge's and Pritchard's simultaneous 8:30-8:45 AM federal felony arrests, Diane Kellerman drafts her immediate Mandatory Withdrawal from Piedmont Bio-Ventures LP and heads to Bramwell Chronicle's newsroom.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. BLUE RIDGE INN PRIVATE PARLOR - MORNING\n\n"
                "Sunlight warms white linen and Earl Grey cups. SIMON PRITCHARD slides a cream Westminster memo beside DR. ALISTAIR FINCH and BEATRICE ASHWORTH as Damian, unshielded CLARA, HENRIK, and VIVIENNE HARGRAVE step calmly inside. At Damian's quiet Heathrow question, Pritchard's manicured hand halts half a second before INVESTIGATOR GALLOWAY, SHERIFF COLE HARLAN, and two Deputy U.S. Marshals step cleanly through the arch.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Save your boarding pass, Mr. Pritchard. Federal felony arrest warrant out of Richmond Eastern District for wire fraud and environmental watershed conspiracy tied straight to Thames and Solent's Washington escrow on Roanoke invoice R-four-four-one-eight. Your freight driver flipped Wednesday night, and Roanoke marshals cuffed Dr. Marcus Aldridge at his lab fifteen minutes ago. "
                + sc("W", "person_or_agent", "npc_marcus_aldridge", 100, {"location": "federal_marshal_custody_roanoke", "emotional": "quiet_withdrawal -> federal_felony_arrest"}, "Roanoke Deputy U.S. Marshals arrest Dr. Marcus Aldridge on federal felony brine-sabotage and witness-bribery warrants")
                + "\n\n"
                "SHERIFF COLE HARLAN\n"
                "Confirmed clean on Channel One, Martin: Dr. Aldridge is in federal custody without incident, and Russell Dalton's porch affidavit sits sealed on Richmond's docket. Passport on the linen please, Mr. Pritchard.\n\n"
                "SIMON PRITCHARD sets his navy British passport beside his teacup without creasing his sleeve and offers his wrists calmly to the steel cuffs.\n\n"
                "SIMON PRITCHARD\n"
                "Remarkably tidy mountain police work, Investigator; my Washington counsel will see you at noon bail court, and I make zero comment on vendor invoices. My compliments too, Mr. Halvorsen: a third syndicate broken in daylight without one forced mind. Still, do read the embossed royal stamp beside your saucer before celebrating, Alistair. "
                + sc("W", "person_or_agent", "npc_simon_pritchard", 100, {"location": "federal_marshal_custody_richmond_bound", "emotional": "cold_westminster_pivot -> cuffed_aristocratic_defiance"}, "Deputy U.S. Marshals arrest Simon Pritchard in Bramwell's Blue Ridge Inn parlor ahead of his 11:45 AM Heathrow flight")
                + "\n\n"
                "SIMON PRITCHARD\n"
                "My London partners logged Thames and Solent's formal Parliamentary Heritage Query at Westminster at eight AM Greenwich, three hours before your marshals reached Main Street. Virginia handcuffs do not touch London clerks, Beatrice, and Tuesday's bench just went under parliamentary floodlights. Good morning, all.\n\n"
                "Deputy Marshals escort Pritchard smoothly out past the frosted glass. DR. ALISTAIR FINCH lifts the cream London sheet with quiet Oxford gravity.\n\n"
                "ALISTAIR FINCH\n"
                "That parliamentary registry stamp is genuine, Miss Reid. I am cabling Whitehall immediately with Investigator Galloway's federal arrest returns, yet know this honestly: Westminster queries do not vanish simply because their author sits in bail court. Meet me at Halvorsen Manor at five-ten once London replies.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Aldridge cuffed, Pritchard cuffed, and my four stone courses still standing clean. Let London reply; first, Isabel just texted that Diane Kellerman is walking straight toward the Chronicle newsroom alone."
            )
        },
        "player_handoff": {
            "active_dilemma": "Both Dr. Marcus Aldridge and Simon Pritchard are in federal felony custody on spotless uncoerced evidence, yet Pritchard's 8:00 AM GMT Westminster Parliamentary Query is authentic and Diane Kellerman just headed straight for Isabel Morales's five-paper newsroom alone.",
            "prompt": "Step into the Bramwell Chronicle newsroom at 1:20 PM Friday afternoon beside unshielded Clara, Vivienne Hargrave, and Henrik to see what Diane Kellerman puts on Isabel Morales's press table.",
        },
    }

    # =========================================================================
    # BEAT 231: Counselor Kellerman's Exit (Friday, Jan 29, 2027 | 1:20 PM)
    # =========================================================================
    move_231 = (
        "Four hours and thirty-five minutes later at one-twenty crisp Friday afternoon inside the "
        "warm, ink-scented newsroom of the Bramwell Chronicle where Isabel Morales's five-paper "
        "Atlantic bureau presses roll out a special arrest extra naming both Simon Pritchard and "
        "Dr. Marcus Aldridge, I lean quietly against the brick corner beside Henrik with empty "
        "hands and zero compulsion across one hundred and sixty-seven consecutive beats. Dropping "
        "my eyes cleanly off unshielded Washington patent litigator Diane Kellerman as she steps "
        "alone through the frosted street door carrying two stamped federal withdrawal folios, "
        "I listen calmly as she lays her survival terms squarely between Isabel, Clara, and "
        "Vivienne Hargrave."
    )
    beat_231 = {
        "turn_metadata": {
            "beat_id": 231,
            "scene_title": "Counselor Kellerman's Exit",
            "location_id": "loc_bramwell_chronicle_newsroom",
            "in_world_timestamp": "2027-01-29T13:20:00Z",
            "in_world_day_label": "Friday, Jan 29, 2027 | 1:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 35 minutes",
            "calendar_check": "Advances monotonically +4h35m from 2027-01-29T08:45:00Z (Beat 230) to 2027-01-29T13:20:00Z; grounded inside Bramwell Chronicle five-paper newsroom.",
            "why_cut_here": "Gives Diane Kellerman a razor-sharp, uncartoonish HBO exit mirroring real bar-survival pragmatism while sharpening Isabel's fiercely unbought press edge and underscoring that Beltsville's 72-hour assay and London's surviving Thames & Solent directors still press forward.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Diane Kellerman wants her mandatory federal withdrawal and clean Section 102 non-opposition printed accurately across five papers to protect her D.C. Bar license; Isabel wants full accountability for Kellerman's Maryland transfer trucks without softening a comma.",
                    "what_if_they_fail": "Kellerman risks disbarment if tied to Aldridge's criminal brine dump; Vivienne and Clara still cannot lift quarantine early without Beltsville's Sunday assay.",
                    "why_now": "Four hours after both principals hit federal cuffs, Kellerman files electronic withdrawal before Richmond bail court adjourns.",
                },
                "value_charge_flip": "piedmont_legal_front: collapsed -> london_shadow_exposed",
                "active_opposition_and_clock": "Beltsville USDA 72-hour assay (51h 40m to Sun Jan 31 5:00 PM); Whitehall Parliamentary Query response due at 5:10 PM today.",
                "someone_behaves_badly": "Isabel refuses to soften a single line of her ethics coverage even when Kellerman hand-delivers an exclusive withdrawal copy, calling out Wednesday's Maryland transfer motion bluntly to her face.",
            },
            "core_problem": "Closing out Piedmont's Washington patent counsel cleanly while tracking what Thames & Solent's surviving unindicted London partners are doing behind closed doors.",
            "pressure_and_dilemma": "Piedmont's American legal counsel just walked away clean, removing domestic patent opposition, yet Beltsville's statutory clock still holds through Sunday AND London's surviving credit partners are completely outside U.S. jurisdiction.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_START),
            "who_knows_what": {
                "npc_diane_kellerman": {
                    "knows": [
                        "She filed Mandatory Rule 1.16 Withdrawal from Piedmont Bio-Ventures LP and Shenandoah Bio-Botanicals at 12:05 PM, withdrawing all corporate opposition to Vivienne and Beatrice's Section 102 Open-Prior-Art Commons",
                        "She is cooperating strictly on non-privileged agency disclosures with Examiner Lindholm's ethics office to preserve her Washington bar license",
                        "Thames & Solent's remaining London directors bypassed her completely on Wednesday night to hire City-of-London parliamentary and public-relations contractors",
                    ],
                    "falsely_believes": [
                        "That handing Isabel Morales a clean on-the-record withdrawal copy might soften five-paper framing around her USPTO ethics referral",
                    ],
                    "hides": [
                        "Stinging professional humiliation at being used as a blind shield by Simon Pritchard's brine conspiracy",
                    ],
                    "must_not_know": [
                        "Vampire biology or hereditary vervain lore",
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Her five-paper Atlantic afternoon extra just broke both federal felony arrests and Roanoke invoice R-4418 across five states",
                        "Kellerman's withdrawal confirms Piedmont has zero surviving American patent counsel left for Sunday's Alexandria docket",
                        "Her London stringer warns Thames & Solent's remaining directors are shopping a hostile 'British Crown encroachment' brief toward South Carolina regional papers",
                    ],
                    "falsely_believes": [
                        "That Charleston's local papers will verify corporate funding before touching an anonymous London brief",
                    ],
                    "hides": [
                        "Sharp journalistic relish watching another slick D.C. litigator learn five-paper ink cannot be managed",
                    ],
                    "must_not_know": [
                        "Vampire biology or hereditary vervain compulsion lore",
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Piedmont's formal opposition to her Section 102 Open-Prior-Art Botanical Commons is officially withdrawn on federal docket",
                        "Yellow USDA tags still stay on her Alderbrook gate strictly until Beltsville certifies live frost-alkaloid germination Sunday at 4:45 PM",
                    ],
                    "falsely_believes": [
                        "That once Kellerman exits, Sunday's federal closeout is purely a formality",
                    ],
                    "hides": [
                        "Dry satisfaction accepting Kellerman's non-opposition folio without offering a polite farewell smile",
                    ],
                    "must_not_know": [
                        "That Whitehall's deputy permanent secretary is about to issue a binding unanimous-ratification tribunal order at 5:10 PM",
                    ],
                },
            },
            "cause_and_effect": "Beat 230 (Aldridge and Pritchard were arrested on federal felony warrants) -> Because Diane Kellerman immediately files Mandatory Withdrawal and drops all Section 102 opposition inside Isabel's newsroom -> Domestic patent litigation collapses completely while Kellerman inadvertently confirms Thames & Solent's London partners hired separate transatlantic political operatives.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_kellerman",
                    "obvious_cliche_reaction": "Breaking down in tears begging Vivienne for forgiveness.",
                    "original_chosen_reaction": "Remaining crisp, brisk, and wholly unsentimental: protecting her own Washington bar license, confirming Piedmont's patent claim is dead, and warning them coolly that London's remaining directors cut her out two nights ago.",
                    "new_light_reframe": "Honors Kellerman as an intelligent professional adversary who knows exactly when a client becomes radioactive.",
                    "voice_fingerprint_check": "Crisp Washington bar-counsel precision ('mandatory withdrawal', 'non-opposition stipulation', 'ethics docket').",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Cutting a polite off-the-record deal with Kellerman in exchange for the scoop.",
                    "original_chosen_reaction": "Refusing any framing favors flatly while still printing Kellerman's exact withdrawal verbatim alongside Wednesday's Maryland truck conflict.",
                    "new_light_reframe": "Proves Isabel's unbought journalistic spine never bends for flattery or convenience.",
                    "voice_fingerprint_check": "Punchy five-paper bureau sharpness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "167 unbroken zero-compulsion turns; calm eye studying Kellerman's sharp tactical exit.",
                    "whole_life_pressure": "Getting back to Halvorsen Manor by 5:10 PM for Dr. Alistair Finch's Whitehall reply.",
                    "sensory_perceptions": {
                        "sight": "Fresh afternoon arrest extras stacked tall beside Isabel's glowing lightbox.",
                        "hearing": "Diane Kellerman snapping her stamped federal withdrawal neatly onto oak.",
                        "touch_and_kinesthetics": "Brick wall cool against his wool shoulder.",
                        "smell": "Warm printing ink and cold coffee.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Hannah Greer withdrawing under Rule 1.16 the exact second Grant Whitaker's warrant unsealed."],
                    "emotions": {
                        "surface_emotion": "Dry, amused composure",
                        "hidden_underlying_emotion": "Quiet alert tracking Kellerman's mention of London's separate political consultants",
                    },
                    "needs": ["Hear every factual detail Kellerman lets slip about Thames & Solent's London partners without pressing her"],
                    "intentions": "Stay silent by the brick pillar and let Isabel, Clara, and Vivienne own the room.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_diane_kellerman",
                    "entity_type": "human",
                    "unconscious_effects": "Hard-boiled D.C. regulatory instinct cutting all ties to indicted clients before sundown.",
                    "whole_life_pressure": "Preparing her written ethics response to the USPTO Office of Enrollment and Discipline by Monday.",
                    "sensory_perceptions": {
                        "sight": "Isabel Morales's unblinking glare across the layout desk.",
                        "hearing": "Press rollers thrumming beneath floorboards.",
                        "touch_and_kinesthetics": "Cold leather briefcase handle firm in her gloved palm.",
                        "smell": "Solvent ink and winter sleet.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Examiner Lindholm's icy voice referring Arthur Keegan's non-disclosure yesterday morning."],
                    "emotions": {
                        "surface_emotion": "Clipped Washington professionalism",
                        "hidden_underlying_emotion": "Cold disgust at Simon Pritchard for dragging her bar standing through creek brine",
                    },
                    "needs": ["Put her Rule 1.16 withdrawal and non-opposition cleanly into both press and opposing hands"],
                    "intentions": "Deliver both stamped folios cleanly, answer Isabel's needle without flinching, and drive straight back to D.C.",
                    "internal_monologue": "Isabel Morales will still skin me over Arthur Keegan's trucks, fine; I earned that bruise by trusting Simon Pritchard's vendor list. Put the Rule 1.16 withdrawal on every desk, bury Piedmont's patent docket forever, and never take another London arbitrage client.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought investigative instinct refusing to trade soft print for exclusive documents.",
                    "whole_life_pressure": "Tracking Thames & Solent's surviving London directors before Sunday's syndicate edition.",
                    "sensory_perceptions": {
                        "sight": "Federal court electronic filing stamp gleaming crisp at the top of Kellerman's page.",
                        "hearing": "Kellerman calmly noting London bypassed her two nights ago.",
                        "touch_and_kinesthetics": "Blue grease pencil poised crisp over her pad.",
                        "smell": "Hot newsprint and diner coffee.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Refusing Fenwick's embargo three times across one winter."],
                    "emotions": {
                        "surface_emotion": "Blunt, unforgiving crispness",
                        "hidden_underlying_emotion": "Sharp investigative interest catching Kellerman's clue about separate London PR operatives",
                    },
                    "needs": ["Get Kellerman's withdrawal verified verbatim while chasing what London's surviving partners are leaking"],
                    "intentions": "Tell Kellerman plainly her withdrawal prints right beside her USPTO ethics referral, then alert Clara to London's PR track.",
                    "internal_monologue": "She thinks hand-delivering a withdrawal copy buys a gentle sidebar. Not in my newsroom. Still, London cutting its own Washington lawyer out Wednesday night confirms my stringer's tip: Thames and Solent's survivors are playing a coastal press game next.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Measured Tidewater vindication watching Piedmont's entire American patent legal team fold.",
                    "whole_life_pressure": "Waiting on Beltsville USDA's Sunday viability report so the yellow plastic comes off her four stone courses.",
                    "sensory_perceptions": {
                        "sight": "Piedmont's signed non-opposition to Section 102 resting crisp in her hands.",
                        "hearing": "Kellerman confirming no domestic patent counsel remains on Docket 27-BS-14.",
                        "touch_and_kinesthetics": "Warm heavy wool coat resting easily across her shoulders.",
                        "smell": "Newsprint and winter rain.",
                        "taste": "Clear resolve.",
                    },
                    "triggered_memories": ["Standing at Alderbrook's iron gate ten days ago while Marcus Aldridge called her four stone courses 'amateur preservation.'"],
                    "emotions": {
                        "surface_emotion": "Cool, dry parity",
                        "hidden_underlying_emotion": "Deep quiet relief knowing her fifteen years of breeding stock are almost free of federal plastic",
                    },
                    "needs": ["Verify Beltsville's neutral assay clears Sunday and stay steady for Saturday's coastal caucus"],
                    "intentions": "Accept Kellerman's non-opposition sheet cleanly without theatrics and head back to Halvorsen Manor for Finch's 5:10 PM news.",
                    "internal_monologue": "No corporate counsel left on Docket Twenty-Seven-B-S-Fourteen, both principals in federal custody, and non-opposition entered on our Open-Prior-Art Commons. Sunday at five o'clock that yellow plastic comes off my stone.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded archival focus fitting Kellerman's London clue right beside Finch's Westminster stamp.",
                    "whole_life_pressure": "Finishing her Dual-Chamber charter amendment draft ahead of Saturday morning's 10:30 AM caucus.",
                    "sensory_perceptions": {
                        "sight": "Henrik nodding subtly from the brick corner beside Damian.",
                        "hearing": "Isabel warning about hostile London briefs aimed at South Carolina.",
                        "touch_and_kinesthetics": "Fountain pen resting snug inside her coat pocket.",
                        "smell": "Ink and crisp snow air.",
                        "taste": "Hot tea.",
                    },
                    "triggered_memories": ["Reading Graham Pinckney's prickly Charleston memos about local harbor keys."],
                    "emotions": {
                        "surface_emotion": "Steady clear focus",
                        "hidden_underlying_emotion": "Urgent conviction that her Dual-Chamber firewall must be airtight before London's press leaks hit Charleston",
                    },
                    "needs": ["Hear Whitehall's 5:10 PM cable from Dr. Finch and lock down every clause of tomorrow's caucus draft"],
                    "intentions": "Thank Isabel on clean ground and gather everyone back at Halvorsen Manor for 5:10 PM.",
                    "internal_monologue": "Washington just collapsed, and Thames and Solent's survivors are already pivoting toward Charleston's local papers to keep Graham Pinckney voting Nay. Good thing we saw that seam twenty-four hours early.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Tense civil-service precision decoding Whitehall's encrypted afternoon dispatch beside Philippa Grant.",
                    "whole_life_pressure": "Delivering Westminster's harsh new unanimous-ratification terms cleanly at Halvorsen Manor at 5:10 PM.",
                    "sensory_perceptions": {
                        "sight": "Royal blue cipher text printing crisp inside his Blue Ridge Inn room.",
                        "hearing": "Philippa Grant exhaling sharp over paragraph three.",
                        "touch_and_kinesthetics": "Cold fountain pen balanced across his blotter.",
                        "smell": "Bergamot tea and wet snow.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Certifying Phase One passed with distinction twelve days ago hoping London would stay quiet."],
                    "emotions": {
                        "surface_emotion": "Steely Oxford self-control",
                        "hidden_underlying_emotion": "Frustration that Westminster clerks turned a felon's complaint into an all-or-nothing Tuesday test",
                    },
                    "needs": ["Give Clara, Margaret Fenwick, and Beatrice the unvarnished text of Whitehall's cable at 5:10 PM"],
                    "intentions": "Walk up Mill Creek Road with Philippa Grant at 5:10 PM and put London's exact terms on the library table.",
                    "internal_monologue": "Westminster acknowledged Pritchard's felony arrest in one brisk sentence and then demanded an ironclad, zero-fracture unanimous ratification on Tuesday anyway. Not unfair, merely unforgiving.",
                    "offscreen_activity": "At the Blue Ridge Inn, Dr. Alistair Finch and Philippa Grant decode Whitehall's encrypted afternoon cable mandating zero-fracture unanimous ratification at Tuesday's Crown Compliance Bench.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL CHRONICLE NEWSROOM - AFTERNOON\n\n"
                "Afternoon arrest extras stack high beside humming presses. Unshielded DIANE KELLERMAN steps alone through the frosted street door, setting two stamped federal folios squarely across ISABEL's desk before unshielded CLARA, VIVIENNE HARGRAVE, HENRIK, and Damian.\n\n"
                "DIANE KELLERMAN\n"
                "Electronic filing logged at twelve-oh-five PM, Miss Morales, Dr. Hargrave. Mandatory Rule One-Point-Sixteen Withdrawal removing my firm from Piedmont Bio-Ventures LP and Shenandoah Bio-Botanicals following this morning's federal arrests, paired with formal corporate non-opposition to your USPTO Section One-Zero-Two Transatlantic Open-Prior-Art Botanical Commons. "
                + sc("W", "person_or_agent", "npc_diane_kellerman", 75, {"role": "withdrawn_patent_counsel_under_uspto_ethics_review", "emotional": "ice_smooth_legal_agility -> unsentimental_bar_survival"}, "Diane Kellerman files mandatory federal withdrawal from Piedmont Bio-Ventures LP and enters non-opposition to the Section 102 Open-Prior-Art Commons")
                + "\n\n"
                "ISABEL scans the court seal in three seconds flat, leaving her blue grease pencil pointed straight at Kellerman.\n\n"
                "ISABEL\n"
                "Appreciate the verified stamp, Counselor, and understand my pressroom before you button that coat: hand-delivering your withdrawal does not erase Wednesday's Maryland transfer trucks or Examiner Lindholm's ethics referral. My five-paper Saturday edition prints your clean withdrawal right beside Arthur Keegan's Dominion Clearinghouse payroll.\n\n"
                "DIANE KELLERMAN\n"
                "Fair enough, Miss Morales; I never expected a valentine from five newspapers, only accurate attribution that I never knew about Roanoke brine drums. One unpaid factual warning before I drive back to Washington, Miss Reid: Beltsville's neutral seventy-two-hour viability assay still binds Examiner Lindholm through Sunday at five PM, AND Thames and Solent's remaining London directors stopped returning my calls Wednesday night after retaining their own transatlantic political consultants.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Good luck salvaging your Washington license, Counselor. Beltsville's live cuttings are clean, my four lime-and-stone courses stay mine, and no pharmaceutical corporation on earth can patent my winter stock again.\n\n"
                "HENRIK\n"
                "Notice how fast corporate patent lawyers remember legal ethics the exact morning federal cuffs land in Roanoke and Bramwell, Vivienne. Not one forced mind, and Piedmont's entire American counsel bench just walked out the door.\n\n"
                "Kellerman nods once, wholly dry-eyed, and exits smoothly into the winter street. ISABEL circles a red line across her London wire pad.\n\n"
                "ISABEL\n"
                "Did you catch that, Clara? London cut its own Washington lawyer loose Wednesday night. My London stringer says Thames and Solent's survivors are shopping an unsigned 'British Crown encroachment' memo straight toward South Carolina papers to spook Graham Pinckney's trustees before Tuesday! "
                + sc("M", "person_or_agent", "npc_isabel", 25, {"knowledge_gained": "thames_and_solent_london_survivors_hired_political_consultants_aiming_at_charleston_press"}, "Isabel connects Kellerman's exit directly to her London stringer's tip about Thames & Solent targeting Charleston press")
                + "\n\n"
                "CLARA\n"
                "Which gives us four hours before Dr. Alistair Finch walks into Halvorsen Manor with Whitehall's reply. Let us go hear what London demands."
            )
        },
        "player_handoff": {
            "active_dilemma": "Diane Kellerman formally withdrew from Piedmont Bio-Ventures LP leaving domestic patent opposition dead, yet Thames & Solent's surviving London directors have already activated Westminster and are shopping anti-British smears toward Charleston's local papers.",
            "prompt": "Meet Dr. Alistair Finch and Philippa Grant inside Halvorsen Manor's firelit library at 5:10 PM Friday dusk beside unshielded Clara, Henrik, Vivienne Hargrave, Beatrice Ashworth, and Margaret Fenwick to read Whitehall's encrypted cable.",
        },
    }

    # =========================================================================
    # BEAT 232: The Parliamentary Cable (Friday, Jan 29, 2027 | 5:10 PM)
    # =========================================================================
    move_232 = (
        "Three hours and fifty minutes later at five-ten cold Friday dusk inside Halvorsen Manor's "
        "firelit library while January snow deepens over our three hundred ninety-six permanent "
        "public acres below, I set plain hot tea calmly along the mahogany table with empty hands "
        "and zero compulsion across one hundred and sixty-eight consecutive beats. Watching Dr. "
        "Alistair Finch and Philippa Grant lay a decoded navy-ribboned Whitehall dispatch squarely "
        "before unshielded Clara, Henrik, Rotating Chair Margaret Fenwick, Vivienne Hargrave, and "
        "Beatrice Ashworth, I ask Finch levelly what exact price Westminster's Parliamentary "
        "Heritage Committee just attached to Tuesday, February second."
    )
    beat_232 = {
        "turn_metadata": {
            "beat_id": 232,
            "scene_title": "The Parliamentary Cable",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2027-01-29T17:10:00Z",
            "in_world_day_label": "Friday, Jan 29, 2027 | 5:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 50 minutes",
            "calendar_check": "Advances monotonically +3h50m from 2027-01-29T13:20:00Z (Beat 231) to 2027-01-29T17:10:00Z; grounded inside Halvorsen Manor's firelit library.",
            "why_cut_here": "Escalates the transatlantic stakes sharply ahead of Saturday's 7-house caucus: Westminster acknowledged Pritchard's arrest yet imposed a strict zero-fracture unanimous ratification requirement for Feb 2 AND barred any private Halvorsen bailout for Beatrice's real £420,000 Kent glasshouse roof matching gap.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Finch wants the American houses and Kent to deliver an ironclad, unanimous, unbought settlement by Tuesday so Westminster drops Thames & Solent's query; Beatrice wants real parity without charity while Henrik's protective reflex runs straight into her Kent pride.",
                    "what_if_they_fail": "Any coastal walkout or perceived private buyout triggers Whitehall's parliamentary suspension and Kew's Clause Nine reversion.",
                    "why_now": "Saturday morning's 10:30 AM seven-house caucus sits seventeen hours away, and Graham Pinckney plus Owen Gallagher arrive in Bramwell tonight.",
                },
                "value_charge_flip": "feb2_margin: flexible_compliance -> zero_fracture_unanimity",
                "active_opposition_and_clock": "Westminster zero-fracture unanimity demand ahead of Tuesday, Feb 2 (3d 17h left); Beltsville Sunday 5:00 PM cutoff; Beatrice's April 1 £420,000 Kent roof shortfall.",
                "someone_behaves_badly": "Beatrice cuts Henrik's silent glance toward his ledger off cold before he can speak a word, matching Vivienne's fierce refusal of Halvorsen bailouts flatly across the oak table.",
            },
            "core_problem": "Satisfying Westminster's demand for zero-fracture transatlantic unanimity without bribing Kent's £420,000 roof shortfall or trampling Charleston and St. Michaels's local harbor sovereignty.",
            "pressure_and_dilemma": "Even one dissenting American house on Tuesday collapses compliance under Westminster's spotlight, yet Beatrice cannot surrender genuine treaty parity without losing UK National Heritage's matching eligibility for her storm-damaged 1840s conservatory.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_START),
            "who_knows_what": {
                "npc_alistair_finch": {
                    "knows": [
                        "Whitehall noted Simon Pritchard's federal arrest with dry satisfaction, YET Parliamentary Heritage clerks ordered full formal audit compliance for Tuesday, February 2",
                        "Under London's return cable, Tuesday's Bench requires zero coastal walkouts, clean Beltsville/USDA dismissal on Sunday, AND verified zero private side-payments influencing Ashworth Herbarium's vote",
                    ],
                    "falsely_believes": [
                        "That Graham Pinckney and Owen Gallagher will yield once they hear Westminster's pressure",
                    ],
                    "hides": [
                        "Quiet gratitude for Philippa Grant's steady hydrological documentation backing Bramwell's springhouse trail",
                    ],
                    "must_not_know": [
                        "That Thames & Solent's London partners are already leaking a tabloid smear to Charleston papers",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "She caught Henrik's split-second glance toward his estate ledger when her £420,000 Kent roof shortfall came up, and shut it down instantly",
                        "Westminster's strict zero-private-inducement rule actually confirms her own instinct: Kent's roof match MUST come strictly from public UK National Heritage standing earned by real open-commons governance",
                    ],
                    "falsely_believes": [
                        "That Graham Pinckney might listen calmly tomorrow once she states plainly she wants zero vote over Charleston Wharf Fourteen",
                    ],
                    "hides": [
                        "Brief, sharp admiration catching Vivienne's dry grin across the table as she rebukes Henrik cleanly",
                    ],
                    "must_not_know": [
                        "That Charleston's Battery trustees already instructed Pinckney to serve an Article Eleven walkout ultimatum tomorrow morning",
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "He crossed an unspoken line by even glancing at Halvorsen Manor's accounts while Beatrice spoke of Kent's roof, and owned the rebuke cleanly",
                        "His scarred Season 1 shoulder reminds him every winter that real belonging is built through equals, never patrons",
                    ],
                    "falsely_believes": [
                        "That Owen Gallagher's opposition can be eased quickly tomorrow once St. Michaels hears about the arrests",
                    ],
                    "hides": [
                        "Dry self-amusement realizing both Vivienne and Beatrice just slapped his checkbook closed inside ten days",
                    ],
                    "must_not_know": [
                        "What exact terms Charleston's Article Eleven ultimatum contains tomorrow morning",
                    ],
                },
                "npc_margaret_fenwick": {
                    "knows": [
                        "Graham Pinckney and Owen Gallagher arrive in Bramwell tonight for Saturday's 10:30 AM caucus, with Eleanor Marsh already driving south from Baltimore",
                        "Westminster's zero-fracture mandate just stripped away any illusion that a 4-3 tiebreak vote could pass Tuesday",
                    ],
                    "falsely_believes": [
                        "That Clara's upcoming structural draft will only need minor wording adjustments tomorrow",
                    ],
                    "hides": [
                        "Tight senatorial pressure knowing tomorrow morning's reading-room caucus could blow the entire seven-house council wide open",
                    ],
                    "must_not_know": [
                        "That Thames & Solent's London survivors also hold a hidden £180,000 commercial lien inside Kent's local municipal registry",
                    ],
                },
            },
            "cause_and_effect": "Beat 231 (Kellerman withdrew and warned London's surviving directors bypassed her) -> Because Finch decodes Whitehall's return cable demanding zero-fracture unanimity and zero private inducements for Tuesday's Bench -> All illusions of a 4-3 tiebreak vanish, raising Saturday morning's caucus into a make-or-break constitutional crucible.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Thanking Henrik tearfully or snapping angrily without self-awareness.",
                    "original_chosen_reaction": "Intercepting Henrik's silent glance at his ledger with crisp, humorous Kent steel, refusing a single Virginia penny before he even opens his mouth.",
                    "new_light_reframe": "Echoes Vivienne's Beat 209 boundary cleanly and cements genuine craft kinship between both botanists.",
                    "voice_fingerprint_check": "Dry English wit paired with fierce self-reliance ('UK National Heritage', 'storm rafters', 'equal chair').",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Getting defensive about trying to be generous.",
                    "original_chosen_reaction": "Raising both hands cleanly with wry fraternal humor, admitting two formidable botanists have permanently cured him of reaching for a checkbook.",
                    "new_light_reframe": "Shows Henrik's mature, unburdened Season 4 warmth without erasing his permanent shoulder scar or past lessons.",
                    "voice_fingerprint_check": "Measured, dry, self-deprecating elder-brother cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "168 straight zero-compulsion turns; keen enjoyment watching Beatrice stop Henrik's checkbook reflex cold.",
                    "whole_life_pressure": "Giving Clara a quiet evening tonight before Saturday's explosive 10:30 AM caucus.",
                    "sensory_perceptions": {
                        "sight": "Navy Whitehall ribbon glowing deep blue beneath brass reading lamps.",
                        "hearing": "Vivienne letting out one dry, approving half-laugh across the oak.",
                        "touch_and_kinesthetics": "Warm cedar hearth radiating softly across his coat sleeve.",
                        "smell": "Oak smoke, black tea, and wet snow.",
                        "taste": "Rich Darjeeling.",
                    },
                    "triggered_memories": ["Vivienne telling Henrik ten days ago in this exact room to put his checkbook away."],
                    "emotions": {
                        "surface_emotion": "Quiet wry composure",
                        "hidden_underlying_emotion": "Deep respect for a room full of adults who refuse every shortcut and every buyout",
                    },
                    "needs": ["Understand every syllable of Whitehall's unanimity condition so Clara's Saturday draft holds ironclad"],
                    "intentions": "Listen to Finch's closing terms and keep tonight calm once guests retire.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Scrupulous Whitehall neutrality refusing to sugarcoat London's parliamentary scrutiny.",
                    "whole_life_pressure": "Preparing formal diplomatic bench procedures alongside Senior Circuit Judge Arthur Halstead for Tuesday 10:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Margaret Fenwick tightening her fountain pen grip at the word 'unanimous.'",
                        "hearing": "Philippa Grant confirming every springhouse hydrological file stands certified clean.",
                        "touch_and_kinesthetics": "Crisp decoded dispatch sheet dry under his knuckles.",
                        "smell": "Woodsmoke and chamomile-vervain.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Simon Pritchard smiling coldly in steel cuffs this morning."],
                    "emotions": {
                        "surface_emotion": "Grave diplomatic clarity",
                        "hidden_underlying_emotion": "Quiet admiration watching Clara stay completely calm under London's escalated bar",
                    },
                    "needs": ["Ensure everyone walks into Saturday's caucus knowing a 4-3 forced ballot fails London Tuesday"],
                    "intentions": "Deliver Whitehall's three exact conditions cleanly and let the council wrestle out its own answer.",
                    "internal_monologue": "Zero coastal walkouts, clean Beltsville certification Sunday, and zero private money touching Ashworth Herbarium's roof match. A brutally narrow gate, yet if any room on this coast can walk through it unforced, it is this one.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Stalwart Kent self-respect refusing Halvorsen charity just as cleanly as she refused Simon Pritchard.",
                    "whole_life_pressure": "Nine weeks to April 1's £420,000 UK National Heritage matching deadline.",
                    "sensory_perceptions": {
                        "sight": "Henrik lifting both hands in dry surrender across the brass lamp.",
                        "hearing": "Finch confirming Westminster forbids any private American inducement toward Kent.",
                        "touch_and_kinesthetics": "Warm china cup steady between gloved fingers.",
                        "smell": "Cedar fire and old rag paper.",
                        "taste": "Hot Darjeeling.",
                    },
                    "triggered_memories": ["Vivienne building four lime-and-stone courses strictly on her own five-year note."],
                    "emotions": {
                        "surface_emotion": "Crisp, witty firmness",
                        "hidden_underlying_emotion": "Real warmth feeling genuinely understood by Vivienne and Clara",
                    },
                    "needs": ["Stand ready for Saturday's caucus with clear, honest terms Charleston can inspect directly"],
                    "intentions": "Shut down private bailouts before anyone offers one and commit to facing Pinckney and Gallagher head-on at 10:30 AM.",
                    "internal_monologue": "Henrik Halvorsen glanced at his shelf for half a second and I caught him red-handed. No Virginia cheques for Kent's rafters; we earn UK Heritage matching standing strictly through honest treaty parity tomorrow.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "human",
                    "unconscious_effects": "Old elder-brother fixing habit cleanly checked by two fierce botanists.",
                    "whole_life_pressure": "Stiff scarred left shoulder aching faintly in the January cold snap.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's dry, wicked grin flashing straight across the lamp at him.",
                        "hearing": "Beatrice cutting off his unspoken thought with pinpoint English timing.",
                        "touch_and_kinesthetics": "Warm teacup easing the winter stiffness along his left forearm.",
                        "smell": "Oak woodsmoke and Darjeeling tea.",
                        "taste": "Spiced tea.",
                    },
                    "triggered_memories": ["Vivienne snapping his checkbook shut ten nights ago right beside this hearth."],
                    "emotions": {
                        "surface_emotion": "Dry, amused humility",
                        "hidden_underlying_emotion": "Genuine contentment realizing he no longer has to carry every house's roof on his own back",
                    },
                    "needs": ["Support Clara's constitutional work cleanly tomorrow without stepping over anyone's autonomy"],
                    "intentions": "Accept Beatrice's rebuke with wry grace and check the snowy drive for Pinckney's arrival.",
                    "internal_monologue": "Twice inside ten days two brilliant botanists caught me reaching for a wallet before I even spoke a syllable. Consider me permanently cured.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded calm locking every piece of her Dual-Chamber charter architecture cleanly into focus.",
                    "whole_life_pressure": "Drafting precise legal firewall clauses tonight that neither Charleston nor Kent can call half-baked.",
                    "sensory_perceptions": {
                        "sight": "Margaret Fenwick nodding grimly beside Philippa Grant's neat survey folder.",
                        "hearing": "Finch naming Tuesday's three non-negotiable Westminster tests.",
                        "touch_and_kinesthetics": "Warm oak table beneath her forearms.",
                        "smell": "Cedar smoke and winter tea.",
                        "taste": "Warm Darjeeling.",
                    },
                    "triggered_memories": ["Standing on Nassau's quay watching all seven houses discover equal governance beat central control."],
                    "emotions": {
                        "surface_emotion": "Composed strategic resolve",
                        "hidden_underlying_emotion": "Quiet determination to turn tomorrow's clash into a structure stronger than either continent built alone",
                    },
                    "needs": ["Get through tonight's quiet rest beside Damian and bring a real constitutional bridge to 10:30 AM tomorrow"],
                    "intentions": "Confirm Saturday's 10:30 AM Reading Room caucus with Fenwick and let tonight settle quietly.",
                    "internal_monologue": "Westminster wants zero coastal walkouts, clean Beltsville certification, and zero private money touching Kent's roof. Tomorrow morning Graham Pinckney and Owen Gallagher come swinging; we meet them with plain honesty instead of speeches.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Hard-earned St. Michaels vigilance swearing never again to leave his town exposed to foreign voting control.",
                    "whole_life_pressure": "Driving down icy Maryland and Virginia roads to reach Bramwell before Saturday 10:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Snowflakes streaking through headlights along Route Twenty-Nine.",
                        "hearing": "Graham Pinckney on Bluetooth insisting Charleston and St. Michaels hold the line together tomorrow.",
                        "touch_and_kinesthetics": "Stiff fingers gripping a warm steering wheel.",
                        "smell": "Car heater dust and pine.",
                        "taste": "Road-trip coffee.",
                    },
                    "triggered_memories": ["Signing Hugh Albury's coerced attornment in Nassau while his seawall hung over a cliff."],
                    "emotions": {
                        "surface_emotion": "Stubborn, sober caution",
                        "hidden_underlying_emotion": "Honest wish not to hurt Clara or Bramwell, outweighed by his duty to St. Michaels's trustees",
                    },
                    "needs": ["Make sure no foreign trustee can ever vote on Maryland municipal bonds or harbors"],
                    "intentions": "Stand squarely beside Pinckney at 10:30 AM tomorrow unless Bramwell shows him an ironclad constitutional firewall.",
                    "internal_monologue": "I owe Clara Reid and Henrik Halvorsen my town's charter, truly I do. Still, one month ago a foreign board nearly stripped St. Michaels's seawall clean. Until somebody writes an iron wall barring foreign votes off American docks, my ink stays Nay.",
                    "offscreen_activity": "Driving south toward Bramwell Crossing through January snow, St. Michaels custodian Owen Gallagher confirms by phone with Graham Pinckney that he will hold firm against any unprotected foreign council seat tomorrow morning.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - DUSK\n\n"
                "Oak logs crackle warm beside tall snow-dusted panes. DR. ALISTAIR FINCH and PHILIPPA GRANT lay a navy-ribboned Whitehall dispatch across the table before unshielded CLARA, HENRIK, MARGARET FENWICK, VIVIENNE HARGRAVE, BEATRICE ASHWORTH, and Damian.\n\n"
                "ALISTAIR FINCH\n"
                "Whitehall acknowledged Simon Pritchard's and Dr. Aldridge's federal felony arrests with brisk approval, Damian. However, because Thames and Solent's London partners formally entered a Parliamentary Heritage Query at eight AM Greenwich, Westminster's Permanent Secretary placed Tuesday, February second's Compliance Bench under direct parliamentary audit. "
                + sc("M", "person_or_agent", "npc_alistair_finch", 25, {"emotional": "composed_oxford_gravity -> taut_parliamentary_accountability", "knowledge_gained": "whitehall_mandates_zero_fracture_unanimous_ratification_and_zero_private_inducements_for_feb_2"}, "Dr. Alistair Finch delivers Whitehall's encrypted dispatch imposing parliamentary zero-fracture scrutiny onto Feb 2's Compliance Bench")
                + "\n\n"
                "MARGARET FENWICK\n"
                "Spell out the exact floor, Alistair. No diplomatic fog.\n\n"
                "ALISTAIR FINCH\n"
                "Three iron conditions by Tuesday afternoon, Senator: clean federal Beltsville certification dismissing Docket Twenty-Seven-B-S-Fourteen Sunday; unanimous, zero-fracture ratification uniting all American houses with Ashworth Herbarium so zero coastal walkout occurs; and certified proof that zero private American funds or loans touch Dr. Ashworth's four-hundred-twenty-thousand-pound Kent roof matching shortfall.\n\n"
                "Henrik's eyes flick half a second toward his estate ledger shelf. BEATRICE ASHWORTH intercepts the glance cold before he opens his mouth.\n\n"
                "BEATRICE ASHWORTH\n"
                "Do not even reach for your reading glasses, Henrik Halvorsen! You tried offering Vivienne Washington retainers ten days ago and got your fingers slapped; Kent will not take a single private Virginia penny for its rafters either. UK National Heritage grants my four-hundred-twenty-thousand-pound match strictly on genuine open-commons treaty parity, or my roof leaks cleanly on its own honor.\n\n"
                "VIVIENNE HARGRAVE lets out one crisp, dry laugh across the brass lamp. HENRIK lifts both empty hands in unhurried surrender.\n\n"
                "HENRIK\n"
                "Fair hit, Dr. Ashworth. Two formidable botanists inside two weeks have permanently cured me of reaching for a checkbook. Wallet stays bolted shut.\n\n"
                "PHILIPPA GRANT\n"
                "For the record, Miss Reid, every hydrological stone on your eighty-four-acre north-orchard trail and all three hundred twelve waterworks acres stand certified spotless on Whitehall's roll. The sole live fracture sits at ten-thirty tomorrow morning.\n\n"
                "MARGARET FENWICK\n"
                "Graham Pinckney, Eleanor Marsh, and Owen Gallagher arrive in Bramwell tonight. No four-to-three forced tiebreak survives Westminster now, Clara; tomorrow morning we either build real common ground or watch Kew's Clause Nine snap shut.\n\n"
                "CLARA\n"
                "Then nobody walks into my Reading Room tomorrow pretending a four-to-three vote is enough, Margaret. We let Graham Pinckney and Owen Gallagher speak plain, and we show both continents real craft."
            )
        },
        "player_handoff": {
            "active_dilemma": "Whitehall's encrypted cable wiped out any hope of a 4-3 tiebreak vote: Tuesday's Crown Bench now demands zero-fracture unanimous ratification, Sunday's clean Beltsville certification, and zero private money touching Beatrice's £420,000 Kent roof shortfall.",
            "prompt": "Close the library door on London and Charleston for one honest winter night upstairs beside unshielded Clara at 10:30 PM Friday before Saturday morning's explosive seven-house caucus.",
        },
    }

    return [
        (move_229, beat_229),
        (move_230, beat_230),
        (move_231, beat_231),
        (move_232, beat_232),
    ]


def _build_chunk_17_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 233-236 (Quiet After Handcuffs, Three Against Three, Two Greenhouses One Soil, Five O'Clock Without Quarantine)."""

    # =========================================================================
    # BEAT 233: Quiet After Handcuffs (Friday, Jan 29, 2027 | 10:30 PM) [CRISP HBO FADE-TO-BLACK]
    # =========================================================================
    move_233 = (
        "Five hours and twenty minutes later at ten-thirty quiet Friday night upstairs in "
        "Halvorsen Manor's firelit bedroom after a relentless day of federal warrants, "
        "newsroom exits, and Whitehall cables, I drape my wool jacket neatly across the oak "
        "chair behind one hundred and sixty-nine consecutive zero-compulsion beats while "
        "snow settles deep across our three hundred ninety-six permanent public acres below "
        "and Henrik banks the downstairs oak grate. Crossing calmly to unshielded Clara "
        "beside the frosted windowpane, I rest my warm palm lightly over hers on the wood "
        "sill and ask with dry amusement whether watching Simon Pritchard surrender his "
        "British passport beside Earl Grey beats every clever parlor trick I ever pulled."
    )
    beat_233 = {
        "turn_metadata": {
            "beat_id": 233,
            "scene_title": "Quiet After Handcuffs",
            "location_id": "loc_halvorsen_manor_upstairs_bedroom",
            "in_world_timestamp": "2027-01-29T22:30:00Z",
            "in_world_day_label": "Friday, Jan 29, 2027 | 10:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 20 minutes",
            "calendar_check": "Advances monotonically +5h20m from 2027-01-29T17:10:00Z (Beat 232) to 2027-01-29T22:30:00Z; grounded inside Halvorsen Manor's upstairs bedroom.",
            "why_cut_here": "Provides Chunk 17's crisp HBO fade-to-black intimacy beat (first half of the 50/50 adult intimacy balance), grounding Damian and Clara's unshielded devotion right before Saturday's explosive 3-3 coastal caucus.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and Clara want one honest, unarmored evening free of London cables and coastal ultimatums before Saturday's 10:30 AM storm.",
                    "what_if_they_fail": "They carry Friday's tension raw into tomorrow's delicate constitutional fight.",
                    "why_now": "Both corporate principals hit cuffs today, yet twelve hours remain until Graham Pinckney and Owen Gallagher confront Kent inside Founders' Archive.",
                },
                "value_charge_flip": "strain: taut_diplomatic -> grounded_chosen_stillness",
                "active_opposition_and_clock": "Saturday 10:30 AM 7-house caucus (12 hours away); Sunday 5:00 PM Beltsville cutoff; Tuesday Feb 2 Westminster unanimity bench.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Choosing steady ordinary presence and trust in craft over the old immortal impulse to engineer every outcome from the shadows.",
            "pressure_and_dilemma": "Tomorrow's 3-3 coastal tie cannot be forced with supernatural eyes or bought with estate gold; they have to earn agreement strictly through human fairness.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_START),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian passed 169 straight zero-compulsion turns through Arthur Keegan, Examiner Lindholm, Simon Pritchard, and Diane Kellerman without a flicker of old swagger",
                        "Her Dual-Chamber constitutional draft separating American harbor governance from equal Transatlantic Botanical Commons parity is nearly ready for tomorrow's caucus",
                    ],
                    "falsely_believes": [
                        "That once Owen Gallagher hears the harbor firewall clearly tomorrow morning, Charleston's bloc might soften quickly",
                    ],
                    "hides": [
                        "Quiet gratitude for how effortlessly Henrik accepted Beatrice's checkbook rebuke downstairs",
                    ],
                    "must_not_know": [
                        "That Graham Pinckney is bringing a formal Article Eleven Coastal Walkout Ultimatum to the 10:30 AM table tomorrow",
                    ],
                },
            },
            "cause_and_effect": "Beat 232 (Whitehall mandated zero-fracture unanimity ahead of Saturday's caucus) -> Because Clara and Damian take one grounded, unshielded night of quiet candor and crisp fade-to-black stillness -> Both step into Saturday morning's constitutional ambush clear-headed and wholly aligned.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Giving a melodramatic speech about love conquering all obstacles.",
                    "original_chosen_reaction": "Teasing Damian warmly about Pritchard's Earl Grey, defending both Owen Gallagher's Bay Street scar and Beatrice's Kent pride with practical archival respect, then kissing him once and clicking the brass lamp dark cleanly.",
                    "new_light_reframe": "Executes crisp HBO fade-to-black intimacy rooted in real character parity and dry wit.",
                    "voice_fingerprint_check": "Crisp, affectionate archivist voice blending civic craft with unhurried adult warmth.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "169 straight zero-compulsion turns now feeling wholly natural; deep settled peace beside unshielded Clara.",
                    "whole_life_pressure": "Early 10:30 AM caucus tomorrow with Graham Pinckney, Owen Gallagher, Eleanor Marsh, and Beatrice Ashworth.",
                    "sensory_perceptions": {
                        "sight": "Frost silvering the bedroom panes above the snowy north-orchard trail.",
                        "hearing": "The quiet click of the brass bedside lamp switch.",
                        "touch_and_kinesthetics": "Clara's warm fingers curling cleanly beneath his palm on the wooden sill.",
                        "smell": "Oak firelight, lavender soap, and winter snow.",
                        "taste": "Warmth of Clara's slow kiss.",
                    },
                    "triggered_memories": ["Beat 214's quiet library lamp switch eight nights ago right before Magistrate Fletcher vacated the state writ."],
                    "emotions": {
                        "surface_emotion": "Dry, grounded fondness",
                        "hidden_underlying_emotion": "Deep wonder at how quiet, ordinary belonging outlasted every game he ever played",
                    },
                    "needs": ["Hold onto this unhurried quiet until sunrise before stepping into tomorrow's coastal clash"],
                    "intentions": "Meet Clara's kiss without haste and turn off the night cleanly.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded calm completely at ease beside Damian's restraint and dry humor.",
                    "whole_life_pressure": "Three pages of Dual-Chamber charter clauses folded neatly on her writing desk downstairs.",
                    "sensory_perceptions": {
                        "sight": "Damian's relaxed posture beside the frosted window with zero armor left.",
                        "hearing": "Wind brushing snow gently across the eaves.",
                        "touch_and_kinesthetics": "Soft wool sweater warm against Damian's linen sleeve.",
                        "smell": "Cedar smoke and clean winter air.",
                        "taste": "Faint Darjeeling and warmth.",
                    },
                    "triggered_memories": ["Beatrice stopping Henrik's glance toward his ledger downstairs before he even spoke."],
                    "emotions": {
                        "surface_emotion": "Warm, wry parity",
                        "hidden_underlying_emotion": "Quiet certainty that tomorrow's Dual-Chamber structure can honor both continents",
                    },
                    "needs": ["Leave London and Charleston outside the oak door until morning"],
                    "intentions": "Share candid warmth with Damian, kiss him unhurriedly once, and click the bedside lamp off.",
                    "internal_monologue": "One hundred sixty-nine clean turns, two corporate principals in cuffs, and Henrik laughed when Beatrice slapped his wallet shut. Tomorrow will be loud; tonight belongs strictly behind this oak latch.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Lowcountry pride sharpened by urgent phone calls from four uneasy Charleston Battery trustees.",
                    "whole_life_pressure": "Drafting his Article Eleven Coastal Sovereignty Ultimatum inside his Blue Ridge Inn room before tomorrow's 10:30 AM caucus.",
                    "sensory_perceptions": {
                        "sight": "Three crisp handwritten paragraphs on Charleston Battery letterhead.",
                        "hearing": "Owen Gallagher knocking softly to review tomorrow's joint statement.",
                        "touch_and_kinesthetics": "Silver fountain pen firm between stiff knuckles.",
                        "smell": "Polished inn oak and winter wool.",
                        "taste": "Strong black coffee.",
                    },
                    "triggered_memories": ["Swearing to Charleston's Battery board he would never trade Bay Street's leash for London's."],
                    "emotions": {
                        "surface_emotion": "Stern coastal resolve",
                        "hidden_underlying_emotion": "Honest wish for Bramwell to give him a real harbor firewall he can carry home to South Carolina",
                    },
                    "needs": ["Draw an unmistakable constitutional line at 10:30 AM protecting American harbors permanently"],
                    "intentions": "Review his Article Eleven ultimatum cleanly with Owen Gallagher before turning in.",
                    "internal_monologue": "I respect Beatrice Ashworth turning down dirty money, and I respect Clara Reid beating Washington clean. Still, Charleston's trustees want iron ink barring British votes off South Carolina wharves, and tomorrow at ten-thirty I lay Article Eleven straight on the oak.",
                    "offscreen_activity": "At the Blue Ridge Inn, Graham Pinckney and Owen Gallagher finalize Charleston's formal Article Eleven Coastal Sovereignty Ultimatum ahead of Saturday's 10:30 AM caucus.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\n"
                "January snow settles bright beyond frosted glass while oak coals warm the hearth. Unshielded CLARA curls her warm fingers beneath Damian's palm on the wooden sill, dry amusement touching her smile.\n\n"
                "CLARA\n"
                "Beats every parlor trick you ever pulled by a country mile, Mr. Halvorsen. Did you see Simon Pritchard set his navy passport right beside that Earl Grey saucer without creasing a single Savile Row cuff? One hundred and sixty-nine consecutive turns without forcing a living soul, and two separate syndicates put themselves in handcuffs strictly because honest county clerks and truck drivers refused to stay quiet.\n\n"
                "She turns cleanly from the frosted pane, resting one warm hand lightly against Damian's dark wool collar.\n\n"
                "CLARA\n"
                "And admit you nearly laughed aloud downstairs when Beatrice Ashworth caught Henrik glancing at his ledger shelf before he even opened his mouth. That woman has the exact same stubborn spine as Vivienne Hargrave. Neither of them wants a patron; they both want fair ground where real craft stands on its own weight.\n\n"
                "Her smile steadies by half a degree, candid and clear-eyed in amber hearthlight.\n\n"
                "CLARA\n"
                "Which is why tomorrow at ten-thirty cannot turn into a shouting match between Charleston and Kent. Owen Gallagher is not playing petty politics; thirty days ago Hugh Albury nearly stripped St. Michaels's seawall from offshore. And Beatrice is not hunting American docks; she needs honest institutional parity so UK National Heritage approves her four-hundred-twenty-thousand-pound roof match cleanly before April.\n\n"
                "CLARA\n"
                "Every single piece of our winter taught us the exact same lesson, Damian: nobody trusts a room where one hand holds all the locks. Tomorrow we listen to Graham Pinckney take his hardest swing without flinching, and then we walk them out onto our eighty-four-acre snow trail where Kent's rootstock actually met Virginia soil in eighteen sixty-four.\n\n"
                "She rises smoothly onto her toes, meeting Damian's mouth in one slow, unhurried kiss wholly free of haste or armor. Drawing back half an inch, she reaches past his dark linen cuff and clicks the brass bedside lamp cleanly dark. "
                + sc("M", "pc_damian", "pc_damian", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "anchored_158_beat_sensual_devotion -> quiet_169_beat_chosen_stillness"}, "Damian and unshielded Clara share crisp HBO fade-to-black stillness across 169 unbroken zero-compulsion turns")
                + " "
                + sc("M", "person_or_agent", "npc_clara", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "deep_chosen_sensual_certainty -> grounded_unhurried_eve_calm"}, "Clara clicks the bedside lamp dark cleanly ahead of Saturday's 7-house constitutional caucus")
                + "\n\n"
                "CLARA\n"
                "Until sunrise, though, Westminster and Charleston both stay outside that oak latch. Leave tomorrow's gavel in the snow, Damian, and come to bed.\n\n"
                "Amber coals glow low across dark walnut floorboards as the room falls quiet.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "After a quiet, grounded Friday night across 169 unbroken zero-compulsion turns, Saturday morning's 10:30 AM seven-house caucus convenes inside Founders' Archive Reading Room with Graham Pinckney and Owen Gallagher arriving armed for a constitutional stand.",
            "prompt": "Step into Founders' Archive Reading Room at 10:30 AM Saturday morning beside unshielded Clara, Henrik, Vivienne Hargrave, and Beatrice Ashworth as Rotating Chair Margaret Fenwick gavels all seven American houses to order.",
        },
    }

    # =========================================================================
    # BEAT 234: Three Against Three (Saturday, Jan 30, 2027 | 10:30 AM) [PLANTS NEW TRIGGER #1]
    # =========================================================================
    move_234 = (
        "Twelve hours across the fade-to-black to ten-thirty crisp Saturday morning inside "
        "Founders' Archive Reading Room beside Vault Two's untouched herbarium tray and County "
        "Asset Tag four-oh-nine, I stand motionless behind Henrik with open hands and zero "
        "compulsion across one hundred and seventy consecutive beats. Watching Rotating Chair "
        "Margaret Fenwick gavel all seven American coastal houses to order with Eleanor Marsh, "
        "Charleston's Graham Pinckney, and St. Michaels's Owen Gallagher sitting in person while "
        "Savannah, Cape May, and Wilmington glow live on screen opposite unshielded Clara, "
        "Vivienne Hargrave, and Beatrice Ashworth, I hold dead still as Owen Gallagher and Graham "
        "Pinckney bring the three-to-three deadlock straight to a constitutional boil."
    )
    beat_234 = {
        "turn_metadata": {
            "beat_id": 234,
            "scene_title": "Three Against Three",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-01-30T10:30:00Z",
            "in_world_day_label": "Saturday, Jan 30, 2027 | 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "12 hours",
            "calendar_check": "Advances monotonically +12h from 2027-01-29T22:30:00Z (Beat 233) to 2027-01-30T10:30:00Z; grounded inside Founders' Archive Reading Room.",
            "why_cut_here": "Brings the 3-3 coastal governance clash into white-hot on-screen friction and plants Season 4 Act III's first tightly plotted conditional trigger (`trg_charleston_coastal_veto_walkout_ultimatum`), giving Pinckney, Gallagher, and Beatrice sharp, mutually legitimate dilemmas.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Graham Pinckney and Owen Gallagher want ironclad immunity barring any English trustee from voting on American harbors; Beatrice wants real equal treaty standing so UK National Heritage approves Kent's £420,000 roof match; Fenwick and Marsh want unanimity before Westminster freezes Feb 2.",
                    "what_if_they_fail": "Charleston, Savannah, and St. Michaels withhold Tuesday ratification, fracturing the council and triggering Kew's Clause Nine reversion.",
                    "why_now": "Only three days remain until Tuesday, February 2's 10:00 AM Crown Compliance Bench.",
                },
                "value_charge_flip": "council_cohesion: deadlocked_3_to_3 -> article_eleven_ultimatum_served",
                "active_opposition_and_clock": "NEW Trigger `trg_charleston_coastal_veto_walkout_ultimatum` (72h floor expiring Tue Feb 2 10:00 AM); Beltsville Sunday 5:00 PM cutoff; Feb 2 Westminster unanimity demand.",
                "someone_behaves_badly": "Graham Pinckney slams Charleston's silver cane sharply beside his brass seal, cutting across Eleanor Marsh's Baltimore defense to invoke Article Eleven's coastal walkout ultimatum aloud.",
            },
            "core_problem": "Breaking a legitimate three-against-three constitutional impasse where every faction speaks from real earned scars rather than cartoon stubbornness.",
            "pressure_and_dilemma": "Forcing Kent onto a single undifferentiated council fractures American harbor sovereignty; reducing Kent to a powerless guest destroys Beatrice's UK Heritage roof match and triggers Kew Clause Nine.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_START),
            "who_knows_what": {
                "npc_owen_gallagher": {
                    "knows": [
                        "Bramwell Crossing saved St. Michaels's charter cleanly in Nassau one month ago without coercing a soul",
                        "Even so, his Maryland trustees will not ratify any single-chamber charter allowing a British trustee to vote on American municipal bonds or harbor deeds",
                    ],
                    "falsely_believes": [
                        "That Kent's Eighth Seat automatically grants British voting standing over American coastal docks",
                    ],
                    "hides": [
                        "Deep personal reluctance standing against Clara Reid and Eleanor Marsh after all they did for St. Michaels",
                    ],
                    "must_not_know": [
                        "That Clara and Vivienne already drafted a Dual-Chamber structure separating American harbor votes from equal Transatlantic Botanical Commons parity",
                    ],
                },
                "npc_graham_pinckney": {
                    "knows": [
                        "Invoking Article Eleven's 72-Hour Coastal Sovereignty Ultimatum forces Bramwell Crossing and Kent to deliver an ironclad constitutional firewall barring English votes on American harbors before Tuesday 10:00 AM, or Charleston and Savannah walk",
                    ],
                    "falsely_believes": [
                        "That Beatrice Ashworth will refuse any harbor firewall out of English institutional pride",
                    ],
                    "hides": [
                        "Genuine pressure from four nervous Battery trustees back in South Carolina",
                    ],
                    "must_not_know": [
                        "That Thames & Solent's London partners are about to drop a hostile 'British encroachment' tabloid brief into Charleston's local press by Monday",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "She will not accept second-class guest status that fails UK National Heritage's April 1 matching panel",
                        "Hearing Owen Gallagher describe Bay Street's seawall trauma makes his opposition suddenly human rather than parochial",
                    ],
                    "falsely_believes": [
                        "That Charleston's Article Eleven ultimatum means American houses want to lock Kent out permanently",
                    ],
                    "hides": [
                        "Unexpected flash of respect for Owen Gallagher speaking plainly about his town's scar",
                    ],
                    "must_not_know": [
                        "What exact Dual-Chamber charter architecture Clara is about to show them along the snowy springhouse trail at 4:15 PM",
                    ],
                },
            },
            "cause_and_effect": "Beat 233 (Clara and Damian prepared calmly overnight for Saturday's caucus) -> Because Owen Gallagher voices St. Michaels's real post-Nassau scar and Graham Pinckney serves Charleston's formal Article Eleven Ultimatum -> `trg_charleston_coastal_veto_walkout_ultimatum` activates live, forcing Clara to take both factions out onto the 1864 springhouse soil at 4:15 PM to bridge them.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Being a cowardly villain obstructing the heroes.",
                    "original_chosen_reaction": "Speaking quietly and candidly straight to Clara, honoring everything Bramwell did for St. Michaels while refusing on principle to hand any offshore seat power over Maryland seawalls.",
                    "new_light_reframe": "Makes the Nay bloc deeply human, credible, and impossible to dismiss cheaply.",
                    "voice_fingerprint_check": "Plainspoken Chesapeake waterman-trustee honesty.",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Storming out of the building forever without listening.",
                    "original_chosen_reaction": "Serving a sharp, legally structured Article Eleven ultimatum that explicitly states WHAT firewall would earn Charleston's vote, keeping the door open strictly on hard terms.",
                    "new_light_reframe": "Turns Pinckney's pride into an actual constitutional challenge Clara can solve through craft.",
                    "voice_fingerprint_check": "Crisp Charleston Battery patrician legal cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "170 unbroken zero-compulsion turns; calm eye recognizing Pinckney's Article Eleven ultimatum actually gave Clara the exact legal door she needed.",
                    "whole_life_pressure": "Keeping the afternoon snow trail clear for a four-fifteen walk beside the 1864 springhouse stone.",
                    "sensory_perceptions": {
                        "sight": "Seven gleaming brass coastal seals arranged opposite Beatrice's plain silver Kew specimen tin.",
                        "hearing": "Graham Pinckney's silver cane striking oak sharp beside Charleston's brass seal.",
                        "touch_and_kinesthetics": "Warm brass rail behind his empty hands.",
                        "smell": "Old cedar bindings and cold overcoat wool.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing in this same room in December when Charleston's severance motion lost 2-4."],
                    "emotions": {
                        "surface_emotion": "Still, watchful poise",
                        "hidden_underlying_emotion": "Quiet admiration hearing Owen Gallagher speak from genuine civic duty rather than fear",
                    },
                    "needs": ["Let Clara break the room's deadlock by moving everyone out of committee walls onto the 1864 springhouse trail"],
                    "intentions": "Stand steady behind Henrik while Clara calls a four-fifteen afternoon recess at the springhouse culvert.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Fresh memory of Bay Street holding St. Michaels's seawall hostage over New Year's.",
                    "whole_life_pressure": "St. Michaels's Maryland municipal bond pool final closing hits Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Clara Reid listening to him without a trace of condescension.",
                        "hearing": "Eleanor Marsh holding her tongue respectfully instead of lecturing him like old Baltimore.",
                        "touch_and_kinesthetics": "Calloused fingers clasped tight over his leather notebook.",
                        "smell": "Coffee and damp cedar.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Signing Hugh Albury's coerced attornment in Nassau while his hands shook."],
                    "emotions": {
                        "surface_emotion": "Quiet, stubborn candor",
                        "hidden_underlying_emotion": "Genuine hope Clara actually hears what he is asking for",
                    },
                    "needs": ["Protect St. Michaels from ever answering to a foreign voting seat over Maryland docks"],
                    "intentions": "State St. Michaels's boundary plainly and hear whether Bramwell can wall off harbor authority cleanly.",
                    "internal_monologue": "I am not Victor Delacroix, and I hate voting against Clara Reid. Yet nobody who did not watch Bay Street put a foreclosure knife against their own town's seawall understands why St. Michaels needs an iron wall before signing England onto this table.",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Charleston Battery autonomy mixed with fierce determination not to be lectured by Baltimore.",
                    "whole_life_pressure": "Answering to four hardheaded Charleston trustees watching Tuesday's docket closely.",
                    "sensory_perceptions": {
                        "sight": "Eleanor Marsh stiffening half an inch when he cuts across her sentence.",
                        "hearing": "Savannah's Lydia Brennan backing his firewall requirement live over speakerphone.",
                        "touch_and_kinesthetics": "Heavy silver cane ferrule firm against oak floorboards.",
                        "smell": "Old parchment and winter sleet.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Expelling Victor Delacroix on Christmas night to keep Charleston's wharf local."],
                    "emotions": {
                        "surface_emotion": "Bristling patrician steel",
                        "hidden_underlying_emotion": "Pragmatic readiness to deal IF Clara puts an iron harbor firewall in black ink",
                    },
                    "needs": ["Serve Article Eleven cleanly so neither Annapolis nor London tries to paper over Charleston's vote"],
                    "intentions": "Docket his 72-hour Coastal Sovereignty Ultimatum and challenge Clara to produce real constitutional paper.",
                    "internal_monologue": "There it sits on the oak in plain English: Article Eleven. Give Charleston, Savannah, and St. Michaels an unbreakable firewall keeping English votes off American wharves while proving Alexandria lifts quarantine Sunday, or our ink stays dry Tuesday.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought English dignity refusing ceremonial handouts while listening closely to Owen Gallagher's honesty.",
                    "whole_life_pressure": "UK National Heritage's April 1 matching panel sitting over her storm-damaged 1840s rafters.",
                    "sensory_perceptions": {
                        "sight": "Owen Gallagher meeting her eyes without bluster or malice.",
                        "hearing": "Pinckney's cane cracking sharp onto oak.",
                        "touch_and_kinesthetics": "Plain silver Kent specimen tin cool beside her wrist.",
                        "smell": "Dry rag paper and cedar.",
                        "taste": "Crisp tea.",
                    },
                    "triggered_memories": ["Standing in her Kent herbarium watching November rain drip past warped iron glazing bars."],
                    "emotions": {
                        "surface_emotion": "Crisp, formidable composure",
                        "hidden_underlying_emotion": "Sudden clarity realizing Gallagher's wall does not actually conflict with Kent's botanical parity",
                    },
                    "needs": ["Defend equal botanical treaty parity firmly while accepting Clara's afternoon trail invitation"],
                    "intentions": "Refuse guest status flatly, acknowledge Gallagher's harbor point respectfully, and agree to meet at the springhouse at 4:15 PM.",
                    "internal_monologue": "Listen to Mr. Gallagher, not Mr. Pinckney's cane. He does not begrudge Kent our botanical lineage; he refuses to let another overseas board touch his town's seawall. If Miss Reid actually knows how to separate those two gavels cleanly, I will walk through Virginia snow to read it.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded calm recognizing this heated clash is the exact forge needed to build a lasting charter.",
                    "whole_life_pressure": "Bringing both Pinckney and Beatrice out to the 1864 springhouse trail at 4:15 PM before positions calcify.",
                    "sensory_perceptions": {
                        "sight": "Margaret Fenwick looking strained behind her gavel as Eleanor Marsh holds her temper cleanly.",
                        "hearing": "Lydia Brennan confirming Savannah stands with Pinckney's firewall clause.",
                        "touch_and_kinesthetics": "Folded Dual-Chamber charter outline warm inside her coat pocket.",
                        "smell": "Old ink and winter frost.",
                        "taste": "Clear resolve.",
                    },
                    "triggered_memories": ["Standing on Beat 1's rainy steps knowing real agreements happen when both sides drop the bluff."],
                    "emotions": {
                        "surface_emotion": "Steady archival command",
                        "hidden_underlying_emotion": "Quiet confidence that the Dual-Chamber bridge answers every honest objection in this room",
                    },
                    "needs": ["Pause the indoor shouting match cleanly and convene Pinckney, Gallagher, Vivienne, and Beatrice on the 1864 springhouse trail at 4:15 PM"],
                    "intentions": "Accept Pinckney's Article Eleven filing respectfully without forcing a vote and invite the key voices onto the snowy trail at 4:15 PM.",
                    "internal_monologue": "Nobody walks out of this reading room bitter today. Pinckney just put Charleston's exact line on paper, Owen gave us the honest heart behind it, and Beatrice heard him. Four-fifteen by the eighteen sixty-four springhouse stone, we put two chambers onto the table.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_russell_dalton",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet working-class pride walking his clear creek fenceline alongside Mayor Genevieve Odom.",
                    "whole_life_pressure": "Deciding cleanly whether to sign Mayor Odom's market-rate municipal creek-buffer stewardship contract now that Martha-Anne's oncology scan held clear.",
                    "sensory_perceptions": {
                        "sight": "Clean snow covering his lower creek verge beside Bramwell's 312 orange municipal stakes.",
                        "hearing": "Mayor Odom laughing dryly over his stubborn fence measurements.",
                        "touch_and_kinesthetics": "Heavy leather work gloves gripping cedar posts.",
                        "smell": "Cold pine and wet bark.",
                        "taste": "Thermos coffee.",
                    },
                    "triggered_memories": ["Walking out of Magistrate Fletcher's courtroom holding his permanent Clause 11 rescission."],
                    "emotions": {
                        "surface_emotion": "Grounded Blue Ridge steadiness",
                        "hidden_underlying_emotion": "Deep relief knowing both his wife's scan and his ninety-nine-year creek water are safe",
                    },
                    "needs": ["Review every buffer-strip boundary line honestly before signing Mayor Odom's public contract"],
                    "intentions": "Walk the lower springhouse verge with Mayor Odom this afternoon right where Clara's delegation will spot them.",
                    "internal_monologue": "No Roanoke patent sharks, no hilltop charity, just honest county wages for keeping Mill Creek's buffer clean. Genevieve wants to walk the lower wire line around four; let us check every cedar post in daylight.",
                    "offscreen_activity": "Down along Mill Creek's lower fenceline, Russell Dalton walks his snow-cleared buffer strip with Mayor Genevieve Odom reviewing the market-rate municipal watershed stewardship contract.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - MORNING\n\n"
                "Seven brass coastal seals circle Clara's oak table beside Vault Two's steel rail. MARGARET FENWICK presides opposite ELEANOR MARSH, GRAHAM PINCKNEY, OWEN GALLAGHER, VIVIENNE HARGRAVE, BEATRICE ASHWORTH, unshielded CLARA, HENRIK, and Damian as Savannah, Cape May, and Wilmington glow live on screen.\n\n"
                "OWEN GALLAGHER\n"
                "Look straight at me before anyone votes, Clara. Bramwell Crossing saved St. Michaels in Nassau without forcing one mind, and I owe you honest words. Thirty days ago a foreign board put a six-point-four-million-dollar knife against my town's seawall. My local trustees will NOT sign a single-chamber charter handing an English seat voting power over Maryland docks or bonds. St. Michaels stays Nay.\n\n"
                "ELEANOR MARSH\n"
                "That is not what Dr. Ashworth asked for, Owen! Without Kent's eighteen sixty-four pressing, Washington would still hold Vivienne's glasshouse!\n\n"
                "GRAHAM PINCKNEY slams his silver cane sharply onto oak floorboards, cutting clean across Marsh.\n\n"
                "GRAHAM PINCKNEY\n"
                "Lower your Baltimore gavel, Eleanor; you hold one vote out of seven! Charleston seconds St. Michaels, and Savannah stands beside us three to three. Under Article Eleven of our Nassau rotating compact, I hereby serve a formal seventy-two-hour Coastal Sovereignty Ultimatum: unless Bramwell and Kent produce an ironclad constitutional firewall barring British votes over American municipal wharves and bonds before Tuesday ten AM, Charleston, Savannah, and St. Michaels withhold ratification! "
                + sc("N", "rule_or_effect", "trg_charleston_coastal_veto_walkout_ultimatum", 75, {"name": "Charleston Article Eleven Coastal Sovereignty Ultimatum (72-Hour Floor)", "activation_status": "active", "targets": ["pc_damian", "npc_clara", "npc_graham_pinckney", "npc_margaret_fenwick", "npc_eleanor_marsh", "npc_owen_gallagher", "npc_beatrice_ashworth"], "cooldown_or_timer_hours": 72, "condition": "Served Jan 30 by Charleston's Graham Pinckney backed by St. Michaels and Savannah: unless Bramwell Crossing and Kent execute an ironclad constitutional firewall barring British votes over American municipal harbors and local deeds before Tue Feb 2 at 10:00 AM, the three-house Nay bloc withholds ratification and shatters Westminster's unanimity test.", "exceptions": ["Cannot touch Bramwell's 396 permanent public acres, $700,000 public endowments, or Vault One", "Satisfied permanently by a Dual-Chamber Sovereign Firewall protecting American harbor autonomy while granting Kent equal Botanical Commons parity"], "hard_invariants": ["Zero Halvorsen compulsion permitted on Pinckney, Gallagher, Brennan, or any coastal trustee under Clause Four and trg_hearth_threshold_covenant", "Beatrice Ashworth rejects ceremonial non-voting status that fails UK National Heritage's £420,000 roof matching panel"], "intensity_driver": "season_4_act_3_trigger_1_charleston_article_eleven_ultimatum"}, "Graham Pinckney serves Charleston's formal Article Eleven Coastal Sovereignty Ultimatum locking the 3-3 deadlock ahead of Tuesday's Crown Bench", trigger_id="trg_charleston_coastal_veto_walkout_ultimatum")
                + "\n\n"
                "LYDIA BRENNAN (V.O.)\n"
                "Savannah confirms on record, Margaret. Put real harbor iron in writing, not verbal promises.\n\n"
                "BEATRICE ASHWORTH\n"
                "And hear Kent clearly in return, Mr. Gallagher, Mr. Pinckney: I respect what Bay Street did to your seawall, and I have ZERO interest in voting on American docks. Still, I will NOT accept ceremonial guest status that UK National Heritage's April roof panel throws straight into the bin. Equal treaty standing on our shared Botanical Commons, or Clause Nine stands Tuesday!\n\n"
                "MARGARET FENWICK\n"
                "Three to three, seventy-two hours on Article Eleven, and Westminster demanding unanimity Tuesday. Bramwell holds the seventh voice, Clara; what is your move?\n\n"
                "CLARA\n"
                "Recess this reading room until four-fifteen, Margaret. Put on snow boots, Mr. Pinckney, Mr. Gallagher, Beatrice, and Vivienne. Meet Damian and me beside our eighteen sixty-four springhouse stone; I am going to put two separate chambers onto the snow where nobody loses their roof or their harbor."
            )
        },
        "player_handoff": {
            "active_dilemma": "Graham Pinckney served Charleston's formal 72-hour Article Eleven Coastal Sovereignty Ultimatum backed by Owen Gallagher and Savannah while Beatrice refused ceremonial guest status, locking the council 3-3 with Westminster demanding unanimity on Tuesday.",
            "prompt": "Lead Graham Pinckney, Owen Gallagher, Vivienne Hargrave, Beatrice Ashworth, and unshielded Clara out onto Halvorsen Manor's snow-draped 84-acre springhouse trail at 4:15 PM Saturday afternoon to unveil your Dual-Chamber Transatlantic Charter Amendment.",
        },
    }

    # =========================================================================
    # BEAT 235: Two Greenhouses, One Soil (Saturday, Jan 30, 2027 | 4:15 PM)
    # =========================================================================
    move_235 = (
        "Five hours and forty-five minutes later at four-fifteen crisp Saturday afternoon along "
        "Halvorsen Manor's snow-packed eighty-four-acre north-orchard Public River-Trail Heritage "
        "Easement beside the carved eighteen sixty-four Crown-Admiralty Broad Arrow springhouse "
        "stone, I step quietly aside near the cedar trail post with empty hands and zero "
        "compulsion across one hundred and seventy-one consecutive beats. Pointing mildly down "
        "the frosty slope where sixty-two-year-old Russell Dalton walks his lower fenceline with "
        "Mayor Genevieve Odom measuring honest municipal buffer stakes on his own terms, I let "
        "unshielded Clara and Dr. Vivienne Hargrave lay their Dual-Chamber Transatlantic Charter "
        "Amendment straight across the stone lintel before Graham Pinckney, Owen Gallagher, and "
        "Beatrice Ashworth."
    )
    beat_235 = {
        "turn_metadata": {
            "beat_id": 235,
            "scene_title": "Two Greenhouses, One Soil",
            "location_id": "loc_north_orchard_springhouse_trail",
            "in_world_timestamp": "2027-01-30T16:15:00Z",
            "in_world_day_label": "Saturday, Jan 30, 2027 | 4:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 45 minutes",
            "calendar_check": "Advances monotonically +5h45m from 2027-01-30T10:30:00Z (Beat 234) to 2027-01-30T16:15:00Z; grounded at the 1864 springhouse culvert on Halvorsen Manor's 84-acre public river trail.",
            "why_cut_here": "Delivers the creative constitutional breakthrough (Dual-Chamber Sovereign Firewall: Chamber One = 7 American houses exclusively over American harbors/deeds; Chamber Two = 8 Equal Permanent Transatlantic Seats over the Botanical & Archival Commons) while maintaining realistic resistance: Pinckney refuses instant surrender and demands overnight Charleston trustee review PLUS proof that Alexandria actually lifts USDA quarantine tomorrow at 5:00 PM.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Vivienne want Pinckney, Gallagher, and Beatrice to recognize that separating Chamber One (American Harbor Sovereignty) from Chamber Two (8-Seat Transatlantic Botanical Commons) satisfies every legitimate wound on both continents; Pinckney wants hard verification before committing Charleston.",
                    "what_if_they_fail": "Article Eleven expires Tuesday morning without unanimity, breaking the Rotating Council under Westminster's eyes.",
                    "why_now": "Twenty-four hours before Sunday's 5:00 PM Alexandria closeout and sixty-five hours before Tuesday's Crown Bench.",
                },
                "value_charge_flip": "deadlock: binary_collision -> structural_bridge_under_test",
                "active_opposition_and_clock": "Charleston Article Eleven 72h Ultimatum (66h left); Beltsville Sunday 5:00 PM federal cutoff (24h 45m left); Feb 2 Crown Bench.",
                "someone_behaves_badly": "Graham Pinckney refuses to shake Beatrice's offered hand on the snowy trail, telling her bluntly Charleston does not sign warm feelings before Alexandria cuts yellow federal plastic off Alderbrook's gate tomorrow.",
            },
            "core_problem": "Proving that real institutional craft can divide authority cleanly so neither American harbor sovereignty nor English botanical parity ever threatens the other.",
            "pressure_and_dilemma": "The Dual-Chamber Amendment genuinely moves Owen Gallagher and satisfies Beatrice's UK Heritage criteria, yet Graham Pinckney ties Charleston's final signature strictly to Sunday 5:00 PM's federal closeout AND his Battery trustees' scrutiny.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_WITH_CHARLESTON),
            "who_knows_what": {
                "npc_owen_gallagher": {
                    "knows": [
                        "Under Chamber One of Clara's Dual-Chamber Amendment, ONLY the seven American houses ever vote on American wharves, local municipal bonds, county vaults, or harbor charters -- Kent holds zero standing there permanently",
                        "Under Chamber Two, Ashworth Herbarium of Kent holds full equal voting parity (one of eight) strictly over the Transatlantic Open-Prior-Art Botanical Commons and shared archival science",
                    ],
                    "falsely_believes": [
                        "That once Charleston's trustees read Chamber One's ironclad harbor firewall, Graham Pinckney will easily carry South Carolina",
                    ],
                    "hides": [
                        "Deep, genuine relief seeing a clean institutional blueprint that heals his post-Nassau fear without punishing Kent",
                    ],
                    "must_not_know": [
                        "That Thames & Solent's London partners are about to leak an anti-British smear brief into Charleston's local papers",
                    ],
                },
                "npc_graham_pinckney": {
                    "knows": [
                        "Chamber One's black-letter exclusion of British votes from American harbor deeds answers his Article Eleven firewall requirement cleanly on paper",
                        "Below the slope, sixty-two-year-old Russell Dalton is walking his clear creek fenceline freely beside Mayor Odom, proving Bramwell's open stewardship actually works in winter mud",
                    ],
                    "falsely_believes": [
                        "That his Charleston Battery trustees will only have dry constitutional clauses to weigh tomorrow night",
                    ],
                    "hides": [
                        "Grudging admiration for Clara Reid's constitutional craftsmanship, which he refuses to let soften his Charleston bargaining posture prematurely",
                    ],
                    "must_not_know": [
                        "That London arbitrageurs are targeting his Charleston trustees through local tabloid leaks before Monday night",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Full equal voting parity and rotating co-chairmanship on Chamber Two's eight-seat Transatlantic Botanical & Archival Commons satisfies UK National Heritage's matching panel cleanly without touching American docks or taking a cent of Halvorsen money",
                    ],
                    "falsely_believes": [
                        "That once Examiner Lindholm lifts USDA quarantine tomorrow at 5:00 PM, Charleston will have zero remaining grounds to balk",
                    ],
                    "hides": [
                        "Warm quiet joy realizing Kent's 1840s glasshouse roof can actually be saved through pure open-commons honor",
                    ],
                    "must_not_know": [
                        "That Thames & Solent's surviving London directors hold a hidden £180,000 commercial lien inside Kent's local land registry",
                    ],
                },
            },
            "cause_and_effect": "Beat 234 (Pinckney served Article Eleven's 72-hour ultimatum locking the reading room 3-3) -> Because Clara and Vivienne bring both factions onto the snowy 1864 springhouse stone to unveil the Dual-Chamber Transatlantic Charter Amendment -> Owen Gallagher bends visibly toward Aye and Beatrice approves Chamber Two, while Pinckney withholds Charleston's ink pending tomorrow's 5:00 PM Alexandria quarantine dismissal and trustee review.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Instantly beaming, shaking Beatrice's hand, and declaring Charleston votes Aye on the spot.",
                    "original_chosen_reaction": "Pocketing the crisp Dual-Chamber draft coldly, acknowledging its legal workmanship without shaking hands yet, and tying Charleston's final ink strictly to Examiner Lindholm's 5:00 PM Sunday gavel and his own Battery trustees.",
                    "new_light_reframe": "Maintains real political friction straight into Sunday and Monday rather than folding a formidable coastal elder in five minutes.",
                    "voice_fingerprint_check": "Dry Charleston appellate reserve ('written firewall', 'Battery trustees', 'yellow plastic').",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Getting offended when Pinckney refuses her handshake.",
                    "original_chosen_reaction": "Lowering her gloved hand smoothly with wry English poise, telling Pinckney she respects a man who reads the fine print before signing.",
                    "new_light_reframe": "Shows earned adult dignity between two sharp elders.",
                    "voice_fingerprint_check": "Crisp Linnean candor with zero fragile ego.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "171 straight zero-compulsion turns; quiet pride watching Russell Dalton walk his own creek line below while Clara lays down real constitutional craft.",
                    "whole_life_pressure": "Driving back east to Alexandria tomorrow afternoon for Examiner Lindholm's 4:45 PM final closeout.",
                    "sensory_perceptions": {
                        "sight": "Carved 1864 Crown Broad Arrow stone gleaming beside Clara's crisp two-chamber vellum draft.",
                        "hearing": "Mill Creek rushing cold beneath shelf ice while Russell Dalton waves briefly uphill toward Mayor Odom.",
                        "touch_and_kinesthetics": "Rough cedar trail post dry beneath his gloved fingers.",
                        "smell": "Pine needles, snow, and wet limestone.",
                        "taste": "Crisp mountain cold.",
                    },
                    "triggered_memories": ["Standing on this exact snowy trail with Henrik three weeks ago watching a neighbor wave instead of hurrying past an iron gate."],
                    "emotions": {
                        "surface_emotion": "Quiet, grounded steadiness",
                        "hidden_underlying_emotion": "Deep satisfaction watching Owen Gallagher's shoulders ease the instant he reads Chamber One's harbor firewall",
                    },
                    "needs": ["Keep everyone steady through tomorrow's 5:00 PM federal closeout so Pinckney gets his concrete proof"],
                    "intentions": "Let Clara and Vivienne close the trail briefing and prepare for tomorrow's drive to Alexandria.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded archival command turning a bitter binary tie into clean constitutional geometry.",
                    "whole_life_pressure": "Sending certified copies of the Dual-Chamber text to Annapolis, Baltimore, Cape May, Savannah, and Wilmington tonight.",
                    "sensory_perceptions": {
                        "sight": "Owen Gallagher tracing Clause Two of Chamber One twice with his thumb.",
                        "hearing": "Pinckney refusing Beatrice's premature handshake with dry honesty.",
                        "touch_and_kinesthetics": "Cold wind brushing her unshielded neck above dark wool.",
                        "smell": "Wet stone and winter pine.",
                        "taste": "Clean frost.",
                    },
                    "triggered_memories": ["Watching Evelyn Reid's 1864 and 1865 riders solve conflicts by pairing boundaries with reciprocity."],
                    "emotions": {
                        "surface_emotion": "Clear-eyed poise",
                        "hidden_underlying_emotion": "Quiet thrill sensing St. Michaels just moved from Nay toward Aye",
                    },
                    "needs": ["Get Pinckney and Gallagher clean copies for overnight board review and crush federal quarantine tomorrow at 5:00 PM"],
                    "intentions": "Hand out crisp signed drafts and hold everyone strictly to tomorrow's Alexandria proof.",
                    "internal_monologue": "Owen Gallagher just stopped fighting us. Graham Pinckney did not shake hands yet, which means he is taking every single clause seriously enough to read it line by line with Charleston tonight. Now beat Sunday five o'clock.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Practical Tidewater craft anchoring abstract treaty law straight onto real soil and stone.",
                    "whole_life_pressure": "Twenty-four hours until Beltsville's viability readout frees her Alderbrook cold-frames.",
                    "sensory_perceptions": {
                        "sight": "Fourteen yards downhill, Russell Dalton checking municipal cedar stakes with unbought dignity.",
                        "hearing": "Beatrice confirming Chamber Two qualifies Kent cleanly for UK Heritage matching grants.",
                        "touch_and_kinesthetics": "Heavy winter boots planted solid in packed snow.",
                        "smell": "Cold creek water and spruce.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Julian Brooks's dual chromatograph proving 99.6% Kent basal identity plus fifteen novel Virginia frost markers."],
                    "emotions": {
                        "surface_emotion": "Solid, unsentimental resolve",
                        "hidden_underlying_emotion": "Genuine warmth watching Beatrice finally see an honest path to save Kent's 1840s roof",
                    },
                    "needs": ["Keep Chamber Two strictly botanical and scientific so neither coast fears overreach"],
                    "intentions": "Co-present Chamber Two beside Clara and meet Pinckney's bluntness squarely.",
                    "internal_monologue": "Chamber One belongs wholly to seven American harbors; Chamber Two belongs equally to all eight houses guarding our shared Botanical Commons. Even Graham Pinckney cannot poke a hole in that masonry.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Enormous relief finding an ironclad legal wall that protects St. Michaels without forcing him to betray Clara.",
                    "whole_life_pressure": "Phoning St. Michaels's seven local trustees tonight to walk them through Chamber One line by line.",
                    "sensory_perceptions": {
                        "sight": "Black-letter text reading 'Chamber One exercises sole, non-delegable jurisdiction over American municipal deeds, wharves, and local bonds.'",
                        "hearing": "Mill Creek rushing cleanly past Russell Dalton's freed orchard fence.",
                        "touch_and_kinesthetics": "Cold vellum steady between gloved hands.",
                        "smell": "Snow and cedar.",
                        "taste": "Clean cold air.",
                    },
                    "triggered_memories": ["Standing on Nassau's quay holding St. Michaels's rescued mahogany charter box."],
                    "emotions": {
                        "surface_emotion": "Sober, brightening scrutiny",
                        "hidden_underlying_emotion": "Deep gratitude toward Clara for actually listening to St. Michaels's wound instead of bulldozing past it",
                    },
                    "needs": ["Review Chamber One with St. Michaels's trustees tonight so he can move cleanly to Aye"],
                    "intentions": "Tell Clara plainly he is taking this draft straight to St. Michaels's trustees tonight.",
                    "internal_monologue": "Sole, non-delegable jurisdiction over American wharves and bonds. Zero foreign gavel on Maryland stone, while Kent gets real equal standing on the plant commons. My trustees will vote Aye on this before sunrise Monday.",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Old-school Charleston legal caution refusing to surrender leverage before every condition clears.",
                    "whole_life_pressure": "Knowing his Battery trustees still bristle whenever London's name hits a Charleston docket.",
                    "sensory_perceptions": {
                        "sight": "Beatrice lowering her unshaken gloved hand without a flicker of petty offense.",
                        "hearing": "Owen Gallagher clearly leaning toward Aye beside him.",
                        "touch_and_kinesthetics": "Folded Dual-Chamber amendment crisp inside his wool breast pocket.",
                        "smell": "Cold limestone and damp wool.",
                        "taste": "Winter frost.",
                    },
                    "triggered_memories": ["Seeing three hundred ninety-six permanent public acres staked clean across Bramwell's valley."],
                    "emotions": {
                        "surface_emotion": "Flinty Charleston reserve",
                        "hidden_underlying_emotion": "Reluctant respect realizing Clara just engineered a real way through Article Eleven",
                    },
                    "needs": ["Test Chamber One against Charleston's local counsel tonight AND see Examiner Lindholm lift USDA quarantine tomorrow"],
                    "intentions": "Decline premature handshakes, keep Article Eleven live until Alexandria rules Sunday, and promise honest trustee review.",
                    "internal_monologue": "Clever archivist. Chamber One locks English fingers permanently off Wharf Fourteen while giving Kent real botanical parity. Still, Charleston signs zero paper while federal plastic hangs on Virginia glass. Show me Lindholm's gavel at five o'clock tomorrow first.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_patricia_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Exact federal administrative diligence monitoring Beltsville's 72-hour frost-alkaloid viability assay.",
                    "whole_life_pressure": "Preparing her comprehensive Sunday 4:45 PM closeout order incorporating both AUSA Kenneth Delgado's criminal indictment and Beltsville's lab readout.",
                    "sensory_perceptions": {
                        "sight": "Preliminary 48-hour Beltsville germination curves glowing bright green on her secure federal terminal.",
                        "hearing": "Quiet Saturday hum of the Alexandria annex hallway.",
                        "touch_and_kinesthetics": "Red fountain pen tapping softly beside AUSA Delgado's sealed felony indictment return.",
                        "smell": "Desk paper and hot green tea.",
                        "taste": "Green tea.",
                    },
                    "triggered_memories": ["Vivienne Hargrave standing dry-eyed accepting her Monday six-day quarantine without losing composure."],
                    "emotions": {
                        "surface_emotion": "Impartial judicial readiness",
                        "hidden_underlying_emotion": "Quiet professional satisfaction seeing open prior art and honest criminal enforcement converge cleanly",
                    },
                    "needs": ["Receive Beltsville's final 72-hour stamped certificate by Sunday 3:30 PM ahead of her 4:45 PM sitting"],
                    "intentions": "Prepare clean final dismissal orders vacating USDA Rule 14-C quarantine the exact minute Beltsville certifies.",
                    "internal_monologue": "Forty-eight-hour Beltsville viability curves are already hitting peak minus-twelve protein expression, Diane Kellerman filed mandatory withdrawal, and Richmond DOJ indicted both principals. Provided seventy-two-hour confirmation holds tomorrow afternoon, Docket Twenty-Seven-B-S-Fourteen closes with prejudice before five.",
                    "offscreen_activity": "In Alexandria, Examiner Patricia Lindholm reviews preliminary positive 48-hour USDA Beltsville viability curves alongside Richmond DOJ's felony indictment returns ahead of Sunday's 4:45 PM final closeout.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NORTH-ORCHARD SPRINGHOUSE TRAIL - LATE AFTERNOON\n\n"
                "Cold sun slants across snow above Mill Creek, where RUSSELL DALTON walks his freed fenceline beside MAYOR ODOM. At the carved 1864 Broad Arrow stone, unshielded CLARA and VIVIENNE HARGRAVE flatten a crisp parchment before GRAHAM PINCKNEY, OWEN GALLAGHER, BEATRICE ASHWORTH, and Damian.\n\n"
                "CLARA\n"
                "Look downhill first, gentlemen. Sixty-two-year-old Russell Dalton walked out of court free of Roanoke's hooks without taking a dime of Halvorsen charity, and today he is walking his own fence on his own time deciding whether to contract with Bramwell's public watershed board. Now read the Dual-Chamber Transatlantic Charter Amendment Dr. Hargrave and I drafted beside this eighteen sixty-four stone.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Chamber One: The Seven-House American Harbor and Municipal Sovereignty Bench. Seven American seats ONLY. Sole, non-delegable authority over American wharves, local municipal bonds, county vaults, and coastal charters. Neither London nor Kent can ever cast a single vote touching Charleston Wharf Fourteen or St. Michaels's seawall. "
                + sc("W", "object", "obj_dual_chamber_transatlantic_amendment", 75, {"functional_or_digital_state": "drafted_and_presented_at_1864_springhouse_stone_separating_7_american_harbor_seats_from_8_botanical_commons_seats"}, "Clara Reid and Vivienne Hargrave unveil the Dual-Chamber Transatlantic Charter Amendment at the 1864 springhouse stone")
                + "\n\n"
                "CLARA\n"
                "Chamber Two: The Eight-House Transatlantic Botanical and Archival Commons Council. Ashworth Herbarium of Kent enters as a permanent, equal Eighth Seat with full voting parity, rotating botanical co-chairmanship, and shared scientific stewardship over our USPTO and Kew Open-Prior-Art Commons.\n\n"
                "OWEN GALLAGHER traces Clause Two slowly with a gloved thumb, tension visibly easing across his shoulders.\n\n"
                "OWEN GALLAGHER\n"
                "Sole, non-delegable jurisdiction over American wharves and municipal bonds? No foreign vote anywhere near St. Michaels's seawall, while Kent gets real equal standing over the shared plant commons? Clara, I am phoning my seven Maryland trustees tonight; that is craftsmanship I can carry home. "
                + sc("M", "person_or_agent", "npc_owen_gallagher", 50, {"emotional": "quiet_stubborn_candor -> relieved_earned_openness", "knowledge_gained": "chamber_one_permanently_bars_foreign_votes_from_american_harbors_and_bonds"}, "Owen Gallagher sees Chamber One's ironclad harbor firewall and commits to presenting it favorably to St. Michaels's trustees")
                + "\n\n"
                "BEATRICE ASHWORTH\n"
                "Equal treaty parity on Chamber Two satisfies UK National Heritage's April roof matching panel completely without touching one Virginia penny or one American dock. I will withdraw Clause Nine reversion Tuesday on these exact terms, Mr. Pinckney.\n\n"
                "Beatrice extends her gloved hand cleanly. GRAHAM PINCKNEY slips Clara's draft crisp inside his wool coat without taking her palm.\n\n"
                "GRAHAM PINCKNEY\n"
                "Save handshakes for ink, Dr. Ashworth. Admirably drafted firewall, Miss Reid, and not a bad piece of Virginia law. Still, Article Eleven stays live until my Charleston Battery trustees read every comma AND until Examiner Patricia Lindholm actually cuts yellow federal plastic off Dr. Hargrave's glasshouse tomorrow at five PM. Beat Washington first, then bring me your parchment Monday."
            )
        },
        "player_handoff": {
            "active_dilemma": "Clara and Vivienne's Dual-Chamber Transatlantic Amendment won over Owen Gallagher and satisfied Beatrice Ashworth's UK Heritage matching requirements cleanly, yet Graham Pinckney keeps Charleston's Article Eleven ultimatum armed pending tomorrow's 5:00 PM Alexandria quarantine closeout and his Battery trustees' review.",
            "prompt": "Return to Alexandria's Federal USPTO/USDA Interagency Hearing Room at 4:45 PM Sunday afternoon beside unshielded Clara, Henrik, Vivienne Hargrave, Beatrice Ashworth, Julian Brooks, Raymond Cho, and Martin Galloway for Examiner Patricia Lindholm's final statutory closeout.",
        },
    }

    # =========================================================================
    # BEAT 236: Five O'Clock Without Quarantine (Sunday, Jan 31, 2027 | 4:45 PM) [EXPIRES FEDERAL PREEMPTION!]
    # =========================================================================
    move_236 = (
        "Twenty-four hours and thirty minutes later at four-forty-five crisp Sunday afternoon, "
        "fifteen minutes before USDA's statutory five-o'clock cutoff inside Alexandria's packed "
        "USPTO and USDA Interagency Hearing Room, I sit rock-still in row one beside Henrik with "
        "both hands open on my knees and zero compulsion across one hundred and seventy-two "
        "consecutive beats. Watching unshielded Senior Interagency Examiner Patricia Lindholm "
        "unseal USDA Beltsville's certified seventy-two-hour viability printout right beside "
        "Richmond DOJ's felony indictment return while Piedmont's vacated counsel table holds "
        "only a silent court receivership observer, I track Dr. Alistair Finch's sudden "
        "stillness in the rear pew even as federal law prepares to free Alderbrook Hall forever."
    )
    beat_236 = {
        "turn_metadata": {
            "beat_id": 236,
            "scene_title": "Five O'Clock Without Quarantine",
            "location_id": "loc_alexandria_federal_hearing_room",
            "in_world_timestamp": "2027-01-31T16:45:00Z",
            "in_world_day_label": "Sunday, Jan 31, 2027 | 4:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "24 hours 30 minutes",
            "calendar_check": "Advances monotonically +24h30m from 2027-01-30T16:15:00Z (Beat 235) to 2027-01-31T16:45:00Z; grounded inside Alexandria Federal Hearing Room fifteen minutes before Jan 31 5:00 PM cutoff.",
            "why_cut_here": "Cleanly resolves and EXPIRES `trg_federal_alderbrook_biosecurity_preemption` on-screen before Jan 31 5:00 PM as Examiner Lindholm enters the USPTO Section 102 Transatlantic Open-Prior-Art Botanical Commons permanently and lifts Alderbrook's USDA quarantine -- while immediately refusing a smooth victory as Finch receives Westminster's 4:00 PM Tuesday clock.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne, Beatrice, Clara, and Julian Brooks want Examiner Lindholm to certify Beltsville's 72-hour assay, enter Section 102 permanently, and lift USDA quarantine off Alderbrook Hall; Lindholm wants a spotless statutory closeout with zero agency loose ends.",
                    "what_if_they_fail": "Quarantine extends past Jan 31, handing Charleston pretext to keep Article Eleven locked and triggering Kew reversion Tuesday.",
                    "why_now": "4:45 PM Sunday, January 31 -- fifteen minutes before the hard statutory 5:00 PM federal deadline.",
                },
                "value_charge_flip": "federal_preemption: six_day_quarantine -> permanently_vacated_and_expired",
                "active_opposition_and_clock": "EXPIRES `trg_federal_alderbrook_biosecurity_preemption` cleanly before Jan 31 5:00 PM; remaining clocks tighten onto Tuesday Feb 2 10:00 AM Bench + Westminster's newly attached 4:00 PM Tuesday guillotine.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Closing out Washington's entire federal bio-security seizure cleanly without a single coerced mortal while immediately pivoting to Tuesday's looming transatlantic tribunal.",
            "pressure_and_dilemma": "Even as Vivienne's four self-funded stone courses win total freedom from both corporate patents and federal quarantine, Westminster's encrypted alert to Finch locks a hard Tuesday 4:00 PM deadline over Charleston's still-uncommitted signature.",
            "active_triggers_and_rules_audit": _audit_triggers(
                NINE_WITH_CHARLESTON,
                {
                    "trg_federal_alderbrook_biosecurity_preemption": (
                        "expired_explicitly",
                        "Examiner Patricia Lindholm certifies USDA Beltsville's 72-hour viability readout and Richmond DOJ's felony indictment, enters the irrevocable USPTO Section 102 Transatlantic Open-Prior-Art Botanical Commons permanently, vacates USDA Rule 14-C quarantine effective Monday sunrise, and dismisses Docket 27-BS-14 and 27-BS-14-M2 with prejudice.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_patricia_lindholm": {
                    "knows": [
                        "USDA Beltsville Germplasm Lab certified 100% viable minus-twelve-Celsius frost-alkaloid germination matching Kew Gardens' synchronized digital accession of Sheet K-1864-VIII",
                        "AUSA Kenneth Delgado entered certified federal felony indictments against Simon Pritchard and Dr. Marcus Aldridge, permanently disqualifying Piedmont Bio-Ventures LP",
                        "Both statutory exits written into her Monday order are fulfilled simultaneously, extinguishing USDA Rule 14-C quarantine and closing Docket 27-BS-14 with prejudice",
                    ],
                    "falsely_believes": [
                        "That closing this federal docket ends the entire winter battle for Vivienne Hargrave and Clara Reid",
                    ],
                    "hides": [
                        "Rare, genuine judicial admiration for Vivienne Hargrave and Beatrice Ashworth turning a predatory patent raid into a permanent public scientific commons",
                    ],
                    "must_not_know": [
                        "Vampire biology, hereditary vervain lore, or Whitehall's 1864 treaty tribunal",
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Her self-funded Alderbrook cold-frames are officially free of federal quarantine effective 8:30 AM Monday sunrise",
                        "USPTO Accession Number 2027-US-KEW-102 renders Verbena sanguinea hyemalis permanently unpatentable worldwide while leaving Alderbrook's soil and four stone courses 100% hers",
                    ],
                    "falsely_believes": [
                        "That delivering this stamped federal dismissal to Graham Pinckney tomorrow practically clinches Charleston's vote",
                    ],
                    "hides": [
                        "Fierce, unsentimental joy realizing fifteen winters of lonely frost notebooks just became an immortal public shield",
                    ],
                    "must_not_know": [
                        "That Thames & Solent's London partners just leaked a hostile tabloid smear to Charleston's local papers attacking Chamber Two",
                    ],
                },
                "npc_alistair_finch": {
                    "knows": [
                        "Examiner Lindholm's dismissal with prejudice clears Whitehall's first parliamentary hurdle cleanly",
                        "An encrypted message just landed on his phone from Whitehall's Permanent Secretary: Westminster attached a hard Tuesday, February 2, 4:00 PM final ratification cutoff and formal Tribunal Protocol to be served tomorrow afternoon in Bramwell",
                    ],
                    "falsely_believes": [
                        "That Charleston's only hesitation remains constitutional wording rather than a freshly planted London press smear",
                    ],
                    "hides": [
                        "Sharp reluctance interrupting Vivienne's hard-won federal victory with fresh Whitehall urgency",
                    ],
                    "must_not_know": [
                        "That Isabel Morales is already tracing a London-to-Charleston smear leak and a hidden £180,000 Kent registry lien",
                    ],
                },
            },
            "cause_and_effect": "Beat 235 (Pinckney demanded proof that Alexandria actually lifts USDA quarantine Sunday at 5:00 PM) -> Because Beltsville's 72-hour assay and Richmond DOJ's indictments clear simultaneously before Examiner Lindholm -> `trg_federal_alderbrook_biosecurity_preemption` EXPIRES permanently on-screen and Alderbrook's quarantine lifts at sunrise Monday, immediately passing the torch to Tuesday's Westminster tribunal.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_patricia_lindholm",
                    "obvious_cliche_reaction": "Giving a sentimental victory toast from the bench.",
                    "original_chosen_reaction": "Issuing a crisp, razor-precise final federal order citing exact accession codes, ordering USDA tags cut at 8:30 AM Monday, and adding one dry, spare compliment to two honest scientists.",
                    "new_light_reframe": "Honors Lindholm's impartial HBO institutional realism through her final scene.",
                    "voice_fingerprint_check": "Exact federal administrative-bench precision ('vacated forthwith', 'dismissed with prejudice', 'accession code').",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Weeping and hugging everyone in the courtroom.",
                    "original_chosen_reaction": "Accepting the stamped federal accession receipt dry-eyed, thanking Raymond Cho and Julian Brooks cleanly, and telling Beatrice they cut the yellow tape off her gate together at sunrise.",
                    "new_light_reframe": "Stays 100% faithful to Vivienne's fierce, unsentimental craft dignity.",
                    "voice_fingerprint_check": "Spare Tidewater steel and botanical exactitude.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "172 unbroken zero-compulsion turns; deep quiet pride watching Washington's entire bio-security seizure collapse strictly on open science and honest law.",
                    "whole_life_pressure": "Tracking Finch's grim glance at his phone in the rear pew before anyone relaxes.",
                    "sensory_perceptions": {
                        "sight": "Examiner Lindholm stamping her final crimson dismissal seal cleanly at four-fifty-two PM.",
                        "hearing": "The crisp chime of Dr. Alistair Finch's encrypted Whitehall phone from the rear pew.",
                        "touch_and_kinesthetics": "Henrik's calm shoulder brushing his sleeve in quiet fraternal relief.",
                        "smell": "Polished mahogany and crisp paper.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Senior Judge Halstead vacating Dominion's preemption writ on Monday, December seventh."],
                    "emotions": {
                        "surface_emotion": "Still, composed satisfaction",
                        "hidden_underlying_emotion": "Immediate alert noticing Finch's eyes darken over his phone screen",
                    },
                    "needs": ["Watch Vivienne take her earned victory cleanly and hear what Westminster just cabled Finch"],
                    "intentions": "Remain motionless until the gavel falls, then walk out beside Clara and Vivienne.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_patricia_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Deep career satisfaction closing an abused regulatory docket on pristine scientific and statutory grounds.",
                    "whole_life_pressure": "Clearing her Sunday evening desk so Monday's patent calendar starts clean.",
                    "sensory_perceptions": {
                        "sight": "Piedmont's counsel table occupied solely by a quiet federal receivership observer.",
                        "hearing": "The heavy oak gavel echoing cleanly across a hushed hearing room.",
                        "touch_and_kinesthetics": "Warm steel stamp crisp in her hand.",
                        "smell": "Ink pad and polished wood.",
                        "taste": "Clear water.",
                    },
                    "triggered_memories": ["Twenty years of corporate patent petitions trying to enclose public botany."],
                    "emotions": {
                        "surface_emotion": "Crisp federal finality",
                        "hidden_underlying_emotion": "Quiet admiration for Vivienne Hargrave, Beatrice Ashworth, and Clara Reid",
                    },
                    "needs": ["Enter permanent Section 102 protection and order USDA tags removed promptly at 8:30 AM Monday"],
                    "intentions": "Read the final dismissal order cleanly and close Docket 27-BS-14 forever.",
                    "internal_monologue": "One hundred percent viable frost-alkaloid germination at Beltsville, synchronized Kew accession, and two Richmond felony indictments. That is how federal law is supposed to work. Cut the yellow plastic off Dr. Hargrave's gate at sunrise.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce, quiet vindication keeping her posture diamond-straight as fifteen winters of craft become untouchable.",
                    "whole_life_pressure": "Being back at Alderbrook Hall's iron gate by 8:30 AM Monday when USDA cuts the yellow quarantine tape.",
                    "sensory_perceptions": {
                        "sight": "Federal Accession Receipt 2027-US-KEW-102 stamped crisp in crimson ink.",
                        "hearing": "Examiner Lindholm dismissing Docket 27-BS-14 with prejudice.",
                        "touch_and_kinesthetics": "Warm linen spine of her oldest Cambridge notebook beneath her palm.",
                        "smell": "Oak room polish and cold dusk outside.",
                        "taste": "Clear relief.",
                    },
                    "triggered_memories": ["Standing in December sleet refusing Halvorsen carpenters and swearing her roof stays hers."],
                    "emotions": {
                        "surface_emotion": "Dry-eyed Tidewater command",
                        "hidden_underlying_emotion": "Profound relief that Alderbrook's soil and four self-funded stone courses stand free forever",
                    },
                    "needs": ["Cut the yellow tape off her gate at Monday sunrise and carry this stamped order straight to Charleston's eyes"],
                    "intentions": "Thank Cho, Brooks, and Galloway cleanly and invite Beatrice to stand beside her at Alderbrook at 8:30 AM.",
                    "internal_monologue": "Vacated with prejudice, permanently unpatentable across both continents, and my four stone courses stay wholly mine. Tomorrow at eight-thirty, that yellow plastic comes off my latch.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Scholarly triumph knowing Accession 2027-US-KEW-102 immediately clears the first half of UK National Heritage's review.",
                    "whole_life_pressure": "Forty-one hours left until Tuesday's 10:00 AM Crown Compliance Bench.",
                    "sensory_perceptions": {
                        "sight": "Alistair Finch lifting his eyes slowly off his phone in the rear pew.",
                        "hearing": "Examiner Lindholm entering Kew Sheet K-1864-VIII permanently onto federal public rolls.",
                        "touch_and_kinesthetics": "Leather Kew folio warm beneath her elbow.",
                        "smell": "Paper ink and rain-damp coats.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Telling Simon Pritchard his cheque reeked of brine and five-thousand-dollar bribes."],
                    "emotions": {
                        "surface_emotion": "Crisp English satisfaction",
                        "hidden_underlying_emotion": "Sharp alertness catching Finch's sober look over London's fresh dispatch",
                    },
                    "needs": ["Transmit Accession 2027-US-KEW-102 straight to UK National Heritage's London panel tonight and stand at Alderbrook at dawn"],
                    "intentions": "Accept Vivienne's sunrise invitation and ask Alistair plainly what Westminster just cabled.",
                    "internal_monologue": "Accession Twenty-Twenty-Seven-U-S-Kew-One-Zero-Two goes straight to UK National Heritage's inbox before I even reach Goochland tonight. Now let us hear what fresh headache Westminster just dropped onto Alistair's telephone.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded joy tempered by crisp awareness that Charleston's Article Eleven clock still ticks toward Tuesday.",
                    "whole_life_pressure": "Getting Lindholm's certified dismissal straight into Graham Pinckney's hands before Monday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Martin Galloway nodding once with quiet blue-ridge grit beside Julian Brooks and Raymond Cho.",
                        "hearing": "Finch warning quietly about Westminster's Tuesday four-o'clock final seal.",
                        "touch_and_kinesthetics": "Stamped federal dismissal copy crisp inside her archival sleeve.",
                        "smell": "Oak wood and crisp dusk air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Sitting in this exact room six days ago when Rule 14-C slammed the quarantine latch shut."],
                    "emotions": {
                        "surface_emotion": "Luminous calm",
                        "hidden_underlying_emotion": "Steely readiness for the final forty-eight-hour sprint to Tuesday's Crown Bench",
                    },
                    "needs": ["Transmit Lindholm's dismissal to Graham Pinckney immediately and meet Finch at Founders' Archive tomorrow at 2:15 PM"],
                    "intentions": "Congratulate Vivienne warmly, log the federal order straight to Margaret Fenwick, and head to Alderbrook for sunrise.",
                    "internal_monologue": "Federal quarantine is dead and buried fifteen minutes ahead of five o'clock without a single forced mind. Now we watch that yellow tape come off Vivienne's stone at sunrise, and then we finish breaking Charleston's tie.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce five-paper vigilance tracking a breaking Sunday evening leak hitting South Carolina press wires.",
                    "whole_life_pressure": "Verifying who paid for a sensationalist 'British Crown Encroachment on Charleston Wharves' column hitting Charleston's Monday morning tabloid.",
                    "sensory_perceptions": {
                        "sight": "A leaked galley proof from a Charleston regional tabloid glowing across her newsroom monitor.",
                        "hearing": "Her London financial stringer calling urgent on line two.",
                        "touch_and_kinesthetics": "Grease pencil tapping brisk against a hot mug.",
                        "smell": "Fresh newsprint and late diner coffee.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Diane Kellerman warning Friday that Thames & Solent's London partners hired separate transatlantic political consultants."],
                    "emotions": {
                        "surface_emotion": "Razor-sharp investigative fire",
                        "hidden_underlying_emotion": "Fierce determination to trace both the Charleston smear AND a strange Kent land-registry cross-hit before Tuesday dawn",
                    },
                    "needs": ["Trace the payment trail behind Charleston's Monday tabloid hit and pull Kent's municipal lien roll before Tuesday 6:00 AM"],
                    "intentions": "Bring verified London-to-Charleston proof straight into Founders' Archive tomorrow afternoon at 2:15 PM.",
                    "internal_monologue": "There it is! Thames and Solent's London directors just planted a 'British Crown Encroachment' smear straight into Charleston's Monday morning paper to panic Graham Pinckney's trustees. Wait -- why does that same London escrow company show up on a Kent land-registry lien?",
                    "offscreen_activity": "Back at the Chronicle bureau, Isabel Morales intercepts a London-funded Charleston tabloid smear attacking Kent's Chamber Two seat and spots a matching Thames & Solent registry hit inside Kent.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. ALEXANDRIA FEDERAL HEARING ROOM - LATE AFTERNOON\n\n"
                "Dusk deepens past tall Potomac windows. Piedmont's counsel bench holds only a silent receivership observer. Unshielded PATRICIA LINDHOLM stamps her final order before VIVIENNE HARGRAVE, BEATRICE ASHWORTH, unshielded CLARA, JULIAN BROOKS, RAYMOND CHO, INVESTIGATOR GALLOWAY, MARGARET FENWICK, HENRIK, and Damian while DR. ALISTAIR FINCH checks a buzzing phone behind them.\n\n"
                "PATRICIA LINDHOLM\n"
                "Final order at four-fifty-two PM, eight minutes ahead of statutory cutoff. First: USDA Beltsville Germplasm Lab certifies one hundred percent viable minus-twelve-Celsius frost-alkaloid germination on Dr. Hargrave's split cuttings paired cleanly with Kew Gardens' synchronized digital accession of Sheet K-eighteen-sixty-four-Eight. Second: Richmond DOJ's certified felony indictments against Simon Pritchard and Dr. Marcus Aldridge permanently disqualify Piedmont Bio-Ventures LP.\n\n"
                "PATRICIA LINDHOLM\n"
                "Accordingly, USPTO Accession Number Twenty-Twenty-Seven-U-S-Kew-One-Zero-Two enters the Transatlantic Open-Prior-Art Botanical Commons permanently onto public federal rolls; Verbena sanguinea hyemalis is unpatentable worldwide forever. USDA Rule Fourteen-C Cold-Frame Custodial Quarantine is VACATED forthwith, federal officers will cut all seals off Alderbrook Hall at eight-thirty AM Monday, and Dockets Twenty-Seven-B-S-Fourteen and M-Two are DISMISSED WITH PREJUDICE! "
                + sc("N", "rule_or_effect", "trg_federal_alderbrook_biosecurity_preemption", 100, {"activation_status": "expired", "intensity_level": "vacated_and_dismissed_with_prejudice_section_102_commons_certified"}, "Examiner Patricia Lindholm vacates USDA Rule 14-C quarantine, enters USPTO Section 102 Open-Prior-Art Commons permanently, and dismisses Docket 27-BS-14 with prejudice", trigger_id="trg_federal_alderbrook_biosecurity_preemption")
                + " "
                + sc("W", "object", "obj_transatlantic_open_prior_art_commons", 100, {"functional_or_digital_state": "permanently_certified_uspto_2027_us_kew_102_and_usda_beltsville_viable"}, "USPTO and USDA permanently certify the Transatlantic Open-Prior-Art Botanical Commons under Accession 2027-US-KEW-102")
                + "\n\n"
                "Examiner Lindholm's gavel cracks clean. She offers Vivienne and Beatrice one brief, unsentimental nod.\n\n"
                "PATRICIA LINDHOLM\n"
                "Exemplary scientific craft, ladies. Good evening to you all.\n\n"
                "VIVIENNE HARGRAVE lifts her crimson-stamped order dry-eyed, clasping RAYMOND CHO's and JULIAN BROOKS's hands cleanly.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Thank you, Raymond, Julian, and Martin. My four self-funded stone courses stand free at sunrise, and zero syndicates can ever touch winter vervain again. Ride down to Alderbrook with me at eight-thirty tomorrow, Beatrice; we cut that yellow plastic off together.\n\n"
                "BEATRICE ASHWORTH\n"
                "Gladly, Vivienne, and Accession One-Zero-Two goes straight to UK National Heritage tonight. Alistair, why are you looking at your telephone like winter just froze the Thames?\n\n"
                "ALISTAIR FINCH steps quietly forward, sober and crisp.\n\n"
                "ALISTAIR FINCH\n"
                "My warmest congratulations on Washington, Dr. Hargrave. Yet Westminster just cabled our final diplomatic instructions: Tuesday's ten-AM Crown Compliance Bench carries a hard four-PM final ratification guillotine under formal Parliamentary Tribunal Protocol, and Charleston still has not signed Chamber Two. Two-fifteen sharp inside Founders' Archive tomorrow once Alderbrook's seals come off.\n\n"
                "CLARA\n"
                "Transmit Examiner Lindholm's stamped dismissal straight to Graham Pinckney's Charleston desk tonight, Margaret. He asked for hard federal proof before Monday; we just handed it to him eight minutes ahead of five o'clock."
            )
        },
        "player_handoff": {
            "active_dilemma": "Examiner Patricia Lindholm permanently vacated Alderbrook's USDA quarantine and certified USPTO Accession 2027-US-KEW-102, retiring `trg_federal_alderbrook_biosecurity_preemption` forever, yet Westminster just locked a hard Tuesday 4:00 PM final ratification guillotine over Charleston's still-uncommitted signature.",
            "prompt": "Stand beside Vivienne Hargrave, Beatrice Ashworth, unshielded Clara, Henrik, Julian Brooks, and Raymond Cho at Alderbrook Hall's iron gate at 8:30 AM Monday morning as USDA officers cut the yellow quarantine tape off Vivienne's four self-funded stone courses.",
        },
    }

    return [
        (move_233, beat_233),
        (move_234, beat_234),
        (move_235, beat_235),
        (move_236, beat_236),
    ]


def _build_chunk_17_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 237-240 (Yellow Tape Off the Lime Stone, Whitehall's Final Docket, Eve of the Bench, Threshold of February Second)."""

    # =========================================================================
    # BEAT 237: Yellow Tape Off the Lime Stone (Monday, Feb 1, 2027 | 8:30 AM)
    # =========================================================================
    move_237 = (
        "Fifteen hours and forty-five minutes later at eight-thirty bright Monday morning east "
        "along the frosted James River at Alderbrook Hall, twenty-five hours and thirty minutes "
        "before Tuesday's Crown Compliance Bench, I stand respectfully two paces clear of the "
        "wrought-iron gate beside unshielded Clara, Henrik, Julian Brooks, and Raymond Cho with "
        "open hands and zero compulsion across one hundred and seventy-three consecutive beats. "
        "Watching the uniformed USDA Compliance Officer slice the last strip of yellow federal "
        "quarantine tape cleanly off Vivienne Hargrave's four self-funded lime-and-stone courses "
        "while Beatrice Ashworth holds an overnight London email open beside the steaming glass "
        "sash, I let both botanists claim the sunrise wholly on their own terms."
    )
    beat_237 = {
        "turn_metadata": {
            "beat_id": 237,
            "scene_title": "Yellow Tape Off the Lime Stone",
            "location_id": "loc_alderbrook_hall_conservatory_ruins",
            "in_world_timestamp": "2027-02-01T08:30:00Z",
            "in_world_day_label": "Monday, Feb 1, 2027 | 8:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 45 minutes",
            "calendar_check": "Advances monotonically +15h45m from 2027-01-31T16:45:00Z (Beat 236) to 2027-02-01T08:30:00Z; grounded at Alderbrook Hall's conservatory ruins at Monday sunrise.",
            "why_cut_here": "Pays off Vivienne Hargrave's four self-funded stone courses winning total freedom from USDA quarantine and confirms UK National Heritage's London Grants Panel cleared Beatrice's scholarly eligibility for her £420,000 Kent roof match strictly contingent on Tuesday's signed Dual-Chamber governance.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne wants to reclaim her self-funded cold-frames free of yellow federal plastic; Beatrice wants to share UK National Heritage's overnight eligibility ruling while keeping pressure focused on Charleston before Tuesday.",
                    "what_if_they_fail": "If Charleston refuses to sign Chamber Two tomorrow, Beatrice's UK Heritage matching eligibility expires unfulfilled and Clause Nine snaps back alive.",
                    "why_now": "8:30 AM Monday morning -- exact statutory hour Examiner Lindholm ordered federal quarantine tape cut, twenty-five and a half hours before Tuesday's 10:00 AM Bench.",
                },
                "value_charge_flip": "alderbrook_custody: federal_quarantine -> sovereign_open_craft",
                "active_opposition_and_clock": "Charleston Article Eleven Ultimatum (25h 30m left); Feb 2 10:00 AM Crown Compliance Bench; Beatrice's real £420,000 Kent roof match.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Honoring an earned victory of unbought craft while recognizing that Tuesday's transatlantic council ratification remains one stubborn coastal vote from collapse.",
            "pressure_and_dilemma": "Both Vivienne's Alderbrook glasshouse and Beatrice's Kent roof now sit one signature away from lasting safety, yet neither woman will beg Halvorsen money or browbeat Charleston to cross the finish line.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_AFTER_FEDERAL),
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Every yellow USDA quarantine tag is cut off her iron gate and cold-frames cleanly under Examiner Lindholm's dismissal order",
                        "Her four self-funded courses of pale lime-and-stone masonry, soil, and cold-frames remain 100% hers with zero Halvorsen bailout and zero corporate patent threat forever",
                        "She hands Beatrice a clean packet of live frost-hardy Alderbrook cuttings strictly as equal botanical exchange",
                    ],
                    "falsely_believes": [
                        "That once Graham Pinckney sees Lindholm's stamped federal dismissal today, Charleston's remaining hesitation will dissolve cleanly",
                    ],
                    "hides": [
                        "Deep, quiet emotion touching her warm glass sash again without federal plastic across the latch",
                    ],
                    "must_not_know": [
                        "That a London-funded Charleston tabloid column just went live attacking Kent's Chamber Two seat",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "UK National Heritage's London Grants Panel emailed overnight confirming USPTO Accession 2027-US-KEW-102 cleared Ashworth Herbarium's scholarly eligibility stage for her £420,000 1840s roof matching grant",
                        "Final UK Heritage release requires one remaining item: Tuesday's signed Dual-Chamber Transatlantic Compact proving permanent institutional co-governance",
                    ],
                    "falsely_believes": [
                        "That her Kent municipal land registry title is completely clean once the £420,000 matching grant releases",
                    ],
                    "hides": [
                        "Quiet gratitude accepting Vivienne's live frost-hardy cuttings as an equal botanist rather than a petitioner",
                    ],
                    "must_not_know": [
                        "That Thames & Solent's London directors secretly acquired a secondary £180,000 commercial lien inside Kent's local municipal land registry",
                    ],
                },
                "npc_raymond_cho": {
                    "knows": [
                        "The USDA Compliance Officer executed Examiner Lindholm's dismissal order cleanly at 8:30 AM sharp, restoring Alderbrook Hall to normal Virginia agricultural standing",
                    ],
                    "falsely_believes": [
                        "That his role ends happily here with honest state botany vindicated",
                    ],
                    "hides": [
                        "Genuine professional pleasure seeing Vivienne's fifteen-year breeding stock stay intact and permanently public",
                    ],
                    "must_not_know": [
                        "Vampire biology, hereditary vervain lore, or Whitehall's 1864 treaty bench",
                    ],
                },
            },
            "cause_and_effect": "Beat 236 (Examiner Lindholm vacated USDA quarantine and permanently expired `trg_federal_alderbrook_biosecurity_preemption`) -> Because USDA officers cut the yellow tape off Alderbrook's iron gate at Monday sunrise right as UK National Heritage clears Beatrice's scholarly stage -> Vivienne and Beatrice seal equal botanical kinship, turning every eye west toward Bramwell's 2:15 PM Whitehall briefing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Giving a tearful speech thanking Damian and Clara for saving her.",
                    "original_chosen_reaction": "Lifting her steamed cold-frame sash quietly to check leaf turgor first, handing Beatrice three living winter cuttings in damp sphagnum as plain equal exchange, and reminding her candidly that Charleston still hasn't signed.",
                    "new_light_reframe": "Stays completely true to Vivienne's pragmatic horticultural voice and unsentimental warmth.",
                    "voice_fingerprint_check": "Dry Tidewater botanical exactitude ('sphagnum wrap', 'leaf turgor', 'four stone courses').",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Celebrating prematurely as though Kent's roof is already paid for.",
                    "original_chosen_reaction": "Reading UK National Heritage's exact conditional line aloud without softening it, keeping her £420,000 roof shortfall squarely tied to earning Charleston's ink tomorrow.",
                    "new_light_reframe": "Preserves real cost and real stakes entering Monday afternoon and Tuesday's Finale.",
                    "voice_fingerprint_check": "Measured Kent botanical crispness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "173 consecutive zero-compulsion turns; deep quiet pleasure watching Vivienne reclaim her four stone courses strictly on her own feet.",
                    "whole_life_pressure": "Driving back west across Virginia by 2:15 PM for Dr. Alistair Finch's pre-bench Vault Two inspection.",
                    "sensory_perceptions": {
                        "sight": "Bright yellow federal plastic dropping cleanly into the USDA officer's disposal pouch beside four crisp lime stone courses.",
                        "hearing": "The steel padlock clicking open smoothly under Vivienne's own brass key.",
                        "touch_and_kinesthetics": "Crisp February river wind brushing his wool lapel.",
                        "smell": "Warm damp greenhouse soil, crushed red vervain leaf, and pale lime mortar.",
                        "taste": "Clean morning frost.",
                    },
                    "triggered_memories": ["Standing outside these charred iron ribs in December sleet watching Vivienne pour her first concrete footings alone."],
                    "emotions": {
                        "surface_emotion": "Quiet, grounded admiration",
                        "hidden_underlying_emotion": "Real satisfaction witnessing how much cleaner earned parity looks than any rescue",
                    },
                    "needs": ["Give Vivienne and Beatrice their morning cleanly, then get west to Founders' Archive by 2:15 PM"],
                    "intentions": "Step back politely beside Henrik and Clara while both botanists exchange live winter cuttings.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, earned craft pride keeping her hands completely steady as she lifts her own heated sash.",
                    "whole_life_pressure": "Fifth lime-and-stone masonry course scheduled to begin next week once Tuesday's bench closes.",
                    "sensory_perceptions": {
                        "sight": "Healthy crimson-veined leaves misted lightly beneath clear winter glass.",
                        "hearing": "The USDA officer's sedan rolling quietly back down her frosted gravel lane.",
                        "touch_and_kinesthetics": "Warm cedar sash handle familiar beneath ungloved fingers.",
                        "smell": "Rich damp loam and sharp winter vervain sap.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Fifteen lonely winters in Cambridge and Goochland breeding cold stability by hand."],
                    "emotions": {
                        "surface_emotion": "Composed Tidewater steel",
                        "hidden_underlying_emotion": "Fierce, quiet joy sharing her hard-won cuttings freely with Dr. Edmund Ashworth's descendant",
                    },
                    "needs": ["Honor Beatrice's partnership cleanly while keeping eyes squarely on Charleston's vote"],
                    "intentions": "Press three live frost-hardy cuttings wrapped in damp sphagnum into Beatrice's palm and head west to Bramwell.",
                    "internal_monologue": "No yellow plastic, no corporate patent claim anywhere on earth, and not a single dollar owed to Halvorsen Manor. Give Beatrice three live winter cuttings for Kent's frames, and let us go settle Charleston before Tuesday ten o'clock.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Profound Linnean kinship accepting Vivienne's living cuttings as the exact closure of 1864's transatlantic loop.",
                    "whole_life_pressure": "Waiting on UK National Heritage's final £420,000 sign-off contingent solely on tomorrow's Dual-Chamber ratification.",
                    "sensory_perceptions": {
                        "sight": "Three vigorous crimson-veined cuttings nestled in damp green sphagnum moss.",
                        "hearing": "Raymond Cho offering warm state congratulations before departing.",
                        "touch_and_kinesthetics": "Cool damp moss wrapping neatly inside her leather specimen box.",
                        "smell": "Fresh earth, winter frost, and bitter vervain leaf.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Dr. Edmund Ashworth shipping live rhizomes west from Kent in autumn eighteen sixty-four."],
                    "emotions": {
                        "surface_emotion": "Crisp, dignified warmth",
                        "hidden_underlying_emotion": "Quiet emotion realizing the loop her ancestor opened in 1864 just returned live cuttings to Kent",
                    },
                    "needs": ["Hold steady through this afternoon's Whitehall tribunal briefing and earn Charleston's ink tomorrow"],
                    "intentions": "Read UK National Heritage's overnight email aloud accurately and ride west beside Vivienne.",
                    "internal_monologue": "In autumn eighteen sixty-four Kent sent winter rhizomes west to Thomas Hargrave; on February first twenty-twenty-seven Vivienne Hargrave puts living cuttings back into my hand as an equal. Now let us finish earning Charleston's signature.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded warmth watching two fierce, stubborn women seal an honest transatlantic partnership.",
                    "whole_life_pressure": "Reaching Founders' Archive by 2:15 PM so Clerk Hollis and Dr. Alistair Finch can complete pre-bench vault verification.",
                    "sensory_perceptions": {
                        "sight": "Four crisp courses of pale lime stone shining clean without a shred of yellow plastic.",
                        "hearing": "Julian Brooks confirming Beltsville's digital accession mirror went live overnight.",
                        "touch_and_kinesthetics": "Warm wool gloves clasped comfortably before her.",
                        "smell": "River frost and greenhouse earth.",
                        "taste": "Hot thermos coffee.",
                    },
                    "triggered_memories": ["Vivienne driving through Thanksgiving sleet holding a single living crimson vervain sprig."],
                    "emotions": {
                        "surface_emotion": "Luminous morning ease",
                        "hidden_underlying_emotion": "Alert resolve knowing twenty-five hours remain to carry Charleston over the line",
                    },
                    "needs": ["Get everyone back to Bramwell by 2:15 PM for Finch's final pre-bench inspection"],
                    "intentions": "Witness the gate release cleanly and lead the drive west.",
                    "internal_monologue": "Look at those four stone courses standing free in February sunlight. One front completely won; twenty-five hours left to lock the second.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Blazing five-paper investigative focus tracing an ugly Monday morning Charleston tabloid hit back to London.",
                    "whole_life_pressure": "Cross-referencing the London escrow shell that funded Charleston's Monday smear against Kent's municipal land registry ahead of tomorrow's 6:00 AM print deadline.",
                    "sensory_perceptions": {
                        "sight": "Charleston's Monday morning tabloid screaming 'BRITISH CROWN ENCROACHMENT ON BATTERY WHARVES' beside a London payment voucher.",
                        "hearing": "Her Charleston stringer confirming Graham Pinckney's trustees are calling emergency meetings.",
                        "touch_and_kinesthetics": "Grease pencil flying fast across yellow legal sheets.",
                        "smell": "Newsprint ink and scorched pot coffee.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Diane Kellerman's unpaid warning Friday afternoon about Thames & Solent's London political consultants."],
                    "emotions": {
                        "surface_emotion": "Electric journalistic fury",
                        "hidden_underlying_emotion": "Deep determination to put the hard corporate receipts on Founders' Archive's oak table by 2:15 PM today",
                    },
                    "needs": ["Deliver the Charleston tabloid brief to Clara and Finch at 2:15 PM while pulling the certified Kent registry lien overnight"],
                    "intentions": "Walk straight into Founders' Archive at 2:15 PM with the Charleston smear clip and keep digging into Kent's registry tonight.",
                    "internal_monologue": "Thames and Solent's surviving London directors paid a Charleston PR cutout to drop 'British Crown Encroachment' on Graham Pinckney's trustees twenty-four hours before the bench! Wait until I finish pulling this matching £180,000 Kent registry file tonight.",
                    "offscreen_activity": "At the Chronicle bureau, Isabel Morales obtains Charleston's Monday morning tabloid smear attacking Kent's Chamber Two seat and traces its funding toward Thames & Solent's surviving London directors.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ALDERBROOK HALL CONSERVATORY RUINS - MORNING\n\n"
                "February sun warms frost off four crisp pale courses of self-funded lime stone. The uniformed USDA COMPLIANCE OFFICER slices the final strip of yellow federal quarantine plastic cleanly off the iron gate before RAYMOND CHO, JULIAN BROOKS, VIVIENNE HARGRAVE, BEATRICE ASHWORTH, unshielded CLARA, HENRIK, and Damian.\n\n"
                "USDA COMPLIANCE OFFICER\n"
                "Quarantine seals removed at eight-thirty sharp per Examiner Lindholm's order, Dr. Hargrave. Alderbrook Hall returns to normal Virginia agricultural custody. Good morning, ma'am. "
                + sc("W", "location", "loc_alderbrook_hall_conservatory_ruins", 75, {"access_security": "quarantine_lifted_full_sovereign_private_custody_restored"}, "USDA Compliance Officer cuts all yellow federal quarantine seals off Alderbrook Hall's iron gate and heated cold-frames")
                + "\n\n"
                "RAYMOND CHO\n"
                "Cleanest state-to-federal handoff I have witnessed in twelve years, Vivienne. Keep building that fifth stone course straight; Virginia botany owes you one.\n\n"
                "VIVIENNE HARGRAVE unlocks her own brass padlock, lifts the steamed cold-frame sash to check thriving crimson leaves, and wraps three live winter cuttings neatly in damp green sphagnum moss.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Thank you, Raymond, and thank you, Julian. Four stone courses, zero Halvorsen debt, zero federal plastic, and zero patents on earth. Take these three live cuttings for your Kent frames, Beatrice; in autumn eighteen sixty-four Edmund Ashworth sent winter rootstock west, and today Alderbrook sends fifteen winters of Appalachian cold stability back east as equals. "
                + sc("M", "person_or_agent", "npc_vivienne_hargrave", 50, {"emotional": "dry_eyed_tidewater_command -> luminous_sovereign_botanical_kinship"}, "Vivienne Hargrave reclaims her unquarantined Alderbrook glasshouse and exchanges live frost-hardy cuttings with Beatrice Ashworth as equals")
                + "\n\n"
                "BEATRICE ASHWORTH tucks the damp sphagnum packet carefully inside her leather specimen box and tilts her glowing phone screen toward Vivienne and Clara.\n\n"
                "BEATRICE ASHWORTH\n"
                "Honored cleanly, Vivienne. Now read what UK National Heritage's London Grants Panel emailed at seven AM Greenwich: USPTO Accession Twenty-Twenty-Seven-U-S-Kew-One-Zero-Two ALREADY cleared Ashworth Herbarium's scholarly eligibility for our four-hundred-twenty-thousand-pound roof matching grant, contingent SOLELY on Tuesday's signed Dual-Chamber Transatlantic Compact confirming permanent institutional co-governance.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Good. Just do not pop English cider before Charleston puts ink on paper, Beatrice; Graham Pinckney's Article Eleven clock still ticks down to ten AM tomorrow.\n\n"
                "HENRIK\n"
                "Notice the pale lime courses beside that steamed glass, Vivienne: four plumb rows built on your own five-year budget, zero yellow tape left on the iron, and not one Halvorsen penny anywhere in the mortar. Thomas Hargrave would tip his hat.\n\n"
                "CLARA\n"
                "And every word of Examiner Lindholm's federal dismissal sits logged onto Charleston's morning fax tray already. Let us ride west with clear heads.\n\n"
                "JULIAN BROOKS\n"
                "Both Beltsville and Kew digital accession mirrors certified live overnight, Clara. Let us drive west before afternoon frost; Dr. Alistair Finch expects Vault One and Vault Two open at two-fifteen sharp."
            )
        },
        "player_handoff": {
            "active_dilemma": "Alderbrook Hall stands permanently free of federal quarantine and UK National Heritage cleared Beatrice's scholarly stage for Kent's £420,000 roof match contingent strictly on tomorrow's Dual-Chamber Compact, yet Charleston's Article Eleven clock still hangs over Tuesday's 10:00 AM Bench.",
            "prompt": "Return to Founders' Archive Reading Room at 2:15 PM Monday afternoon beside unshielded Clara, Henrik, Vivienne Hargrave, and Beatrice Ashworth as Dr. Alistair Finch and Philippa Grant inspect Vault Two and serve Westminster's final Tuesday Tribunal Protocol.",
        },
    }

    # =========================================================================
    # BEAT 238: Whitehall's Final Docket (Monday, Feb 1, 2027 | 2:15 PM) [PLANTS NEW TRIGGER #2]
    # =========================================================================
    move_238 = (
        "Five hours and forty-five minutes later at two-fifteen crisp Monday afternoon inside "
        "Founders' Archive Reading Room with nineteen hours and forty-five minutes left until "
        "Tuesday's Crown Compliance Bench, I stand quietly beside Henrik near County Asset Tag "
        "four-oh-nine with open hands and zero compulsion across one hundred and seventy-four "
        "consecutive beats. Watching Dr. Alistair Finch and Philippa Grant complete their final "
        "pre-bench verification of Vault One and Vault Two beside Clerk Walter Hollis, Sheriff "
        "Cole Harlan, unshielded Clara, Rotating Chair Margaret Fenwick, Eleanor Marsh, Vivienne "
        "Hargrave, and Beatrice Ashworth, I hold dead still as Finch unseals Westminster's "
        "binding Tuesday Tribunal Protocol right before Isabel Morales strides through the glass "
        "vestibule carrying Monday's Charleston tabloid."
    )
    beat_238 = {
        "turn_metadata": {
            "beat_id": 238,
            "scene_title": "Whitehall's Final Docket",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-02-01T14:15:00Z",
            "in_world_day_label": "Monday, Feb 1, 2027 | 2:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 45 minutes",
            "calendar_check": "Advances monotonically +5h45m from 2027-02-01T08:30:00Z (Beat 237) to 2027-02-01T14:15:00Z; grounded inside Founders' Archive Reading Room.",
            "why_cut_here": "Plants Season 4 Act III's second tightly plotted conditional trigger (`trg_whitehall_feb2_unanimous_ratification_seal`) formalizing Tuesday's 10:00 AM-4:00 PM Dual-Bench Transatlantic Ratification Tribunal AND detonates Thames & Solent's Charleston tabloid smear rattling Graham Pinckney's trustees on the eve of the Finale.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dr. Alistair Finch wants all three Westminster Tribunal pillars locked cleanly before 4:00 PM tomorrow; Isabel wants the room to see Thames & Solent's Charleston tabloid sabotage before it fractures Graham Pinckney's trustees overnight.",
                    "what_if_they_fail": "Charleston and Savannah bolt under the tabloid smear tomorrow morning, failing Westminster's 4:00 PM Tribunal Protocol and triggering Kew reversion.",
                    "why_now": "Less than twenty hours remain before Senior Circuit Judge Arthur Halstead and Dr. Alistair Finch convene Hearing Room One at 10:00 AM Tuesday.",
                },
                "value_charge_flip": "tuesday_runway: clearing -> ambushed_by_london_smear",
                "active_opposition_and_clock": "NEW Trigger `trg_whitehall_feb2_unanimous_ratification_seal` (expires Tue Feb 2 4:00 PM); Charleston Article Eleven Ultimatum (19h 45m to 10:00 AM Bench); Thames & Solent's surviving London directors.",
                "someone_behaves_badly": "Eleanor Marsh snaps bitterly at Isabel for not stopping Charleston's tabloid before print, and Isabel slices straight back that five independent papers report corporate lies in daylight instead of censoring sister cities.",
            },
            "core_problem": "Holding together a fragile transatlantic consensus under Westminster's unforgiving 4:00 PM Tuesday tribunal deadline while indicted Simon Pritchard's London partners poison Charleston's local press.",
            "pressure_and_dilemma": "Vault One, Vault Two, 396 public acres, $700K endowments, and USPTO Accession 2027-US-KEW-102 are all spotless -- yet one panicked Charleston Battery trustee vote tomorrow morning breaks the entire unanimous seal.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_AFTER_FEDERAL),
            "who_knows_what": {
                "npc_alistair_finch": {
                    "knows": [
                        "Vault One (1864 Sanctuary Charter + Fourth Seal box), Vault Two (retired brass locket, Deed Book C, Thomas Hargrave's letter, dormant seed vial), County Asset Tag 409, and all 396 public acres pass inspection spotless",
                        "Westminster's formal Tuesday Feb 2 Transatlantic Ratification Tribunal Protocol binds Hearing Room One from 10:00 AM to 4:00 PM sharp alongside Senior Circuit Judge Arthur Halstead",
                        "Isabel's Charleston tabloid clipping bears unmistakable City-of-London PR fingerprints from Thames & Solent's surviving partners",
                    ],
                    "falsely_believes": [
                        "That exposing the tabloid's London funding alone will settle Charleston's Battery trustees cleanly",
                    ],
                    "hides": [
                        "Quiet disgust at seeing Thames & Solent's surviving directors play dirty colonial politics from Mayfair",
                    ],
                    "must_not_know": [
                        "That Isabel is about to uncover a hidden £180,000 Thames & Solent commercial lien inside Kent's local land registry tonight",
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Monday's Charleston regional tabloid ran a front-page column screaming 'British Crown Encroachment on Battery Wharves' attacking Chamber Two specifically",
                        "Payment metadata links the Charleston PR cutout directly toward Thames & Solent's surviving London directors, AND she spotted an unverified secondary hit inside Kent's land registry she is pulling certified copies on overnight for Tuesday 6:00 AM print",
                    ],
                    "falsely_believes": [
                        "None; waiting strictly for certified UK registry paperwork before naming the Kent lien aloud",
                    ],
                    "hides": [
                        "Her unverified Kent land-registry lead until certified British paperwork clears overnight (strict press ethics!)",
                    ],
                    "must_not_know": [
                        "Vampire biology or hereditary vervain compulsion immunity",
                    ],
                },
                "npc_margaret_fenwick": {
                    "knows": [
                        "St. Michaels's Owen Gallagher is convening his seven Maryland trustees tonight over Chamber One's harbor firewall and sounds strongly inclined to flip Aye",
                        "Charleston's tabloid smear just threw kerosene onto Graham Pinckney's already nervous Battery trustees",
                    ],
                    "falsely_believes": [
                        "That Pinckney will withdraw from the table tonight unless Bramwell offers extra concessions",
                    ],
                    "hides": [
                        "Fierce legislative determination refusing to let Mayfair PR hacks ruin two months of honest seven-house building",
                    ],
                    "must_not_know": [
                        "That Owen Gallagher's trustees will vote 7-0 Aye before sunrise tomorrow",
                    ],
                },
            },
            "cause_and_effect": "Beat 237 (Alderbrook's quarantine tape came off cleanly and UK Heritage cleared Beatrice's scholarly stage) -> Because Finch serves Westminster's binding Tuesday Tribunal Protocol right as Isabel exposes Thames & Solent's Charleston tabloid smear -> `trg_whitehall_feb2_unanimous_ratification_seal` activates live, setting up one final firelit night before Tuesday morning's Finale launchpad.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Blurting out her unverified Kent land-registry rumor before pulling certified copies.",
                    "original_chosen_reaction": "Cutting Eleanor Marsh off sharp over press independence, laying down ONLY the verified Charleston tabloid clip today, and keeping her unverified Kent registry trace locked in her own notebook until certified copies clear by 6:00 AM Tuesday.",
                    "new_light_reframe": "Demonstrates real HBO investigative journalism discipline and builds an organic dawn bombshell for Beat 240.",
                    "voice_fingerprint_check": "Crisp, fiercely independent five-paper bureau tone.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Staying serenely above the fray.",
                    "original_chosen_reaction": "Letting a sharp flash of old Baltimore impatience slip out over Charleston's tabloid before catching herself cleanly under Fenwick's rotating gavel.",
                    "new_light_reframe": "Shows authentic, imperfect character continuity -- Eleanor is learning equal governance, not magically sainted.",
                    "voice_fingerprint_check": "Razor Baltimore institutional crispness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "174 straight zero-compulsion turns; calm, sharp eye noticing Isabel holding one extra unpublished lead close to her vest.",
                    "whole_life_pressure": "Giving Clara one unhurried, warm evening before Tuesday's 10:00 AM Tribunal.",
                    "sensory_perceptions": {
                        "sight": "Red-bordered Charleston tabloid newsprint glaring harsh beside Finch's royal-waxed Westminster protocol.",
                        "hearing": "Clerk Walter Hollis clicking Vault Two's spotless steel latch shut behind them.",
                        "touch_and_kinesthetics": "Cold brass rail steady beneath his fingertips.",
                        "smell": "Fresh newspaper ink, cedar drawers, and winter wool.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing beside County Asset Tag 409 watching honest light dismantle Dominion Clearinghouse."],
                    "emotions": {
                        "surface_emotion": "Dry, composed vigilance",
                        "hidden_underlying_emotion": "Quiet admiration for Isabel refusing to print a single unverified syllable",
                    },
                    "needs": ["Watch Westminster's three tribunal pillars lock cleanly and trust Isabel's overnight press hunt"],
                    "intentions": "Stand motionless beside Henrik while Clara coordinates with Fenwick and Hollis ahead of Tuesday morning.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Exact Crown-Admiralty impartiality balanced with genuine respect for Bramwell's spotless vaults.",
                    "whole_life_pressure": "Coordinating tomorrow's 10:00 AM Hearing Room One seating alongside Senior Circuit Judge Arthur Halstead.",
                    "sensory_perceptions": {
                        "sight": "Retired brass locket, Deed Book C, Thomas Hargrave's letter, and Vivienne's dormant seed vial gleaming intact inside Vault Two.",
                        "hearing": "Isabel naming Thames & Solent's London PR cutout.",
                        "touch_and_kinesthetics": "Heavy navy-ribboned Tribunal Protocol crisp in his gloved hand.",
                        "smell": "Archival rag paper and cold sleet.",
                        "taste": "Chamomile-vervain.",
                    },
                    "triggered_memories": ["Walking Halvorsen Manor's snow-draped 84-acre springhouse trail with Philippa Grant three weeks ago."],
                    "emotions": {
                        "surface_emotion": "Formal Whitehall solemnity",
                        "hidden_underlying_emotion": "Sincere wish to certify this council tomorrow cleanly if Charleston holds firm",
                    },
                    "needs": ["Enter Westminster's Tuesday Tribunal Protocol cleanly onto Bramwell's archive record"],
                    "intentions": "Certify Vault One and Vault Two spotless, serve the 4:00 PM Tuesday ratification protocol, and step back cleanly.",
                    "internal_monologue": "Every county vault, every acre, and every federal accession receipt stands spotless. Westminster's Tribunal opens at ten AM sharp tomorrow beside Senior Judge Halstead; four PM closes the door forever.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Iron journalistic discipline refusing both censorship complaints and premature speculation.",
                    "whole_life_pressure": "Pulling certified Kent municipal registry filings through her London stringer before her 6:00 AM Tuesday five-paper lock.",
                    "sensory_perceptions": {
                        "sight": "Eleanor Marsh bristling briefly across the oak table.",
                        "hearing": "Clerk Walter Hollis tutting softly at the gaudy Charleston tabloid headline.",
                        "touch_and_kinesthetics": "Warm brass recorder tucked securely inside her coat pocket.",
                        "smell": "Newsprint and crisp January snow.",
                        "taste": "Bitter diner coffee.",
                    },
                    "triggered_memories": ["Exposing Palmetto Exchange Bank's offshore wire just hours before Charleston's Battery voted."],
                    "emotions": {
                        "surface_emotion": "Flinty press poise",
                        "hidden_underlying_emotion": "Electric focus racing to verify that hidden £180,000 Kent registry link before sunrise",
                    },
                    "needs": ["Put Charleston's tabloid smear in front of Fenwick right now, then sprint back to her bureau to verify London's final receipt"],
                    "intentions": "Deliver the Charleston clip cleanly, shut down Marsh's irritation, and promise a verified 6:00 AM Tuesday front page.",
                    "internal_monologue": "Wait until six AM tomorrow morning, everyone. If my London stringer pulls certified Kent land-registry ink tying Thames and Solent straight to a hidden £180,000 lien behind Beatrice's back, Charleston's trustees will choke on that tabloid over breakfast.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Old centralized-Baltimore frustration flaring one beat before her new rotating-council discipline reins it back.",
                    "whole_life_pressure": "Coordinating Cape May, Wilmington, and Annapolis delegates arriving for tomorrow's 10:00 AM bench.",
                    "sensory_perceptions": {
                        "sight": "Bold red tabloid ink reading 'BRITISH CROWN ENCROACHMENT.'",
                        "hearing": "Isabel slicing straight back without blinking once.",
                        "touch_and_kinesthetics": "Silver fountain pen tapping once against her leather binder.",
                        "smell": "Oak polish and damp wool.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Margaret Fenwick reminding her in Nassau that equal houses mean nobody controls the press or the gavel."],
                    "emotions": {
                        "surface_emotion": "Sharp institutional flash turning to dry respect",
                        "hidden_underlying_emotion": "Real alarm knowing how badly that headline rattles Charleston's Battery board tonight",
                    },
                    "needs": ["Keep Annapolis, Baltimore, and Cape May steady while Fenwick works Owen Gallagher and Graham Pinckney"],
                    "intentions": "Own her brief snap cleanly and coordinate tonight's legal prep with Margaret Fenwick.",
                    "internal_monologue": "Old habits die slow, Eleanor; barking at Isabel Morales never worked once all winter. Focus on tomorrow's ten AM sitting and pray Owen Gallagher swings St. Michaels clean tonight.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded stillness absorbing Westminster's formal 4:00 PM Tuesday clock without panic.",
                    "whole_life_pressure": "Nineteen hours and forty-five minutes until Senior Judge Halstead and Dr. Alistair Finch open Hearing Room One.",
                    "sensory_perceptions": {
                        "sight": "Clerk Walter Hollis polishing County Asset Tag 409 beside Vault Two with quiet small-town pride.",
                        "hearing": "Sheriff Cole Harlan confirming Bramwell Courthouse security runs spotless tomorrow morning.",
                        "touch_and_kinesthetics": "Finch's navy-ribboned Tribunal Protocol cool beneath her palms.",
                        "smell": "Old cedar bindings and cold air.",
                        "taste": "Clear resolve.",
                    },
                    "triggered_memories": ["Standing on snowy Courthouse Square twelve hours before Senior Judge Halstead's December seventh gavel."],
                    "emotions": {
                        "surface_emotion": "Calm archival steel",
                        "hidden_underlying_emotion": "Deep trust in Isabel's overnight reporting and in the Dual-Chamber bridge they built",
                    },
                    "needs": ["Log Whitehall's Tribunal Protocol cleanly, keep tonight steady, and walk into Tuesday dawn wide awake"],
                    "intentions": "Accept Finch's protocol on the record, back Isabel's press independence cleanly, and set tomorrow's 7:45 AM staging at Halvorsen Manor.",
                    "internal_monologue": "Vault One spotless, Vault Two spotless, Asset Tag four-oh-nine ready, and Senior Judge Halstead sitting beside Alistair Finch at ten sharp tomorrow. Let Thames and Solent throw cheap headlines at Charleston; daylight hits at six AM.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_judge_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Dry Virginia judicial steadiness reviewing tomorrow's Dual-Bench protocol beside Magistrate Boyd Fletcher.",
                    "whole_life_pressure": "Ensuring Bramwell Courthouse Hearing Room One runs airtight federal and transatlantic video links at 10:00 AM sharp Tuesday.",
                    "sensory_perceptions": {
                        "sight": "Examiner Patricia Lindholm's stamped Sunday USPTO dismissal lying squarely beside Whitehall's Tribunal docket.",
                        "hearing": "Snowplows clearing Bramwell Courthouse square outside his chambers.",
                        "touch_and_kinesthetics": "Heavy wooden bench file smooth under his palms.",
                        "smell": "Old law books and warm wood polish.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Certifying County Asset Tag 409 live into Justice Malcolm Rolle's Nassau courtroom four weeks ago."],
                    "emotions": {
                        "surface_emotion": "Impartial judicial readiness",
                        "hidden_underlying_emotion": "Dry Virginia pleasure presiding over another clean open-daylight sitting in Bramwell",
                    },
                    "needs": ["Verify every court video feed to Charleston, Savannah, Cape May, Wilmington, and Kew Gardens tests green before 9:30 AM Tuesday"],
                    "intentions": "Sign off on tomorrow morning's courtroom seating and await 10:00 AM sharp.",
                    "internal_monologue": "First Richmond, then Nassau, now Westminster's parliamentary clock. Tell Clerk Walter Hollis to keep Asset Tag four-oh-nine plugged in; Hearing Room One opens at ten sharp tomorrow.",
                    "offscreen_activity": "Inside Bramwell Courthouse chambers, Senior Circuit Judge Arthur Halstead reviews Examiner Lindholm's dismissal alongside Whitehall's Tribunal Protocol and confirms live 10:00 AM court readiness.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "CLERK WALTER HOLLIS locks Vault Two beside County Asset Tag 409 and SHERIFF COLE HARLAN. DR. ALISTAIR FINCH and PHILIPPA GRANT lay a navy-ribboned parchment before unshielded CLARA, MARGARET FENWICK, ELEANOR MARSH, VIVIENNE HARGRAVE, BEATRICE ASHWORTH, HENRIK, and Damian.\n\n"
                "ALISTAIR FINCH\n"
                "Vault One, Vault Two's retired brass locket and Deed Book C, three hundred ninety-six permanent public acres, seven hundred thousand public dollars, and Examiner Lindholm's USPTO Accession One-Zero-Two all certify spotless. Pursuant to Westminster's Parliamentary Heritage directive, I hereby serve Whitehall's binding Tuesday, February Second Transatlantic Ratification Tribunal Protocol. Between ten AM and four PM tomorrow in Hearing Room One beside Senior Judge Arthur Halstead, all seven American houses plus Ashworth Herbarium must ratify one unified, zero-walkout settlement with zero private money touching Kent's four-hundred-twenty-thousand-pound roof match, or Clause Nine Kew reversion opens automatically. "
                + sc("N", "rule_or_effect", "trg_whitehall_feb2_unanimous_ratification_seal", 100, {"name": "Westminster Feb 2 Unanimous Transatlantic Ratification Tribunal (10 AM-4 PM)", "activation_status": "active", "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_alistair_finch", "npc_margaret_fenwick", "npc_graham_pinckney", "npc_beatrice_ashworth"], "cooldown_or_timer_hours": 26, "condition": "Served Feb 1 at 2:15 PM by Dr. Alistair Finch under Westminster Parliamentary Heritage scrutiny: between 10:00 AM and 4:00 PM on Tuesday, Feb 2 in Bramwell Hearing Room One alongside Senior Judge Arthur Halstead, all seven American houses and Ashworth Herbarium of Kent must enter a unified, zero-walkout Dual-Chamber ratification backed by USPTO/Kew receipts and verified zero private bailouts for Kent's £420,000 roof match.", "exceptions": ["Cannot touch Bramwell's 396 permanent public acres, $700,000 public endowments, Vault One, or Alderbrook Hall's clear title", "Satisfied permanently upon unanimous 7+1 Dual-Chamber ratification and clean UK National Heritage eligibility verification before 4:00 PM Feb 2"], "hard_invariants": ["Zero Halvorsen compulsion permitted on Finch, Grant, Halstead, Pinckney, Ashworth, or any trustee under Clause Four and trg_hearth_threshold_covenant", "Beatrice Ashworth's £420,000 Kent glasshouse roof matching gap must clear strictly on public open-commons merit with zero Halvorsen private charity"], "intensity_driver": "season_4_act_3_trigger_2_whitehall_feb2_unanimous_tribunal_protocol"}, "Dr. Alistair Finch formally serves Westminster's binding Tuesday Feb 2 Transatlantic Ratification Tribunal Protocol ahead of Season 4 Finale", trigger_id="trg_whitehall_feb2_unanimous_ratification_seal")
                + "\n\n"
                "The glass vestibule door bangs open. ISABEL strides straight to the oak table slapping a garish Monday Charleston tabloid flat beside Finch's royal seal.\n\n"
                "ISABEL\n"
                "Read what Thames and Solent's surviving London directors just bought off a South Carolina PR cutout: 'British Crown Encroachment Targets Charleston Wharves!' Graham Pinckney's Battery trustees are blowing up his phone right now, less than twenty hours before ten o'clock!\n\n"
                "ELEANOR MARSH\n"
                "Good Lord, Miss Morales, you knew London hired PR consultants Friday! Could your bureau not have flagged Charleston's editors before that garbage hit newsstands?\n\n"
                "ISABEL\n"
                "Watch your tone, Registrar Marsh! Five independent papers do NOT run back-channel censorship calls to rival editors! I chase the money trail in daylight, and I am pulling one more certified British registry record overnight before my six-AM Tuesday front page locks. Read it over breakfast!\n\n"
                "MARGARET FENWICK\n"
                "Stand down, Eleanor; Miss Morales is dead right. Owen Gallagher meets St. Michaels's trustees tonight over Chamber One's harbor firewall. If we hold St. Michaels, tomorrow morning comes down strictly to breaking that London smear in front of Graham Pinckney.\n\n"
                "CLARA\n"
                "Tribunal Protocol logged clean, Dr. Finch. Seven-forty-five sharp on Halvorsen Manor's west portico tomorrow morning; we read Isabel's six-AM front page together and walk into Hearing Room One wide awake."
            )
        },
        "player_handoff": {
            "active_dilemma": "Dr. Alistair Finch served Westminster's binding Tuesday 10:00 AM-4:00 PM Transatlantic Ratification Tribunal Protocol right as Isabel exposed Thames & Solent's Charleston tabloid smear rattling Graham Pinckney's trustees overnight.",
            "prompt": "Step into Halvorsen Manor's firelit library at 10:15 PM Monday night beside unshielded Clara for one unhurried, deeply earned evening before Tuesday, February 2's Crown Compliance Bench dawns.",
        },
    }

    # =========================================================================
    # BEAT 239: Eve of the Bench (Monday, Feb 1, 2027 | 10:15 PM) [NON-GRAPHIC SOFT-EROTIC ADULT SENSUAL PROSE]
    # =========================================================================
    move_239 = (
        "Eight hours later at ten-fifteen quiet Monday night inside Halvorsen Manor's firelit "
        "library while fresh February snow hushes tall dark panes over our three hundred "
        "ninety-six permanent public acres and Henrik sleeps upstairs beside Vivienne and "
        "Beatrice in the quiet east wing, I lay our finalized Dual-Chamber botanical appendices "
        "gently onto the oak table behind one hundred and seventy-five consecutive zero-compulsion "
        "beats. Crossing slowly to unshielded Clara beside the warm stone hearth with zero armor "
        "left between us, I slide both gentle palms smoothly along her waist and murmur softly "
        "that one hundred seventy-five clean turns ago I never knew earning one quiet eve beside "
        "her could make every old hollow triumph look like dust."
    )
    beat_239 = {
        "turn_metadata": {
            "beat_id": 239,
            "scene_title": "Eve of the Bench",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2027-02-01T22:15:00Z",
            "in_world_day_label": "Monday, Feb 1, 2027 | 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours",
            "calendar_check": "Advances monotonically +8h from 2027-02-01T14:15:00Z (Beat 238) to 2027-02-01T22:15:00Z; grounded inside Halvorsen Manor's firelit library on the eve of Feb 2.",
            "why_cut_here": "Delivers Chunk 17's second consenting adult intimacy beat in non-graphic soft-erotic adult sensual prose (completing an exact 50/50 stylistic balance with Beat 233's crisp HBO fade-to-black), honoring 175 unbroken zero-compulsion turns before Tuesday dawn breaks.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Damian want complete, unhurried physical and emotional presence on the quiet threshold before Season 4 Finale's Tuesday Crown Compliance Bench.",
                    "what_if_they_fail": "They miss the stillness they spent four seasons of hard craft and restraint earning.",
                    "why_now": "10:15 PM on Monday, Feb 1 -- less than twelve hours before Tuesday's 10:00 AM Westminster Tribunal opens.",
                },
                "value_charge_flip": "pre_finale_tension: high_stakes_pressure -> anchored_sensual_devotion",
                "active_opposition_and_clock": "Tuesday Feb 2 10:00 AM Westminster Tribunal (11h 45m away) and Charleston's Article Eleven Ultimatum.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Holding onto deeply chosen, unforced intimacy and stillness when an international tribunal waits twelve hours down the snowy road.",
            "pressure_and_dilemma": "Everything they built across four seasons -- 396 public acres, $700K endowments, unbought craft, and 175 clean turns -- meets its final transatlantic reckoning at sunrise, making tonight's quiet closeness sacred.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_FINALE_LAUNCHPAD),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian reached 175 consecutive zero-compulsion turns across every federal examiner, contractor, arbitrageur, litigator, and coastal trustee without once bending free will",
                        "Alderbrook Hall's yellow quarantine tape is gone, USPTO Accession 2027-US-KEW-102 is permanent, and tomorrow morning decides Charleston and Kent",
                    ],
                    "falsely_believes": [
                        "None regarding tonight; wholly present beside Damian",
                    ],
                    "hides": [
                        "Deep luminous pride watching how completely Damian traded hollow swagger for real craft and patient love",
                    ],
                    "must_not_know": [
                        "That Owen Gallagher's St. Michaels trustees are already casting a unanimous 7-0 Aye vote tonight, or that Isabel just pulled a certified £180,000 Thames & Solent Kent registry lien",
                    ],
                },
            },
            "cause_and_effect": "Beat 238 (Finch served Westminster's Tuesday Tribunal Protocol while Isabel chased Thames & Solent's London money trail overnight) -> Because Damian and unshielded Clara claim one unhurried, deeply sensual firelit night together across 175 clean turns -> Both wake into Tuesday dawn completely anchored for Season 4 Finale's threshold.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Falling into generic melodrama or stock romance clichés.",
                    "original_chosen_reaction": "Grounding slow, warm physical closeness directly in their concrete shared history -- Beat 1's limestone steps, Alderbrook's freed stone, and 175 turns of unforced hands -- with tender, unhurried adult sensuality and zero clichés.",
                    "new_light_reframe": "Balances Beat 233's crisp fade-to-black cleanly with rich, non-graphic soft-erotic adult warmth.",
                    "voice_fingerprint_check": "Unmistakable Clara Reid warmth: dry wit yielding into luminous, chosen adult sensuality.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "175 unbroken zero-compulsion turns; deep unarmored devotion held in patient sensual restraint.",
                    "whole_life_pressure": "7:45 AM staging on the west portico tomorrow before Hearing Room One opens at 10:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight warming the curve of Clara's neck and collarbone as soft knit slides off her shoulder.",
                        "hearing": "February snow whispering against leaded panes and the steady warmth of her breath beside his ear.",
                        "touch_and_kinesthetics": "Warm skin beneath patient palms gliding along her waist, ribs, and spine.",
                        "smell": "Oak woodsmoke, soft wool, and warm skin.",
                        "taste": "Slow, unhurried kisses full of quiet heat.",
                    },
                    "triggered_memories": ["Standing on rainy limestone stairs fourteen weeks ago convinced control was the only shelter worth having."],
                    "emotions": {
                        "surface_emotion": "Patient, tender stillness",
                        "hidden_underlying_emotion": "Profound gratitude for an unforced home and chosen partner",
                    },
                    "needs": ["Hold unshielded Clara wholly in this firelit hour before dawn arrives"],
                    "intentions": "Meet her kiss unhurriedly and stay wholly present until morning.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unshielded certainty welcoming Damian's patient strength without a trace of armor.",
                    "whole_life_pressure": "Tomorrow's 10:00 AM Dual-Bench Tribunal sitting just twelve hours away.",
                    "sensory_perceptions": {
                        "sight": "Golden hearth glow softening Damian's dark eyes inches from hers.",
                        "hearing": "Oak logs settling quietly inside the stone grate.",
                        "touch_and_kinesthetics": "His warm mouth moving slow along her jaw, throat, and collarbone while her fingertips curl through his dark hair.",
                        "smell": "Cedar fire and clean linen.",
                        "taste": "Warm lips and quiet night air.",
                    },
                    "triggered_memories": ["Leaving her grandmother's brass locket behind on this exact mahogany desk at eight-thirteen PM in November."],
                    "emotions": {
                        "surface_emotion": "Luminous, warm tenderness",
                        "hidden_underlying_emotion": "Deep, fierce certainty that whatever Tuesday brings, this chosen home stands unshakeable",
                    },
                    "needs": ["Feel warm skin, steady breath, and unhurried closeness with Damian before morning calls"],
                    "intentions": "Draw Damian close across the firelit velvet cushions and claim every quiet hour until dawn.",
                    "internal_monologue": "One hundred seventy-five clean turns, Alderbrook's yellow tape gone, Henrik sleeping peaceful upstairs, and not a single locked secret left between us. Let tomorrow's tribunal wait behind the snow; tonight belongs wholly to warm hands and chosen ground.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Tireless five-paper investigative stamina pulling certified UK land-registry records past midnight London time.",
                    "whole_life_pressure": "Locking her blazing 6:00 AM Tuesday five-paper front page naming both the Charleston tabloid wire AND Kent's hidden £180,000 commercial lien.",
                    "sensory_perceptions": {
                        "sight": "Certified Kent County Land Registry printout showing a £180,000 Thames & Solent secondary lien acquired three weeks ago.",
                        "hearing": "The Heidelberg press warming up for Tuesday's 6:00 AM run.",
                        "touch_and_kinesthetics": "Ink-smudged thumb gripping a hot diner mug.",
                        "smell": "Fresh newsprint and strong coffee.",
                        "taste": "Scorched coffee.",
                    },
                    "triggered_memories": ["Pulling Dominion Clearinghouse's $40M bond schedule through the night back in November."],
                    "emotions": {
                        "surface_emotion": "Fierce, unbought triumph",
                        "hidden_underlying_emotion": "Quiet satisfaction knowing Thames & Solent's final London ambush dies at six AM sharp",
                    },
                    "needs": ["Print clean, airtight verified records across five Atlantic papers and drop fresh copies on Halvorsen Manor's porch at 7:45 AM"],
                    "intentions": "Lock the 6:00 AM front page strictly on bureau authority and drive up Mill Creek Road at dawn.",
                    "internal_monologue": "Bingo! Certified Kent municipal land-registry roll: Thames and Solent's surviving London senior partner bought a secondary £180,000 commercial lien beside Beatrice's conservatory three weeks ago specifically to stall her April roof grant -- the exact same partner who funded Charleston's Monday tabloid smear! Five states read both receipts at six AM sharp.",
                    "offscreen_activity": "Overnight at the Bramwell Chronicle newsroom, Isabel Morales obtains certified British land-registry records proving Thames & Solent's surviving London partner funded both Charleston's tabloid smear and a hidden £180,000 commercial lien targeting Kent's roof grant, locking Tuesday's 6:00 AM five-paper front page.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Soft February snow hushes dark panes while oak logs glow amber inside the stone hearth. Unshielded CLARA leans warm into Damian's steady palms, sliding both hands gently up to unfasten his dark linen collar with radiant tenderness.\n\n"
                "CLARA\n"
                "One hundred and seventy-five straight turns without forcing one living mind, Mr. Halvorsen. Look at what ordinary craft built since October rain on those limestone steps: three hundred ninety-six open public acres, Alderbrook's yellow plastic sliced clean off Vivienne's stone, Henrik sleeping easy upstairs, and two stubborn botanists trading live cuttings across an ocean. Every old parlor trick looks like dust beside this room. Come here.\n\n"
                "Her fingertips glide warmly into the dark hair at his nape as she rises gently onto her toes, meeting his lips in a slow, lingering kiss full of quiet heat and unhurried certainty.\n\n"
                "CLARA\n"
                "Unhurried, love. Keep your hands warm right along my waist and ribs while this soft knit slips easy off my shoulder. Tomorrow morning Senior Judge Halstead and Alistair Finch open Hearing Room One, Isabel brings whatever truth she pulled out of London, and we stand straight before Charleston in daylight. Tonight I want only your mouth moving slow along my jaw and throat while the fire settles low.\n\n"
                "Golden firelight glides softly across warm skin as Damian's lips trace in patient restraint from her mouth along the curve of her neck down to the steady pulse resting above her collarbone, every caress lingering gently while her breath warms his cheek and her palms slide softly down his spine. "
                + sc("M", "pc_damian", "pc_damian", 25, {"location": "halvorsen_manor_library", "emotional": "quiet_169_beat_chosen_stillness -> deep_175_beat_sensual_devotion"}, "Damian meets unshielded Clara in patient, non-graphic sensual closeness across 175 unbroken zero-compulsion turns on the eve of Feb 2")
                + " "
                + sc("M", "person_or_agent", "npc_clara", 25, {"location": "halvorsen_manor_library", "emotional": "grounded_unhurried_eve_calm -> radiant_175_beat_chosen_belonging"}, "Clara claims unhurried, deeply chosen sensual intimacy beside Damian before Tuesday's Crown Compliance Bench")
                + "\n\n"
                "CLARA\n"
                "Right there. Stay wholly close against me while winter snow seals Mill Creek quiet outside our shutters. Zero brass lockets resting cold between us, zero hollow midnight games, zero debts left hiding behind locked doors. Only warm skin, steady breath, your lips lingering softly along my collarbone, your fingers sliding gently through my hair, and two stubborn adults who earned every honest inch of this home. Hold me close until sunrise.\n\n"
                "Her mouth finds his again in slow, deep warmth as amber light softens the curve of her shoulder and he draws her gently across the velvet cushions.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "With 175 unbroken zero-compulsion turns behind you and one unhurried eve claimed beside unshielded Clara, Tuesday, February 2 dawns -- two hours and fifteen minutes before Senior Circuit Judge Arthur Halstead and Dr. Alistair Finch open the final Crown Compliance Bench.",
            "prompt": "Step out onto Halvorsen Manor's frost-bright white-oak west portico at 7:45 AM Tuesday morning, February 2, 2027 beside unshielded Clara, Henrik, Vivienne Hargrave, and Beatrice Ashworth to meet Margaret Fenwick, Eleanor Marsh, Sheriff Harlan, Martin Galloway, and Isabel Morales's blazing 6:00 AM front page.",
        },
    }

    # =========================================================================
    # BEAT 240: Threshold of February Second (Tuesday, Feb 2, 2027 | 7:45 AM) [SEASON 4 ACT III CURTAIN / FINALE LAUNCHPAD]
    # =========================================================================
    move_240 = (
        "Nine hours and thirty minutes across the fade-to-black to seven-forty-five bright "
        "Tuesday morning, February second, two hours and fifteen minutes before Senior Circuit "
        "Judge Arthur Halstead and Dr. Alistair Finch open the Crown Compliance Bench, I step "
        "out onto Halvorsen Manor's frost-silvered white-oak west portico overlooking all three "
        "hundred ninety-six permanent public acres beside unshielded Clara, Henrik, Vivienne "
        "Hargrave, and Beatrice Ashworth with open hands and zero compulsion across one hundred "
        "and seventy-six consecutive beats. Watching Rotating Chair Margaret Fenwick, Eleanor "
        "Marsh, Sheriff Cole Harlan, Investigator Martin Galloway, and wind-flushed Isabel "
        "Morales climb our snowy stairs carrying Tuesday's blazing six-AM five-paper front page "
        "right as Graham Pinckney rings live onto Fenwick's phone, I hold rock-still on the "
        "threshold of Season Four's final reckoning."
    )
    beat_240 = {
        "turn_metadata": {
            "beat_id": 240,
            "scene_title": "Threshold of February Second",
            "location_id": "loc_halvorsen_manor_west_portico",
            "in_world_timestamp": "2027-02-02T07:45:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 | 7:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 30 minutes",
            "calendar_check": "Advances monotonically +9h30m from 2027-02-01T22:15:00Z (Beat 239) to 2027-02-02T07:45:00Z (Tuesday, Feb 2, 2027); lands squarely at the white-knuckle threshold 2h15m before Season 4 Finale's 10:00 AM Crown Compliance Bench.",
            "why_cut_here": "Delivers the explosive Season 4 Act III curtain and Finale launchpad: 176 straight zero-compulsion turns, St. Michaels flipping 7-0 Aye on Chamber One's harbor firewall (breaking 3-3 into 4-2!), Isabel's blazing 6 AM five-paper front page exposing Thames & Solent's hidden £180,000 Kent registry lien behind Charleston's tabloid smear, and Graham Pinckney ringing live from Courthouse Square giving them 2 hours 15 minutes until 10:00 AM sharp in Hearing Room One!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Margaret Fenwick, Clara, Vivienne, and Beatrice want Charleston and Savannah to ratify the Dual-Chamber 7+1 Compact cleanly at 10:00 AM; Graham Pinckney wants live courtroom proof under Judge Halstead and Dr. Finch that neither Westminster nor Thames & Solent's newly exposed £180,000 Kent registry lien holds any silent string over Kent's Eighth Seat.",
                    "what_if_they_fail": "Charleston and Savannah invoke Article Eleven at 10:00 AM, shattering Westminster's 4:00 PM unanimous ratification seal, leaving Kent's £420,000 roof stranded, and triggering Kew's Clause Nine reversion.",
                    "why_now": "7:45 AM on Tuesday, February 2, 2027 -- exactly two hours and fifteen minutes before the 10:00 AM Crown Compliance Bench opens in Hearing Room One.",
                },
                "value_charge_flip": "transatlantic_deadlock: 3_to_3_stalemate -> 4_to_2_finale_countdown_with_kent_lien_exposed",
                "active_opposition_and_clock": "2h 15m to Tue Feb 2 10:00 AM Crown Compliance Bench; 8h 15m to 4:00 PM Westminster Unanimous Ratification guillotine; Charleston Article Eleven Ultimatum; newly exposed £180,000 Thames & Solent Kent municipal registry lien.",
                "someone_behaves_badly": "Graham Pinckney refuses to concede over speakerphone even after Isabel's 6 AM exposé hits Charleston, snapping sharply that discovering a hidden £180,000 London lien on Kent's own registry proves Charleston was right to read the fine print before signing.",
            },
            "core_problem": "Walking into Tuesday morning's 10:00 AM Dual-Bench Transatlantic Tribunal with St. Michaels newly won (4-2), federal quarantine permanently buried, and 176 zero-compulsion beats intact -- yet needing to neutralize Thames & Solent's hidden £180,000 Kent registry lien cleanly in daylight to earn Charleston's and Savannah's unanimous ink before 4:00 PM.",
            "pressure_and_dilemma": "Everything hinges on the final 16-beat Season 4 Finale (Chunk 18): zero Halvorsen charity may touch Beatrice's £420,000 roof match or Kent's £180,000 lien, zero coercion may touch any trustee or Westminster observer, and Charleston plus Savannah demand airtight open-court proof by 10:00 AM sharp.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_FINALE_LAUNCHPAD),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Her 6:00 AM Tuesday five-paper front page broke certified British corporate and land-registry records proving Thames & Solent's surviving London senior partner paid for Monday's Charleston tabloid smear AND quietly acquired a secondary £180,000 commercial lien inside Kent's municipal land registry three weeks ago specifically to stall Beatrice Ashworth's April 1 roof match",
                    ],
                    "falsely_believes": [
                        "None; every single figure is certified on five front pages",
                    ],
                    "hides": [
                        "Fierce unbought satisfaction dropping another transatlantic syndicate's hidden blade straight into sunlight two hours before gavel",
                    ],
                    "must_not_know": [
                        "Vampire biology or hereditary vervain compulsion immunity",
                    ],
                },
                "npc_margaret_fenwick": {
                    "knows": [
                        "Owen Gallagher's St. Michaels local trustees voted 7-0 Aye overnight on Clara and Vivienne's Dual-Chamber Sovereign Firewall, breaking the 3-3 deadlock into 4-2 (Annapolis, Baltimore, Cape May, St. Michaels vs. Charleston and Savannah, with Bramwell holding the seventh voice)",
                        "Westminster still requires zero-walkout unanimity by 4:00 PM today, meaning Charleston and Savannah MUST come aboard cleanly inside Hearing Room One",
                    ],
                    "falsely_believes": [
                        "That hearing Isabel's 6:00 AM exposé will immediately soften Pinckney's tone on speakerphone",
                    ],
                    "hides": [
                        "Electric relief over St. Michaels's 7-0 flip tempered instantly by Pinckney's razor focus on Kent's £180,000 lien",
                    ],
                    "must_not_know": [
                        "How Beatrice and Clara will clear Thames & Solent's £180,000 Kent lien cleanly inside Hearing Room One without violating Westminster's zero-private-inducement rule",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Thames & Solent's surviving London partner bought a hidden £180,000 commercial lien inside Kent's local land registry three weeks ago -- the exact reason Simon Pritchard felt so smug about April rain hitting her rafters",
                        "She still refuses a single private Halvorsen penny and will face that lien strictly under British and American daylight law at 10:00 AM",
                    ],
                    "falsely_believes": [
                        "None; eyes wide open entering Tuesday's bench",
                    ],
                    "hides": [
                        "White-hot Kent fury turning immediately into crisp legal steel",
                    ],
                    "must_not_know": [
                        "What exact legal lever Dr. Alistair Finch and Senior Judge Halstead hold over an indicted firm's secondary lien during today's Tribunal",
                    ],
                },
                "npc_graham_pinckney": {
                    "knows": [
                        "St. Michaels just flipped 7-0 Aye on Chamber One's harbor firewall, leaving Charleston and Savannah as the sole two holdouts",
                        "Isabel Morales's 6:00 AM front page exposed Thames & Solent funding Monday's Charleston smear AND holding a secondary £180,000 lien inside Kent's local registry",
                    ],
                    "falsely_believes": [
                        "That unless that £180,000 Kent lien is neutralized under lawful judicial receivership today, Thames & Solent could still squeeze Kent's Eighth Seat from London",
                    ],
                    "hides": [
                        "Grudging recognition that he ACTUALLY WANTS to vote Aye at 10:00 AM once Kent's registry lien is stripped clean in open court",
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik",
                    ],
                },
            },
            "cause_and_effect": "Beat 239 (Damian and Clara closed 175 clean turns in unhurried firelit closeness on the eve of Feb 2) -> Because Tuesday dawn delivers St. Michaels's 7-0 Aye flip (4-2), Isabel's blazing 6:00 AM five-paper exposé of Thames & Solent's Charleston smear AND hidden £180,000 Kent registry lien, and Pinckney's 10:00 AM courtroom ultimatum -> Season 4 Act III closes on a white-knuckle two-hour countdown straight into Season 4 Finale's Crown Compliance Bench (Chunk 18, Beats 241-256).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Apologizing sheepishly over speakerphone and voting Aye immediately.",
                    "original_chosen_reaction": "Using Isabel's own 6:00 AM exposé sharply -- acknowledging St. Michaels flipped and London planted the smear, yet insisting Charleston will NOT sign Chamber Two until open court strips Thames & Solent's £180,000 lien off Kent's registry cleanly at 10:00 AM!",
                    "new_light_reframe": "Makes Pinckney razor-smart and builds a genuinely thrilling, fair-minded Season 4 Finale problem for Chunk 18.",
                    "voice_fingerprint_check": "Acid, rigorous Charleston legal realism ('secondary lien', 'Hearing Room One', 'ten AM sharp').",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Panicking over the newly exposed £180,000 Kent lien.",
                    "original_chosen_reaction": "Going glacial and furious for two seconds, then connecting the dots instantly to Simon Pritchard's federal receivership and demanding Judge Halstead and Finch put Thames & Solent's London books straight under daylight at ten o'clock.",
                    "new_light_reframe": "Turns a nasty dawn surprise into Beatrice's finest fighting hour heading into the Finale.",
                    "voice_fingerprint_check": "Formidable Kent botanical steel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "176 consecutive zero-compulsion turns steady as granite; exhilarated calm facing the final two-hour sprint to Season 4's Finale.",
                    "whole_life_pressure": "Two hours and fifteen minutes until Senior Circuit Judge Arthur Halstead and Dr. Alistair Finch bang the 10:00 AM gavel in Hearing Room One.",
                    "sensory_perceptions": {
                        "sight": "Bright February sunrise gilding all 396 permanent public acres below Henrik's rebuilt white-oak rail.",
                        "hearing": "Graham Pinckney's crisp Charleston baritone snapping over Fenwick's speakerphone.",
                        "touch_and_kinesthetics": "Clara's warm gloved hand resting calm against his empty wool sleeve.",
                        "smell": "Fresh newsprint, frost-bright pine, and hot coffee.",
                        "taste": "Clean winter morning.",
                    },
                    "triggered_memories": ["Every single winter porch and archive step across 240 beats without forcing one living mind since Season 1."],
                    "emotions": {
                        "surface_emotion": "Dry, unshakeable poise",
                        "hidden_underlying_emotion": "Fierce, quiet readiness to bring Season 4 home cleanly in open court",
                    },
                    "needs": ["Walk into Hearing Room One at 10:00 AM sharp beside Clara, Henrik, Vivienne, and Beatrice with clean hands"],
                    "intentions": "Stand steady beside Clara as Season 4 Finale's countdown begins.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought five-paper pride dropping the final puzzle piece onto the snowy rail strictly on her own authority.",
                    "whole_life_pressure": "Securing her front-row press bench inside Hearing Room One before 9:45 AM sharp.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Ashworth's eyes flashing steel as she reads Kent's £180,000 registry line aloud.",
                        "hearing": "Investigator Galloway whistling low beside Sheriff Harlan.",
                        "touch_and_kinesthetics": "Crisp cold stack of Tuesday's front page tucked under her elbow.",
                        "smell": "Fresh black ink and winter snow.",
                        "taste": "Hot diner coffee.",
                    },
                    "triggered_memories": ["Swearing on Courthouse steps in November she would keep a live notebook trained on every gate in Bramwell forever."],
                    "emotions": {
                        "surface_emotion": "Blazing press command",
                        "hidden_underlying_emotion": "Quiet respect for Beatrice Ashworth refusing to blink once at Thames & Solent's last dirty trick",
                    },
                    "needs": ["Deliver certified British registry copies cleanly onto the public record and take her front press seat at 10:00 AM"],
                    "intentions": "Hand Galloway and Beatrice their verified copies and head straight downhill to Courthouse Square.",
                    "internal_monologue": "Wait until Westminster's parliamentary clerks read Tuesday's five-paper front page: the exact London house that filed their query just got caught paying for Charleston smears and hiding a £180,000 Kent registry lien. See you on the press bench at ten.",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned legislative drive sensing victory within arm's reach if they clear Pinckney's final lien hurdle.",
                    "whole_life_pressure": "Holding Annapolis, Baltimore, Cape May, Wilmington, and newly flipped St. Michaels unified through 10:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Eleanor Marsh nodding crisp approval beside her as St. Michaels's 7-0 flip lands.",
                        "hearing": "Pinckney holding firm from Courthouse Square two miles downhill.",
                        "touch_and_kinesthetics": "Cold phone warm against her wool glove.",
                        "smell": "Pine frost and fresh ink.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Taking the rotating gavel in Nassau promising decentralized houses could solve hard fights honestly."],
                    "emotions": {
                        "surface_emotion": "Focused senatorial steel",
                        "hidden_underlying_emotion": "Real exhilaration hearing Pinckney effectively admit Charleston votes Aye the instant Kent's £180,000 lien dies in court",
                    },
                    "needs": ["Keep everyone razor-focused for the 10:00 AM sitting beside Judge Halstead and Dr. Finch"],
                    "intentions": "Announce St. Michaels's 7-0 flip cleanly, take Pinckney's 10:00 AM challenge straight on, and rally the council downhill.",
                    "internal_monologue": "St. Michaels flipped seven to zero overnight! Four to two now, and Graham Pinckney practically just told us his exact price for Charleston and Savannah: strip Thames and Solent's dirty £180,000 lien off Kent's registry in open court at ten sharp.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Flinty Kent resilience turning shock at Thames & Solent's hidden £180,000 lien straight into courtroom steel.",
                    "whole_life_pressure": "Both her £420,000 roof match AND Thames & Solent's hidden £180,000 Kent lien now converge at 10:00 AM sharp.",
                    "sensory_perceptions": {
                        "sight": "Certified Kent County Land Registry copy glowing crisp across Isabel's front page.",
                        "hearing": "Martin Galloway confirming Richmond DOJ can flag fraudulent cross-border creditor encumbrances straight to Judge Halstead.",
                        "touch_and_kinesthetics": "Plain silver Kent vervain tin firm inside her tweed coat.",
                        "smell": "Fresh newsprint and crisp snow.",
                        "taste": "Sharp focus.",
                    },
                    "triggered_memories": ["Simon Pritchard smiling coldly at the Blue Ridge Inn assuring her April rain would still reach her rafters."],
                    "emotions": {
                        "surface_emotion": "Icy English wrath harnessed into discipline",
                        "hidden_underlying_emotion": "Fierce gratitude toward Isabel Morales for exposing that hidden lien two hours before gavel",
                    },
                    "needs": ["Walk straight into Hearing Room One at 10:00 AM and bury Thames & Solent's London partners cleanly under both flags"],
                    "intentions": "Own Kent's registry fight squarely alongside Vivienne and Clara and march downhill for 10:00 AM.",
                    "internal_monologue": "That is why Simon Pritchard smirked about April rain! His London partners bought a secondary £180,000 municipal lien behind my back to jam Kent's roof match! Put those certified records straight under Senior Judge Halstead's and Alistair Finch's lamps at ten o'clock sharp.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded morning radiance anchored by 176 consecutive clean turns and Damian's steady warmth beside her.",
                    "whole_life_pressure": "Two hours and fifteen minutes to bring Season 4's entire transatlantic arc home cleanly in Hearing Room One.",
                    "sensory_perceptions": {
                        "sight": "All 396 permanent public acres sparkling white below Henrik's rebuilt white-oak rail.",
                        "hearing": "Henrik flexing his scarred shoulder calmly beside Damian with quiet fraternal ease.",
                        "touch_and_kinesthetics": "Warm wool glove resting light against Damian's empty sleeve.",
                        "smell": "Blue Ridge snow, oak woodsmoke, and fresh five-paper ink.",
                        "taste": "Crisp morning air.",
                    },
                    "triggered_memories": ["Beat 1's rainy Archive steps, Beat 128's snow, Beat 192's Thursday bourbon, and every honest mile to Beat 240."],
                    "emotions": {
                        "surface_emotion": "Clear, steady command",
                        "hidden_underlying_emotion": "Deep, incandescent certainty that daylight, open craft, and unforced will finish Season 4 whole",
                    },
                    "needs": ["Bring every verified receipt straight into Hearing Room One at 10:00 AM sharp"],
                    "intentions": "Rally the whole house cleanly toward Bramwell Courthouse Square as Season 4 Finale begins.",
                    "internal_monologue": "One hundred seventy-six consecutive clean turns, St. Michaels flipped seven to zero, Alderbrook's yellow tape gone, and Isabel just handed us Thames and Solent's last hidden blade two hours before gavel. Let us go finish February second.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Razor Whitehall impartiality turning electric the instant Isabel's 6:00 AM front page lands on his Blue Ridge Inn breakfast tray.",
                    "whole_life_pressure": "Convening Hearing Room One at 10:00 AM sharp beside Senior Circuit Judge Arthur Halstead with Westminster's Parliamentary Tribunal link live.",
                    "sensory_perceptions": {
                        "sight": "Tuesday's blazing five-paper headline exposing Thames & Solent's Charleston smear and hidden £180,000 Kent lien.",
                        "hearing": "Philippa Grant setting her teacup down sharp with dry Oxford delight.",
                        "touch_and_kinesthetics": "Royal-waxed Westminster compliance ledger solid under his forearm.",
                        "smell": "Chamomile-vervain tea and fresh newsprint.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Simon Pritchard taunting him in steel cuffs that Westminster queries cannot be arrested."],
                    "emotions": {
                        "surface_emotion": "Impeccable diplomatic gravity",
                        "hidden_underlying_emotion": "Dry, unmistakable Oxford satisfaction realizing Westminster's own query just boomeranged straight onto Thames & Solent",
                    },
                    "needs": ["Enter Isabel's certified UK registry exhibits onto Westminster's live tribunal docket at 10:00 AM sharp"],
                    "intentions": "Walk across snowy Courthouse Square beside Philippa Grant to join Senior Judge Halstead before 9:45 AM.",
                    "internal_monologue": "Thames and Solent's surviving London senior partner filed a Parliamentary Heritage Query claiming American impropriety while secretly funding Charleston smears and buying a £180,000 lien to block Ashworth Herbarium's roof match. Westminster's ten AM link is going to be unforgettable.",
                    "offscreen_activity": "At the Blue Ridge Inn, Dr. Alistair Finch and Philippa Grant read Isabel's 6:00 AM five-paper exposé of Thames & Solent's Charleston smear and hidden £180,000 Kent lien before walking to Bramwell Courthouse for the 10:00 AM Bench.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR WEST PORTICO - MORNING\n\n"
                "Crisp February sunrise gilds snow across all 396 permanent public acres below Henrik's rebuilt white-oak rail. MARGARET FENWICK, ELEANOR MARSH, SHERIFF COLE HARLAN, INVESTIGATOR GALLOWAY, and wind-flushed ISABEL climb the stairs carrying Tuesday's blazing six-AM five-paper front page before Damian, unshielded CLARA, HENRIK, VIVIENNE HARGRAVE, and BEATRICE ASHWORTH.\n\n"
                "MARGARET FENWICK\n"
                "Breakthrough first, Clara: Owen Gallagher's St. Michaels trustees read Chamber One's harbor firewall overnight and voted seven to zero Aye! The three-to-three tie just broke four to two, leaving ONLY Charleston and Savannah under Article Eleven! "
                + sc("W", "group_or_faction", "grp_rotating_coastal_council", 50, {"cohesion": "3_to_3_deadlock -> 4_to_2_st_michaels_flipped_aye_pending_charleston_and_savannah"}, "St. Michaels votes 7-0 Aye on Chamber One's harbor firewall overnight, breaking the 3-3 coastal deadlock to 4-2 ahead of the 10:00 AM Crown Bench")
                + "\n\n"
                "ISABEL slaps her fresh six-AM five-paper front page cleanly onto the oak rail.\n\n"
                "ISABEL\n"
                "And here is what my bureau verified at three AM London time strictly on press ink: Thames and Solent's surviving London senior partner did NOT stop at paying for Monday's Charleston tabloid smear. Three weeks ago that exact London shell quietly bought a hidden one-hundred-eighty-thousand-pound commercial lien inside Kent's municipal land registry specifically to jam Beatrice Ashworth's April roof match! "
                + sc("M", "person_or_agent", "npc_beatrice_ashworth", 50, {"emotional": "crisp_dignified_warmth -> icy_kent_steel_exposed_180k_lien", "knowledge_gained": "thames_and_solent_london_partner_bought_hidden_180k_kent_registry_lien_to_stall_roof_match"}, "Isabel Morales's 6 AM five-paper front page exposes Thames & Solent's hidden £180,000 commercial lien inside Kent's municipal land registry")
                + "\n\n"
                "BEATRICE ASHWORTH\n"
                "A hidden one-hundred-eighty-thousand-pound lien behind my herbarium's back! That is why Simon Pritchard smirked about April rain! Martin, put those certified British registry slips straight beside his federal indictment!\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Already scanned straight into Senior Judge Halstead's chambers ten minutes ago, Doctor, right off my quiet Blue Ridge desk.\n\n"
                "Fenwick's phone buzzes sharp on speaker. GRAHAM PINCKNEY's crisp Charleston baritone cuts across the frosty air.\n\n"
                "GRAHAM PINCKNEY (V.O.)\n"
                "Morning from Courthouse Square, Margaret. Yes, I read St. Michaels's flip AND Miss Morales's front page over coffee, and Charleston will NOT fold over a telephone! If Thames and Solent holds a hidden one-hundred-eighty-thousand-pound hook inside Kent's own land registry, prove in open court at ten AM sharp before Judge Halstead and Alistair Finch that neither London speculators nor Westminster hold a string over Kent's Eighth Seat, or Article Eleven stands!\n\n"
                "HENRIK flexes his scarred left shoulder easily beside Damian, dry and unburdened.\n\n"
                "HENRIK\n"
                "One hundred and seventy-six straight turns without forcing one living mind, federal quarantine dead, St. Michaels home, and two hours fifteen minutes until ten o'clock sharp.\n\n"
                "CLARA rests her warm gloved hand lightly on Damian's empty sleeve beneath the bright blue sky.\n\n"
                "CLARA\n"
                "Two hours and fifteen minutes to break Thames and Solent's last London hook, clear Beatrice's Kent roof cleanly on merit, and bring Charleston and Savannah home unanimous before four PM. Come on, Damian; February second is here."
            )
        },
        "player_handoff": {
            "active_dilemma": "At 7:45 AM on Tuesday, February 2, 2027 (2h 15m before the 10:00 AM Crown Compliance Bench), St. Michaels has flipped 7-0 Aye (4-2), Alderbrook's federal quarantine is dead, and Isabel's 6:00 AM front page exposed Thames & Solent's hidden £180,000 Kent registry lien -- leaving Charleston and Savannah demanding airtight open-court proof at 10:00 AM sharp before Westminster's 4:00 PM guillotine.",
            "prompt": "Step into Bramwell Courthouse Hearing Room One at 10:00 AM Tuesday morning, February 2, 2027 beside unshielded Clara, Henrik, Vivienne Hargrave, Beatrice Ashworth, and all seven coastal houses before Senior Circuit Judge Arthur Halstead and Dr. Alistair Finch to launch Season 4 Finale (Chunk 18, Beats 241-256).",
        },
    }

    return [
        (move_237, beat_237),
        (move_238, beat_238),
        (move_239, beat_239),
        (move_240, beat_240),
    ]


CHUNK_17_CHRONICLE = (
    "From Thursday, Jan 28 at 5:45 AM to Tuesday, Feb 2 at 7:45 AM (Beats 225-240), Season 4 "
    "Act III broke Washington's bio-security siege completely while escalating the 3-3 coastal "
    "deadlock straight onto the doorstep of Tuesday's Crown Compliance Bench across 16 unbroken "
    "zero-compulsion turns (160 -> 176 consecutive beats). At pre-dawn Alderbrook Hall, Vivienne "
    "Hargrave, Beatrice Ashworth, Clara, and Virginia State Police Sergeant Rayford Moss used "
    "Isabel Morales's 6:00 AM front-page exposé to block ex-Dominion logistics director Arthur "
    "Keegan's Maryland bio-transport trucks. In Alexandria, Vivienne and Beatrice jointly filed "
    "their irrevocable USPTO Section 102 Transatlantic Open-Prior-Art Botanical Commons paired "
    "with 1864 Kew Sheet K-1864-VIII, driving unshielded Examiner Patricia Lindholm to deny "
    "Motion 27-BS-14-M2 with prejudice, refer Diane Kellerman for ethics review, and order a "
    "neutral 72-hour USDA Beltsville viability check. On Friday morning, Investigator Martin "
    "Galloway, Sheriff Cole Harlan, and Deputy U.S. Marshals arrested Dr. Marcus Aldridge in "
    "Roanoke and Simon Pritchard at Bramwell's Blue Ridge Inn ahead of his Heathrow flight, "
    "triggering Kellerman's Rule 1.16 withdrawal -- yet Pritchard's surviving London directors "
    "lodged an authentic Westminster Parliamentary Query mandating zero-fracture unanimity "
    "Tuesday. After Saturday's reading-room clash prompted Charleston's Graham Pinckney (backed "
    "by St. Michaels's Owen Gallagher and Savannah) to serve his 72-hour Article Eleven Coastal "
    "Sovereignty Ultimatum, Clara and Vivienne unveiled the Dual-Chamber Transatlantic Charter "
    "Amendment beside the 1864 springhouse stone separating American harbor exclusivity (Chamber "
    "One) from equal eight-seat Botanical Commons parity (Chamber Two). On Sunday Jan 31 at 4:45 PM, "
    "Beltsville viability and Richmond DOJ indictments led Examiner Lindholm to certify USPTO "
    "Accession 2027-US-KEW-102, vacate USDA quarantine, and permanently expire "
    "trg_federal_alderbrook_biosecurity_preemption. On Monday sunrise USDA cut yellow seals off "
    "Vivienne's four self-funded stone courses and UK National Heritage cleared Beatrice's "
    "scholarly stage for Kent's £420,000 roof match, before Dr. Alistair Finch served Westminster's "
    "Tuesday 10 AM-4 PM Tribunal Protocol. By Tuesday Feb 2 at 7:45 AM, St. Michaels flipped "
    "7-0 Aye (breaking 3-3 to 4-2), while Isabel's 6:00 AM front page exposed Thames & Solent's "
    "Charleston tabloid smear AND a hidden £180,000 Kent registry lien, giving Bramwell two "
    "hours and fifteen minutes to break London's final hook in Hearing Room One."
)


def build_custom_chunk_17_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 14 cross-season (Beat 1 -> Beat 240) multi-hop QA benchmark items for Chunk 17."""
    start_id = 1
    return [
        {
            "qa_id": f"rpg_qa_c17_{start_id + 0:04d}",
            "category": "zero_compulsion_streak_beat_1_to_240",
            "target_entity": "pc_damian",
            "evidence_beats": [50, 58, 64, 128, 192, 208, 224, 225, 226, 230, 231, 236, 240],
            "question": "Trace Damian Halvorsen's unbroken zero-compulsion honor streak from Beat 1 through Beat 240, naming every unshielded mortal adversary or official he faced across Season 4 Act III (Chunk 17) without compelling a single mind.",
            "ground_truth": {
                "streak": "176 consecutive beats without compelling a single innocent mortal (all 64 beats of Season 2 + all 64 beats of Season 3 + all 48 beats of Season 4 Acts I-III, Beats 65-240).",
                "chunk_17_unshielded_mortals_spared": [
                    "Ex-Dominion Maryland contractor director Arthur Keegan and Virginia State Police Sergeant Rayford Moss at Alderbrook's pre-dawn gate (Beat 225)",
                    "Senior Interagency Examiner Patricia Lindholm, Diane Kellerman, Dr. Marcus Aldridge, and Simon Pritchard in Alexandria federal court (Beats 226-227, 236)",
                    "Simon Pritchard during his Friday morning Blue Ridge Inn arrest (Beat 230) and Diane Kellerman during her Bramwell Chronicle withdrawal visit (Beat 231)",
                    "Five-paper bureau chief Isabel Morales, USDA Compliance Officer, Raymond Cho, Clerk Walter Hollis, Sheriff Cole Harlan, and unshielded Clara Reid throughout Beats 225-240",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c17_{start_id + 1:04d}",
            "category": "maryland_transfer_strike_crushed_27_bs_14_m2",
            "target_entity": "npc_arthur_keegan",
            "evidence_beats": [224, 225, 226, 227],
            "question": "How did Clara, Vivienne, Beatrice, Sergeant Rayford Moss, Isabel Morales, and Examiner Patricia Lindholm defeat Emergency Transfer Motion 27-BS-14-M2 without supernatural shortcuts?",
            "ground_truth": {
                "sequence": [
                    "Beat 225 (Thu 5:45 AM): When ex-Dominion Clearinghouse logistics director Arthur Keegan tried bluffing Virginia State Police Sergeant Rayford Moss into unlocking Alderbrook's cold-frames ahead of court, Beatrice verified Alderbrook's beds stood steady at 38.4F (exposing Keegan's thermal excuse) while Clara showed Moss Isabel's 6:00 AM front-page PDF exposing Keegan's 9-year Dominion Clearinghouse executive past; Moss forced both Maryland reefer trucks off private gravel.",
                    "Beats 226-227 (Thu 9:30-10:20 AM): In Alexandria, Examiner Patricia Lindholm rebuked Diane Kellerman over concealing Keegan's Dominion conflict, Vivienne and Beatrice filed their irrevocable USPTO Section 102 Transatlantic Open-Prior-Art Botanical Commons paired with 1864 Kew Sheet K-1864-VIII, and Lindholm DENIED Motion 27-BS-14-M2 with prejudice, ordered Maryland trucks off Route 6 within 60 minutes, referred Kellerman to USPTO ethics review, and ordered a neutral 72-hour USDA Beltsville viability check.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c17_{start_id + 2:04d}",
            "category": "friday_doj_felony_arrests_and_kellerman_exit",
            "target_entity": "npc_simon_pritchard",
            "evidence_beats": [212, 215, 224, 229, 230, 231],
            "question": "Trace the evidentiary chain from Friday's potassium-chloride brine dump through the simultaneous Friday Jan 29 federal felony arrests of Dr. Marcus Aldridge and Simon Pritchard and Diane Kellerman's Rule 1.16 exit.",
            "ground_truth": {
                "chain": [
                    "Investigator Martin Galloway traced Friday's broken blue brine drums to Roanoke freight invoice R-4418 billed to Simon Pritchard's Thames & Solent Washington escrow (Beat 212), paired with Russell Dalton's notarized $5,000 porch-bribe affidavit (Beat 212) and State Police flipping the subpoenaed Roanoke freight driver naming Dr. Marcus Aldridge (Beat 224).",
                    "On Thursday night (Beat 229), AUSA Kenneth Delgado confirmed Richmond federal magistrate arrest warrants effective Friday 8:30 AM right as Sheriff Cole Harlan logged Pritchard back at Bramwell's Blue Ridge Inn ahead of an 11:45 AM Dulles-to-Heathrow flight.",
                    "At 8:30-8:45 AM Friday (Beat 230), Roanoke marshals cuffed Aldridge at his lab while Galloway, Harlan, and Deputy U.S. Marshals cuffed Pritchard over Earl Grey in Bramwell's Blue Ridge Inn parlor, confiscating his British passport.",
                    "At 12:05-1:20 PM Friday (Beat 231), Diane Kellerman filed Mandatory Rule 1.16 Withdrawal from Piedmont Bio-Ventures LP with formal non-opposition to Section 102, hand-delivering her stamped copy to Isabel's newsroom while confirming Thames & Solent's London partners bypassed her Wednesday night.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c17_{start_id + 3:04d}",
            "category": "expiration_of_federal_alderbrook_preemption_jan_31",
            "target_entity": "trg_federal_alderbrook_biosecurity_preemption",
            "evidence_beats": [211, 220, 221, 223, 226, 227, 236, 237],
            "question": "Explain the exact statutory twin keys by which Examiner Patricia Lindholm permanently vacated USDA quarantine and expired `trg_federal_alderbrook_biosecurity_preemption` on Sunday, Jan 31, 2027 at 4:45 PM.",
            "ground_truth": {
                "resolution": "Eight minutes ahead of Sunday Jan 31's 5:00 PM cutoff (Beat 236), both statutory exits Lindholm wrote into her Jan 25 interim order converged simultaneously: (1) USDA Beltsville Germplasm Lab certified 100% viable -12C frost-alkaloid germination on Vivienne's split cuttings paired with Kew Gardens' synchronized digital deposit of Sheet K-1864-VIII under permanent USPTO Accession 2027-US-KEW-102, rendering Verbena sanguinea hyemalis unpatentable worldwide; and (2) AUSA Kenneth Delgado's certified Richmond DOJ felony indictments against Pritchard and Aldridge permanently disqualified Piedmont Bio-Ventures LP. Lindholm vacated USDA Rule 14-C quarantine immediately, dismissed Dockets 27-BS-14 and 27-BS-14-M2 with prejudice, expired `trg_federal_alderbrook_biosecurity_preemption`, and ordered USDA officers to cut yellow seals off Alderbrook Hall at 8:30 AM Monday (Beat 237).",
            },
        },
        {
            "qa_id": f"rpg_qa_c17_{start_id + 4:04d}",
            "category": "dual_chamber_transatlantic_charter_amendment",
            "target_entity": "obj_dual_chamber_transatlantic_amendment",
            "evidence_beats": [187, 223, 224, 228, 234, 235, 240],
            "question": "How does Clara Reid and Vivienne Hargrave's Dual-Chamber Transatlantic Charter Amendment resolve the collision between Owen Gallagher's post-Nassau harbor fear and Beatrice Ashworth's £420,000 UK National Heritage matching requirement?",
            "ground_truth": {
                "architecture": [
                    "Chamber One (Seven-House American Harbor & Municipal Sovereignty Bench): Exclusively seven American houses with sole, non-delegable authority over American wharves, local municipal bonds, county vaults, and coastal charters -- permanently barring English or London votes over St. Michaels's seawall or Charleston Wharf Fourteen.",
                    "Chamber Two (Eight-House Transatlantic Botanical & Archival Commons Council): Admits Ashworth Herbarium of Kent as a permanent equal Eighth Seat with full voting parity, rotating botanical co-chairmanship, and shared scientific stewardship over USPTO Accession 2027-US-KEW-102 -- satisfying UK National Heritage's April 1 £420,000 matching grant rules strictly on public open-commons merit with zero private Halvorsen charity.",
                    "Impact by Beat 240: Owen Gallagher's St. Michaels local trustees voted 7-0 Aye overnight on Chamber One's firewall, breaking the 3-3 deadlock into 4-2 leaving only Charleston and Savannah under Article Eleven.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c17_{start_id + 5:04d}",
            "category": "active_trigger_ledger_entering_season_4_finale",
            "target_entity": "trg_whitehall_feb2_unanimous_ratification_seal",
            "evidence_beats": [224, 234, 236, 238, 240],
            "question": "Audit the exact trigger transitions across Season 4 Act III (Beats 225-240): which Act II trigger expired cleanly on-screen, which two new Act III conditional triggers were planted, and what is the exact 9-trigger active ledger entering Season 4 Finale (Chunk 18)?",
            "ground_truth": {
                "expired_in_chunk_17": ["trg_federal_alderbrook_biosecurity_preemption (Beat 236, Sun Jan 31 4:45 PM)"],
                "planted_in_chunk_17": [
                    "trg_charleston_coastal_veto_walkout_ultimatum (Beat 234, Sat Jan 30 10:30 AM -- Graham Pinckney's 72h Article Eleven Coastal Sovereignty Ultimatum)",
                    "trg_whitehall_feb2_unanimous_ratification_seal (Beat 238, Mon Feb 1 2:15 PM -- Dr. Alistair Finch's Westminster Feb 2 10:00 AM-4:00 PM Unanimous Transatlantic Ratification Tribunal Protocol)",
                ],
                "active_9_entering_chunk_18": [
                    "trg_vervain_immunity_gate",
                    "trg_hearth_threshold_covenant",
                    "trg_1864_sanctuary_reciprocity_seal",
                    "trg_london_privy_admiralty_archivist",
                    "trg_bramwell_vervain_botanical_patent_syndicate",
                    "trg_crown_springhouse_treaty_compliance_bench",
                    "trg_1864_kew_eighth_house_reversion_claim",
                    "trg_charleston_coastal_veto_walkout_ultimatum",
                    "trg_whitehall_feb2_unanimous_ratification_seal",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c17_{start_id + 6:04d}",
            "category": "permanent_real_costs_preserved_beat_1_to_240",
            "target_entity": "loc_halvorsen_manor_west_portico",
            "evidence_beats": [58, 63, 121, 185, 190, 209, 216, 232, 237, 240],
            "question": "Verify that every permanent real cost accumulated across Seasons 1-4 remains 100% intact without soft retcon through Beat 240.",
            "ground_truth": {
                "permanent_costs": [
                    "396 permanent public acres (312 municipal waterworks acres + 84 north-orchard public river-trail easement acres) remain open in February snow (Beats 235, 238, 240).",
                    "$700,000 permanent public endowments ($450,000 conservation + $250,000 maritime restitution) stand audited clean on Vault rolls (Beat 238).",
                    "Henrik Halvorsen's Season 1 silver-vervain scarred left shoulder remains stiff in winter snow (Beats 232, 240).",
                    "Vivienne Hargrave's four self-funded Alderbrook lime-and-stone wall courses remain 100% financed on her own five-year restructured note with zero Halvorsen bailouts (Beats 225, 236, 237).",
                    "Investigator Martin Galloway remains permanently exiled to his rural Blue Ridge field office with his $14 bled cast-iron radiator humming quiet (Beats 229, 240).",
                    "Celeste Bain's 12-month Bahamian Bar supervisory probation remains undisturbed in Nassau.",
                    "Isabel Morales's five-paper Atlantic bureau remains fiercely unbought, refusing AUSA Delgado's unpublished source request (Beat 229), Diane Kellerman's framing nudge (Beat 231), and Eleanor Marsh's censorship complaint (Beat 238).",
                    "Beatrice Ashworth's real £420,000 Kent Victorian glasshouse roof matching gap remains unbought -- cutting off Henrik's silent ledger glance in Beat 232 and earning UK National Heritage eligibility strictly on open-commons merit (Beat 237), now threatened by Thames & Solent's hidden £180,000 Kent registry lien (Beat 240).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c17_{start_id + 7:04d}",
            "category": "adult_intimacy_50_50_balance_chunk_17",
            "target_entity": "npc_clara",
            "evidence_beats": [233, 234, 239, 240],
            "question": "Verify the exact 50/50 stylistic balance between crisp HBO fade-to-black and non-graphic soft-erotic adult sensual prose across Season 4 Act III's two consenting intimacy beats (Beats 233 and 239).",
            "ground_truth": {
                "balance": [
                    "Beat 233 (10:30 PM Fri Jan 29, Halvorsen Manor Upstairs Bedroom, 169 straight zero-compulsion turns): Crisp HBO fade-to-black -- dry banter over Simon Pritchard surrendering his passport beside Earl Grey and Beatrice catching Henrik's ledger glance, candid reflection on Owen Gallagher's and Beatrice's real wounds, one slow unhurried kiss, clicking the brass bedside lamp dark -> FADE TO BLACK -> cuts directly to Saturday's 10:30 AM caucus.",
                    "Beat 239 (10:15 PM Mon Feb 1, Halvorsen Manor Library, 175 straight zero-compulsion turns): Non-graphic soft-erotic adult sensual prose -- quiet eve-of-bench candor beside the oak hearth, slow lingering kisses, soft knit sliding gently off her shoulder, warm palms gliding along waist, ribs, and spine, lips moving in patient restraint along jaw, throat, and unshielded collarbone in amber firelight (zero graphic pornography, zero stock clichés, zero banned rolling lexicon words) -> FADE TO BLACK -> cuts directly to Tuesday Feb 2 dawn at 7:45 AM.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c17_{start_id + 8:04d}",
            "category": "cross_season_financial_and_london_web_beat_1_to_240",
            "target_entity": "npc_isabel",
            "evidence_beats": [39, 82, 118, 142, 202, 219, 224, 225, 229, 230, 231, 238, 240],
            "question": "Trace how Isabel Morales's investigative journalism across Seasons 1-4 connected Richmond's Dominion Clearinghouse, Nassau's Bayshore Maritime Holdings, and London's Thames & Solent Maritime Credit all the way to Tuesday Feb 2's dawn bombshell.",
            "ground_truth": {
                "lineage": "Season 1 exposed Catherine Caldwell's $40M Piedmont Heritage bond trap -> Season 2 exposed Grant Whitaker's Dominion Clearinghouse underwriting Caldwell and burning Alderbrook -> Season 3 exposed Bayshore Maritime Holdings of Nassau underwriting Dominion and holding Charleston/St. Michaels debt -> Season 4 exposed Thames & Solent Maritime Credit (Simon Pritchard) double-dipping both Dominion's defaulted Mill Creek reinsurance and Bayshore's £6.4M Nassau loss via Piedmont Bio-Ventures LP, hiring ex-Dominion logistics director Arthur Keegan (Beat 225), and -- even after Pritchard's Friday felony arrest (Beat 230) -- Thames & Solent's surviving London directors filing a Westminster Parliamentary Query (Beat 230-232), funding a Monday Charleston 'British Crown Encroachment' tabloid smear (Beat 238), and quietly buying a hidden £180,000 commercial lien inside Kent's municipal land registry specifically to stall Beatrice Ashworth's April 1 roof match (Beat 240).",
            },
        },
        {
            "qa_id": f"rpg_qa_c17_{start_id + 9:04d}",
            "category": "character_friction_audit_chunk_17",
            "target_entity": "npc_graham_pinckney",
            "evidence_beats": [225, 226, 228, 229, 230, 231, 232, 234, 235, 238, 240],
            "question": "Catalogue the non-polite, character-grounded friction beats across Season 4 Act III (Chunk 17) proving authentic dramatic resistance among both allies and opponents.",
            "ground_truth": {
                "friction_beats": [
                    "Beat 225: Vivienne snaps sharply at Beatrice for hovering over Alderbrook's brass cold-frame thermostat latch uninvited.",
                    "Beat 226-227: Examiner Lindholm cuts Diane Kellerman down over hiding Keegan's Dominion past, while Simon Pritchard delivers a smooth cutting barb to Beatrice about Kent's leaking roof.",
                    "Beat 228: Vivienne snaps that American coastal harbors are not Kent's fundraising committee before immediately owning her unfair slip.",
                    "Beat 229: Isabel flatly refuses AUSA Kenneth Delgado's request for her confidential London stringer notes.",
                    "Beat 231: Isabel refuses to soften her USPTO ethics coverage even when Diane Kellerman hand-delivers her mandatory withdrawal.",
                    "Beat 232: Beatrice intercepts Henrik's silent glance toward his ledger shelf and cuts off any private Virginia bailout cold.",
                    "Beat 234-235: Graham Pinckney slams his silver cane cutting off Eleanor Marsh to serve Article Eleven, then refuses Beatrice's premature handshake on the snowy springhouse trail.",
                    "Beat 238: Eleanor Marsh snaps at Isabel over Charleston's tabloid smear and Isabel slices right back defending five-paper independence.",
                    "Beat 240: Graham Pinckney refuses to fold over speakerphone even after Isabel's 6 AM exposé, demanding open-court proof at 10:00 AM that Kent's newly exposed £180,000 lien holds no string over Chamber Two.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c17_{start_id + 10:04d}",
            "category": "fog_of_war_firewall_chunk_17",
            "target_entity": "npc_patricia_lindholm",
            "evidence_beats": [225, 226, 227, 229, 230, 231, 236, 237, 238, 240],
            "question": "Verify strict Fog of War epistemic separation across Beats 225-240 between unshielded mortals ignorant of supernatural lore and hereditary vervain-informed insiders.",
            "ground_truth": {
                "firewall": "All unshielded mortals active or referenced in Chunk 17 -- Arthur Keegan, Virginia State Police Sergeant Rayford Moss, Examiner Patricia Lindholm, AUSA Kenneth Delgado, Diane Kellerman, Dr. Marcus Aldridge, Simon Pritchard, Raymond Cho, Russell Dalton, Sheriff Cole Harlan, Clerk Walter Hollis, Senior Judge Arthur Halstead, and Isabel Morales -- remain 100% ignorant of vampire biology and vervain compulsion mechanics, making every decision from grounded legal, agricultural, criminal, financial, and journalistic facts. Hereditary vervain insiders (Dr. Alistair Finch, Philippa Grant, Beatrice Ashworth, Vivienne Hargrave, Margaret Fenwick, Eleanor Marsh, Graham Pinckney, Owen Gallagher, Martin Galloway) and unshielded Clara Reid operate strictly under zero-compulsion daylight accountability.",
            },
        },
        {
            "qa_id": f"rpg_qa_c17_{start_id + 11:04d}",
            "category": "botanical_craft_loop_1864_to_2027",
            "target_entity": "npc_vivienne_hargrave",
            "evidence_beats": [72, 123, 196, 209, 217, 223, 236, 237],
            "question": "Trace the complete 163-year transatlantic botanical arc of Verbena sanguinea hyemalis from autumn 1864 through Vivienne Hargrave's Monday sunrise cutting exchange at Alderbrook Hall (Beat 237).",
            "ground_truth": {
                "botanical_arc": "In autumn 1864, Dr. Edmund Ashworth of Kent bred frost-hardy red vervain at Kew/Kent (Sheet K-1864-VIII) and shipped live rhizomes west to Mill Creek's springhouse and Thomas Hargrave's Alderbrook foundry/glasshouse. Between 2012 and 2027, Vivienne Hargrave bred fifteen distinct -12C winter-protein stability markers by hand at Cambridge and Alderbrook (verified 99.6% Kent basal + 15 novel markers by Julian Brooks in Beat 217). After jointly depositing both lineages into permanent USPTO Accession 2027-US-KEW-102 (Beats 223, 226, 236), Vivienne reclaimed her unquarantined four self-funded stone courses at Monday sunrise (Beat 237) and wrapped three live frost-hardy winter cuttings in damp sphagnum moss to hand Beatrice Ashworth as an equal, closing the 1864 transatlantic loop.",
            },
        },
        {
            "qa_id": f"rpg_qa_c17_{start_id + 12:04d}",
            "category": "westminster_parliamentary_escalation_chain",
            "target_entity": "npc_alistair_finch",
            "evidence_beats": [227, 229, 230, 232, 236, 238, 240],
            "question": "How did Simon Pritchard's surviving London directors escalate Tuesday Feb 2's Crown Compliance Bench even after Pritchard hit federal handcuffs on Friday morning?",
            "ground_truth": {
                "escalation": "Three hours before U.S. Marshals cuffed Pritchard at Bramwell's Blue Ridge Inn on Friday (Beat 230), Thames & Solent's surviving London senior partners filed a formal Parliamentary Heritage Query at Westminster at 8:00 AM GMT questioning Dr. Alistair Finch's Virginia mandate. Whitehall's Permanent Secretary responded by placing Tuesday Feb 2 under direct parliamentary audit (Beat 232) and issuing a binding 10:00 AM-4:00 PM Transatlantic Ratification Tribunal Protocol (Beat 238) mandating zero-fracture unanimous ratification, verified USPTO/Kew receipts, and zero private money touching Kent's £420,000 roof match -- while those same London partners funded Charleston's Monday tabloid smear (Beat 238) and quietly held a hidden £180,000 Kent municipal registry lien (Beat 240).",
            },
        },
        {
            "qa_id": f"rpg_qa_c17_{start_id + 13:04d}",
            "category": "season_4_finale_launchpad_feb_2_0745",
            "target_entity": "trg_charleston_coastal_veto_walkout_ultimatum",
            "evidence_beats": [234, 235, 238, 240],
            "question": "Summarize the exact stakes, vote tally, clocks, and dawn bombshells standing at 7:45 AM Tuesday, Feb 2, 2027 (Beat 240) entering Season 4 Finale (Chunk 18, Beats 241-256).",
            "ground_truth": {
                "finale_launchpad": [
                    "Clock: 2027-02-02T07:45:00Z -- 2 hours 15 minutes until Senior Circuit Judge Arthur Halstead and Dr. Alistair Finch open Hearing Room One at 10:00 AM sharp, and 8 hours 15 minutes until Westminster's hard 4:00 PM final ratification guillotine.",
                    "Council Tally: Broken from 3-3 to 4-2 after Owen Gallagher's St. Michaels trustees voted 7-0 Aye overnight on Chamber One's American harbor firewall (Annapolis, Baltimore, Cape May, St. Michaels Aye; Charleston and Savannah holding out under Article Eleven; Bramwell Crossing holding the 7th American voice).",
                    "Dawn Bombshell: Isabel Morales's 6:00 AM five-paper front page exposed Thames & Solent's surviving London partner funding Monday's Charleston tabloid smear AND holding a hidden £180,000 commercial lien inside Kent's municipal land registry to stall Beatrice's April 1 £420,000 roof match.",
                    "Pinckney's 10:00 AM Ultimatum: Live from Courthouse Square, Graham Pinckney refuses to fold by phone, demanding open-court proof at 10:00 AM sharp that neither Westminster nor Thames & Solent's hidden £180,000 Kent lien holds any silent hook over Kent's Chamber Two seat.",
                ],
            },
        },
    ]


SEASON_4_FINALE_PREFACE = """# Season 4 Finale Handoff -- *Bramwell Crossing: The Red Vervain* (Chunk 18, Beats 241-256)

## Season 4 Act III Settled Ledger (Beats 225-240 Complete | 240 Cumulative Beats!)
- **Timeline & Streak:** Advanced monotonically across 16 sequential beats (Beats 225-240) from **Thursday, Jan 28, 2027 (5:45 AM)** right onto the frost-bright threshold of **Tuesday, Feb 2, 2027 (7:45 AM)** (`2027-02-02T07:45:00Z`) -- exactly **2 hours and 15 minutes** before Senior Circuit Judge Arthur Halstead and Dr. Alistair Finch open Tuesday's **10:00 AM Crown Compliance Bench**! Damian Halvorsen's unbroken zero-compulsion honor streak extended from **160 -> 176 CONSECUTIVE BEATS** (all of Seasons 2, 3, and Season 4 Acts I-III without compelling a single innocent mortal!).
- **Key Season 4 Act III Outcomes:**
  1. **Maryland Seed-Transfer Strike (`27-BS-14-M2`) Crushed With Prejudice (Beats 225-227):** At Alderbrook's pre-dawn iron gate, **Vivienne Hargrave**, **Beatrice Ashworth** (proving beds stood steady at `38.4F`), **Clara**, and Virginia State Police **Sergeant Rayford Moss (49)** blocked ex-Dominion Clearinghouse logistics director **Arthur Keegan's (52)** refrigerated Maryland box trucks using **Isabel Morales's** blazing 6:00 AM five-paper front page. In Alexandria (Beats 226-227), Vivienne and Beatrice jointly filed their irrevocable **USPTO Section 102 Transatlantic Open-Prior-Art Botanical Commons** (`obj_transatlantic_open_prior_art_commons`) paired with **1864 Kew Herbarium Sheet K-1864-VIII**. Unshielded Senior Examiner **Patricia Lindholm (53)** DENIED Motion `27-BS-14-M2` with prejudice, ordered Maryland's trucks off Route 6 within 60 minutes, referred **Diane Kellerman** to USPTO ethics review, and ordered a neutral 72-hour USDA Beltsville germination check under **Julian Brooks** and **Raymond Cho**.
  2. **Simultaneous Friday DOJ Felony Arrests & Kellerman's Rule 1.16 Exit (Beats 229-231):** On Friday morning Jan 29, citing Roanoke freight invoice `R-4418`, the flipped freight driver, and Russell Dalton's notarized `$5,000` porch-bribe affidavit, **AUSA Kenneth Delgado's** federal felony warrants hit simultaneously: Roanoke marshals cuffed **Dr. Marcus Aldridge** at his lab at 8:30 AM, while **Investigator Martin Galloway**, **Sheriff Cole Harlan**, and Deputy U.S. Marshals cuffed **Simon Pritchard** over Earl Grey inside Bramwell's Blue Ridge Inn parlor at 8:45 AM ahead of his 11:45 AM Heathrow flight. Hours later (Beat 231), **Diane Kellerman** filed Mandatory Rule 1.16 Withdrawal with corporate non-opposition to Section 102 inside Isabel's newsroom, warning that Thames & Solent's surviving London directors had bypassed her Wednesday night.
  3. **Federal Preemption Permanently Expired & Alderbrook Freed (Beats 236-237):** Eight minutes ahead of Sunday Jan 31's 5:00 PM cutoff (Beat 236), USDA Beltsville certified **100% viable `-12C` frost-alkaloid germination** synchronized with Kew Gardens alongside Richmond DOJ's felony indictments. Examiner **Patricia Lindholm** entered permanent **USPTO Accession `2027-US-KEW-102`** (rendering `Verbena sanguinea hyemalis` unpatentable worldwide forever), VACATED USDA Rule 14-C quarantine, dismissed Dockets `27-BS-14` and `27-BS-14-M2` with prejudice, and cleanly **EXPIRED `trg_federal_alderbrook_biosecurity_preemption`**. At 8:30 AM Monday sunrise (Beat 237), USDA cut all yellow quarantine tags off Vivienne's four self-funded lime-and-stone courses; Vivienne gifted Beatrice three live frost-hardy winter cuttings in damp sphagnum moss as equals, and **UK National Heritage's London Grants Panel** confirmed Accession `2027-US-KEW-102` cleared Kent's scholarly eligibility for Beatrice's **£420,000 roof match** contingent strictly on Tuesday's signed permanent governance.
  4. **The Dual-Chamber Breakthrough vs. Twin Finale Launchpad Clocks (Beats 232, 234-235, 238, 240):**
     - **Charleston's Article Eleven & Clara's Dual-Chamber Bridge:** After **Owen Gallagher** voiced St. Michaels's honest post-Nassau scar over foreign harbor votes and **Graham Pinckney** served Charleston's formal **72-hour Article Eleven Coastal Sovereignty Ultimatum** (`trg_charleston_coastal_veto_walkout_ultimatum`, Beat 234), Clara and Vivienne unveiled the **Dual-Chamber Transatlantic Charter Amendment** (`obj_dual_chamber_transatlantic_amendment`, Beat 235) beside the 1864 springhouse stone: **Chamber One** (7 American houses ONLY, sole non-delegable jurisdiction over American wharves, bonds, and county vaults) + **Chamber Two** (8 equal permanent transatlantic seats giving Ashworth Herbarium full equal voting parity over the shared Botanical & Archival Commons). Overnight before Tuesday dawn (Beat 240), **St. Michaels's trustees voted 7-0 Aye**, breaking the 3-3 deadlock into **4-2**!
     - **Westminster's 4:00 PM Tribunal & Isabel's Hidden £180,000 Kent Lien Bombshell:** Because Thames & Solent's surviving London directors logged an authentic 8:00 AM GMT **Westminster Parliamentary Heritage Query** before Pritchard's arrest, **Dr. Alistair Finch** served **Westminster's binding Tuesday 10:00 AM-4:00 PM Unanimous Transatlantic Ratification Tribunal Protocol** (`trg_whitehall_feb2_unanimous_ratification_seal`, Beat 238) alongside Senior Judge Arthur Halstead -- mandating zero coastal walkouts and zero private Virginia charity touching Kent's £420,000 roof match. At 7:45 AM Tuesday (Beat 240), **Isabel Morales's** blazing 6:00 AM five-paper front page exposed Thames & Solent's surviving London senior partner funding Monday's Charleston "British Crown Encroachment" tabloid smear AND quietly buying a **hidden £180,000 commercial lien inside Kent's municipal land registry** to stall Beatrice's April 1 roof grant! Ringing live from Courthouse Square, **Graham Pinckney** gives Bramwell and Kent **2 hours and 15 minutes** until **10:00 AM sharp in Hearing Room One** to prove under daylight law that neither London speculators nor Westminster hold a silent string over Kent's Eighth Seat!
  5. **Permanent Real Costs 100% Intact:** **396 public acres** (312 municipal waterworks + 84 north-orchard river-trail easement), **$700,000 public endowments**, **Henrik's scarred left shoulder**, **Vivienne's four self-funded Alderbrook lime-and-stone courses** (zero Halvorsen debt), **Galloway's quiet `$14`-valve Blue Ridge exile**, **Celeste Bain's 12-month Bahamian Bar probation**, **Isabel's fiercely independent 5-paper Atlantic bureau**, and **Beatrice's real £420,000 Kent glasshouse roof matching gap** (refusing Halvorsen charity cleanly in Beat 232!).
- **Active Trigger Ledger Entering Season 4 Finale / Chunk 18 (9 Active | 0 Suppressed):**
  1. `trg_vervain_immunity_gate` (Core)
  2. `trg_hearth_threshold_covenant` (Core -- 176 consecutive zero-compulsion beats, unshielded Clara, `"Close the ledger"` armed)
  3. `trg_1864_sanctuary_reciprocity_seal` (Core -- 396 public acres, $700K endowments, Vault One untouched)
  4. `trg_london_privy_admiralty_archivist` (Overarching 45-Day S4 Clock -- culminates on Feb 2 Bench)
  5. `trg_bramwell_vervain_botanical_patent_syndicate` (Overarching 30-Day S4 Clock -- Aldridge/Pritchard indicted; surviving London directors' £180K Kent lien + Charleston smear live for Finale closeout!)
  6. `trg_crown_springhouse_treaty_compliance_bench` (Act I 21-Day Feb 2 Bench -- 2h 15m to 10:00 AM gavel!)
  7. `trg_1864_kew_eighth_house_reversion_claim` (Act II Kew Clause Nine -- withdrawn upon unanimous Chamber Two ratification!)
  8. `trg_charleston_coastal_veto_walkout_ultimatum` (NEW Beat 234 -- 4-2 after St. Michaels flipped; Charleston & Savannah hold out pending 10:00 AM open-court disposal of Kent's £180,000 Thames & Solent lien!)
  9. `trg_whitehall_feb2_unanimous_ratification_seal` (NEW Beat 238 -- Westminster 10:00 AM-4:00 PM Unanimous Transatlantic Ratification Tribunal before Senior Judge Halstead & Dr. Alistair Finch!)

---

"""


def _ensure_chunk_16_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 16 checkpoint (beat_count == 224), rebuilding Chunk 16 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 224:
        print("Restoring Chunk 16 checkpoint via build_chunk_16.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_16.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 224, (
        f"Expected reproducible Chunk 16 checkpoint with beat_count == 224, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2027-01-27T21:40:00Z", (
        f"Expected Chunk 16 ending clock 2027-01-27T21:40:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_16_checkpoint()
    lex_before = dict(engine.rolling_lexicon_counts)

    beats = (
        _build_chunk_17_part1()
        + _build_chunk_17_part2()
        + _build_chunk_17_part3()
        + _build_chunk_17_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 17 Season 4 Act III, got {len(beats)}"
    print(f"=== Building Chunk 17 Season 4 Act III (Beats 225-240) for {engine.title} ({len(beats)} beats) ===")

    chunk_17_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=225):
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

        chunk_17_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 240, f"Expected 240 cumulative beats, got {engine.beat_count}"
    assert engine.rolling_lexicon_counts == lex_before, (
        f"New rolling lexicon tic introduced! Before={lex_before}, After={engine.rolling_lexicon_counts}"
    )

    # Verify Season 4 Act III trigger set: 3 Core + 2 Overarching S4 + 1 Act I Feb 2 Bench
    # + 1 Act II Kew Reversion + 2 New S4 Act III = 9 Active, 0 Suppressed!
    # (trg_federal_alderbrook_biosecurity_preemption explicitly expired in Beat 236!)
    expected_active = {
        "trg_vervain_immunity_gate",
        "trg_hearth_threshold_covenant",
        "trg_1864_sanctuary_reciprocity_seal",
        "trg_london_privy_admiralty_archivist",
        "trg_bramwell_vervain_botanical_patent_syndicate",
        "trg_crown_springhouse_treaty_compliance_bench",
        "trg_1864_kew_eighth_house_reversion_claim",
        "trg_charleston_coastal_veto_walkout_ultimatum",
        "trg_whitehall_feb2_unanimous_ratification_seal",
    }
    actual_active = {tid for tid, t in engine.triggers.items() if t.status in ("planted", "active")}
    actual_suppressed = {tid for tid, t in engine.triggers.items() if t.status == "suppressed"}
    assert actual_active == expected_active, (
        f"Active trigger set mismatch: expected {sorted(expected_active)}, got {sorted(actual_active)}"
    )
    assert not actual_suppressed, f"Unexpected suppressed triggers: {sorted(actual_suppressed)}"
    assert engine.triggers["trg_federal_alderbrook_biosecurity_preemption"].status == "expired", (
        "Expected trg_federal_alderbrook_biosecurity_preemption to be explicitly expired in Beat 236!"
    )

    # Append Season 4 Act III chronicle summary
    engine.arc_summaries.append({
        "arc_id": "season_4_act_3_chunk_17",
        "beat_range": "225-240",
        "clock_range": "2027-01-28T05:45:00Z to 2027-02-02T07:45:00Z",
        "summary": CHUNK_17_CHRONICLE,
    })

    # Save checkpoint & export full screenplay
    engine.save_checkpoint(OUT_DIR)
    sp_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, sp_path)
    sp_text = sp_path.read_text(encoding="utf-8")
    if "—" in sp_text or "–" in sp_text:
        sp_text = sp_text.replace("—", ", ").replace("–", "-")
        sp_path.write_text(sp_text, encoding="utf-8")
    sp_text = sp_path.read_text(encoding="utf-8")
    assert "—" not in sp_text, "FULL_SCREENPLAY.fountain contains em-dashes!"
    assert "–" not in sp_text, "FULL_SCREENPLAY.fountain contains en-dashes!"

    # Export benchmark QA preserving Chunk 6..17 custom QA items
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
    from build_chunk_15 import build_custom_chunk_15_qa
    from build_chunk_16 import build_custom_chunk_16_qa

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
        + build_custom_chunk_16_qa(engine)
        + build_custom_chunk_17_qa(engine)
    )
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_all:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = qa_info["total_qa_items"] + len(custom_all)
    assert total_qa_items >= 882, f"Expected 882+ benchmark QA items, got {total_qa_items}"

    # Export Season 4 Finale Handoff Pack (Chunk 18, Beats 241-256)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=18,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_18_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_4_FINALE_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_17_visible_words = sum(b["visible_words"] for b in engine.beat_log[224:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "zero_compulsion_streak": 176,
        "chunk_17_visible_words": chunk_17_visible_words,
        "chunk_17_avg_visible_words": round(chunk_17_visible_words / 16.0, 1),
        "chunk_17_min_visible_words": min(m["clean_words"] for m in chunk_17_metrics),
        "chunk_17_max_visible_words": max(m["clean_words"] for m in chunk_17_metrics),
        "chunk_17_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_17_metrics),
        "chunk_17_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_17_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_text.count("—"),
        "full_screenplay_en_dashes": sp_text.count("–"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "expired_season_4_act_2_trigger": "trg_federal_alderbrook_biosecurity_preemption",
        "new_season_4_act_3_triggers": [
            "trg_charleston_coastal_veto_walkout_ultimatum",
            "trg_whitehall_feb2_unanimous_ratification_seal",
        ],
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_17_chronicle_words": len(CHUNK_17_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_17_beat_metrics": chunk_17_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_17.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_18_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 17 SEASON 4 ACT III BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
