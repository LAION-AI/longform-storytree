"""Build Chunk 16 -- Season 4 Act II: The Bio-Security Preemption & The Eighth House (Beats 209-224)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 15 Season 4 Act I checkpoint
(`beat_count == 208` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 15 if needed), advances 16 sequential beats
(Beats 209-224) from Tuesday, Jan 19, 2027 (8:25 PM) through Wednesday, Jan 27, 2027 (9:40 PM),
validates every beat with zero errors, zero warnings, 350-500 visible screenplay words,
and >=0.80 dialogue ratio, folds world/mind/narrative state deterministically, extends the
unbroken zero-compulsion streak from 144 to 160 consecutive beats across Seasons 2, 3, and
Season 4 Acts I-II, preserves all permanent costs intact (396 ceded/eased acres, $700,000 public
endowments, Henrik's scarred shoulder, Vivienne's four self-funded Alderbrook stone courses,
Galloway's rural Blue Ridge exile with his $14 brass bleed valve, Celeste Bain's 12-month
Bahamian Bar probation, Isabel's fiercely independent 5-paper Atlantic bureau, and real
governance friction inside the Rotating Coastal Council), introduces Kew's surviving Eighth
English Heir (Beatrice Ashworth, 51), Washington federal examiner Patricia Lindholm (53), and
London arbitrageur Simon Pritchard (57), cleanly resolves and expires Virginia's state aquifer
writ (`trg_mill_creek_aquifer_patent_injunction`, Beat 215) while planting 2 tightly plotted
Season 4 Act II conditional triggers (`trg_federal_alderbrook_biosecurity_preemption`, Beat 211;
`trg_1864_kew_eighth_house_reversion_claim`, Beat 218), keeps both overarching Season 4 clocks
active entering Act III, appends a Season 4 Act II chronicle summary to `engine.arc_summaries`,
and exports:
  - world_state.json (224 cumulative beats)
  - beats.jsonl (224 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 224 beats, zero em-dashes, zero en-dashes)
  - benchmark_qa.jsonl (cumulative auto + Chunk 6-16 cross-season QA items)
  - chunk_17_handoff.md (Season 4 Act III handoff brief for Beats 225-240)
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
            "London diplomats, Kew heir Beatrice Ashworth, rotating coastal custodians, and Vivienne Hargrave maintain hereditary vervain discipline while Clara stands wholly unshielded and corporate/federal mortals remain unshielded.",
        ),
        "trg_hearth_threshold_covenant": (
            ["pc_damian", "npc_clara", "npc_henrik"],
            "firing",
            "Damian honors unbroken zero compulsion across every Virginia neighbor, state hydrologist, corporate litigator, London arbitrageur, journalist, and federal examiner with Clara's 'Close the ledger' armed.",
        ),
        "trg_1864_sanctuary_reciprocity_seal": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
            "active_latent",
            "Vault One, 312 municipal waterworks acres, 84 north-orchard public river-trail easement acres, and $700,000 in public endowments stand permanently recorded under Virginia law.",
        ),
        "trg_london_privy_admiralty_archivist": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_margaret_fenwick", "npc_vivienne_hargrave"],
            "firing",
            "45-day Crown-Admiralty Transatlantic Archive inspection led by Dr. Alistair Finch escalated by the unsealed 1864 Kew Botanical Codicil and surviving eighth English heir Beatrice Ashworth.",
        ),
        "trg_bramwell_vervain_botanical_patent_syndicate": (
            ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_isabel", "npc_deputy_harlan", "npc_investigator_galloway"],
            "firing",
            "30-day Shenandoah Bio-Botanicals / Piedmont Bio-Ventures LP botanical patent campaign escalated into federal USPTO/USDA Bio-Security Preemption led by Aldridge, Kellerman, and London arbitrageur Simon Pritchard.",
        ),
        "trg_mill_creek_aquifer_patent_injunction": (
            ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_russell_dalton", "npc_diane_kellerman", "npc_raymond_cho"],
            "active_latent",
            "14-day Virginia state Mill Creek Aquifer Sampling Writ pending Magistrate Fletcher's closeout after brine sabotage and Dalton's Clause 11 rescission.",
        ),
        "trg_crown_springhouse_treaty_compliance_bench": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_margaret_fenwick", "npc_graham_pinckney", "npc_eleanor_marsh", "npc_alistair_finch"],
            "firing",
            "21-day Crown-Admiralty Springhouse Boundary and Rotating Council Compliance Bench concluding Feb 2, 2027; Phase One passed, Phase Two confronting Kew's arriving eighth English heir.",
        ),
        "trg_federal_alderbrook_biosecurity_preemption": (
            ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_diane_kellerman", "npc_marcus_aldridge", "npc_patricia_lindholm"],
            "firing",
            "Emergency Federal USPTO/USDA National Bio-Security Preemption Show-Cause Order 27-BS-14 targeting Vivienne Hargrave's self-funded Alderbrook cold-frames on a compressed clock ending Jan 31, 2027.",
        ),
        "trg_1864_kew_eighth_house_reversion_claim": (
            ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_beatrice_ashworth", "npc_alistair_finch", "npc_margaret_fenwick", "npc_graham_pinckney"],
            "firing",
            "1864 Kew Gardens Eighth-House Reversion & Co-Custodianship Petition docketed by Beatrice Ashworth before Feb 2's Crown Compliance Bench demanding open transatlantic botanical governance or Kew reversion.",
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


SEVEN_START = [
    "trg_vervain_immunity_gate",
    "trg_hearth_threshold_covenant",
    "trg_1864_sanctuary_reciprocity_seal",
    "trg_london_privy_admiralty_archivist",
    "trg_bramwell_vervain_botanical_patent_syndicate",
    "trg_mill_creek_aquifer_patent_injunction",
    "trg_crown_springhouse_treaty_compliance_bench",
]

EIGHT_WITH_FEDERAL = SEVEN_START + ["trg_federal_alderbrook_biosecurity_preemption"]

SEVEN_AFTER_STATE_WRIT = [
    t for t in EIGHT_WITH_FEDERAL if t != "trg_mill_creek_aquifer_patent_injunction"
]

EIGHT_WITH_KEW_HEIR = SEVEN_AFTER_STATE_WRIT + ["trg_1864_kew_eighth_house_reversion_claim"]


def _build_chunk_16_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 209-212 (The Codicil Under Lantern Glass, The Four Courses and the Federal Seal, Critical Strategic Reserve, The Quiet Radiator and the Freight Bill)."""

    # =========================================================================
    # BEAT 209: The Codicil Under Lantern Glass (Tuesday, Jan 19, 2027 | 8:25 PM)
    # =========================================================================
    move_209 = (
        "Forty minutes after the twin storms broke beside our springhouse stone, I set two "
        "brass reading lamps wide across Halvorsen Manor's firelit library table while snow "
        "husks against dark panes behind one hundred and forty-five consecutive zero-compulsion "
        "beats. Keeping both hands open beside unshielded Clara as Dr. Alistair Finch unrolls "
        "Whitehall's sealed eighteen sixty-four Kew Botanical Codicil under Philippa Grant's "
        "cotton gloves, I step politely back from Vivienne Hargrave's bristling shoulder and ask "
        "Finch mildly who England's surviving eighth-house heir actually is."
    )
    beat_209 = {
        "turn_metadata": {
            "beat_id": 209,
            "scene_title": "The Codicil Under Lantern Glass",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2027-01-19T20:25:00Z",
            "in_world_day_label": "Tuesday, Jan 19, 2027 | 8:25 PM",
        },
        "author_simulation": {
            "time_step_duration": "40 minutes",
            "calendar_check": "Advances monotonically +40m from 2027-01-19T19:45:00Z (Beat 208) to 2027-01-19T20:25:00Z; grounded inside Halvorsen Manor's library immediately following the springhouse unsealing.",
            "why_cut_here": "Immediately pays off Beat 208's twin cliffhangers by naming the arriving eighth English heir (Beatrice Ashworth, 51, Kent Herbarium Director), establishing Vivienne's fierce refusal of Halvorsen rescue money, and putting London arbitrageur Simon Pritchard on Washington soil.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Vivienne, and Damian want the exact legal teeth of the 1864 Kew Codicil and the identity of the arriving English heir from Dr. Alistair Finch; Henrik tries to help Vivienne retain Washington patent counsel and hits her pride.",
                    "what_if_they_fail": "They walk blind into both tomorrow's federal service at Alderbrook Hall and Thursday's arrival of the eighth English heir.",
                    "why_now": "Federal USPTO/USDA show-cause papers hit Goochland within fifteen hours and Beatrice Ashworth lands at Dulles in forty-one hours.",
                },
                "value_charge_flip": "mystery: unknown_threat -> named_two_front_crisis",
                "active_opposition_and_clock": "12-day Washington USPTO/USDA Bio-Security Preemption clock (11d 22h remaining) and 14-day Feb 2 Crown Compliance Bench clock.",
                "someone_behaves_badly": "Vivienne snaps coldly at Henrik's well-intentioned offer to underwrite Washington patent counsel for Alderbrook, refusing to take a cent from Halvorsen Manor.",
            },
            "core_problem": "Honoring Vivienne's fiercely independent self-funded fight while defending Alderbrook Hall against a federal bio-security seizure backed by a London arbitrageur and scrutinized by Kew's eighth heir.",
            "pressure_and_dilemma": "Halvorsen Manor cannot buy Vivienne's legal defense without violating her earned parity, yet losing Alderbrook's cold-frames triggers Kew's 1864 reversion clause across all seven American houses.",
            "active_triggers_and_rules_audit": _audit_triggers(SEVEN_START),
            "who_knows_what": {
                "npc_alistair_finch": {
                    "knows": [
                        "The 1864 Kew Gardens Botanical Codicil names Dr. Edmund Ashworth of Kent as the eighth founding supplier of frost-hardy winter vervain rootstock to Mill Creek and Alderbrook Hall",
                        "His sixth-generation descendant, Beatrice Ashworth (51), Director of Ashworth Herbarium in Kent, lands at Dulles Thursday morning",
                    ],
                    "falsely_believes": [
                        "That Beatrice Ashworth's intervention is strictly archival rather than financially pressured by her own Kent glasshouse roof grants"
                    ],
                    "hides": [
                        "Quiet concern that Beatrice Ashworth and Vivienne Hargrave carry the exact same stubborn botanical pride"
                    ],
                    "must_not_know": [
                        "That London arbitrageur Simon Pritchard plans to offer Beatrice Ashworth a £1.2M Kent glasshouse restoration grant"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Her 15-year Cambridge cold-frames face an emergency 12-day federal USPTO/USDA Bio-Security Preemption filing",
                        "Kew Gardens holds an 1864 reversionary codicil tied to an eighth English house named Ashworth",
                    ],
                    "falsely_believes": [
                        "That Thomas Hargrave bred Alderbrook's winter vervain stock entirely from local James River mutations rather than 1864 Kent rootstock"
                    ],
                    "hides": [
                        "Stinging pride at discovering an English botanist claims partial historical parentage over her life's work"
                    ],
                    "must_not_know": [
                        "That Beatrice Ashworth carries pressed 1864 Kew leaf samples matching Alderbrook's base lineage"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Piedmont Bio-Ventures LP's London maritime arbitrageur is Simon Pritchard (57), Managing Partner of Thames & Solent Maritime Credit, who flew into Washington today"
                    ],
                    "falsely_believes": [
                        "That Pritchard's sole motive is recouping his £6.4M Bayshore Nassau receivership loss through pharmaceutical alkaloid patents"
                    ],
                    "hides": [
                        "A fresh tip from a Delaware registry clerk hinting Pritchard also bought old Dominion Clearinghouse distressed debt"
                    ],
                    "must_not_know": [
                        "Vampire compulsion mechanics or hereditary vervain bloodline lore"
                    ],
                },
            },
            "cause_and_effect": "Beat 208 (Isabel broke Washington's 12-day federal bio-security strike while Finch unsealed the 1864 Kew Codicil) -> Because Finch reads the Codicil inside Halvorsen's library -> Everyone learns Beatrice Ashworth arrives Thursday and Simon Pritchard landed in Washington, launching tomorrow morning's defense at Alderbrook Hall.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Gratefully accept Henrik's offer to fund a top Washington patent law firm.",
                    "original_chosen_reaction": "Cut Henrik off sharply, refusing Halvorsen money while declaring she will meet USDA inspectors behind her own four courses of Alderbrook lime-and-stone.",
                    "new_light_reframe": "Protects Vivienne's hard-won Season 2-3 agency and makes the federal threat sting genuinely.",
                    "voice_fingerprint_check": "Crisp Cambridge-trained Tidewater steel with mortar-and-botany precision.",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "obvious_cliche_reaction": "Dramatically announce Beatrice Ashworth is a ruthless British villain coming to seize Virginia.",
                    "original_chosen_reaction": "Describe Beatrice Ashworth with dry Oxford fairness as a formidable Linnean Society botanist who respects clean science and despises sloppy paperwork.",
                    "new_light_reframe": "Establishes the eighth heir as a three-dimensional adult peer rather than a melodramatic foil.",
                    "voice_fingerprint_check": "Dry, exact Whitehall archivist cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred forty-five straight zero-compulsion beats steady; attentive to Vivienne's fierce pride and Clara's unshielded steadiness.",
                    "whole_life_pressure": "Two converging clocks from Washington and London pressing against the home he and Clara built.",
                    "sensory_perceptions": {
                        "sight": "Yellowed 1864 Kew parchment pinned flat under brass weights beside Philippa Grant's cotton gloves.",
                        "hearing": "Oak logs popping softly while Isabel's phone buzzes with Washington flight manifests.",
                        "touch_and_kinesthetics": "Warm library air after snowy trail cold; hands resting calm and empty on the oak chair rail.",
                        "smell": "Dry rag paper, cedar smoke, and faint bitter vervain from Finch's wool sleeve.",
                        "taste": "Trace of cold mountain snow.",
                    },
                    "triggered_memories": ["Standing beside Vivienne's charred east glasshouse footings in December knowing she would never accept charity."],
                    "emotions": {
                        "surface_emotion": "Dry, unhurried stillness",
                        "hidden_underlying_emotion": "Sharp protective focus ready to dismantle Pritchard's syndicate strictly in daylight",
                    },
                    "needs": ["Know Beatrice Ashworth's exact legal lever and keep Vivienne's independence respected"],
                    "intentions": "Listen cleanly to Finch's disclosure and Isabel's Washington wire.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Strict Whitehall archival impartiality mixed with hereditary vervain vigilance.",
                    "whole_life_pressure": "Managing a diplomatic codicil untouched since 1864 without letting London look heavy-handed.",
                    "sensory_perceptions": {
                        "sight": "Clara's spotless archival lamp lighting Dr. Edmund Ashworth's 1864 ink clearly.",
                        "hearing": "Vivienne's brisk refusal cutting across Henrik's quiet voice.",
                        "touch_and_kinesthetics": "Chilled fingers warming beside a plain mug of chamomile-vervain tea.",
                        "smell": "Old beeswax seal and cedar woodsmoke.",
                        "taste": "Bitter floral tisane.",
                    },
                    "triggered_memories": ["Reading Dr. Edmund Ashworth's cramped 1864 field notes inside Kew's basement strongroom."],
                    "emotions": {
                        "surface_emotion": "Measured Oxford precision",
                        "hidden_underlying_emotion": "Dry curiosity watching two brilliant botanists prepare to collide",
                    },
                    "needs": ["Place the 1864 Kew Codicil cleanly on the table without favoring either Atlantic shore"],
                    "intentions": "Name Beatrice Ashworth and explain the reversion clause plainly.",
                    "internal_monologue": "Beatrice Ashworth is nobody's villain and nobody's charity case. Put her in the same room with Dr. Vivienne Hargrave over eighteen sixty-four taxonomy and sparks will fly before tea cools.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Tidewater self-reliance forged after Edmund Hargrave's hidden 2019 debt burned her east wing.",
                    "whole_life_pressure": "Four self-funded stone courses curing in Goochland frost while federal inspectors drive down Route Six at dawn.",
                    "sensory_perceptions": {
                        "sight": "The unfamiliar English surname 'Ashworth' inked right beside Thomas Hargrave's alder mark.",
                        "hearing": "Henrik offering Washington legal funds she refuses to touch.",
                        "touch_and_kinesthetics": "Calloused fingers resting flat on cool oak.",
                        "smell": "Woodsmoke and lime mortar still clinging to her cuffs.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Fifteen winters alone inside freezing cold-frames logging germination curves by hand."],
                    "emotions": {
                        "surface_emotion": "Razor-edged pride",
                        "hidden_underlying_emotion": "Stung determination refusing to let Washington or Kent claim her fifteen years of sweat",
                    },
                    "needs": ["Drive back to Alderbrook before dawn and face federal USDA officers on her own ground"],
                    "intentions": "Refuse Halvorsen legal money flatly and prepare her Cambridge notebooks for morning.",
                    "internal_monologue": "Nobody buys my defense, not even Henrik with good manners. And if Beatrice Ashworth thinks an eighteen sixty-four Kew shipping slip erases fifteen winters of my cold-frame work, she can step into Goochland frost and prove it.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded archival composure grounded in 145 straight zero-compulsion turns.",
                    "whole_life_pressure": "Coordinating Vault Two prior-art provenance, Rotating Council counsel, and tomorrow's Goochland drive.",
                    "sensory_perceptions": {
                        "sight": "Damian stepping cleanly clear of Vivienne's pride without offering a single smug quip.",
                        "hearing": "Isabel naming London arbitrageur Simon Pritchard from her glowing bureau phone.",
                        "touch_and_kinesthetics": "Warm wool sleeves brushing the crisp edge of Finch's photostat.",
                        "smell": "Old iron-gall rag stock and oak smoke.",
                        "taste": "Warm cider.",
                    },
                    "triggered_memories": ["Checking Thomas Hargrave's slanted Roman eleven inside her Vault Two brass locket hinge."],
                    "emotions": {
                        "surface_emotion": "Focused archival poise",
                        "hidden_underlying_emotion": "Steady resolve knowing clean science and daylight beat both empires",
                    },
                    "needs": ["Keep Vivienne respected as an equal partner while tracking Simon Pritchard's Washington filing"],
                    "intentions": "Back Vivienne's autonomy and organize tomorrow morning's Alderbrook stand with Julian Brooks.",
                    "internal_monologue": "Beatrice Ashworth lands Thursday, and Simon Pritchard already cleared Washington customs tonight. Good thing Damian knew better than to wave a checkbook near Vivienne's mortar.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Season 1 scarred left shoulder throbbing softly after standing out in trail snow.",
                    "whole_life_pressure": "Resisting old fraternal habits of over-protecting allies with estate money.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's blazing eye contact cutting his offer off in half a sentence.",
                        "hearing": "Galloway's dry chuckle by the hearth.",
                        "touch_and_kinesthetics": "Stiff shoulder easing near oak coals.",
                        "smell": "Cedar smoke and winter wool.",
                        "taste": "Plain hot tea.",
                    },
                    "triggered_memories": ["Vivienne turning down his carpenters in December with the exact same proud steel."],
                    "emotions": {
                        "surface_emotion": "Chastened dry respect",
                        "hidden_underlying_emotion": "Quiet admiration for Vivienne's refusal to bend",
                    },
                    "needs": ["Respect Vivienne's boundaries cleanly while guarding Bramwell's springhouse trail"],
                    "intentions": "Acknowledge Vivienne's boundary and stay in Bramwell with Galloway and Harlan tomorrow.",
                    "internal_monologue": "Fair hit, Vivienne. Sixteen decades and I still catch myself reaching for a ledger when a friend hits trouble. Keep the wallet shut and guard the creek.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Fiercely unbought journalist's adrenaline tracking a transatlantic financial story.",
                    "whole_life_pressure": "Filing Wednesday morning's five-paper lead before midnight press lock.",
                    "sensory_perceptions": {
                        "sight": "Her glowing phone showing Simon Pritchard's Washington corporate appearance.",
                        "hearing": "Finch's crisp English vowels reading 1864 Kew provenance.",
                        "touch_and_kinesthetics": "Cold fingertips flying across her notepad.",
                        "smell": "Ink from her coat pocket and oak fire.",
                        "taste": "Cold diner coffee.",
                    },
                    "triggered_memories": ["Tracing Bayshore Maritime Holdings into Nassau court-supervised receivership two weeks ago."],
                    "emotions": {
                        "surface_emotion": "Electric, unsentimental sharpness",
                        "hidden_underlying_emotion": "Satisfaction connecting London's burned Bayshore money straight to Washington's patent docket",
                    },
                    "needs": ["Verify every corporate tie behind Simon Pritchard before printing"],
                    "intentions": "Drop Pritchard's name cleanly onto the table and head straight back to her pressroom.",
                    "internal_monologue": "Simon Pritchard of Thames and Solent Maritime Credit lost six point four million pounds in Nassau two weeks ago and now shows up in Washington calling a Virginia garden a national security asset. That is page one across five states.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Formidable scholarly pride anchored by hereditary vervain discipline and fierce duty to her Kent herbarium.",
                    "whole_life_pressure": "Waiting on a £420,000 UK National Heritage matching grant to save her storm-bowed 1840s Kent glasshouse roof while packing for Virginia.",
                    "sensory_perceptions": {
                        "sight": "Pressed 1864 crimson-veined vervain specimen sheet K-1864-VIII tucked safely inside her leather folio.",
                        "hearing": "Rain drumming hard on Kent conservatory glass.",
                        "touch_and_kinesthetics": "Cool silver specimen tin tucked inside her tweed jacket.",
                        "smell": "Dried lavender, herbarium glue, and damp wool.",
                        "taste": "Strong Yorkshire tea.",
                    },
                    "triggered_memories": ["Her late grandfather showing her Dr. Edmund Ashworth's 1864 Atlantic shipping ledger."],
                    "emotions": {
                        "surface_emotion": "Crisp, unsentimental readiness",
                        "hidden_underlying_emotion": "Quiet determination not to let American corporate raiders or careless stewards lose Kew's 1864 rootstock",
                    },
                    "needs": ["Verify Alderbrook's cold-frames and Bramwell's springhouse firsthand before February 2"],
                    "intentions": "Finish packing Sheet K-1864-VIII for tomorrow's Heathrow flight to Dulles.",
                    "internal_monologue": "Seven American houses think eighteen sixty-four began on their own shoreline. By Thursday afternoon we will see whether Virginia craft actually holds up under a microscope.",
                    "offscreen_activity": "Beatrice Ashworth seals 1864 Kew Herbarium Sheet K-1864-VIII inside her leather press in Kent ahead of her Wednesday night Heathrow-to-Dulles flight.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Brass lamps brighten the yellowed 1864 Kew Botanical Codicil under PHILIPPA GRANT's cotton gloves before DR. ALISTAIR FINCH, Damian, unshielded CLARA, HENRIK, VIVIENNE HARGRAVE, INVESTIGATOR GALLOWAY, and ISABEL.\n\n"
                "ALISTAIR FINCH\n"
                "Her name is Dr. Beatrice Ashworth, fifty-one, Fellow of the Linnean Society and Director of the Ashworth Herbarium in Kent. In autumn eighteen sixty-four, her ancestor Dr. Edmund Ashworth bred Kew's frost-hardy winter vervain rootstock and shipped live rhizomes to this springhouse and to Thomas Hargrave's glasshouse. Under Clause Nine of this codicil, if commercial patent enclosure threatens American treaty watersheds, reversionary botanical trusteeship returns exclusively to Kent and Kew Gardens. She lands at Dulles Thursday morning. "
                + sc("M", "person_or_agent", "npc_clara", 25, {"knowledge_gained": "eighth_english_heir_is_beatrice_ashworth_of_kent_herbarium_clause_nine_reversion"}, "Dr. Alistair Finch identifies surviving eighth-house heir Dr. Beatrice Ashworth and Clause Nine's Kew reversion trigger")
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Reversionary trusteeship? My great-great-grandfather grafted his own James River river-bottom stock in sixty-four, Dr. Finch, and I spent fifteen winters breeding Verbena sanguinea hyemalis by hand at Cambridge and Alderbrook. Neither Washington nor Kent owns my cold-frames.\n\n"
                "HENRIK\n"
                "You should not stand in front of federal USPTO lawyers alone tomorrow, Vivienne. Say the word and Damian and I wire a senior Washington patent retainer tonight, strictly off the record.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Stop right there, Henrik Halvorsen! Put your checkbook away and do not insult four courses of my own lime-and-stone masonry! I took zero Halvorsen timber for my roof, I pay my father's lawful note myself, and I will defend Alderbrook Hall on my own Cambridge science without owing this house a dime. "
                + sc("M", "person_or_agent", "npc_vivienne_hargrave", 25, {"emotional": "blazing_tidewater_steel -> fierce_unyielding_autonomy"}, "Vivienne sharply rejects Henrik's offer of Washington legal money to protect her hard-won parity")
                + "\n\n"
                "HENRIK\n"
                "Fair hit, Vivienne. Wallet stays shut. My apologies.\n\n"
                "ISABEL lifts her glowing phone briskly, tapping a fresh wire receipt.\n\n"
                "ISABEL\n"
                "Hate to break up your polite Virginia pride, folks, yet my Washington stringer just pulled the lead signature behind Piedmont Bio-Ventures LP's federal filing. Meet Simon Pritchard, fifty-seven, Managing Partner of Thames and Solent Maritime Credit in London. He lost six point four million pounds when Bayshore Maritime collapsed in Nassau two weeks ago, and he cleared Dulles customs six hours ago. "
                + sc("W", "person_or_agent", "npc_simon_pritchard", 50, {"location": "washington_dc_hotel", "age": 57, "role": "managing_partner_thames_and_solent_piedmont_lead_gp", "vervain_protected": False, "emotional": "cold_calculating_revenge"}, "Isabel identifies Piedmont Bio-Ventures LP's London arbitrageur Simon Pritchard arriving in Washington")
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "So Bayshore's burned London money flies straight into Washington to grab Vivienne's garden while Kew's eighth heir flies straight into Bramwell to judge us. My federal brine-drum referral leaves my quiet desk before midnight.\n\n"
                "CLARA\n"
                "Julian Brooks drives south from Baltimore at dawn with your spectral baselines, Vivienne. We ride to Alderbrook beside you strictly as equal witnesses at ten sharp, zero bailouts and zero shortcuts. Let Washington knock."
            )
        },
        "player_handoff": {
            "active_dilemma": "With Beatrice Ashworth arriving Thursday and burned London arbitrageur Simon Pritchard already in Washington, federal USDA officers and Diane Kellerman descend on Vivienne's self-funded Alderbrook cold-frames at ten tomorrow morning.",
            "prompt": "Drive east to Alderbrook Hall at ten Wednesday morning beside unshielded Clara and Julian Brooks, respecting Vivienne's strict autonomy as Washington arrives.",
        },
    }

    # =========================================================================
    # BEAT 210: The Four Courses and the Federal Seal (Wednesday, Jan 20, 2027 | 10:15 AM)
    # =========================================================================
    move_210 = (
        "Thirteen hours and fifty minutes later at ten-fifteen crisp Wednesday morning east along "
        "the frozen James River at Alderbrook Hall, I step calmly out of our sedan beside unshielded "
        "Clara and Chief Conservation Chemist Julian Brooks with empty hands and zero compulsion "
        "across one hundred and forty-six consecutive beats. Pausing respectfully outside the "
        "wrought-iron gate where four fresh courses of Vivienne Hargrave's self-funded lime-and-stone "
        "masonry gleam above her heated winter cold-frames, I watch honest Virginia hydrologist "
        "Raymond Cho sign off on Vivienne's clean germination trays right as two dark federal "
        "USDA sedans crunch up the frosted gravel behind Diane Kellerman and Dr. Marcus Aldridge."
    )
    beat_210 = {
        "turn_metadata": {
            "beat_id": 210,
            "scene_title": "The Four Courses and the Federal Seal",
            "location_id": "loc_alderbrook_hall_conservatory_ruins",
            "in_world_timestamp": "2027-01-20T10:15:00Z",
            "in_world_day_label": "Wednesday, Jan 20, 2027 | 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 50 minutes",
            "calendar_check": "Advances monotonically +13h50m from 2027-01-19T20:25:00Z (Beat 209) to 2027-01-20T10:15:00Z; grounded at Alderbrook Hall's masonry ruins and cold-frames in Goochland County.",
            "why_cut_here": "Contrasts Vivienne's earned craft (four self-funded lime-and-stone courses + honest hydrologist Raymond Cho verifying clean trays) against the arrival of federal USDA compliance officers escorted by Kellerman and Aldridge.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne wants Raymond Cho and Julian Brooks to seal her 15-year prior-art cold-frame baseline onto sworn record before federal compliance marshals touch a single slate bench; Kellerman wants immediate federal statutory service inside Alderbrook.",
                    "what_if_they_fail": "USDA agents log Vivienne's bred heritage stock as uncatalogued wild alkaloid forage.",
                    "why_now": "Federal sedans are already turning through Alderbrook's iron gate.",
                },
                "value_charge_flip": "scientific_readiness: steady -> federal_encroachment",
                "active_opposition_and_clock": "12-day federal USPTO/USDA Bio-Security clock (11d 10h remaining) physically arriving at Alderbrook's gate.",
                "someone_behaves_badly": "Dr. Marcus Aldridge patronizingly compliments Vivienne's stonework as 'charming amateur preservation' right in front of federal officers.",
            },
            "core_problem": "Honest state science (Raymond Cho) already confirmed Vivienne's cultivar is private heritage breeding, yet federal bio-security preemption threatens to steamroll state findings.",
            "pressure_and_dilemma": "Blocking USDA officers at the iron gate invites immediate federal contempt arrest, yet letting them inside gives Aldridge physical proximity to Vivienne's fifteen-year cold-frames.",
            "active_triggers_and_rules_audit": _audit_triggers(SEVEN_START),
            "who_knows_what": {
                "npc_raymond_cho": {
                    "knows": [
                        "He just certified Vivienne Hargrave's heated Alderbrook cold-frames hold fifteen generations of distinct bred Verbena sanguinea hyemalis stock",
                        "Magistrate Fletcher froze Shenandoah's field crew out of Bramwell County after Friday's potassium-chloride brine dump",
                    ],
                    "falsely_believes": [
                        "That federal USDA bio-security examiners will immediately defer to his Virginia Department of Agriculture state taxonomy report"
                    ],
                    "hides": [
                        "Quiet professional disgust at watching a corporate lobbyist bypass state hydrology through Washington"
                    ],
                    "must_not_know": [
                        "Vampire biology or hereditary vervain compulsion immunity"
                    ],
                },
                "npc_julian_brooks": {
                    "knows": [
                        "His portable spectrometer baseline matches Vivienne's cold-frames straight to Vault Two's dormant seed vial and the 7-0 Seaboard Prior-Art Compact"
                    ],
                    "falsely_believes": [
                        "That federal patent examiners rarely grant emergency quarantine freezes on private estate cold-frames"
                    ],
                    "hides": [
                        "Anxiety over how Kew's arriving eighth heir will grade American botanical custody"
                    ],
                    "must_not_know": [
                        "That Kellerman's federal order already contains a temporary outbound propagation freeze"
                    ],
                },
                "npc_diane_kellerman": {
                    "knows": [
                        "She carries stamped USPTO/USDA Show-Cause Order 27-BS-14 signed in Washington yesterday evening",
                        "Senior Interagency Examiner Patricia Lindholm set Monday's preliminary hearing in Alexandria",
                    ],
                    "falsely_believes": [
                        "That Vivienne Hargrave lacks the cash and institutional backing to outlast a compressed federal bio-security docket"
                    ],
                    "hides": [
                        "Nervousness that Galloway's criminal brine-sabotage referral could reach DOJ prosecutors before Jan 31"
                    ],
                    "must_not_know": [
                        "Supernatural compulsion mechanics or Damian's zero-compulsion covenant"
                    ],
                },
            },
            "cause_and_effect": "Beat 209 (Vivienne refused Halvorsen funds and vowed to defend Alderbrook on her own Cambridge science) -> Because federal USDA compliance officers arrive with Kellerman and Aldridge -> Vivienne locks her state-verified prior-art log with Cho and Brooks and brings federal service into her walnut study strictly on her own terms.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_raymond_cho",
                    "obvious_cliche_reaction": "Angrily shout at federal officers and physically block the driveway.",
                    "original_chosen_reaction": "Calmly hand his signed Virginia Department of Agriculture taxonomy seal directly to the lead USDA compliance officer so prior art enters the federal folder at minute one.",
                    "new_light_reframe": "Shows honest civil-service rigor countering corporate preemption without melodrama.",
                    "voice_fingerprint_check": "Measured, empirical state-hydrologist precision.",
                },
                {
                    "character_id": "npc_marcus_aldridge",
                    "obvious_cliche_reaction": "Twirl his mustache and gloat about destroying Alderbrook Hall.",
                    "original_chosen_reaction": "Adopt condescending academic polish, framing federal takeover as 'rescuing rare chemistry from sentimental backyard gardening.'",
                    "new_light_reframe": "Sharpens the implicit tension between coercive industrial control and authentic craft.",
                    "voice_fingerprint_check": "Smooth, mildly patronizing pharmaceutical-researcher cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred forty-six consecutive zero-compulsion beats intact; automatically maintains respectful clearance behind Vivienne's masonry line.",
                    "whole_life_pressure": "Watching federal power step onto an ally's hard-won ground without reaching for supernatural shortcuts.",
                    "sensory_perceptions": {
                        "sight": "Four crisp courses of pale lime mortar catching winter sun beside steaming cold-frame glass.",
                        "hearing": "Gravel crunching under two dark federal sedans pulling past the wrought-iron pillars.",
                        "touch_and_kinesthetics": "Cold James River wind against wool cuffs; hands resting open and visible.",
                        "smell": "Fresh mortar lime, damp winter humus, and sharp crimson vervain sap.",
                        "taste": "Clean frosted river air.",
                    },
                    "triggered_memories": ["Standing on this exact Goochland drive in November watching Vivienne trim crimson vervain stems."],
                    "emotions": {
                        "surface_emotion": "Cool, watchful composure",
                        "hidden_underlying_emotion": "Quiet admiration watching Vivienne stand unbent behind her own stonework",
                    },
                    "needs": ["Respect Vivienne's lead and watch Kellerman's federal paperwork like a hawk"],
                    "intentions": "Stand witness beside Clara and Brooks with zero interference.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Iron self-reliance backed by sap-steeped hereditary vervain protection.",
                    "whole_life_pressure": "Keeping her four fresh stone courses tarped against afternoon freeze while facing federal compliance officers.",
                    "sensory_perceptions": {
                        "sight": "Diane Kellerman stepping out behind two uniformed USDA compliance inspectors.",
                        "hearing": "Marcus Aldridge's patronizing voice praising her masonry.",
                        "touch_and_kinesthetics": "Canvas work gloves dusted white with fresh mortar.",
                        "smell": "Cold lime, wet clay, and heated greenhouse steam.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": ["Grant Whitaker standing in her burnt glasshouse years ago eyeing her rafters the exact same way."],
                    "emotions": {
                        "surface_emotion": "Icy Tidewater control",
                        "hidden_underlying_emotion": "White-hot contempt for Aldridge calling fifteen years of work amateur preservation",
                    },
                    "needs": ["Keep federal boots out of her cold-frame beds and force formal legal service inside her study"],
                    "intentions": "Accept Raymond Cho's sealed Virginia baseline and usher Kellerman cleanly into the walnut study.",
                    "internal_monologue": "Calling fifteen winters of frost selection charming amateur preservation in front of federal marshals. Come inside my study, Marcus, and try saying that beside Julian Brooks's spectrometer.",
                },
                {
                    "character_id": "npc_raymond_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded civil-service integrity offended by corporate forum-shopping.",
                    "whole_life_pressure": "Two other Piedmont groundwater surveys waiting on his Richmond desk before Friday.",
                    "sensory_perceptions": {
                        "sight": "Clean frost-hardy trays labeled by germination year from 2012 through 2027.",
                        "hearing": "Federal sedan doors clicking shut behind the iron pillars.",
                        "touch_and_kinesthetics": "Cold brass clipboard tucked tight against his wool coat.",
                        "smell": "Damp soil and winter river mist.",
                        "taste": "Thermos green tea.",
                    },
                    "triggered_memories": ["Testifying cleanly under oath before Magistrate Fletcher six days ago."],
                    "emotions": {
                        "surface_emotion": "Dry professional steadiness",
                        "hidden_underlying_emotion": "Quiet determination to put honest Virginia science straight into the federal record",
                    },
                    "needs": ["Log his state verification cleanly before federal counsel twists the baseline"],
                    "intentions": "Hand his sealed state taxonomy sheet directly to the USDA compliance lead.",
                    "internal_monologue": "Magistrate Fletcher froze their boots off Mill Creek for brine dumping, and five days later they show up in Goochland waving federal paper. Fine. My state seal goes straight into their receipt folder.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded clarity and fierce respect for Vivienne's independent stand.",
                    "whole_life_pressure": "Getting back west in time for Beatrice Ashworth's Thursday arrival while protecting Alderbrook today.",
                    "sensory_perceptions": {
                        "sight": "Damian standing calm and unhurried three paces behind Vivienne's masonry line.",
                        "hearing": "Raymond Cho calmly logging his state certificate into federal hands.",
                        "touch_and_kinesthetics": "Gloved fingers resting on her certified copy of Sunday's 7-0 Compact.",
                        "smell": "Wet limestone and river frost.",
                        "taste": "Cold morning air.",
                    },
                    "triggered_memories": ["Seeing Vivienne's lime walls rise four courses straight out of winter ash two weeks ago."],
                    "emotions": {
                        "surface_emotion": "Crisp archival steadiness",
                        "hidden_underlying_emotion": "Quiet pride watching Raymond Cho refuse to fold before Washington",
                    },
                    "needs": ["Attach the 7-0 Seaboard Prior-Art Compact straight to today's federal service receipt"],
                    "intentions": "Stand beside Vivienne and Brooks as equal archival witness.",
                    "internal_monologue": "Raymond Cho just slipped Virginia's verified prior-art seal straight into the USDA officer's hands before Kellerman even cleared the gravel. That is how honest institutions fight back.",
                },
                {
                    "character_id": "npc_marcus_aldridge",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded intellectual vanity resenting Vivienne's academic dismissal of his Roanoke lab.",
                    "whole_life_pressure": "Simon Pritchard pressing him hourly to deliver federal alkaloid control before DOJ examines Friday's brine drums.",
                    "sensory_perceptions": {
                        "sight": "Thriving crimson-veined winter leaves gleaming beneath Vivienne's cold-frame sash.",
                        "hearing": "Raymond Cho reading his state certificate smoothly to the USDA lead.",
                        "touch_and_kinesthetics": "Chilled fingers wrapped around a slim aluminum portfolio.",
                        "smell": "Sharp winter vervain sap warming inside glass.",
                        "taste": "Black espresso from the highway.",
                    },
                    "triggered_memories": ["Being barred from Bramwell County by Magistrate Fletcher after Friday's brine disaster."],
                    "emotions": {
                        "surface_emotion": "Urbane, mildly patronizing polish",
                        "hidden_underlying_emotion": "Sharp impatience to strip Vivienne's stock out of private estate hands",
                    },
                    "needs": ["Serve federal Order 27-BS-14 cleanly and lock down Alderbrook's propagation beds"],
                    "intentions": "Needle Vivienne's pride lightly and let Diane Kellerman drop the federal freeze.",
                    "internal_monologue": "Charming lime walls and fifteen years of handwritten notebooks, yet federal bio-security statute cares about strategic alkaloid supply, not Virginia heirloom sentiment.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Dogged ex-prosecutor focus inside his newly quiet Blue Ridge field office.",
                    "whole_life_pressure": "Matching broken blue HDPE brine-drum batch stamps to Roanoke freight invoices before noon.",
                    "sensory_perceptions": {
                        "sight": "A Roanoke freight manifest listing Thames & Solent's Washington escrow account.",
                        "hearing": "Blessed silence from his bled cast-iron radiator.",
                        "touch_and_kinesthetics": "Warm stoneware mug beside his yellow legal pad.",
                        "smell": "Old case files and fresh coffee.",
                        "taste": "Strong dark roast.",
                    },
                    "triggered_memories": ["Pulling $14 out of his wallet for the brass bleed valve that finally silenced the pipe."],
                    "emotions": {
                        "surface_emotion": "Gruff satisfaction",
                        "hidden_underlying_emotion": "Grim excitement watching Pritchard's shell contractor leave a clean paper trail",
                    },
                    "needs": ["Corroborate the freight billing chain with Sheriff Harlan and Russell Dalton this afternoon"],
                    "intentions": "Summon Clara, Henrik, and Damian to his Blue Ridge office at four-forty.",
                    "internal_monologue": "Quiet radiator, clean batch stamps, and a Roanoke shipping clerk who hates taking felony heat for London hedge-fund tourists. Wait until Clara sees this freight bill at four-forty.",
                    "offscreen_activity": "Investigator Galloway matches Friday's broken brine-drum batch stamps to a Roanoke freight invoice billed straight to Simon Pritchard's Thames & Solent escrow account.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ALDERBROOK HALL CONSERVATORY RUINS - MORNING\n\n"
                "Morning frost glitters across four self-funded lime-and-stone courses beside steaming winter cold-frames. RAYMOND CHO hands a sealed state envelope to VIVIENNE HARGRAVE beside unshielded CLARA, JULIAN BROOKS, and Damian as two federal USDA sedans brake behind DIANE KELLERMAN and DR. MARCUS ALDRIDGE.\n\n"
                "RAYMOND CHO\n"
                "Morning, Counselor Kellerman, Officer. Raymond Cho, Virginia Department of Agriculture. Before you post a single notice on this gate, accept my certified state taxonomy report confirming Dr. Hargrave's fifteen-year Cambridge cold-frame trays are private bred heritage stock, completely distinct from wild commercial forage. Log my seal straight onto your federal receipt. "
                + sc("W", "person_or_agent", "npc_raymond_cho", 25, {"location": "alderbrook_hall_conservatory_ruins", "emotional": "empirical_steadiness -> quiet_civil_service_steel"}, "Raymond Cho places his certified Virginia prior-art taxonomy seal directly into federal USDA custody before Kellerman speaks")
                + "\n\n"
                "MARCUS ALDRIDGE\n"
                "Touching county solidarity, Mr. Cho, and genuinely charming lime masonry, Vivienne. Truly admirable amateur preservation. Yet Washington did not send federal compliance officers down Route Six to admire backyard stonework; strategic neuro-vascular alkaloids belong under national pharmaceutical stewardship, not locked behind a private river gate.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Amateur preservation? Fifteen winters of documented cold-frame genetics, Dr. Aldridge, funded strictly on my own five-year restructured budget without taking one corporate bribe or dumping potassium-chloride brine into a county creek! And keep your boots off my stone apron; federal officers step strictly onto the walk, not inside my heated sash.\n\n"
                "JULIAN BROOKS\n"
                "Chief Conservation Chemist Julian Brooks, rotating coastal council. My spectrometer assay logged this morning matches Dr. Hargrave's cold-frame beds line for line to Sunday's seven-to-zero Seaboard Botanical Heritage Prior-Art Compact and Vault Two's herbarium baseline. Every trace curve goes straight into the federal record alongside Mr. Cho's state seal.\n\n"
                "DIANE KELLERMAN\n"
                "Noted cleanly for the docket, Mr. Brooks. Officer, please log both state and coastal attachments without argument so nobody accuses Washington of ignoring rural notebooks. Dr. Hargrave, federal USPTO and USDA Interagency Show-Cause Order Twenty-Seven-B-S-Fourteen requires formal personal service before witnesses.\n\n"
                "CLARA\n"
                "We will witness every line cleanly inside Dr. Hargrave's walnut study, Counselor, where your federal officers can read the timestamp on Magistrate Fletcher's Virginia brine-sabotage order right beside your Washington petition.\n\n"
                "VIVIENNE HARGRAVE\n"
                "My study, five minutes. Leave your patronizing compliments out here in the frost, Marcus, and wipe your boots clean off my lime dust; let us see what Washington actually put its ink behind."
            )
        },
        "player_handoff": {
            "active_dilemma": "Diane Kellerman and Dr. Marcus Aldridge step into Vivienne's walnut study with federal USDA compliance officers to serve USPTO/USDA Show-Cause Order 27-BS-14 directly over Alderbrook's self-funded cold-frames.",
            "prompt": "Step into Alderbrook's walnut study beside unshielded Clara and Vivienne, hold zero compulsion on every unshielded mortal in the room, and expose the fatal omission inside Kellerman's Washington filing.",
        },
    }

    # =========================================================================
    # BEAT 211: Critical Strategic Reserve (Wednesday, Jan 20, 2027 | 11:05 AM)
    # =========================================================================
    move_211 = (
        "Fifty minutes later at eleven-oh-five Wednesday morning inside Alderbrook Hall's "
        "north-lit walnut study beside Thomas Hargrave's framed eighteen sixty-four foundry ledger, "
        "I stand quietly behind Clara's oak chair with both hands open and zero compulsion across "
        "one hundred and forty-seven consecutive beats while Diane Kellerman lays federal "
        "USPTO and USDA Show-Cause Order Twenty-Seven-B-S-Fourteen squarely onto Vivienne "
        "Hargrave's desk. Dropping my eyes politely off unshielded Kellerman and Marcus Aldridge "
        "as the USDA officer reads a temporary outbound propagation freeze aloud, I ask Kellerman "
        "mildly why Piedmont Bio-Ventures LP's Washington bio-security affidavit omitted Magistrate "
        "Fletcher's Friday criminal brine-sabotage freeze."
    )
    beat_211 = {
        "turn_metadata": {
            "beat_id": 211,
            "scene_title": "Critical Strategic Reserve",
            "location_id": "loc_alderbrook_hall_walnut_study",
            "in_world_timestamp": "2027-01-20T11:05:00Z",
            "in_world_day_label": "Wednesday, Jan 20, 2027 | 11:05 AM",
        },
        "author_simulation": {
            "time_step_duration": "50 minutes",
            "calendar_check": "Advances monotonically +50m from 2027-01-20T10:15:00Z (Beat 210) to 2027-01-20T11:05:00Z; grounded inside Alderbrook Hall's walnut study.",
            "why_cut_here": "Formally plants Season 4 Act II Trigger #1 (`trg_federal_alderbrook_biosecurity_preemption`), locking Monday Jan 25's Alexandria federal hearing before Examiner Patricia Lindholm and an immediate outbound propagation freeze on Vivienne's cold-frames while Damian's omission question draws first blood.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Diane Kellerman wants Vivienne legally boxed under a federal outbound propagation freeze before Monday's Alexandria hearing; Vivienne and Clara want to puncture Kellerman's federal affidavit with Fletcher's omitted brine-sabotage order.",
                    "what_if_they_fail": "Examiner Patricia Lindholm signs federal compulsory alkaloid licensing over Alderbrook Hall by Jan 31.",
                    "why_now": "Formal federal service sets the compressed 10-day countdown live right now.",
                },
                "value_charge_flip": "estate_sovereignty: private_craft -> federal_show_cause_freeze",
                "active_opposition_and_clock": "NEW `trg_federal_alderbrook_biosecurity_preemption` (10-day clock -> Monday Jan 25 Alexandria preliminary hearing, Sunday Jan 31 5 PM final deadline).",
                "someone_behaves_badly": "Dr. Marcus Aldridge snaps coldly at Vivienne that her grandfather's 1864 foundry notes are sentimental folklore compared to a forty-million-dollar neuro-vascular patent.",
            },
            "core_problem": "Federal administrative preemption moves faster than state criminal referrals, letting Piedmont freeze Vivienne's cold-frames using the very scarcity their own brine crew tried to engineer.",
            "pressure_and_dilemma": "Violating the USDA outbound propagation freeze hands Examiner Lindholm summary forfeiture on Monday, yet obeying it leaves Alderbrook's live stock exposed to federal custodial inspection while Kew's eighth heir arrives tomorrow.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SEVEN_START,
                {
                    "trg_bramwell_vervain_botanical_patent_syndicate": (
                        "firing",
                        "Escalates cleanly into formal federal Show-Cause Order 27-BS-14 served directly inside Alderbrook's walnut study.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_diane_kellerman": {
                    "knows": [
                        "Show-Cause Order 27-BS-14 sets Monday Jan 25 at 10:30 AM before Senior Interagency Examiner Patricia Lindholm in Alexandria",
                        "She deliberately framed Friday's Mill Creek brine incident as 'unverified local contamination threatening wild alkaloid supply' without attaching Fletcher's freeze order",
                    ],
                    "falsely_believes": [
                        "That Investigator Galloway's rural Virginia office lacks the forensic speed to link the broken brine drums to Simon Pritchard before Jan 31"
                    ],
                    "hides": [
                        "Sharp annoyance at Damian catching her exact federal affidavit omission in front of a USDA compliance officer"
                    ],
                    "must_not_know": [
                        "That Galloway already matched Friday's drum batch stamps to Thames & Solent's Washington escrow account"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Her Alderbrook cold-frames are now under a federal USDA outbound propagation freeze pending Monday's Alexandria hearing before Examiner Patricia Lindholm",
                        "Kellerman's federal affidavit conveniently omitted Magistrate Fletcher's criminal brine-sabotage freeze",
                    ],
                    "falsely_believes": [
                        "That proving Friday's brine sabotage alone will automatically collapse Lindholm's federal jurisdiction"
                    ],
                    "hides": [
                        "Cold fury watching federal plastic tags hang over glass she rebuilt with her own hands"
                    ],
                    "must_not_know": [
                        "That Kellerman plans to weaponize Mill Creek's contamination itself under USDA's Emergency Continuity Rule"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "The federal USDA officer visibly logged Damian's omission challenge onto the service sheet",
                        "Galloway texted asking everyone back in Bramwell at four-forty sharp over a Roanoke freight bill",
                    ],
                    "falsely_believes": [
                        "That Friday's Virginia state closeout before Fletcher will weaken federal preemption directly"
                    ],
                    "hides": [
                        "Quiet awe watching Damian rattle a seasoned Washington patent litigator with one calm question and zero compulsion"
                    ],
                    "must_not_know": [
                        "That Simon Pritchard already booked a private parlor at Bramwell's Blue Ridge Inn to court Beatrice Ashworth Friday"
                    ],
                },
            },
            "cause_and_effect": "Beat 210 (Raymond Cho and Julian Brooks logged state and coastal prior art onto the federal receipt) -> Because Kellerman serves Show-Cause Order 27-BS-14 omitting Fletcher's brine freeze -> `trg_federal_alderbrook_biosecurity_preemption` locks Alderbrook under a 10-day federal clock while putting the USDA compliance officer on notice of Piedmont's omissions.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_kellerman",
                    "obvious_cliche_reaction": "Stammer in panic and drop her briefcase when Damian asks about Fletcher's order.",
                    "original_chosen_reaction": "Deflect crisply on procedural jurisdiction ('unadjudicated county allegations do not bind interagency bio-security'), while subtly rushing the USDA officer's signature.",
                    "new_light_reframe": "Keeps Kellerman a genuinely dangerous federal litigator rather than a pushover.",
                    "voice_fingerprint_check": "Clipped, polished Washington patent-bar precision.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Tear up the federal order dramatically and order them off her porch.",
                    "original_chosen_reaction": "Sign the service receipt calmly with her own silver pen while attaching Cho's taxonomy certificate and writing 'Served under protest of omitted Virginia criminal freeze' right above her signature.",
                    "new_light_reframe": "Turns formal compliance into surgical legal counter-pressure.",
                    "voice_fingerprint_check": "Composed, biting Cambridge-Tidewater authority.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred forty-seven straight zero-compulsion beats intact; zero gaze contact with unshielded Kellerman, Aldridge, or federal officers.",
                    "whole_life_pressure": "Watching a federal stamp land on Alderbrook while keeping every response strictly lawful.",
                    "sensory_perceptions": {
                        "sight": "Red-bordered USPTO/USDA Show-Cause Order 27-BS-14 flat on Vivienne's walnut desk.",
                        "hearing": "The crisp scratch of Vivienne's silver nib adding her protest note onto the federal receipt.",
                        "touch_and_kinesthetics": "Cool oak chair rail under open, relaxed palms.",
                        "smell": "Polished walnut, printer toner, and faint river mist.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Watching U.S. Marshals lift Vivienne's mahogany box in Season 2 while keeping both hands empty."],
                    "emotions": {
                        "surface_emotion": "Dry, razor-sharp stillness",
                        "hidden_underlying_emotion": "Cool satisfaction seeing Kellerman's thumb pause at the mention of Fletcher's brine freeze",
                    },
                    "needs": ["Pin Kellerman's federal omission cleanly on record before Monday's Alexandria hearing"],
                    "intentions": "Let Vivienne sign on her own terms and escort Clara back west to Galloway's office.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_diane_kellerman",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded federal-bar discipline shielding irritation over Aldridge's temper.",
                    "whole_life_pressure": "Delivering Simon Pritchard a sealed federal propagation freeze before Friday's state hearing.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's neat protest notation drying straight above her signature on the federal carbon.",
                        "hearing": "Damian's mild question making the USDA compliance officer glance sharply up from his clipboard.",
                        "touch_and_kinesthetics": "Cold brass briefcase handle gripping smooth leather.",
                        "smell": "Aged walnut polish and faint bitter herb.",
                        "taste": "Mint lozenge.",
                    },
                    "triggered_memories": ["Damian's geography question at Walter Hollis's counter eleven days ago that rattled her just as cleanly."],
                    "emotions": {
                        "surface_emotion": "Icy appellate poise",
                        "hidden_underlying_emotion": "Sharp frustration that Damian always finds the exact missing footnote",
                    },
                    "needs": ["Complete service cleanly and get Marcus Aldridge back to the car before he talks too much"],
                    "intentions": "Serve Order 27-BS-14, lock Monday's 10:30 AM Alexandria docket, and depart.",
                    "internal_monologue": "Twice now Halvorsen drops one quiet question without raising his voice and hits the exact soft seam in my filing. Get the signed receipt, get Marcus out of this house, and let Patricia Lindholm hold the gavel Monday.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain-protected composure refusing to look rattled in her own family study.",
                    "whole_life_pressure": "Five-year commercial principal payment coming due next month alongside glasshouse glazing costs.",
                    "sensory_perceptions": {
                        "sight": "Her silver fountain pen inscribing her clean protest right beside the federal seal.",
                        "hearing": "Aldridge sneering at Thomas Hargrave's framed 1864 foundry ledger.",
                        "touch_and_kinesthetics": "Cool silver barrel steady between sap-stained fingers.",
                        "smell": "Old calfskin bindings and cedar wax.",
                        "taste": "Dry winter calm.",
                    },
                    "triggered_memories": ["Counter-initialing Clause One on December 7 so history stayed plain and honest."],
                    "emotions": {
                        "surface_emotion": "Ice-clear academic authority",
                        "hidden_underlying_emotion": "Steely resolve refusing to surrender one dormant root to London arbitrageurs",
                    },
                    "needs": ["Lock her protest and Cho's state seal into the federal service record"],
                    "intentions": "Sign cleanly under protest and drive west with Clara and Julian to see Galloway's freight trace.",
                    "internal_monologue": "Temporary outbound freeze until Monday ten-thirty in Alexandria before Examiner Patricia Lindholm. Fine. I will bring fifteen winters of notebooks and see how well Piedmont's omitted brine dump plays in federal air.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded archival precision tracking every docket stamp and omission.",
                    "whole_life_pressure": "Clara's phone buzzing quietly inside her wool pocket with Martin Galloway's urgent text.",
                    "sensory_perceptions": {
                        "sight": "The USDA compliance officer carefully copying Vivienne's handwritten protest note verbatim.",
                        "hearing": "Aldridge losing his cool over Thomas Hargrave's ledger.",
                        "touch_and_kinesthetics": "Phone vibrating softly against her coat pocket.",
                        "smell": "Old walnut and paper ink.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Standing in Bramwell Hearing Room One watching Grant Whitaker's polished mask crack."],
                    "emotions": {
                        "surface_emotion": "Steady, razor-focused poise",
                        "hidden_underlying_emotion": "Quiet urgency seeing how fast Washington moved to freeze Alderbrook",
                    },
                    "needs": ["Get Galloway's Roanoke freight proof and Beatrice Ashworth's Kew folio aligned before Monday"],
                    "intentions": "Note Monday's Alexandria courtroom details and pull everyone back west to Galloway's office.",
                    "internal_monologue": "Kellerman left Magistrate Fletcher's criminal brine freeze completely out of her Washington petition, and the USDA officer just copied Vivienne's protest word for word. Now let us see what Martin Galloway found beside his quiet radiator.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_russell_dalton",
                    "entity_type": "human",
                    "unconscious_effects": "Stubborn mountain pride turning into fierce neighborly accountability.",
                    "whole_life_pressure": "Driving Martha-Anne back from her Roanoke oncology follow-up before dropping off his cousin-attorney Dale's signed affidavit.",
                    "sensory_perceptions": {
                        "sight": "Cousin Dale's blue-backed affidavit resting flat on his pickup bench seat.",
                        "hearing": "Gravel spitting beneath winter truck tires up Route Twenty-Nine.",
                        "touch_and_kinesthetics": "Cracked steering wheel leather under warm work gloves.",
                        "smell": "Pine air freshener and cold apples.",
                        "taste": "Peppermint candy.",
                    },
                    "triggered_memories": ["Aldridge's field tech flashing cash beside his wire fence Thursday evening."],
                    "emotions": {
                        "surface_emotion": "Grim orchardist grit",
                        "hidden_underlying_emotion": "Relief that Martha-Anne's latest scan held steady and anger at Shenandoah trying to play him for a fool",
                    },
                    "needs": ["Hand Dale's sworn affidavit directly to Sheriff Harlan and Investigator Galloway"],
                    "intentions": "Pull into Galloway's Blue Ridge field office by four-forty this afternoon.",
                    "internal_monologue": "Aldridge's boy slipped me five grand in cash Thursday dusk asking me to keep my porch light off overnight. Told him to take a hike then, and now Dale put every word under Roanoke notary seal.",
                    "offscreen_activity": "Russell Dalton picks up his Roanoke cousin-attorney Dale's notarized affidavit detailing Shenandoah's Thursday-night cash-bribe attempt and heads toward Galloway's field office.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. ALDERBROOK HALL WALNUT STUDY - MORNING\n\n"
                "North river light falls across Thomas Hargrave's framed 1864 foundry ledger. DIANE KELLERMAN lays crimson-bordered Federal Order 27-BS-14 flat before VIVIENNE HARGRAVE, unshielded CLARA, JULIAN BROOKS, and Damian while a uniformed USDA COMPLIANCE OFFICER logs attachments.\n\n"
                "DIANE KELLERMAN\n"
                "Formally served at eleven-oh-five AM: USPTO and USDA Interagency Show-Cause Order Twenty-Seven-B-S-Fourteen designating Alderbrook's winter Verbena sanguinea hyemalis stock under temporary federal outbound propagation freeze pending Monday, January twenty-fifth at ten-thirty AM in Alexandria federal annex before Senior Interagency Examiner Patricia Lindholm. Final preemption ruling falls Sunday, January thirty-first at five PM sharp. "
                + sc("N", "rule_or_effect", "trg_federal_alderbrook_biosecurity_preemption", 75, {"name": "Federal USPTO/USDA Bio-Security Preemption & Cold-Frame Quarantine (10-Day Clock)", "activation_status": "active", "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_diane_kellerman", "npc_marcus_aldridge", "npc_patricia_lindholm"], "cooldown_or_timer_hours": 240, "condition": "Served Jan 20 by Diane Kellerman via USPTO/USDA Order 27-BS-14 freezing outbound propagation at Vivienne Hargrave's self-funded Alderbrook cold-frames and setting a Monday Jan 25 Alexandria show-cause hearing before Examiner Patricia Lindholm ahead of a Jan 31 final federal licensing ruling.", "exceptions": ["Cannot seize Bramwell's 396 permanent public acres, $700,000 public endowments, or Vault One absent federal statutory condemnation", "Subject to USPTO Section 102 open prior-art disclosure and federal clean-hands criminal disqualification"], "hard_invariants": ["Zero Halvorsen compulsion permitted on Lindholm, Kellerman, Aldridge, Pritchard, or federal compliance officers under permanent Clause Four and trg_hearth_threshold_covenant discipline", "Vivienne Hargrave refuses private Halvorsen bailouts and fights strictly on verifiable botanical science and open law"], "intensity_driver": "season_4_act_2_trigger_1_federal_biosecurity_show_cause_order"}, "Diane Kellerman serves federal USPTO/USDA Show-Cause Order 27-BS-14 placing Vivienne's Alderbrook cold-frames under temporary outbound propagation freeze", trigger_id="trg_federal_alderbrook_biosecurity_preemption")
                + "\n\n"
                "Kellerman's gloved thumb halts half a beat at Damian's quiet question about Magistrate Fletcher's Virginia brine-sabotage order before smooth federal polish snaps back.\n\n"
                "DIANE KELLERMAN\n"
                "Unadjudicated county allegations carry zero binding weight inside an interagency bio-security filing, Mr. Halvorsen. Our petition accurately noted recent Mill Creek chemical instability threatening wild Appalachian alkaloid beds, which only underscores why federal stewardship belongs over Alderbrook.\n\n"
                "MARCUS ALDRIDGE\n"
                "Face reality, Vivienne. Your grandfather's eighteen sixty-four foundry notes are charming folklore, not a substitute for forty-million-dollar industrial synthesis. You cannot hold back national pharmaceutical policy with four courses of garden stone and handwritten frost diaries. Sign a clean licensing stipulation before Monday and save yourself a humiliating week in Alexandria.\n\n"
                "VIVIENNE HARGRAVE uncaps her silver fountain pen calmly, writes one crisp line above her signature, and slides the receipt to the USDA officer.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Officer, record my notation verbatim beside Mr. Cho's state seal and Mr. Brooks's seven-house compact: 'Served under protest of material omission of Magistrate Fletcher's January fifteenth Virginia criminal brine-sabotage freeze.' Good luck explaining why you hid a poisoned county creek and a London arbitrageur's receivership losses from Examiner Patricia Lindholm, Counselor.\n\n"
                "USDA COMPLIANCE OFFICER\n"
                "Logged verbatim onto carbon copy two, Dr. Hargrave, with both state and council attachments sealed intact. Monday ten-thirty sharp in Alexandria.\n\n"
                "Kellerman steers a taut Aldridge smoothly out the oak door. CLARA checks her buzzing phone, eyes brightening sharply.\n\n"
                "CLARA\n"
                "Martin Galloway just texted from Bramwell: his quiet fourteen-dollar radiator office just cracked Friday's blue brine drums wide open. Four-forty sharp back west, Vivienne; Washington just stepped straight onto Virginia evidence."
            )
        },
        "player_handoff": {
            "active_dilemma": "Alderbrook Hall sits under federal outbound propagation freeze ahead of Monday's Alexandria hearing, yet Investigator Galloway just cracked Friday's criminal brine-drum freight chain back in Bramwell.",
            "prompt": "Drive west to Martin Galloway's newly quiet Blue Ridge field office at four-forty Wednesday afternoon to inspect the Roanoke freight bill alongside Sheriff Harlan, Isabel, and an unexpected visitor.",
        },
    }

    # =========================================================================
    # BEAT 212: The Quiet Radiator and the Freight Bill (Wednesday, Jan 20, 2027 | 4:40 PM)
    # =========================================================================
    move_212 = (
        "Five hours and thirty-five minutes later at four-forty crisp Wednesday dusk inside "
        "Investigator Martin Galloway's rural Blue Ridge field office where his bled cast-iron "
        "radiator finally hums silent, I lean quietly against the frosted doorjamb beside Henrik "
        "with open hands and zero compulsion across one hundred and forty-eight consecutive beats "
        "while unshielded Clara, Vivienne, and Sheriff Cole Harlan crowd around Galloway's scarred "
        "metal desk. Keeping my tone wholly neutral as Isabel Morales bristles over Galloway asking "
        "for her unverified Roanoke freight notes before press lock, I glance calmly toward the "
        "gravel lot as Russell Dalton's mud-spattered pickup brakes outside carrying a blue-backed "
        "notarized envelope."
    )
    beat_212 = {
        "turn_metadata": {
            "beat_id": 212,
            "scene_title": "The Quiet Radiator and the Freight Bill",
            "location_id": "loc_galloway_field_office",
            "in_world_timestamp": "2027-01-20T16:40:00Z",
            "in_world_day_label": "Wednesday, Jan 20, 2027 | 4:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 35 minutes",
            "calendar_check": "Advances monotonically +5h35m from 2027-01-20T11:05:00Z (Beat 211) to 2027-01-20T16:40:00Z; grounded inside Galloway's Blue Ridge exile office.",
            "why_cut_here": "Pays off Russell Dalton's uncoerced dignity with a crucial new notarized bribery affidavit while cementing Galloway's forensic link from Friday's brine drums straight to Simon Pritchard's Thames & Solent escrow and preserving Isabel's fierce press friction.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Galloway wants Isabel's raw freight-source phone logs immediately for his DOJ criminal packet; Isabel refuses to turn her five-paper bureau into an unpaid state-police annex; Russell Dalton arrives voluntarily with sworn bribery proof.",
                    "what_if_they_fail": "Galloway's federal DOJ referral stalls before Monday's Alexandria hearing and Friday's Virginia closeout.",
                    "why_now": "Magistrate Fletcher closes Virginia's 14-day aquifer writ in forty-two hours, and Beatrice Ashworth lands tomorrow morning.",
                },
                "value_charge_flip": "criminal_proof: circumstantial_drums -> corroborated_escrow_and_bribe",
                "active_opposition_and_clock": "10-day federal Alderbrook bio-security clock (9d 18h remaining) and Friday morning's Virginia state writ closeout.",
                "someone_behaves_badly": "Isabel snaps sharply at Galloway when he demands her unpublished Roanoke shipping clerk's name before her five-paper bureau clears legal verification.",
            },
            "core_problem": "Independent journalism and state criminal investigation move on different clocks, even when both hunt the same London arbitrageur.",
            "pressure_and_dilemma": "Pressuring Isabel compromises the exact fiercely unbought reporting that exposed Piedmont in Beat 202, yet waiting for federal DOJ corroboration risks losing Alderbrook's propagation beds Monday.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_WITH_FEDERAL),
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Friday's broken blue HDPE potassium-chloride drum stamps trace directly to Roanoke freight invoice R-4418 billed to Thames & Solent Maritime Credit's Washington escrow account",
                        "Russell Dalton just delivered a notarized affidavit signed via Cousin Dale proving Aldridge's field tech offered him $5,000 cash Thursday dusk to keep his porch light dark",
                    ],
                    "falsely_believes": [
                        "That DOJ prosecutors in Richmond will move fast enough to arrest Aldridge before Monday's Alexandria hearing"
                    ],
                    "hides": [
                        "Genuine pride that his $14 brass bleed valve finally quieted his exiled office radiator"
                    ],
                    "must_not_know": [
                        "That Simon Pritchard plans to offer Beatrice Ashworth a £1.2M Kent glasshouse restoration grant Friday"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Her five-paper bureau found an even deeper Delaware ledger showing Thames & Solent bought defaulted Dominion Clearinghouse distressed debt claims too",
                        "She refuses to hand unpublished clerk identities over to Galloway before her editors verify every digit",
                    ],
                    "falsely_believes": [
                        "That Galloway is pushing her on Halvorsen Manor's behalf rather than pure prosecutorial urgency"
                    ],
                    "hides": [
                        "Her unfinished Delaware distressed-debt check connecting Season 2's Dominion loss to Season 3's Bayshore loss"
                    ],
                    "must_not_know": [
                        "Vampire compulsion rules or hereditary vervain bloodline lore"
                    ],
                },
                "npc_russell_dalton": {
                    "knows": [
                        "Aldridge's field tech offered him $5,000 cash by his wire fence Thursday evening to keep his porch dark overnight",
                        "His wife Martha-Anne's Roanoke oncology scan held steady this morning, and Cousin Dale notarized his sworn statement cleanly",
                    ],
                    "falsely_believes": [
                        "That Shenandoah's legal threat dies completely once Magistrate Fletcher closes the Virginia writ Friday"
                    ],
                    "hides": [
                        "Quiet gratitude that nobody from Halvorsen Manor treated him like a charity project"
                    ],
                    "must_not_know": [
                        "Supernatural biology, Kew's 1864 codicil, or vampire compulsion"
                    ],
                },
            },
            "cause_and_effect": "Beat 211 (Kellerman served federal Order 27-BS-14 omitting Fletcher's brine freeze) -> Because Galloway traces Friday's brine drums straight to Thames & Solent's Washington escrow while Russell Dalton voluntarily delivers his notarized $5,000 cash-bribe affidavit -> State court closeout on Friday gains airtight felony ammunition just before Beatrice Ashworth steps off her London flight tomorrow.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Cheerfully dump all her confidential press notes onto Galloway's desk to help the team.",
                    "original_chosen_reaction": "Slap her notebook shut and remind Galloway sharply that she runs a five-paper Atlantic bureau, not an unpaid evidence annex, giving him only the public freight invoice number.",
                    "new_light_reframe": "Preserves Isabel's fiercely unbought journalistic independence across all four seasons.",
                    "voice_fingerprint_check": "Brisk, flinty investigative-bureau cadence.",
                },
                {
                    "character_id": "npc_russell_dalton",
                    "obvious_cliche_reaction": "Apologize tearfully for leasing his creek bank in the first place.",
                    "original_chosen_reaction": "Set Cousin Dale's blue-backed affidavit crisp on Galloway's desk, confirm Martha-Anne's good scan, and remind everyone he is signing zero municipal buffer contracts until Friday's court gavel drops.",
                    "new_light_reframe": "Keeps Dalton's stubborn working-class dignity 100% intact and uncoerced.",
                    "voice_fingerprint_check": "Plainspoken Blue Ridge orchardist grit.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred forty-eight straight zero-compulsion beats intact; zero pressure on unshielded Russell Dalton or Isabel.",
                    "whole_life_pressure": "Tracking how fast federal DOJ moves against Pritchard's escrow before Monday.",
                    "sensory_perceptions": {
                        "sight": "Galloway's quiet cast-iron radiator gleaming dry beside stacks of red-tagged evidence folders.",
                        "hearing": "Russell Dalton's mud-caked boots stepping solidly across scuffed linoleum.",
                        "touch_and_kinesthetics": "Cold painted doorjamb against his wool shoulder; hands empty.",
                        "smell": "Stale office coffee, damp pine, and diesel off Dalton's jacket.",
                        "taste": "Crisp mountain dusk.",
                    },
                    "triggered_memories": ["Standing silent by Dalton's refrigerator magnets ten days ago while Henrik put his wallet away."],
                    "emotions": {
                        "surface_emotion": "Quiet, wry steadiness",
                        "hidden_underlying_emotion": "Genuine respect watching Russell Dalton walk in unforced carrying his own sword",
                    },
                    "needs": ["Keep clear of Isabel's editorial line and let Dalton deal cleanly with Harlan and Galloway"],
                    "intentions": "Listen carefully to both Galloway's escrow trace and Dalton's affidavit.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Ex-prosecutor impatience colliding with hard-won respect for honest county procedure.",
                    "whole_life_pressure": "Waiting on Richmond DOJ white-collar intake to assign a federal prosecutor to his brine referral.",
                    "sensory_perceptions": {
                        "sight": "Cousin Dale's raised Roanoke notary seal gleaming on Dalton's affidavit.",
                        "hearing": "Isabel clipping her leather notebook shut with unmistakable warning.",
                        "touch_and_kinesthetics": "Warm brass valve resting cool and quiet against his knee.",
                        "smell": "Dark coffee and manila folders.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Fixing that clanking radiator for fourteen dollars instead of taking Richmond's quiet desk transfer."],
                    "emotions": {
                        "surface_emotion": "Gruff, sharp focus",
                        "hidden_underlying_emotion": "Real gratification seeing honest small-town integrity dismantle a London arbitrageur's cover",
                    },
                    "needs": ["Combine the freight invoice and Dalton's notarized affidavit for Friday's court and federal DOJ"],
                    "intentions": "Back off Isabel cleanly, log Dalton's affidavit onto evidence, and send a certified copy to DOJ tonight.",
                    "internal_monologue": "Isabel is dead right; I should not ask a journalist for an unverified source name. Good thing Russell Dalton just walked through my door handing DOJ a sworn five-thousand-dollar bribery attempt on silver platter.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Creek Tavern scar still guarding her editorial boundaries fiercely.",
                    "whole_life_pressure": "Confirming Thames & Solent's distressed Dominion bond purchase across Delaware corporate registries by Sunday.",
                    "sensory_perceptions": {
                        "sight": "Galloway's highlighted Roanoke invoice matching her own public dock number.",
                        "hearing": "Dalton's plainspoken account of Thursday night's cash offer.",
                        "touch_and_kinesthetics": "Spiral notebook gripped tight against her wool sleeve.",
                        "smell": "Press ink and damp wool.",
                        "taste": "Cold ginger ale.",
                    },
                    "triggered_memories": ["Refusing Hannah Greer's Washington press fellowship on Main Street snow."],
                    "emotions": {
                        "surface_emotion": "Flinty press independence",
                        "hidden_underlying_emotion": "Electric focus realizing Dalton's affidavit turns Friday's court into a five-state headline",
                    },
                    "needs": ["Protect her shipping-clerk source while logging Dalton's public court filing cleanly"],
                    "intentions": "Draw a hard boundary with Galloway and note Dalton's sworn filing for Friday's press bench.",
                    "internal_monologue": "Public invoice numbers are fair game; my clerk's phone number stays locked inside my skull until five editors clear print. And Russell Dalton walking in here with Dale's notary seal? That kills Aldridge's clean-hands act cold.",
                },
                {
                    "character_id": "npc_russell_dalton",
                    "entity_type": "human",
                    "unconscious_effects": "Proud Blue Ridge self-reliance refusing to look indebted to anyone on the hill.",
                    "whole_life_pressure": "Martha-Anne resting at home after her Roanoke scan; orchard pruning behind schedule.",
                    "sensory_perceptions": {
                        "sight": "Sheriff Harlan's clean county badge and Henrik keeping respectful distance by the door.",
                        "hearing": "The office radiator humming quietly instead of banging.",
                        "touch_and_kinesthetics": "Heavy rubber orchard boots planted firm on linoleum.",
                        "smell": "Cold apple wood and wool.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Mayor Odom apologizing honestly in his kitchen without demanding a rushed signature."],
                    "emotions": {
                        "surface_emotion": "Blunt mountain dignity",
                        "hidden_underlying_emotion": "Steady relief over Martha-Anne's scan and satisfaction hitting back at Shenandoah honestly",
                    },
                    "needs": ["Put Thursday night's $5,000 bribe attempt cleanly on the record and get home before supper"],
                    "intentions": "Deliver Dale's affidavit to Harlan and Galloway and confirm he will testify Friday.",
                    "internal_monologue": "Martha-Anne's scan held clear, Dale typed every word plain, and Marcus Aldridge is about to find out nobody buys a Bramwell porch light for five grand.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded warmth seeing uncoerced human dignity pay off cleanly.",
                    "whole_life_pressure": "Preparing Founders' Archive Reading Room for Beatrice Ashworth's 1:30 PM arrival tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Damian giving Russell Dalton an unhurried, respectful nod from the doorway.",
                        "hearing": "Vivienne quietly thanking Dalton without a trace of condescension.",
                        "touch_and_kinesthetics": "Warm wool gloves tucked inside her coat pockets.",
                        "smell": "Fresh coffee and pine.",
                        "taste": "Clean mountain dusk.",
                    },
                    "triggered_memories": ["Russell Dalton striding down Magistrate Fletcher's aisle in rubber orchard boots six days ago."],
                    "emotions": {
                        "surface_emotion": "Warm, crisp clarity",
                        "hidden_underlying_emotion": "Deep quiet gratitude that patience without shortcuts keeps winning the best allies",
                    },
                    "needs": ["Ensure Galloway's DOJ packet reaches Alexandria ahead of Monday's show-cause sitting"],
                    "intentions": "Confirm Friday's court docket and prepare for Beatrice Ashworth tomorrow afternoon.",
                    "internal_monologue": "No mind tricks in Russell Dalton's kitchen, and ten days later he drives up from Roanoke handing Martin Galloway a notarized bribery affidavit. Wait until Beatrice Ashworth sees what kind of town she walked into tomorrow.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simon_pritchard",
                    "entity_type": "human",
                    "unconscious_effects": "Cold City-of-London arbitrageur discipline masking sting from Nassau's £6.4M Bayshore collapse.",
                    "whole_life_pressure": "Checking Dulles arrival schedules for Beatrice Ashworth while reviewing her Kent estate's public heritage-grant shortfall.",
                    "sensory_perceptions": {
                        "sight": "UK Charity Commission filings showing Ashworth Herbarium's £420,000 glasshouse roof deficit glowing on his laptop.",
                        "hearing": "Rain ticking against his Georgetown hotel glass.",
                        "touch_and_kinesthetics": "Heavy crystal scotch tumbler warming his palm.",
                        "smell": "Single-malt peat and polished hotel leather.",
                        "taste": "Islay scotch.",
                    },
                    "triggered_memories": ["Reading Nassau's receivership wire freezing Bayshore's collateral on January 5."],
                    "emotions": {
                        "surface_emotion": "Urbane, glacial patience",
                        "hidden_underlying_emotion": "Sharp pleasure discovering Beatrice Ashworth needs £420,000 to save her 1840s Kent glasshouse",
                    },
                    "needs": ["Arrange a discreet Friday afternoon tea with Beatrice Ashworth at the Blue Ridge Inn"],
                    "intentions": "Book the Blue Ridge Inn's oak alcove for Friday at five-forty-five and prepare a £1.2M Kent heritage grant offer.",
                    "internal_monologue": "Four hundred twenty thousand pounds short on a Victorian glasshouse roof in Kent. Why fight Kew's eighth heir when Thames and Solent can restore her glasshouse and walk away with Crown-blessed alkaloid rights?",
                    "offscreen_activity": "In Washington, Simon Pritchard uncovers Beatrice Ashworth's £420,000 Kent glasshouse restoration shortfall and reserves Bramwell's Blue Ridge Inn parlor for Friday afternoon.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. GALLOWAY'S BLUE RIDGE FIELD OFFICE - DUSK\n\n"
                "The bled cast-iron radiator hums silent beside steel cabinets. INVESTIGATOR GALLOWAY taps a highlighted Roanoke freight sheet before unshielded CLARA, VIVIENNE HARGRAVE, SHERIFF COLE HARLAN, HENRIK, and Damian while ISABEL snaps her spiral notebook shut sharply.\n\n"
                "ISABEL\n"
                "Do not push your luck, Martin, even with your quiet fourteen-dollar radiator! You got public Roanoke freight invoice R-four-four-one-eight off my wire because it sits on state DOT rolls. You do NOT get my shipping clerk's private cell number before my five-paper bureau clears legal verification. I am an independent reporter, not an unpaid annex of Virginia State Police!\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Fair boundary, Miss Morales; keep your clerk's phone safe until print. Good news is invoice R-four-four-one-eight already gave State Police forensics what we needed: Friday's broken blue potassium-chloride brine drums billed straight to a Washington escrow account under Thames and Solent Maritime Credit, managed by London arbitrageur Simon Pritchard.\n\n"
                "Heavy pickup brakes crunch outside. RUSSELL DALTON steps cleanly across the linoleum in mud-dusted boots and sets a blue-backed notarized packet squarely onto Galloway's blotter.\n\n"
                "RUSSELL DALTON\n"
                "Evening, Cole, Martin. First, Martha-Anne's Roanoke scan held clean this morning, thank heaven. Second, my cousin Dale notarized this sworn affidavit at noon. Thursday dusk at six-fifteen, Dr. Aldridge's field hand met me by my wire fence waving five thousand dollars cash asking me to leave my porch light switched off overnight. I threw him off my lane then, and I will swear to every syllable in front of Magistrate Fletcher Friday morning! "
                + sc("W", "person_or_agent", "npc_russell_dalton", 50, {"location": "galloway_field_office", "emotional": "guarded_orchardist_resolve -> fierce_uncoerced_civic_dignity", "knowledge_gained": "filed_notarized_5000_bribe_affidavit_against_shenandoah"}, "Russell Dalton voluntarily delivers Cousin Dale's notarized affidavit proving Shenandoah tried to pay him $5,000 to look away Thursday night")
                + "\n\n"
                "SHERIFF COLE HARLAN\n"
                "Glad to hear Martha-Anne's scan came back clean, Russell. Logging your sworn affidavit straight into Friday's docket and Martin's federal DOJ criminal packet right now.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Thank you, Mr. Dalton. Plain, unbought courage like yours is worth ten Washington patent firms.\n\n"
                "RUSSELL DALTON\n"
                "Save the speeches until Friday's gavel drops, Dr. Hargrave, and do not rush me on Mayor Odom's creek-buffer contract yet either. Nobody buys my porch light for five grand. Good night, folks.\n\n"
                "CLARA\n"
                "Federal DOJ gets Pritchard's freight escrow AND a notarized bribery affidavit tonight, Vivienne. Get real sleep; at one-thirty sharp tomorrow afternoon, Kew Gardens' eighth house walks straight through my Archive doors."
            )
        },
        "player_handoff": {
            "active_dilemma": "With Galloway's Thames & Solent freight trace and Russell Dalton's notarized $5,000 bribery affidavit wired to federal DOJ, Kew's surviving eighth-house English heir Dr. Beatrice Ashworth arrives at Founders' Archive tomorrow at one-thirty.",
            "prompt": "Meet Dr. Beatrice Ashworth inside Founders' Archive Reading Room at one-thirty Thursday afternoon beside unshielded Clara, Vivienne, Henrik, Dr. Alistair Finch, and Philippa Grant.",
        },
    }

    return [
        (move_209, beat_209),
        (move_210, beat_210),
        (move_211, beat_211),
        (move_212, beat_212),
    ]


def _build_chunk_16_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 213-216 (The Eighth House Steps Off the Gravel, Salt Snow and Lamp Switch, The State Writ Falls, Tea With an Arbitrageur)."""

    # =========================================================================
    # BEAT 213: The Eighth House Steps Off the Gravel (Thursday, Jan 21, 2027 | 1:30 PM)
    # =========================================================================
    move_213 = (
        "Twenty hours and fifty minutes later at one-thirty bright Thursday afternoon inside "
        "Founders' Archive Reading Room beside Vault Two's untouched herbarium shelf and County "
        "Asset Tag four-oh-nine, I stand quietly near Henrik and Rotating Chair Margaret Fenwick "
        "with empty hands and zero compulsion across one hundred and forty-nine consecutive beats. "
        "Catching the crisp, dry scent of Kent herbarium vervain rising from a plain silver "
        "specimen tin as Dr. Alistair Finch and Philippa Grant escort fifty-one-year-old Dr. "
        "Beatrice Ashworth past Clerk Walter Hollis's brass rail, I watch her lay a pressed "
        "eighteen sixty-four Kew Herbarium folio straight across the oak table opposite unshielded "
        "Clara and a flinty Dr. Vivienne Hargrave."
    )
    beat_213 = {
        "turn_metadata": {
            "beat_id": 213,
            "scene_title": "The Eighth House Steps Off the Gravel",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-01-21T13:30:00Z",
            "in_world_day_label": "Thursday, Jan 21, 2027 | 1:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 50 minutes",
            "calendar_check": "Advances monotonically +20h50m from 2027-01-20T16:40:00Z (Beat 212) to 2027-01-21T13:30:00Z; grounded inside Founders' Archive Reading Room in Bramwell Crossing.",
            "why_cut_here": "Introduces Kew's surviving eighth-house English heir Dr. Beatrice Ashworth (51) on-screen as an intelligent, unsentimental Linnean Society peer whose 1864 Kew Herbarium Sheet K-1864-VIII immediately collides with Vivienne Hargrave's botanical pride and Graham Pinckney's coastal territoriality.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice Ashworth wants verifiable proof that American custodianship did not lose Kew's 1864 frost-hardy lineage to corporate patent raiders; Vivienne wants her fifteen years of independent breeding respected; Graham Pinckney wants England out of American coastal business.",
                    "what_if_they_fail": "Beatrice invokes Clause Nine Kew reversion at February 2's Compliance Bench, splitting the alliance just before Alexandria federal court.",
                    "why_now": "Beatrice stepped straight off her Heathrow flight with eleven days left until February 2 and four days until Monday's Alexandria federal hearing.",
                },
                "value_charge_flip": "transatlantic_standing: cautious_hope -> prickly_botanical_clash",
                "active_opposition_and_clock": "10-day federal Alderbrook preemption clock (9d 21h remaining) colliding with Feb 2's Crown Compliance Bench and Beatrice Ashworth's 1864 Kew folio.",
                "someone_behaves_badly": "Beatrice sharply informs Vivienne that Thomas Hargrave grafted Kent rootstock in 1864 and called it Virginia soil, while Graham Pinckney interrupts over speakerphone refusing to let an English botanist audit South Carolina.",
            },
            "core_problem": "Two formidable adult botanists (Vivienne and Beatrice) share the same hatred of corporate patent capture yet clash fiercely over scientific parentage and custodianship.",
            "pressure_and_dilemma": "Appeasing Beatrice by diminishing Vivienne's fifteen years of work betrays Alderbrook's earned craft, yet dismissing Kew's 1864 Herbarium Sheet K-1864-VIII alienates the one English witness who can anchor transatlantic prior art.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_WITH_FEDERAL),
            "who_knows_what": {
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Her ancestor Dr. Edmund Ashworth shipped frost-hardy winter vervain rhizomes from Kent and Kew to Mill Creek and Alderbrook Hall in 1864, recorded on Herbarium Sheet K-1864-VIII",
                        "Her own 1840s Kent glasshouse roof is £420,000 short on UK National Heritage matching funds back home",
                        "Clara Reid's Vault Two logs are genuinely meticulous and Damian Halvorsen has kept 149 consecutive zero-compulsion turns",
                    ],
                    "falsely_believes": [
                        "That Vivienne Hargrave's Verbena sanguinea hyemalis is merely a mildly acclimatized descendant of 1864 Kent stock without fifteen years of novel frost-selection markers"
                    ],
                    "hides": [
                        "Stress over a text from her Surrey deputy curator warning a misting pipe burst during a Kent freeze"
                    ],
                    "must_not_know": [
                        "That Simon Pritchard already pulled her UK Charity Commission roof deficit and plans to court her Friday at the Blue Ridge Inn"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Beatrice Ashworth brought original 1864 pressed specimen Sheet K-1864-VIII bearing Dr. Edmund Ashworth's Kent stamp",
                        "Beatrice refuses to take either Washington's or Virginia's claims on faith until she inspects Alderbrook's heated cold-frames personally",
                    ],
                    "falsely_believes": [
                        "That Beatrice flew over strictly to claim English credit for Alderbrook's breeding work"
                    ],
                    "hides": [
                        "Quiet unease seeing how unmistakably similar the pressed 1864 Kent leaf veins look to her base parent stock"
                    ],
                    "must_not_know": [
                        "That Simon Pritchard is about to offer Beatrice £1.2M for her Kent glasshouse roof"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Beatrice carries hereditary dried vervain inside a plain silver botanical specimen tin and commands instant scholarly respect from Alistair Finch",
                        "Graham Pinckney is already bristling over speakerphone at the prospect of an eighth English voice near the Rotating Council",
                    ],
                    "falsely_believes": [
                        "That Beatrice will naturally side with Bramwell once she sees Friday's brine-sabotage evidence"
                    ],
                    "hides": [
                        "Dry amusement watching Vivienne finally meet an intellectual peer just as stubborn as she is"
                    ],
                    "must_not_know": [
                        "That Simon Pritchard invited Beatrice to tea tomorrow afternoon"
                    ],
                },
            },
            "cause_and_effect": "Beat 212 (Galloway tied Friday's brine drums to Simon Pritchard's escrow and Russell Dalton filed his notarized bribery affidavit) -> Because Beatrice Ashworth lands with original 1864 Kew Herbarium Sheet K-1864-VIII and challenges Vivienne's botanical parentage -> Both women agree to a direct scientific comparison inside Alderbrook's cold-frames after Friday's state court closeout.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Deliver a haughty aristocratic monologue threatening to revoke Bramwell's charter on the spot.",
                    "original_chosen_reaction": "Compliment Clara's acid-free Vault Two storage briskly, ignore Damian's gothic mystique entirely, and immediately challenge Vivienne on leaf-vein morphology and 1864 grafting notes.",
                    "new_light_reframe": "Makes Beatrice feel immediately like a real, formidable 51-year-old British scientist rather than a melodramatic villain.",
                    "voice_fingerprint_check": "Brisk Kent botanist precision with dry Linnean-Society directness.",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Cheerfully welcome England's eighth heir into American coastal governance.",
                    "original_chosen_reaction": "Snap straight over speakerphone that Charleston did not chase Bay Street off Wharf Fourteen to invite Kent into a rotating American charter.",
                    "new_light_reframe": "Keeps genuine seven-house friction alive and foreshadows the Eighth Seat battle.",
                    "voice_fingerprint_check": "Acid Lowcountry trustee pride.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred forty-nine straight zero-compulsion beats intact; finds genuine intellectual amusement watching two razor-sharp botanists spar.",
                    "whole_life_pressure": "Watching both Kent and Washington test Bramwell's newly earned open ground at once.",
                    "sensory_perceptions": {
                        "sight": "Pressed 1864 dark crimson-veined leaf specimens mounted cleanly on linen card inside Beatrice's leather press.",
                        "hearing": "Beatrice's clipped Kent vowels slicing neatly across Vivienne's Tidewater cadence.",
                        "touch_and_kinesthetics": "Warm library oak behind his shoulders; hands relaxed and open.",
                        "smell": "Dry herbarium glue, cold tweed, and faint dried vervain from Beatrice's silver tin.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["The first afternoon Vivienne Hargrave walked into Founders' Archive carrying Thomas Hargrave's foundry bill."],
                    "emotions": {
                        "surface_emotion": "Dry, appreciative stillness",
                        "hidden_underlying_emotion": "Respect for Beatrice's total immunity to flattery or gothic theater",
                    },
                    "needs": ["Keep clear of both women's scientific turf while spotting any opening for open transatlantic prior art"],
                    "intentions": "Watch Beatrice Ashworth's true priorities reveal themselves cleanly.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Linnean Society scientific rigor backed by hereditary vervain discipline and fierce care for her family's Kent herbarium.",
                    "whole_life_pressure": "Six hours of Heathrow jet lag plus a text from her deputy curator about a frozen misting pipe back in Kent.",
                    "sensory_perceptions": {
                        "sight": "Clara's immaculate acid-free Vault Two sleeves and Vivienne's lime-dusted wool cuffs.",
                        "hearing": "Graham Pinckney snapping loudly over Margaret Fenwick's speakerphone.",
                        "touch_and_kinesthetics": "Plain silver botanical tin resting solid inside her tweed pocket.",
                        "smell": "Virginia pine, old rag paper, and winter snow.",
                        "taste": "Dry airline coffee lingering faintly.",
                    },
                    "triggered_memories": ["Standing under her leaking 1840s Kent conservatory ridge beam wondering how to match £420,000 before April."],
                    "emotions": {
                        "surface_emotion": "Unsentimental scholarly briskness",
                        "hidden_underlying_emotion": "Grudging respect for Clara's archival rigor mixed with sharp suspicion of American patent chaos",
                    },
                    "needs": ["Inspect both the springhouse culvert and Alderbrook's cold-frames directly before filing any motion"],
                    "intentions": "Lay Sheet K-1864-VIII flat on the table and demand a direct side-by-side assay at Alderbrook Saturday morning.",
                    "internal_monologue": "Well, the archivist actually knows how to store rag paper properly, and the immortal brothers kept their manners in their pockets. Now let us see whether Dr. Hargrave's famous winter cultivar survives a real microscope beside my ancestor's eighteen sixty-four sheet.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Tidewater scientific pride bristling at having fifteen winters of frost selection minimized.",
                    "whole_life_pressure": "USDA federal outbound propagation freeze hanging over her cold-frames ahead of Monday's Alexandria hearing.",
                    "sensory_perceptions": {
                        "sight": "Unmistakable twin lateral veins on Beatrice's 1864 Kent pressing mirroring Alderbrook's earliest parent stock.",
                        "hearing": "Beatrice's dry English critique cutting straight through Virginia pleasantries.",
                        "touch_and_kinesthetics": "Fingers resting taut against her Cambridge cold-frame binder.",
                        "smell": "Pressed botanical linen and winter wool.",
                        "taste": "Dry tension.",
                    },
                    "triggered_memories": ["Spending Christmas week alone in Goochland frost measuring root frost-tolerance curves."],
                    "emotions": {
                        "surface_emotion": "Cool, flinty academic defiance",
                        "hidden_underlying_emotion": "Stung recognition that Thomas Hargrave may really have started with Kent rhizomes in 1864",
                    },
                    "needs": ["Prove her fifteen years of selective breeding added distinct Appalachian frost genetics no 1864 Kent rhizome possessed"],
                    "intentions": "Accept Beatrice's challenge head-on and invite her to Alderbrook Saturday morning with Julian Brooks's spectrometer.",
                    "internal_monologue": "Fine, Dr. Ashworth. Maybe Thomas Hargrave did graft your ancestor's Kent rootstock in eighteen sixty-four. That still does not give England fifteen winters of my own frost curves, and Saturday morning my cold-frames will prove it.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded archival steadiness bridging fierce peers without smoothing away honest friction.",
                    "whole_life_pressure": "Balancing Friday's Virginia closeout, Saturday's Alderbrook comparison, and Monday's Alexandria hearing.",
                    "sensory_perceptions": {
                        "sight": "Beatrice examining Vault Two's climate log with genuine professional approval before locking horns with Vivienne.",
                        "hearing": "Margaret Fenwick calming Graham Pinckney cleanly over speakerphone.",
                        "touch_and_kinesthetics": "Warm oak blotter beneath steady fingertips.",
                        "smell": "Old cedar bindings and wool.",
                        "taste": "Plain black tea.",
                    },
                    "triggered_memories": ["Watching Eleanor Marsh and Margaret Fenwick lock horns in Nassau before building an equal council."],
                    "emotions": {
                        "surface_emotion": "Poised, attentive hospitality",
                        "hidden_underlying_emotion": "Quiet relief that Beatrice Ashworth cares about real botany instead of cheap greed",
                    },
                    "needs": ["Keep Beatrice focused on verifiable science and daylight law rather than corporate rumors"],
                    "intentions": "Welcome Beatrice cleanly, show her the springhouse trail at dusk, and arrange Saturday's Alderbrook assay.",
                    "internal_monologue": "She checked my Vault Two climate log before she even looked at Damian, and she did not flinch once at Vivienne. Beatrice Ashworth is formidable, and if we earn her respect it will be strictly on verified science.",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Strict Whitehall neutrality watching two fiercely proud botanists test each other's mettle.",
                    "whole_life_pressure": "Keeping Phase Two of February 2's Compliance Bench anchored strictly to treaty evidence.",
                    "sensory_perceptions": {
                        "sight": "Sheet K-1864-VIII gleaming cleanly beneath Clara's halogen archival lamp.",
                        "hearing": "Pinckney's sharp Lowcountry objection echoing off oak shelves.",
                        "touch_and_kinesthetics": "Gloved fingers folded calmly over his leather docket book.",
                        "smell": "Dry parchment and winter snow.",
                        "taste": "Chamomile-vervain.",
                    },
                    "triggered_memories": ["Watching Philippa Grant chip creek ice off the 1864 Broad Arrow ten days ago."],
                    "emotions": {
                        "surface_emotion": "Dry Oxford impartiality",
                        "hidden_underlying_emotion": "Quiet amusement that his prediction about Vivienne and Beatrice proved accurate within ninety seconds",
                    },
                    "needs": ["Keep both Kent and the Rotating Council bound to verifiable evidence before February 2"],
                    "intentions": "Confirm Beatrice's official standing to inspect both Mill Creek's springhouse and Alderbrook's beds.",
                    "internal_monologue": "Ninety seconds and pruning shears are practically hovering in the air. Still, honest argument over primary specimens beats back-room intrigue every single time.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_kellerman",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp federal-litigation focus preparing to lose Friday's Virginia writ cleanly while pivoting all weight to Washington and the Blue Ridge Inn.",
                    "whole_life_pressure": "Coordinating Simon Pritchard's Friday afternoon arrival in Bramwell Crossing.",
                    "sensory_perceptions": {
                        "sight": "Magistrate Fletcher's Friday ten-fifteen closeout docket glowing on her tablet.",
                        "hearing": "Simon Pritchard's dry London voice confirming his Blue Ridge Inn tea invitation.",
                        "touch_and_kinesthetics": "Warm steering wheel cruising south toward Bramwell County.",
                        "smell": "New sedan leather and cold rain.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Seeing Vivienne write her protest straight onto the federal USDA service sheet."],
                    "emotions": {
                        "surface_emotion": "Cold tactical pivot",
                        "hidden_underlying_emotion": "Quiet satisfaction knowing Virginia state court no longer matters if Pritchard flips Beatrice Ashworth",
                    },
                    "needs": ["Survive Friday's state closeout without contempt sanctions and get Pritchard across the table from Beatrice at dusk"],
                    "intentions": "Send Beatrice Ashworth a polite handwritten note at the Blue Ridge Inn inviting her to tea with Simon Pritchard Friday at five-forty-five.",
                    "internal_monologue": "Let Magistrate Fletcher vacate our state writ tomorrow morning with all the rural applause he wants. Five-forty-five tomorrow dusk, Simon Pritchard lays a one-point-two-million-pound Kent glasshouse cheque in front of Beatrice Ashworth.",
                    "offscreen_activity": "Diane Kellerman dispatches a polite couriered tea invitation from Simon Pritchard to Dr. Beatrice Ashworth's room at Bramwell's Blue Ridge Inn for Friday at 5:45 PM.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "DR. BEATRICE ASHWORTH, fifty-one, brisk in heavy Kent tweed with a plain silver specimen tin tucked at her wrist, opens a worn leather press beside DR. ALISTAIR FINCH and PHILIPPA GRANT opposite unshielded CLARA, VIVIENNE HARGRAVE, MARGARET FENWICK, HENRIK, and Damian as GRAHAM PINCKNEY crackles live on speaker.\n\n"
                "BEATRICE ASHWORTH\n"
                "First, Miss Reid, your Vault Two humidity logs are spotless; rare to find an American municipal clerk who treats rag paper with proper respect. Second, Mr. Halvorsen, save any gothic charm for tourists; my tin carries dried Kent leaf, and Dr. Finch already briefed me on your hundred forty-nine quiet turns. Now look at Herbarium Sheet K-eighteen-sixty-four-Eight, Dr. Hargrave. "
                + sc("W", "person_or_agent", "npc_beatrice_ashworth", 75, {"location": "founders_archive_reading_room", "age": 51, "role": "director_ashworth_herbarium_kent_eighth_founding_heir", "vervain_protected": True, "emotional": "crisp_unsentimental_scholarly_command", "knowledge_gained": "verified_clara_vault_two_humidity_logs_spotless"}, "Surviving eighth English founding heir Dr. Beatrice Ashworth arrives in Bramwell Crossing with 1864 Kew Herbarium Sheet K-1864-VIII")
                + "\n\n"
                "Beatrice slides the linen-mounted 1864 pressed crimson-veined vervain specimen squarely under Clara's lamp.\n\n"
                "BEATRICE ASHWORTH\n"
                "My ancestor Dr. Edmund Ashworth shipped live frost-hardy Kent rhizomes to this springhouse and to your great-great-grandfather Thomas Hargrave in October sixty-four. Reading your Washington press clips, one would think Virginia soil invented winter vervain out of thin air. Yet here sits your cultivar's English rootstock, now under federal bio-security freeze because American stewards let venture speculators onto a treaty creek.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Easy, Dr. Ashworth. Your ancestor may well have sent Thomas Hargrave rhizomes in sixty-four, yet look at those shallow basal stomata on your pressing. Fifteen winters of my own cold-frame selection at Cambridge and Goochland doubled frost-alkaloid stability below minus twelve Celsius. Do not erase fifteen years of Virginia science off one Victorian glue card! "
                + sc("W", "object", "obj_1864_kew_herbarium_sheet", 50, {"ownership_possession": "npc_beatrice_ashworth", "spatial_location": "founders_archive_reading_room", "physical_condition": "authenticated_1864_kent_kew_pressed_vervain_sheet_k_1864_viii"}, "Beatrice Ashworth displays Dr. Edmund Ashworth's 1864 Kew Herbarium Sheet K-1864-VIII beside Vivienne's notebooks")
                + "\n\n"
                "GRAHAM PINCKNEY (V.O.)\n"
                "Hold right there, Dr. Ashworth! Charleston did not throw Bay Street off Wharf Fourteen to invite a Kent greenhouse into an American coastal council! Stick to London archives, Margaret!\n\n"
                "MARGARET FENWICK\n"
                "Breathe, Graham; nobody invited England onto our ballot yet. Dr. Ashworth holds lawful treaty standing under Whitehall's eighteen sixty-four codicil to inspect both Mill Creek and Alderbrook before February second.\n\n"
                "BEATRICE ASHWORTH\n"
                "Precisely, Senator. I am neither Washington's ally nor Charleston's guest. After Miss Grant walks me up your eighty-four-acre springhouse trail at dusk and Virginia's magistrate finishes his Friday hearing, I inspect Alderbrook's heated beds Saturday at nine-thirty beside Chief Chemist Brooks's spectrometer. Show me real science, Dr. Hargrave, not speeches."
            )
        },
        "player_handoff": {
            "active_dilemma": "Beatrice Ashworth has arrived with 1864 Kew Herbarium Sheet K-1864-VIII, clashing immediately with Vivienne Hargrave's botanical pride and Graham Pinckney's coastal territoriality ahead of Friday's Virginia state writ closeout.",
            "prompt": "Spend a quiet Thursday evening inside Halvorsen Manor's firelit library with unshielded Clara once Beatrice finishes walking the snowy springhouse trail and Henrik turns in upstairs.",
        },
    }

    # =========================================================================
    # BEAT 214: Salt, Snow, and Lamp Switch (Thursday, Jan 21, 2027 | 10:20 PM)
    # [CRISP HBO FADE-TO-BLACK INTIMACY BEAT -- 50% HALF #1 | 150 ZERO-COMPULSION STREAK]
    # =========================================================================
    move_214 = (
        "Eight hours and fifty minutes later at ten-twenty quiet Thursday night inside Halvorsen "
        "Manor's firelit library, reaching one hundred and fifty consecutive zero-compulsion "
        "beats as January snow settles deep over our three hundred ninety-six permanent public "
        "acres and Margaret Fenwick plus Vivienne sleep in the east wing while Henrik checks "
        "the lower springhouse lantern post once more before turning in, I set two untouched "
        "crystal glasses aside on the oak desk. Crossing calmly to unshielded Clara beside the "
        "tall frosted panes, I slide my fingers warmly beneath hers on the wood sash and ask "
        "with dry, unarmored amusement whether she expects Vivienne Hargrave and Beatrice "
        "Ashworth to settle eighteen sixty-four taxonomy with spectrometers or pruning shears."
    )
    beat_214 = {
        "turn_metadata": {
            "beat_id": 214,
            "scene_title": "Salt, Snow, and Lamp Switch",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2027-01-21T22:20:00Z",
            "in_world_day_label": "Thursday, Jan 21, 2027 | 10:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 50 minutes",
            "calendar_check": "Advances monotonically +8h50m from 2027-01-21T13:30:00Z (Beat 213) to 2027-01-21T22:20:00Z; grounded inside Halvorsen Manor's library.",
            "why_cut_here": "Delivers the crisp HBO fade-to-black half of Chunk 16's 50/50 adult intimacy pacing while marking the milestone 150-beat zero-compulsion streak and letting Damian and unshielded Clara reflect honestly on the real cost of open stewardship before Friday's twin storms.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and Clara want one unhurried, unarmored hour together away from federal orders and transatlantic pride before Friday's state closeout and Monday's Alexandria bench.",
                    "what_if_they_fail": "They let external crises turn their chosen home back into a war room.",
                    "why_now": "One hundred fifty straight zero-compulsion turns reached on the quiet night between Beatrice's arrival and Friday's courtroom reckoning.",
                },
                "value_charge_flip": "domestic_strain: taut_watchfulness -> crisp_chosen_quiet",
                "active_opposition_and_clock": "Friday 10:15 AM Virginia state closeout and 10-day federal Alderbrook preemption clock (9d 12h remaining).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Keeping a chosen home warm and honest when both Washington federal agencies and England's eighth house are weighing every square inch of their open ground.",
            "pressure_and_dilemma": "Even spotless restraint carries real vulnerability: keeping 396 acres open and respecting Vivienne's autonomy means neither Damian nor Clara can guarantee tomorrow's outcome by force.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_WITH_FEDERAL),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian just hit 150 consecutive beats without forcing a single innocent human mind across four seasons",
                        "Beatrice Ashworth respected her Vault Two logs and walked the snowy 84-acre springhouse trail cleanly with Philippa Grant at dusk",
                        "Tomorrow at 10:15 AM Magistrate Fletcher holds the 14-day Virginia aquifer closeout with Russell Dalton and Raymond Cho testifying",
                    ],
                    "falsely_believes": [
                        "That Simon Pritchard is still sitting in Washington waiting for Monday's Alexandria hearing"
                    ],
                    "hides": [
                        "Quiet awe that Damian stayed completely calm watching Vivienne's cold-frames get frozen under federal order"
                    ],
                    "must_not_know": [
                        "That Diane Kellerman already delivered Simon Pritchard's Friday 5:45 PM tea invitation to Beatrice Ashworth's room at the Blue Ridge Inn"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "The 84-acre north-orchard trail is quiet under fresh snow and his scarred left shoulder aches in the January freeze",
                        "Russell Dalton's notarized $5,000 bribery affidavit sits safely inside Galloway's evidence safe for morning",
                    ],
                    "falsely_believes": [
                        "That Friday's court hearing will be the main dramatic peak before Saturday's Alderbrook visit"
                    ],
                    "hides": [
                        "Quiet fraternal pride watching Damian cross 150 turns completely unarmored"
                    ],
                    "must_not_know": [
                        "Simon Pritchard's Friday tea ambush at the Blue Ridge Inn"
                    ],
                },
            },
            "cause_and_effect": "Beat 213 (Beatrice Ashworth arrived with 1864 Kew Sheet K-1864-VIII and challenged Vivienne to a Saturday cold-frame assay) -> Because Damian and Clara pause to anchor their chosen stillness across 150 zero-compulsion turns -> Crisp HBO fade-to-black cuts straight into Friday morning's decisive Virginia state writ closeout.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver a weeping speech declaring love conquers federal court.",
                    "original_chosen_reaction": "Laugh dryly about Vivienne and Beatrice nearly pulling pruning shears over stomata counts, note 150 quiet turns plainly, kiss him once without rush, and click the brass reading lamp dark.",
                    "new_light_reframe": "Executes razor-crisp HBO fade-to-black intimacy grounded in real adult wit and earned calm.",
                    "voice_fingerprint_check": "Wry, grounded archivist cadence with unmistakable warmth.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred fifty consecutive zero-compulsion beats settled cleanly into second nature; complete ease in Clara's unshielded presence.",
                    "whole_life_pressure": "Tomorrow morning's state closeout and Monday's Alexandria federal clock waiting outside the frost.",
                    "sensory_perceptions": {
                        "sight": "Snow drifting quiet past leaded glass while cedar firelight warms Clara's dark knit sleeve.",
                        "hearing": "The low tick of the hallway grandfather clock and Clara's quiet laugh.",
                        "touch_and_kinesthetics": "Clara's warm fingers curling cleanly beneath his palm on the window sash.",
                        "smell": "Cedar woodsmoke, old oak bindings, and clean winter night.",
                        "taste": "Trace of neat bourbon.",
                    },
                    "triggered_memories": ["Beat One's rainy limestone steps feeling like another lifetime compared to this quiet room."],
                    "emotions": {
                        "surface_emotion": "Dry, unarmored warmth",
                        "hidden_underlying_emotion": "Deep quiet certainty that chosen belonging outlasts every shortcut he ever used",
                    },
                    "needs": ["Close the door on Washington and Kent for one honest night beside Clara"],
                    "intentions": "Meet Clara's kiss unhurriedly and leave tomorrow's court outside the frost.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded sovereign ease completely anchored in 150 straight zero-compulsion beats.",
                    "whole_life_pressure": "Morning docket folder sitting ready on the hallway table for Magistrate Fletcher's 10:15 AM gavel.",
                    "sensory_perceptions": {
                        "sight": "Damian's relaxed posture beside the frosted pane, not a trace of old parlor armor left.",
                        "hearing": "Soft wind brushing snowy oaks along the 84-acre springhouse path.",
                        "touch_and_kinesthetics": "Warmth of his palm over hers on cool timber, then his mouth steady against hers.",
                        "smell": "Cedar smoke and clean cotton.",
                        "taste": "Warmth and faint oak.",
                    },
                    "triggered_memories": ["Clicking the brass latch shut a week ago after Russell Dalton marched down Fletcher's aisle."],
                    "emotions": {
                        "surface_emotion": "Wry, effortless fondness",
                        "hidden_underlying_emotion": "Quiet steel knowing whatever Friday brings, they meet it wholly equal",
                    },
                    "needs": ["Share one crisp, unhurried breath of stillness before Friday's hearings start"],
                    "intentions": "Tease Damian lightly about the two botanists, kiss him cleanly, and click the brass library lamp dark.",
                    "internal_monologue": "One hundred and fifty straight beats without forcing one human mind. Vivienne and Beatrice nearly crossed swords over leaf stomata at one-thirty, and tonight I just want the lamp dark and Damian right beside me.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical English scrutiny reading Simon Pritchard's couriered Blue Ridge Inn tea note with icy skepticism.",
                    "whole_life_pressure": "Her Kent deputy curator texting again about the frozen glasshouse misting pipe and April's £420,000 heritage grant deadline.",
                    "sensory_perceptions": {
                        "sight": "Heavy cream stationery signed 'Simon Pritchard, Thames & Solent Maritime Credit' beside her silver vervain tin.",
                        "hearing": "Wind rattling the Blue Ridge Inn shutters.",
                        "touch_and_kinesthetics": "Cool hotel stationery pinched between crisp fingertips.",
                        "smell": "Lavender soap and bitter tea.",
                        "taste": "Strong black tea.",
                    },
                    "triggered_memories": ["Reading Isabel Morales's five-paper expose naming Thames & Solent's brine-drum escrow."],
                    "emotions": {
                        "surface_emotion": "Dry scholarly disdain",
                        "hidden_underlying_emotion": "Sharp curiosity wanting to hear exactly what a burned London arbitrageur dares offer her face to face",
                    },
                    "needs": ["Hear Pritchard's pitch in a wholly public room tomorrow dusk so she can judge his leverage cleanly"],
                    "intentions": "Accept tea strictly in the Blue Ridge Inn's public oak alcove at five-forty-five Friday and keep her silver tin closed in her pocket.",
                    "internal_monologue": "Simon Pritchard of Thames and Solent wants tea in the Inn parlor at five-forty-five tomorrow. Good. I will meet him strictly in public light and see how quickly a City arbitrageur incriminates himself.",
                    "offscreen_activity": "At the Blue Ridge Inn, Beatrice Ashworth reads Simon Pritchard's couriered invitation and agrees to meet him strictly inside the public oak parlor Friday at 5:45 PM.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "January snow hushes dark leaded panes above the glowing hearth. Unshielded CLARA curls her warm fingers beneath Damian's palm on the oak sash, dry amusement curving across her face.\n\n"
                "CLARA\n"
                "My money is on fifty-fifty between spectrometers and pruning shears, Mr. Halvorsen. Did you see Vivienne's posture the second Dr. Ashworth mentioned shallow basal stomata? Two brilliant women who built entire worlds out of stubborn craft, meeting over one pressed eighteen sixty-four leaf while Washington tries to lock both of them inside a patent box.\n\n"
                "She turns cleanly from the frosted glass, resting one warm hand lightly against Damian's dark wool collar.\n\n"
                "CLARA\n"
                "Though admit one quiet thing before you start rehearsing Friday's court docket: Dr. Beatrice Ashworth checked my Vault Two climate logs before she even looked at you, walked our eighty-four-acre trail in snow without complaining once, and did not blink at one hundred and fifty straight turns of clean hands. Even Alistair Finch looked quietly relieved watching her respect real work instead of parlor titles.\n\n"
                "Her smile steadies by half a degree, candid and clear-eyed beneath amber hearthlight.\n\n"
                "CLARA\n"
                "One hundred and fifty beats without forcing a single living mind, Damian. Think about how far we walked from October rain on those limestone steps to standing here tonight with Henrik sleeping easy downstairs and zero locked drawers between us. Tomorrow morning Magistrate Fletcher closes Virginia's aquifer writ, Russell Dalton swears to that five-thousand-dollar fence bribe in daylight, and Monday we face Examiner Patricia Lindholm in Alexandria with Vivienne's cold-frames riding on every comma. Leaving three hundred ninety-six acres open and letting Vivienne stand on her own stone means we never get an easy shield again.\n\n"
                "She rises smoothly onto her toes, meeting Damian's mouth in one slow, lingering kiss wholly free of haste or armor. Drawing back half an inch, she reaches past his dark linen cuff and clicks the brass reading lamp cleanly dark. "
                + sc("M", "person_or_agent", "pc_damian", 25, {"location": "halvorsen_manor_library", "emotional": "quiet_chosen_stillness -> grounded_150_beat_parity"}, "Damian and unshielded Clara mark 150 straight zero-compulsion beats with crisp HBO fade-to-black stillness")
                + sc("M", "person_or_agent", "npc_clara", 25, {"location": "halvorsen_manor_library", "emotional": "warm_unhurried_certainty -> luminous_earned_calm"}, "Clara clicks the library lamp dark, choosing quiet presence before Friday's twin storms")
                + "\n\n"
                "CLARA\n"
                "Still, I would not trade one inch of open snow or one quiet evening beside you for a locked iron gate. Leave Washington and Kent outside the frost until sunrise, Damian. Come upstairs.\n\n"
                "Amber coals settle softly across dark walnut shelves as the brass switch clicks quiet.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "After a crisp, unarmored night marking 150 consecutive zero-compulsion beats, Magistrate Boyd Fletcher convenes Virginia's final 14-day aquifer writ closeout at 10:15 AM Friday morning.",
            "prompt": "Step into Bramwell Courthouse Hearing Room One at 10:15 AM Friday morning beside unshielded Clara, Henrik, Vivienne, and Russell Dalton as Magistrate Fletcher rules on Shenandoah's state aquifer writ.",
        },
    }

    # =========================================================================
    # BEAT 215: The State Writ Falls (Friday, Jan 22, 2027 | 10:15 AM)
    # [CLEANLY RESOLVES & EXPIRES trg_mill_creek_aquifer_patent_injunction ON-SCREEN!]
    # =========================================================================
    move_215 = (
        "Eleven hours and fifty-five minutes across the fade-to-black to ten-fifteen crisp Friday "
        "morning inside packed Bramwell Courthouse Hearing Room One, I sit rock-still in the front "
        "oak gallery beside Henrik and Investigator Martin Galloway with open hands and zero "
        "compulsion across one hundred and fifty-one consecutive beats while Dr. Alistair Finch, "
        "Philippa Grant, and Beatrice Ashworth watch closely from the rear wooden bench. Listening "
        "calmly as honest hydrologist Raymond Cho certifies Friday's brine sabotage and Russell "
        "Dalton swears cleanly to Shenandoah's five-thousand-dollar fence bribe before Magistrate "
        "Boyd Fletcher, I track Diane Kellerman's oddly unruffled posture the exact second "
        "Fletcher brings his gavel down on Shenandoah's fourteen-day Virginia state writ."
    )
    beat_215 = {
        "turn_metadata": {
            "beat_id": 215,
            "scene_title": "The State Writ Falls",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2027-01-22T10:15:00Z",
            "in_world_day_label": "Friday, Jan 22, 2027 | 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 55 minutes",
            "calendar_check": "Advances monotonically +11h55m from 2027-01-21T22:20:00Z (Beat 214) to 2027-01-22T10:15:00Z; grounded inside Bramwell Courthouse Hearing Room One.",
            "why_cut_here": "Cleanly resolves and EXPIRES Season 4 Act I sub-trigger `trg_mill_creek_aquifer_patent_injunction` on-screen with prejudice via Magistrate Fletcher's gavel, then flips victory immediately into a sharp Act II escalation ('yes, but worse') as Kellerman drops Simon Pritchard's 5:45 PM tea with Beatrice Ashworth.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Vivienne, Russell Dalton, and Galloway want Magistrate Fletcher to permanently kill Shenandoah's state aquifer writ and refer Piedmont to federal DOJ; Diane Kellerman lets Virginia go smoothly while pivoting straight to Simon Pritchard's Friday tea with Beatrice Ashworth.",
                    "what_if_they_fail": "Even winning Virginia state court cleanly fails to protect Alderbrook if Pritchard buys Kent's 1864 standing before Monday.",
                    "why_now": "Today is the statutory 14-day closeout of Shenandoah's Jan 9 Virginia writ, seven hours before Pritchard meets Beatrice at the Blue Ridge Inn.",
                },
                "value_charge_flip": "courtroom_leverage: state_triumph -> transatlantic_ambush",
                "active_opposition_and_clock": "Virginia writ EXPIRED; 10-day federal Alderbrook bio-security clock (9d remaining) + 5:45 PM Blue Ridge Inn tea ambush.",
                "someone_behaves_badly": "Diane Kellerman smiles silkily right past Magistrate Fletcher's felony DOJ referral to announce Simon Pritchard's 5:45 PM tea with Dr. Beatrice Ashworth in front of Vivienne.",
            },
            "core_problem": "Winning clean Virginia law with uncoerced neighbors (Dalton, Cho) defeats state encroachment completely, yet London arbitrage capital simply steps around state lines toward Kew's eighth heir.",
            "pressure_and_dilemma": "Stopping Beatrice Ashworth from taking tea with Simon Pritchard would look defensive and insulting to her fierce Kent autonomy, yet letting Pritchard wave £1.2M at her storm-damaged glasshouse risks losing England before Saturday's assay.",
            "active_triggers_and_rules_audit": _audit_triggers(
                EIGHT_WITH_FEDERAL,
                {
                    "trg_mill_creek_aquifer_patent_injunction": (
                        "expired_explicitly",
                        "Magistrate Boyd Fletcher permanently vacates and dismisses Shenandoah's 14-day Virginia Mill Creek Aquifer Sampling Writ with prejudice over criminal brine sabotage and Dalton's confirmed Clause 11 rescission.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_diane_kellerman": {
                    "knows": [
                        "Magistrate Fletcher just permanently vacated Shenandoah's Virginia state writ and referred Piedmont's brine drums and Dalton's bribery affidavit to the U.S. Attorney",
                        "Beatrice Ashworth accepted Simon Pritchard's 5:45 PM tea invitation inside the Blue Ridge Inn's public oak parlor",
                    ],
                    "falsely_believes": [
                        "That Beatrice Ashworth's £420,000 Kent glasshouse roof deficit makes her vulnerable to Pritchard's £1.2M heritage licensing offer"
                    ],
                    "hides": [
                        "Quiet relief that Fletcher cannot touch Monday's Alexandria federal bio-security docket"
                    ],
                    "must_not_know": [
                        "Supernatural biology or Damian's zero-compulsion covenant"
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "She just watched honest Virginia hydrologist Raymond Cho and uncoerced orchardist Russell Dalton prove Piedmont Bio-Ventures dumped potassium-chloride brine into Mill Creek and tried to buy Dalton's porch light for $5,000",
                        "She is meeting Simon Pritchard in the Inn's public alcove at five-forty-five strictly to take his measure in daylight",
                    ],
                    "falsely_believes": [
                        "That Bramwell's allies expect her to rubber-stamp Vivienne's breeding claims simply because Piedmont is crooked"
                    ],
                    "hides": [
                        "Deep quiet approval watching Magistrate Fletcher and Russell Dalton uphold Virginia law without a single theatrical shortcut"
                    ],
                    "must_not_know": [
                        "That Pritchard specifically researched her UK Charity Commission £420,000 roof shortfall"
                    ],
                },
                "npc_russell_dalton": {
                    "knows": [
                        "Magistrate Fletcher formally ratified his rescission of Shenandoah's buried 99-year Clause 11 mineral option with prejudice",
                        "His creek bottom and family orchard are completely free of Roanoke's hooks",
                    ],
                    "falsely_believes": [
                        "That his courtroom role is wholly finished and he can go home to Martha-Anne and consider Mayor Odom's creek-buffer stewardship on his own timetable"
                    ],
                    "hides": [
                        "Quiet working-class pride winning his own land back cleanly without taking a single dime of hilltop charity"
                    ],
                    "must_not_know": [
                        "Supernatural lore or Beatrice Ashworth's 1864 Kew reversion clause"
                    ],
                },
            },
            "cause_and_effect": "Beat 214 (Clara and Damian anchored 150 straight zero-compulsion beats ahead of Friday's hearing) -> Because Cho's hydrology, Dalton's sworn $5,000 bribe testimony, and Galloway's freight trace compel Magistrate Fletcher to permanently vacate and EXPIRE `trg_mill_creek_aquifer_patent_injunction` -> Virginia state law clears Mill Creek cleanly, while Kellerman's parting announcement sends Damian, Clara, and Vivienne straight toward the Blue Ridge Inn's 5:45 PM parlor tea.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_kellerman",
                    "obvious_cliche_reaction": "Storm out of the courtroom cursing Magistrate Fletcher after losing the writ.",
                    "original_chosen_reaction": "Accept state dismissal with silky appellate courtesy and smoothly drop Simon Pritchard's 5:45 PM tea with Beatrice Ashworth right past Vivienne's elbow.",
                    "new_light_reframe": "Proves losing Virginia state court was already priced into Piedmont's federal-plus-Kent strategy.",
                    "voice_fingerprint_check": "Unruffled Washington federal-bar poise.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Stand up in court and cancel her tea with Simon Pritchard dramatically.",
                    "original_chosen_reaction": "Stay seated beside Alistair Finch, incline her head once at Kellerman's smugness, and tell Clara quietly afterward she still plans to sit across from Pritchard in a public room to hear what he dares offer.",
                    "new_light_reframe": "Shows Beatrice's formidable independence: nobody tells a Linnean Society director who she may interview in public.",
                    "voice_fingerprint_check": "Dry, commanding Kent intellectual poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred fifty-one straight zero-compulsion beats intact; instantly clocks why Kellerman barely blinked at losing Virginia.",
                    "whole_life_pressure": "Watching Simon Pritchard step directly into Bramwell Crossing to test Beatrice Ashworth's resolve.",
                    "sensory_perceptions": {
                        "sight": "Magistrate Fletcher's brass gavel striking cleanly while Clerk Hollis stamps dismissal with prejudice.",
                        "hearing": "Kellerman's silky mention of five-forty-five tea at the Blue Ridge Inn.",
                        "touch_and_kinesthetics": "Hands resting relaxed on the dark oak rail beside Henrik.",
                        "smell": "Polished courtroom oak and melting snow off wool coats.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Grant Whitaker pouring oloroso sherry for Delacroix and Fenwick inside that exact Blue Ridge Inn parlor two months ago."],
                    "emotions": {
                        "surface_emotion": "Cool, amused sharpness",
                        "hidden_underlying_emotion": "Wry recognition that every rich London or Richmond financier eventually rents the Blue Ridge Inn parlor",
                    },
                    "needs": ["Watch Pritchard's tea pitch in plain daylight without offending Beatrice Ashworth's independence"],
                    "intentions": "Congratulate Russell Dalton quietly and prepare for five-forty-five at the Blue Ridge Inn.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_raymond_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet empirical satisfaction watching honest chemical sampling hold up under oath.",
                    "whole_life_pressure": "Heading back to Richmond by one o'clock to file his certified Goochland and Mill Creek reports.",
                    "sensory_perceptions": {
                        "sight": "Magistrate Fletcher stamping the brine-sabotage referral crimson onto his bench ledger.",
                        "hearing": "Russell Dalton exhaling steadily beside the gallery rail.",
                        "touch_and_kinesthetics": "Brass clipboard warm beneath his sleeve.",
                        "smell": "Old oak and wool.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Standing beside Vivienne's four fresh stone courses two mornings ago."],
                    "emotions": {
                        "surface_emotion": "Measured civil-service calm",
                        "hidden_underlying_emotion": "Real satisfaction seeing corporate creek poisoning answered cleanly by Virginia law",
                    },
                    "needs": ["Get his signed hearing transcript uploaded for Monday's federal record"],
                    "intentions": "Confirm his empirical findings clearly under oath and hand Clara a duplicate transcript copy.",
                    "internal_monologue": "Three sterile jars, matched potassium-chloride defoliant tracer, and zero political spin. Virginia's record is spotless; let federal examiners read it Monday.",
                },
                {
                    "character_id": "npc_russell_dalton",
                    "entity_type": "human",
                    "unconscious_effects": "Unshaken Blue Ridge dignity standing upright without owing anyone on the hill.",
                    "whole_life_pressure": "Getting home to fix Martha-Anne warm soup before afternoon frost settles.",
                    "sensory_perceptions": {
                        "sight": "Clerk Walter Hollis handing him his stamped Clause 11 rescission order.",
                        "hearing": "Mayor Odom clapping once softly from row two.",
                        "touch_and_kinesthetics": "Thick paper certificate folding crisp inside his canvas coat.",
                        "smell": "Courtroom wax and damp pine.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Throwing Aldridge's field hand off his frosty lane Thursday dusk."],
                    "emotions": {
                        "surface_emotion": "Weathered, steady grit",
                        "hidden_underlying_emotion": "Deep relief knowing ninety-nine years of family creek water belong back to his orchard",
                    },
                    "needs": ["Walk out free and clear and sign Mayor Odom's creek-buffer stewardship strictly on his own schedule next week"],
                    "intentions": "Swear cleanly to the $5,000 bribe attempt and accept Fletcher's rescission order.",
                    "internal_monologue": "Ninety-nine-year mineral clause dead and buried in broad daylight, and not a penny of charity taken off anybody. Martha-Anne is going to smile over supper tonight.",
                },
                {
                    "character_id": "npc_diane_kellerman",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded federal-bar composure wholly focused on Alexandria and Simon Pritchard's tea.",
                    "whole_life_pressure": "Briefing Simon Pritchard on Beatrice Ashworth's demeanor before five-forty-five.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Ashworth listening ice-still from the rear pew beside Dr. Alistair Finch.",
                        "hearing": "Fletcher's gavel vacating her Virginia state writ permanently.",
                        "touch_and_kinesthetics": "Smooth leather briefcase clicking neatly shut.",
                        "smell": "Cold wool and cedar polish.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Filing federal Order 27-BS-14 in Washington specifically so Virginia state court could not end the fight."],
                    "emotions": {
                        "surface_emotion": "Silky, unruffled poise",
                        "hidden_underlying_emotion": "Sharp pleasure dropping Simon Pritchard's tea invitation right across Vivienne's victory lap",
                    },
                    "needs": ["Exit state court smoothly and escort Pritchard into the Blue Ridge Inn"],
                    "intentions": "Accept state dismissal without drama and needle Vivienne with news of Pritchard's 5:45 PM tea.",
                    "internal_monologue": "Celebrate Virginia all afternoon, Dr. Hargrave. Monday morning belongs to Examiner Patricia Lindholm, and five-forty-five belongs to Simon Pritchard and Beatrice Ashworth.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded sharpness tracking both state victory and Kellerman's new flank instantly.",
                    "whole_life_pressure": "Watching Beatrice Ashworth's face closely as Kellerman drops Simon Pritchard's name.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Ashworth inclining her silver-streaked head calmly in the back pew without flinching.",
                        "hearing": "Magistrate Fletcher vacating Shenandoah's state aquifer writ with prejudice.",
                        "touch_and_kinesthetics": "Warm linen folder pressed light against her blazer.",
                        "smell": "Courtroom oak and winter wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in the Blue Ridge Inn dining alcove two months ago laying Horace Whitaker's microfiche beside Margaret Fenwick's gloves."],
                    "emotions": {
                        "surface_emotion": "Crisp, alert steadiness",
                        "hidden_underlying_emotion": "Quiet determination to meet Simon Pritchard in broad daylight at five-forty-five",
                    },
                    "needs": ["Keep Beatrice respected as an independent adult while putting Piedmont's brine-drum invoice straight into the Inn parlor"],
                    "intentions": "Thank Russell Dalton and Raymond Cho warmly, then speak calmly with Beatrice before five-forty-five.",
                    "internal_monologue": "State writ dead with prejudice, Russell Dalton free and clear, and Diane Kellerman did not even blink because Simon Pritchard is pouring tea for Beatrice Ashworth at five-forty-five. Well, we know the Blue Ridge Inn parlor better than London does.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Fiercely unbought investigative focus tracking Delaware distressed-debt assignments.",
                    "whole_life_pressure": "Cross-checking Thames & Solent's secondary bond filings against Season 2's defaulted Dominion Clearinghouse receivership.",
                    "sensory_perceptions": {
                        "sight": "Delaware UCC-3 assignment printouts linking Thames & Solent straight to Dominion's old Mill Creek bond tranches.",
                        "hearing": "Press rollers humming downstairs while her Roanoke stringer texts court gavel updates.",
                        "touch_and_kinesthetics": "Blue grease pencil spinning briskly between ink-stained fingers.",
                        "smell": "Hot newsprint and diner coffee.",
                        "taste": "Stale black coffee.",
                    },
                    "triggered_memories": ["Watching Grant Whitaker get led out in steel cuffs in December."],
                    "emotions": {
                        "surface_emotion": "Fierce journalistic electricity",
                        "hidden_underlying_emotion": "Exhilaration discovering Simon Pritchard double-dipped both Dominion and Bayshore losses",
                    },
                    "needs": ["Get certified Delaware UCC-3 copies cleared by her five-paper legal desk before Sunday afternoon"],
                    "intentions": "Verify every digit of Pritchard's double-dipped revenge ledger ahead of Monday's front page.",
                    "internal_monologue": "Thames and Solent did not just lose six point four million pounds in Bayshore Nassau; Simon Pritchard quietly bought Dominion Clearinghouse's defaulted Mill Creek reinsurance tranches too. Wait until five states read that Monday at six AM.",
                    "offscreen_activity": "At the Chronicle newsroom, Isabel Morales uncovers Delaware UCC-3 filings proving Simon Pritchard's Thames & Solent also bought defaulted Dominion Clearinghouse Mill Creek reinsurance claims.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - MORNING\n\n"
                "Sunlight cuts across gleaming oak benches. RAYMOND CHO steps down beside RUSSELL DALTON's stamped rescission sheet as MAGISTRATE BOYD FLETCHER lifts his gavel opposite DIANE KELLERMAN, VIVIENNE HARGRAVE, unshielded CLARA, INVESTIGATOR GALLOWAY, HENRIK, and Damian, while DR. ALISTAIR FINCH and BEATRICE ASHWORTH watch from the rear pew.\n\n"
                "MAGISTRATE FLETCHER\n"
                "Empirical state hydrology confirms concentrated potassium-chloride brine and synthetic defoliant dumped upstream of Mill Creek's verge, Investigator Galloway traced those broken drums straight to a Washington freight escrow under Thames and Solent Maritime Credit, and Mr. Russell Dalton swore cleanly to a five-thousand-dollar cash offer to darken his porch light Thursday night. Shenandoah Bio-Botanicals' fourteen-day Mill Creek Aquifer Sampling Writ is VACATED and DISMISSED with prejudice! Clause Eleven stands permanently rescinded, Vault Two stays double-bolted, and every brine exhibit is referred forthwith to the United States Attorney! "
                + sc("N", "rule_or_effect", "trg_mill_creek_aquifer_patent_injunction", 100, {"activation_status": "expired", "intensity_level": "vacated_and_dismissed_with_prejudice_criminal_doj_referral"}, "Magistrate Boyd Fletcher permanently vacates and expires Shenandoah's 14-day Virginia state aquifer writ with prejudice over brine sabotage and Dalton's Clause 11 rescission", trigger_id="trg_mill_creek_aquifer_patent_injunction")
                + "\n\n"
                "Clerk Walter Hollis hands Russell Dalton his stamped order. RUSSELL DALTON folds it neatly into his canvas coat.\n\n"
                "RUSSELL DALTON\n"
                "Obliged, Judge Fletcher, and thank you, Mr. Cho. Ninety-nine years of my creek water stays home where it belongs. Mayor Odom, I will read your municipal buffer contract clean over coffee next week on my own time.\n\n"
                "DIANE KELLERMAN clicks her leather briefcase latches shut without a flicker of heat, offering Vivienne a silky federal smile.\n\n"
                "DIANE KELLERMAN\n"
                "Congratulations on Virginia state court, Dr. Hargrave. Naturally, state dismissals carry zero jurisdiction over Monday's Alexandria federal bio-security docket. Oh, and do tell Dr. Beatrice Ashworth in your rear pew that Managing Partner Simon Pritchard looks forward to their five-forty-five tea inside the Blue Ridge Inn parlor to discuss a transatlantic Crown-sanctioned botanical conservation grant. Good morning.\n\n"
                "Kellerman glides out through the oak doors. VIVIENNE HARGRAVE pivots sharply toward the rear pew where BEATRICE ASHWORTH rises calm and wholly unbothered beside Dr. Finch.\n\n"
                "VIVIENNE HARGRAVE\n"
                "You accepted tea with the London arbitrageur whose freight account dumped industrial brine into a treaty creek?\n\n"
                "BEATRICE ASHWORTH\n"
                "Strictly inside a public parlor, Dr. Hargrave, where I intend to hear exactly what Mr. Pritchard dares put on linen. Neither Washington nor Virginia decides whom I interview in daylight.\n\n"
                "CLARA\n"
                "Fair enough, Dr. Ashworth. Just do not be surprised if we order hot water two tables over at five-forty-five; we know the Blue Ridge Inn parlor remarkably well."
            )
        },
        "player_handoff": {
            "active_dilemma": "Magistrate Fletcher permanently killed Virginia's state aquifer writ, yet London arbitrageur Simon Pritchard has already invited Beatrice Ashworth to 5:45 PM tea inside the Blue Ridge Inn's oak parlor.",
            "prompt": "Step into the Blue Ridge Inn's public oak parlor at 5:45 PM Friday dusk beside unshielded Clara and Vivienne, hold zero compulsion on unshielded Simon Pritchard, and see how Beatrice Ashworth answers a £1.2 million Kent glasshouse offer.",
        },
    }

    # =========================================================================
    # BEAT 216: Tea With an Arbitrageur (Friday, Jan 22, 2027 | 5:45 PM)
    # =========================================================================
    move_216 = (
        "Seven hours and thirty minutes later at five-forty-five cold Friday dusk inside the "
        "lamplit public oak alcove of Bramwell's Blue Ridge Inn where Grant Whitaker once poured "
        "sherry two months ago, I step calmly past the tall potted ferns beside unshielded Clara "
        "and Vivienne Hargrave with both hands empty and zero compulsion across one hundred and "
        "fifty-two consecutive beats. Catching zero trace of bitter vervain anywhere on suave "
        "fifty-seven-year-old London arbitrageur Simon Pritchard as he slides an embossed one-point-"
        "two-million-pound Kent glasshouse restoration memorandum across white linen toward "
        "Beatrice Ashworth, I drop my gaze cleanly past Pritchard's eyes and ask him mildly "
        "whether City-of-London maritime credit houses usually pair heritage grants with "
        "potassium-chloride creek brine."
    )
    beat_216 = {
        "turn_metadata": {
            "beat_id": 216,
            "scene_title": "Tea With an Arbitrageur",
            "location_id": "loc_blue_ridge_inn_parlor",
            "in_world_timestamp": "2027-01-22T17:45:00Z",
            "in_world_day_label": "Friday, Jan 22, 2027 | 5:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 30 minutes",
            "calendar_check": "Advances monotonically +7h30m from 2027-01-22T10:15:00Z (Beat 215) to 2027-01-22T17:45:00Z; grounded inside the Blue Ridge Inn's public oak parlor.",
            "why_cut_here": "Brings burned London arbitrageur Simon Pritchard (57, unshielded) face-to-face with Beatrice Ashworth, Damian, Clara, and Vivienne: tests Damian's 152-beat zero-compulsion restraint against an unshielded antagonist offering £1.2M for Beatrice's real Kent roof shortfall, and deepens Beatrice's grounded moral complexity.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simon Pritchard wants Beatrice Ashworth to endorse Piedmont's federal bio-security licensing as Crown botanical custodian in exchange for £1.2M saving her 1840s Kent glasshouse; Beatrice wants to test both Pritchard's integrity and American competence without selling her herbarium's honor.",
                    "what_if_they_fail": "If Beatrice takes Pritchard's grant, Kew's 1864 Codicil aligns with Washington federal preemption Monday.",
                    "why_now": "Beatrice's UK National Heritage roof grant gap is acute, and Monday's Alexandria hearing is sixty-four hours away.",
                },
                "value_charge_flip": "english_allegiance: suspected_temptation -> proud_unbought_probation",
                "active_opposition_and_clock": "10-day federal Alderbrook preemption clock (8d 23h remaining) + Feb 2 Crown Bench + Pritchard's active £1.2M Kent glasshouse cheque.",
                "someone_behaves_badly": "Simon Pritchard coolly mocks Bayshore's Nassau downfall as 'sloppy Caribbean bookkeeping' and needles Beatrice publicly about her leaking 1840s Kent conservatory roof.",
            },
            "core_problem": "Pritchard's offer targets a real, urgent mundane need (Beatrice's £420,000 Victorian glasshouse roof deficit in Kent), proving coercion does not require vampire eyes when money meets real pressure.",
            "pressure_and_dilemma": "Beatrice refuses to take brine-tainted money, yet she equally refuses to pretend Bramwell's alliance has already proven it can stop Washington federal preemption without Kent's oversight.",
            "active_triggers_and_rules_audit": _audit_triggers(SEVEN_AFTER_STATE_WRIT),
            "who_knows_what": {
                "npc_simon_pritchard": {
                    "knows": [
                        "Ashworth Herbarium in Kent faces a £420,000 matching shortfall to save its 1840s Victorian glasshouse roof before April",
                        "Bayshore Maritime's Nassau receivership cost his firm £6.4M, and Monday's Alexandria docket gives him a clean federal vehicle to recoup via alkaloid patents",
                    ],
                    "falsely_believes": [
                        "That Beatrice Ashworth is simply haggling for cleaner optics and will circle back once Examiner Patricia Lindholm freezes Alderbrook Monday"
                    ],
                    "hides": [
                        "His secret Delaware acquisition of Dominion Clearinghouse's defaulted Mill Creek reinsurance tranches (which Isabel is actively auditing)"
                    ],
                    "must_not_know": [
                        "That Isabel Morales already pulled Delaware UCC-3 filings tying Thames & Solent to Dominion's old Mill Creek bonds",
                        "Vampire biology or Damian's zero-compulsion covenant",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Simon Pritchard researched her Kent charity roof filings and offered £1.2M to buy her Kew signature",
                        "She witnessed Raymond Cho's brine-sabotage evidence and Russell Dalton's $5,000 bribe oath this morning in court",
                    ],
                    "falsely_believes": [
                        "That Monday's federal hearing may still trap Vivienne's cold-frames unless England asserts formal 1864 Kew reversion standing"
                    ],
                    "hides": [
                        "Real sting at hearing a London financier cite her leaking Kent roof beam across a Virginia hotel table"
                    ],
                    "must_not_know": [
                        "That Julian Brooks's spectrometer tomorrow morning will prove both Kent 1864 parentage AND Vivienne's fifteen-year novel frost genetics"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Beatrice Ashworth has a real £420,000 Victorian glasshouse roof crisis back in Kent and still pushed Simon Pritchard's £1.2M folder straight back across the linen",
                        "Beatrice still insists on testing Alderbrook's heated cold-frames at 9:30 AM tomorrow morning",
                    ],
                    "falsely_believes": [
                        "That Beatrice is still leaning toward invoking Kew reversion strictly to replace American stewardship"
                    ],
                    "hides": [
                        "Sudden, grudging respect for a fellow botanist who refused £1.2M for her leaking glass roof on pure principle"
                    ],
                    "must_not_know": [
                        "Isabel's Delaware UCC-3 discovery tying Pritchard to Dominion Clearinghouse"
                    ],
                },
            },
            "cause_and_effect": "Beat 215 (Fletcher vacated Virginia's state writ while Kellerman revealed Pritchard's tea with Beatrice) -> Because Pritchard tries to buy Beatrice's Kew signature with £1.2M for her Kent roof and Damian holds unbroken restraint -> Beatrice rejects Pritchard's brine-tainted money on principle yet holds Vivienne strictly to tomorrow morning's Alderbrook scientific test.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simon_pritchard",
                    "obvious_cliche_reaction": "Lose his temper and threaten to burn down Bramwell Crossing.",
                    "original_chosen_reaction": "Stay dry, amused, and dangerously pragmatic ('Keep my card, Dr. Ashworth; when Examiner Lindholm seals Goochland's cold-frames Monday afternoon, Kent's rain will still be leaking through your rafters').",
                    "new_light_reframe": "Establishes Pritchard as a grounded, ruthless City-of-London realist rather than a Bond cartoon.",
                    "voice_fingerprint_check": "Dry, clipped City-of-London merchant-banker sophistication.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Hug Vivienne warmly and swear eternal loyalty to Bramwell Crossing.",
                    "original_chosen_reaction": "Slide Pritchard's £1.2M grant cleanly back over his saucer with icy disdain for brine poisoners, then turn flatly to Vivienne and remind her nine-thirty tomorrow morning is still an audit, not a victory party.",
                    "new_light_reframe": "Keeps Beatrice sharply independent, adult, and dramatically unresolved entering Saturday's cold-frame assay.",
                    "voice_fingerprint_check": "Crisp, unsentimental Kent scientist cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred fifty-two consecutive zero-compulsion beats intact; unshielded Pritchard sits six feet away and Damian does not even flicker toward eye contact.",
                    "whole_life_pressure": "Recognizing the exact pattern of financial coercion repeating from Caldwell and Whitaker to Pritchard.",
                    "sensory_perceptions": {
                        "sight": "Embossed £1.2M Thames & Solent grant folder sliding cleanly back across white linen.",
                        "hearing": "Pritchard's dry City-of-London drawl naming Beatrice's leaking Kent conservatory.",
                        "touch_and_kinesthetics": "Hands resting calm in dark wool pockets beside Clara.",
                        "smell": "Earl Grey tea, damp wool, and cedar hearth smoke.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": ["Standing in this exact parlor two months ago watching Grant Whitaker try to buy off Clara and Vivienne with twelve million in Geneva."],
                    "emotions": {
                        "surface_emotion": "Dry, razor-level composure",
                        "hidden_underlying_emotion": "Genuine admiration watching Beatrice reject £1.2M for her leaking roof without blinking",
                    },
                    "needs": ["Keep Pritchard off-balance in daylight and earn Beatrice's respect cleanly tomorrow morning"],
                    "intentions": "Deliver one dry factual needle about Pritchard's freight escrow and let Beatrice own the table.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simon_pritchard",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded City-of-London financial cynicism convinced every institution eventually breaks under capital shortage.",
                    "whole_life_pressure": "Investors in London demanding quarterly recovery after Bayshore Maritime's £6.4M Nassau write-down.",
                    "sensory_perceptions": {
                        "sight": "Damian Halvorsen keeping calm, unblinking distance while Vivienne's eyes blaze across the ferns.",
                        "hearing": "Beatrice sliding his £1.2M memorandum squarely back against his teacup.",
                        "touch_and_kinesthetics": "Warm bone-china saucer cool beneath manicured knuckles.",
                        "smell": "Bergamot tea and expensive wool.",
                        "taste": "Earl Grey.",
                    },
                    "triggered_memories": ["Hugh Albury's bail revocation flashing across Bloomberg terminals in London."],
                    "emotions": {
                        "surface_emotion": "Urbane, amused detachment",
                        "hidden_underlying_emotion": "Cool certainty that Monday's federal quarantine will force Beatrice back to his table",
                    },
                    "needs": ["Keep the door open for Beatrice once Lindholm seals Alderbrook Monday afternoon"],
                    "intentions": "Brush off Damian's brine remark cleanly, leave his card beside Beatrice's saucer, and depart for Alexandria.",
                    "internal_monologue": "Dignified refusal today, leaking eighteen-forties iron ridge beam back in Kent by Tuesday. Let Patricia Lindholm lock Dr. Hargrave's glasshouse Monday, and Dr. Ashworth will remember where clean capital sits.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain-protected integrity offended equally by Pritchard's cynicism and anyone expecting cheap gratitude.",
                    "whole_life_pressure": "£420,000 roof shortfall still looming back in Kent with zero easy grant left.",
                    "sensory_perceptions": {
                        "sight": "Vivienne Hargrave going subtly still at hearing Kent's Victorian roof needs £420,000.",
                        "hearing": "Damian calmly citing Pritchard's Roanoke brine invoice without theatrics.",
                        "touch_and_kinesthetics": "Silver vervain tin resting cold inside her tweed pocket.",
                        "smell": "Earl Grey and winter rain.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Watching Vivienne stand behind four self-funded stone courses instead of taking Halvorsen charity."],
                    "emotions": {
                        "surface_emotion": "Icy, unsentimental dignity",
                        "hidden_underlying_emotion": "Unexpected flicker of kinship noticing Vivienne understands exactly what fighting for an old glasshouse costs",
                    },
                    "needs": ["Keep her Kent herbarium unbought by brine poisoners AND test Alderbrook's cold-frames rigorously tomorrow"],
                    "intentions": "Reject Pritchard's £1.2M grant flatly while holding Vivienne cleanly to tomorrow's 9:30 AM assay.",
                    "internal_monologue": "Four hundred twenty thousand pounds short on my roof, and this City vulture thinks brine-stained cheques buy Kew's eighteen sixty-four signature. Still, refusing Simon Pritchard does not mean Virginia passed my audit yet.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Tidewater grit recognizing a mirror of her own five-year glasshouse fight in Beatrice Ashworth.",
                    "whole_life_pressure": "Keeping her heated cold-frames steady through tonight's freeze ahead of tomorrow's 9:30 AM assay.",
                    "sensory_perceptions": {
                        "sight": "Beatrice pushing £1.2M straight back across white linen without hesitation.",
                        "hearing": "Pritchard's smooth threat about Monday's Alexandria bench.",
                        "touch_and_kinesthetics": "Warm leather strap of her notebook firm across her shoulder.",
                        "smell": "Tea steam and wool.",
                        "taste": "Dry calm.",
                    },
                    "triggered_memories": ["Standing in her burnt east wing refusing Grant Whitaker's Geneva money and Henrik's carpenters alike."],
                    "emotions": {
                        "surface_emotion": "Composed Tidewater steel",
                        "hidden_underlying_emotion": "Deepening grudging respect for Beatrice Ashworth's unbought backbone",
                    },
                    "needs": ["Show Beatrice honest, verifiable science inside Alderbrook's glass tomorrow morning"],
                    "intentions": "Meet Beatrice cleanly at nine-thirty tomorrow with Julian Brooks and her fifteen-year notebooks open.",
                    "internal_monologue": "She is four hundred twenty thousand pounds short on an eighteen-forties Kent conservatory roof, and she slid one point two million straight back into Simon Pritchard's lap. Fine. Tomorrow morning at nine-thirty, two real botanists look down the same lens.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded warmth watching Beatrice prove she cannot be bought and Damian stay completely unforced across six feet from Pritchard.",
                    "whole_life_pressure": "Preparing both Saturday's Goochland comparison and Sunday's five-paper briefing with Isabel.",
                    "sensory_perceptions": {
                        "sight": "Pritchard's crisp calling card left untouched beside Beatrice's saucer.",
                        "hearing": "Vivienne answering Beatrice with newfound, razor-equal respect.",
                        "touch_and_kinesthetics": "Gloved hand steady beside Damian's wool sleeve.",
                        "smell": "Bergamot tea and wet snow.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Every rich adversary who mistook Bramwell's restraint for weakness."],
                    "emotions": {
                        "surface_emotion": "Alert archival calm",
                        "hidden_underlying_emotion": "Quiet hope that Vivienne and Beatrice just found common ground through shared craft",
                    },
                    "needs": ["Get through Saturday's cold-frame assay cleanly and see what Isabel pulled from Delaware"],
                    "intentions": "Confirm tomorrow's 9:30 AM Goochland arrival and let Pritchard leave the room empty-handed.",
                    "internal_monologue": "Simon Pritchard tried Grant Whitaker's exact playbook at the exact same inn table, and Beatrice Ashworth slid his cheque straight back without blinking. Tomorrow morning at Alderbrook decides whether Kent and Virginia stand together or split.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Exacting conservation-chemist focus preparing high-resolution DNA-alkaloid and spectral markers.",
                    "whole_life_pressure": "Packing verified reagents for tomorrow morning's Goochland side-by-side comparison between 1864 Kew Sheet K-1864-VIII and Alderbrook's live stock.",
                    "sensory_perceptions": {
                        "sight": "Portable chromatograph cartridges lined neat inside aluminum foam.",
                        "hearing": "Quiet snow ticking against his inn room window.",
                        "touch_and_kinesthetics": "Cool aluminum latches snapping shut cleanly.",
                        "smell": "Ethanol wipe and clean steel.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Running blind XRF at three-fifteen AM on Thanksgiving to prove honest chemistry beats bribery."],
                    "emotions": {
                        "surface_emotion": "Scholarly focus",
                        "hidden_underlying_emotion": "Genuine excitement to compare an authentic 1864 Kew pressing directly against Vivienne's fifteen-year cold-frame cultivar",
                    },
                    "needs": ["Ensure zero cross-contamination between Beatrice's 1864 pressing and Alderbrook's live sap tomorrow"],
                    "intentions": "Arrive at Alderbrook Hall at nine sharp tomorrow to set up dual-witness benches before Beatrice and Vivienne arrive.",
                    "internal_monologue": "If tomorrow's assay shows both eighteen sixty-four Kent parentage AND fifteen years of novel Appalachian frost markers, neither botanist wins by erasing the other. Both of them become essential.",
                    "offscreen_activity": "Chief Conservation Chemist Julian Brooks packs dual-witness chromatography cartridges for tomorrow morning's 9:30 AM side-by-side assay at Alderbrook Hall.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. BLUE RIDGE INN PRIVATE PARLOR - DUSK\n\n"
                "White linen catches amber lamplight beside tall parlor ferns. SIMON PRITCHARD, fifty-seven, tailored in dark Savile Row wool, slides a cream Thames and Solent grant folder toward BEATRICE ASHWORTH as Damian, unshielded CLARA, and VIVIENNE HARGRAVE step calmly into the public alcove.\n\n"
                "SIMON PRITCHARD\n"
                "Do not let colonial theatrics sour good tea, Dr. Ashworth. Bayshore's Nassau board ran sloppy Caribbean bookkeeping, which cost my London partners six point four million pounds. Your eighteen-forties Kent conservatory roof faces a four-hundred-twenty-thousand-pound UK Heritage matching shortfall before April. Endorse Piedmont's federal bio-security licensing as lawful Crown botanical custodian Monday, and Thames and Solent wires one point two million pounds straight into your Kent roof trust before Tuesday noon.\n\n"
                "Pritchard glances up smoothly at Damian's quiet creek-brine question without a flicker of heat.\n\n"
                "SIMON PRITCHARD\n"
                "Ah, Mr. Halvorsen. An overzealous Virginia freight contractor dumped road salt near a ditch; my London solicitors already terminated that vendor. Surely a sophisticated observer distinguishes rogue local fieldwork from sensible transatlantic capital.\n\n"
                "BEATRICE ASHWORTH sets her teacup down with one crisp click and slides Pritchard's £1.2 million folder straight back against his knuckles.\n\n"
                "BEATRICE ASHWORTH\n"
                "I sat in Magistrate Fletcher's back pew this morning, Mr. Pritchard. Your vendor did not spill road salt; he dumped industrial potassium-chloride brine and synthetic defoliant off your own Washington escrow invoice after offering an orchardist five thousand dollars to darken his porch. My Kent glasshouse has weathered one hundred eighty winters without taking brine-stained money, and it will weather one more. Take your cheque off this cloth. "
                + sc("M", "person_or_agent", "npc_beatrice_ashworth", 50, {"emotional": "crisp_unsentimental_scholarly_command -> fierce_unbought_kent_integrity", "knowledge_gained": "pritchard_researched_her_420k_kent_roof_shortfall_and_tried_1_2m_buyout"}, "Beatrice Ashworth rejects Simon Pritchard's £1.2M Kent glasshouse grant flatly over Friday's criminal brine sabotage")
                + "\n\n"
                "SIMON PRITCHARD slips his card politely beside her saucer and rises unhurriedly.\n\n"
                "SIMON PRITCHARD\n"
                "Admirable Kent pride, Beatrice. Keep my number anyway. When Examiner Patricia Lindholm locks Dr. Hargrave's cold-frames under federal quarantine Monday afternoon, April rain will still be falling through your rafters. Good evening, all.\n\n"
                "Pritchard strolls out through the oak arch. VIVIENNE HARGRAVE watches him vanish, then meets Beatrice's gaze with sudden, flinty parity.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Four hundred twenty thousand pounds short on an eighteen-forties roof, and you handed back one point two million without blinking. Respect where earned, Dr. Ashworth.\n\n"
                "BEATRICE ASHWORTH\n"
                "Save the camaraderie for after chemistry, Dr. Hargrave. Rejecting a London vulture does not prove American stewardship works. Nine-thirty sharp at Alderbrook tomorrow morning; open your cold-frames."
            )
        },
        "player_handoff": {
            "active_dilemma": "Beatrice Ashworth rejected Simon Pritchard's £1.2 million Kent roof buyout on pure principle, yet she still holds Vivienne Hargrave strictly to tomorrow morning's 9:30 AM scientific comparison inside Alderbrook Hall's cold-frames.",
            "prompt": "Drive east to Alderbrook Hall at 9:30 AM Saturday morning beside unshielded Clara, Beatrice Ashworth, Dr. Alistair Finch, and Julian Brooks to run the side-by-side comparison between 1864 Kew Sheet K-1864-VIII and Vivienne's fifteen-year winter vervain.",
        },
    }

    return [
        (move_213, beat_213),
        (move_214, beat_214),
        (move_215, beat_215),
        (move_216, beat_216),
    ]


def _build_chunk_16_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 217-220 (Two Botanists in Winter Glass, The Eighth-House Reversion, The Paper Trail to Thames and Solent, Alexandria Federal Annex)."""

    # =========================================================================
    # BEAT 217: Two Botanists in Winter Glass (Saturday, Jan 23, 2027 | 9:30 AM)
    # =========================================================================
    move_217 = (
        "Fifteen hours and forty-five minutes later at nine-thirty bright Saturday morning "
        "beside Alderbrook Hall's four self-funded lime-and-stone masonry courses and steaming "
        "heated cold-frames, I stand quietly clear of the glasshouse walk beside unshielded "
        "Clara and Dr. Alistair Finch with empty hands and zero compulsion across one hundred "
        "and fifty-three consecutive beats. Watching Dr. Vivienne Hargrave unlock her fifteen-year "
        "Cambridge germination binders squarely beside Dr. Beatrice Ashworth's eighteen sixty-four "
        "Kew Herbarium Sheet K-eighteen-sixty-four-Eight, I keep silent as Chief Conservation "
        "Chemist Julian Brooks pulls twin alkaloid and stomatal assay printouts straight off his "
        "portable bench analyzer."
    )
    beat_217 = {
        "turn_metadata": {
            "beat_id": 217,
            "scene_title": "Two Botanists in Winter Glass",
            "location_id": "loc_alderbrook_hall_conservatory_ruins",
            "in_world_timestamp": "2027-01-23T09:30:00Z",
            "in_world_day_label": "Saturday, Jan 23, 2027 | 9:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 45 minutes",
            "calendar_check": "Advances monotonically +15h45m from 2027-01-22T17:45:00Z (Beat 216) to 2027-01-23T09:30:00Z; grounded at Alderbrook Hall's masonry ruins and cold-frames.",
            "why_cut_here": "Delivers an authentic scientific revelation that humbles BOTH fiercely proud botanists equally: Brooks's dual assay confirms Beatrice's 1864 Kent-Kew rootstock foundation AND Vivienne's fifteen years of novel Appalachian frost-tolerance breeding, forging grudging mutual parity.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne wants Julian Brooks's spectrometer to vindicate her fifteen-year breeding work; Beatrice wants empirical confirmation of Dr. Edmund Ashworth's 1864 Kent lineage; Alistair Finch wants clean scientific truth for February 2.",
                    "what_if_they_fail": "Unresolved rivalry between England and Virginia hands Washington patent litigators a fractured prior-art record Monday.",
                    "why_now": "Monday's Alexandria federal hearing is forty-nine hours away and Beatrice must decide her formal Phase Two petition this afternoon.",
                },
                "value_charge_flip": "scientific_rivalry: zero_sum_pride -> earned_dual_parentage",
                "active_opposition_and_clock": "10-day federal Alderbrook preemption clock (8d 7h remaining) + Feb 2 Crown Compliance Bench.",
                "someone_behaves_badly": "Beatrice tartly critiques Vivienne's 2016 frost-grafting notation before seeing the actual chromatograph spike, then has to swallow her pride on the spot.",
            },
            "core_problem": "Neither Kent's 1864 heritage nor Virginia's fifteen-year modern selection is complete alone, forcing two proud scientists to admit neither owns the whole truth.",
            "pressure_and_dilemma": "Admitting shared 1864 Kent parentage gives Beatrice real treaty standing over Alderbrook's lineage, yet denying it ignores verifiable chemistry right under Julian Brooks's lens.",
            "active_triggers_and_rules_audit": _audit_triggers(SEVEN_AFTER_STATE_WRIT),
            "who_knows_what": {
                "npc_julian_brooks": {
                    "knows": [
                        "Dual chromatography confirms Alderbrook's Verbena sanguinea hyemalis carries Dr. Edmund Ashworth's 1864 Kent-Kew basal alkaloid marker AND fifteen distinct modern frost-tolerance protein mutations bred by Vivienne Hargrave between 2012 and 2027"
                    ],
                    "falsely_believes": [
                        "That proving dual parentage will immediately persuade Beatrice Ashworth to drop her 1864 Kew reversion petition"
                    ],
                    "hides": [
                        "Quiet professional thrill holding one of the cleanest botanical provenance matches of his career"
                    ],
                    "must_not_know": [
                        "That Beatrice still intends to formally docket her Kew reversion claim at 3:10 PM today to force American houses into binding transatlantic accountability"
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Vivienne Hargrave genuinely doubled winter alkaloid stability below minus twelve Celsius across fifteen documented seasons of hand selection",
                        "Thomas Hargrave undeniably built Alderbrook's 1864 base stock from Dr. Edmund Ashworth's Kent rhizomes",
                    ],
                    "falsely_believes": [
                        "That the Rotating Seven-House Council will never voluntarily accept Kew co-custodianship unless she puts a formal reversion petition on Finch's February 2 docket"
                    ],
                    "hides": [
                        "Deep scholarly admiration for Vivienne's fifteen-year cold-frame notebooks and self-funded lime stonework"
                    ],
                    "must_not_know": [
                        "Isabel's Delaware UCC-3 discovery tying Simon Pritchard to Season 2's Dominion Clearinghouse debt"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Her grandfather's 1864 parent stock genuinely began with Dr. Edmund Ashworth's Kent-Kew rhizomes",
                        "Beatrice Ashworth just acknowledged Vivienne's fifteen-year frost-tolerance breakthroughs honestly out loud in front of Dr. Alistair Finch",
                    ],
                    "falsely_believes": [
                        "That Beatrice will now simply testify alongside her in Alexandria without pressing Clause Nine reversion"
                    ],
                    "hides": [
                        "Quiet relief that her fifteen years of frost nights stood up to a Linnean Society director's sharpest scrutiny"
                    ],
                    "must_not_know": [
                        "That Beatrice plans to docket her formal 1864 Kew Eighth-House Reversion Petition at 3:10 PM back in Bramwell"
                    ],
                },
            },
            "cause_and_effect": "Beat 216 (Beatrice rejected Pritchard's £1.2M roof buyout yet demanded an empirical Alderbrook cold-frame audit) -> Because Julian Brooks's assay proves both 1864 Kent-Kew rootstock parentage AND Vivienne's fifteen-year novel frost genetics -> Both botanists earn genuine scientific parity, while Beatrice realizes England holds ironclad treaty standing to docket her formal Phase Two Kew petition back in Bramwell at 3:10 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Refuse to accept Julian Brooks's assay results out of stubborn arrogance.",
                    "original_chosen_reaction": "Examine the cold-tolerance chromatograph peak twice, concede Vivienne's fifteen years of brilliant selection plainly without false flattery, and point straight at the matching 1864 Kent basal peak proving co-origin.",
                    "new_light_reframe": "Proves Beatrice is a genuine scientist who bows to hard data rather than ego.",
                    "voice_fingerprint_check": "Crisp, data-driven Linnean Society precision.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Bristle defensively when Brooks confirms Thomas Hargrave started from Kent rootstock.",
                    "original_chosen_reaction": "Accept the 1864 Kent rootstock line cleanly on the nose because honest science never hides a parent strain, earning Beatrice's sharpest respect.",
                    "new_light_reframe": "Deepens Vivienne's integrity: craft matters more than vanity.",
                    "voice_fingerprint_check": "Unsentimental Cambridge-Tidewater clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred fifty-three consecutive zero-compulsion beats intact; deeply appreciates watching real craft command a room better than leverage ever could.",
                    "whole_life_pressure": "Watching how Finch and Beatrice weigh Monday's Alexandria threat against February 2's Crown Bench.",
                    "sensory_perceptions": {
                        "sight": "Twin chromatograph spikes overlapping cleanly on Julian Brooks's thermal printout under winter sun.",
                        "hearing": "Beatrice and Vivienne trading rapid, razor-sharp botanical terms over steaming cold-frame glass.",
                        "touch_and_kinesthetics": "Crisp January breeze brushing his collar; hands resting calm in wool pockets.",
                        "smell": "Heated greenhouse loam, fresh mortar lime, and pungent winter vervain sap.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing silent beside Julian Brooks's Thanksgiving blind assay watching honest science break Paul Hendricks."],
                    "emotions": {
                        "surface_emotion": "Quiet, amused appreciation",
                        "hidden_underlying_emotion": "Real satisfaction seeing two fierce women respect each other through pure verified craft",
                    },
                    "needs": ["Keep watching for how shared Kent-Virginia provenance can disarm USPTO patent exclusivity"],
                    "intentions": "Listen cleanly as Brooks announces the dual match and return west for 3:10 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Pure conservation-chemist joy at clean, undeniable spectral proof.",
                    "whole_life_pressure": "Getting certified dual-custody printouts ready for Examiner Patricia Lindholm's Alexandria clerk by Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Identical 1864 Kent basal peak beside Vivienne's unmistakable modern minus-twelve frost shift.",
                        "hearing": "Alistair Finch chuckling dryly beside Philippa Grant.",
                        "touch_and_kinesthetics": "Chilled fingers peeling the warm thermal ribbon cleanly off his bench analyzer.",
                        "smell": "Ethanol wipe and damp greenhouse clay.",
                        "taste": "Cold morning air.",
                    },
                    "triggered_memories": ["Measuring Clara's Vault Two brass locket beside Halvorsen's cornerstone."],
                    "emotions": {
                        "surface_emotion": "Bright scholarly precision",
                        "hidden_underlying_emotion": "Pride delivering undeniable science that honors both houses honestly",
                    },
                    "needs": ["Seal twin signed copies of the dual assay for both Washington and Whitehall"],
                    "intentions": "Read both curves plainly so neither woman can misread the other's contribution.",
                    "internal_monologue": "Both curves right there in black and white: Edmund Ashworth's eighteen sixty-four Kent rootstock at the base, and Vivienne Hargrave's fifteen winters of frost selection climbing clean off the top. Nobody can fake that.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Linnean Society integrity overriding defensive territorial pride.",
                    "whole_life_pressure": "Knowing her 1864 Kew reversion petition this afternoon will trigger a storm inside Bramwell's seven-house council.",
                    "sensory_perceptions": {
                        "sight": "Healthy crimson-veined winter crowns thriving beneath Vivienne's tidy hand-glazed cold-frames.",
                        "hearing": "Vivienne conceding 1864 Kent rootstock parentage without a flicker of evasion.",
                        "touch_and_kinesthetics": "Warm glass sash edge beneath wool-gloved knuckles.",
                        "smell": "Rich Tidewater clay and crushed red vervain leaf.",
                        "taste": "Crisp river breeze.",
                    },
                    "triggered_memories": ["Her late grandfather pruning winter vervain inside Kent's east range fifty winters ago."],
                    "emotions": {
                        "surface_emotion": "Crisp, grudging respect",
                        "hidden_underlying_emotion": "Genuine relief discovering Alderbrook is guarded by a real scientist rather than an amateur",
                    },
                    "needs": ["Protect this dual transatlantic lineage from Washington patent sharks by entering formal Kew standing before February 2"],
                    "intentions": "Acknowledge Vivienne's fifteen-year craft honestly and tell Finch she is ready to file her formal Phase Two petition at 3:10 PM.",
                    "internal_monologue": "Doubled alkaloid stability below minus twelve Celsius across fifteen winters, and she did not flinch once when the basal peak matched Kent. She is the real thing. Which makes it even more vital England steps formally onto Finch's docket before Washington steals this room.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Scientific honesty stronger than Tidewater defensiveness.",
                    "whole_life_pressure": "Federal USDA outbound propagation freeze tags fluttering visibly on her iron cold-frame latch.",
                    "sensory_perceptions": {
                        "sight": "Beatrice tracing her 2018 freeze-recovery curves with unmistakable professional admiration.",
                        "hearing": "Julian Brooks reading her fifteen-year frost shift aloud into Alistair Finch's notebook.",
                        "touch_and_kinesthetics": "Cool brass thermometer steady in her gloved hand.",
                        "smell": "Wet lime mortar and warm greenhouse earth.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Thomas Hargrave's scorched 1864 foundry ledger mentioning autumn London shipments."],
                    "emotions": {
                        "surface_emotion": "Poised Tidewater parity",
                        "hidden_underlying_emotion": "Quiet exhilaration knowing her fifteen years of winter science just passed a Linnean Society director's toughest exam",
                    },
                    "needs": ["Carry Julian's verified dual assay straight into Monday's Alexandria hearing"],
                    "intentions": "Accept Kent's 1864 rootstock base cleanly and shake Beatrice's hand as an equal.",
                    "internal_monologue": "Thomas Hargrave grafted Kent rhizomes in eighteen sixty-four, and I spent fifteen winters teaching them to survive Virginia ice. Honest science leaves zero room for vanity; let us see what Beatrice brings to three-ten in Bramwell.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded archival spark spotting a profound USPTO legal weapon buried inside Brooks's dual printout.",
                    "whole_life_pressure": "Connecting 1864 Kew Herbarium prior art directly to federal USPTO Section 102 patent-bar law.",
                    "sensory_perceptions": {
                        "sight": "Beatrice and Vivienne shaking gloved hands cleanly over the steaming glass sash.",
                        "hearing": "Alistair Finch noting both lineage markers cleanly in black ink.",
                        "touch_and_kinesthetics": "Cold leather satchel tucked close against her hip.",
                        "smell": "Fresh mortar lime and red vervain.",
                        "taste": "Crisp morning air.",
                    },
                    "triggered_memories": ["Reading federal prior-art statutes alongside Magistrate Fletcher's December rulings."],
                    "emotions": {
                        "surface_emotion": "Quiet, bright acuity",
                        "hidden_underlying_emotion": "Growing realization that 1864 Kent plus 2027 Virginia is a transatlantic prior-art wall no corporate patent can survive",
                    },
                    "needs": ["Keep Kent and the Rotating Council from fracturing at 3:10 PM before Monday's Alexandria hearing"],
                    "intentions": "Log Brooks's dual assay cleanly and drive back west for Finch's 3:10 PM sitting.",
                    "internal_monologue": "One hundred and sixty-three years of continuous transatlantic breeding lineage, half in Kew's herbarium and half in Alderbrook's notebooks. Wait until federal patent law hears that.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned Annapolis political instinct bracing for Graham Pinckney's temper before 3:10 PM.",
                    "whole_life_pressure": "Fielding anxious calls from Savannah and Charleston trustees worried England is trying to reclaim colonial oversight over American charters.",
                    "sensory_perceptions": {
                        "sight": "Seven coastal council briefings spread across Founders' Archive Reading Room table.",
                        "hearing": "Graham Pinckney's crisp footsteps arriving early at the Archive vestibule.",
                        "touch_and_kinesthetics": "Warm stoneware teacup steadying chilled palms.",
                        "smell": "Earl Grey tea and floor polish.",
                        "taste": "Hot tea.",
                    },
                    "triggered_memories": ["Getting all seven coastal houses to vote 7-0 last Sunday despite Pinckney's resistance."],
                    "emotions": {
                        "surface_emotion": "Iron senatorial readiness",
                        "hidden_underlying_emotion": "Wary anticipation over whatever formal paper Beatrice Ashworth plans to lay on Finch's desk at three-ten",
                    },
                    "needs": ["Keep all seven rotating houses united through Beatrice's afternoon filing and Monday's Alexandria hearing"],
                    "intentions": "Convene the 3:10 PM Phase Two sitting cleanly with Eleanor Marsh and Graham Pinckney present.",
                    "internal_monologue": "Graham flew back up from Charleston in person strictly because he smells British ink coming. Keep the gavel level, Margaret; Monday's federal court needs seven steady houses, not a shouting match.",
                    "offscreen_activity": "Rotating Chair Margaret Fenwick meets Graham Pinckney and Eleanor Marsh inside Founders' Archive Reading Room ahead of Dr. Alistair Finch's 3:10 PM Phase Two sitting.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ALDERBROOK HALL CONSERVATORY RUINS - MORNING\n\n"
                "Morning sun warms steaming cold-frames behind four crisp lime-and-stone courses. JULIAN BROOKS peels a fresh thermal chromatograph ribbon off his portable analyzer before VIVIENNE HARGRAVE, BEATRICE ASHWORTH, DR. ALISTAIR FINCH, PHILIPPA GRANT, unshielded CLARA, and Damian.\n\n"
                "BEATRICE ASHWORTH\n"
                "Before your ribbon finishes printing, Dr. Hargrave, your twenty-sixteen frost-grafting column drops two humidity decimal checks. Sloppy bookkeeping for a Cambridge graduate.\n\n"
                "JULIAN BROOKS\n"
                "Actually, look at trace peak four before either of you draws pruning shears, ladies. Dual assay certified blind and clean: the basal alkaloid fingerprint inside Dr. Hargrave's Alderbrook beds matches Dr. Ashworth's eighteen sixty-four Kew Herbarium Sheet K-eighteen-sixty-four-Eight to ninety-nine point six percent. Thomas Hargrave undeniably built his glasshouse off Kent rootstock in sixty-four.\n\n"
                "Brooks shifts one cotton-gloved finger two inches right along the glowing graph.\n\n"
                "JULIAN BROOKS\n"
                "However, climb straight up to peaks seven through eleven. Those fifteen distinct winter-protein markers stabilizing red vervain alkaloids below minus twelve Celsius do NOT exist anywhere on eighteen sixty-four Kent pressing stock. Dr. Hargrave genuinely bred a novel Appalachian frost-hardy lineage across fifteen winters of hand selection. "
                + sc("M", "person_or_agent", "npc_beatrice_ashworth", 50, {"emotional": "fierce_unbought_kent_integrity -> grudging_scientific_parity", "knowledge_gained": "brooks_assay_proves_both_1864_kent_parentage_and_vivienne_15_year_frost_breeding"}, "Julian Brooks's dual assay proves both 1864 Kent-Kew rootstock parentage and Vivienne's fifteen-year novel frost genetics")
                + "\n\n"
                "Silence holds three bright seconds over the steaming glass sash. BEATRICE ASHWORTH checks the printout twice, then lifts her chin cleanly.\n\n"
                "BEATRICE ASHWORTH\n"
                "Forgive my hasty remark about your twenty-sixteen column, Dr. Hargrave. Fifteen winters of clean minus-twelve cold stability is extraordinary botanical craft, the kind of patient greenhouse discipline half of Oxford could learn from. You earned every stone course in that wall.\n\n"
                "VIVIENNE HARGRAVE\n"
                "And honest chemistry never hides a parent strain, Dr. Ashworth. My great-great-grandfather owed his winter rootstock to Dr. Edmund Ashworth's Kent frames in sixty-four, and I will enter Kent's basal line straight onto my Cambridge appendix myself. Thank you for bringing Sheet K-eighteen-sixty-four-Eight across the ocean. "
                + sc("M", "person_or_agent", "npc_vivienne_hargrave", 50, {"emotional": "composed_tidewater_steel -> earned_transatlantic_botanical_parity", "knowledge_gained": "thomas_hargrave_grafted_1864_kent_kew_rhizomes_into_alderbrook_base_stock"}, "Vivienne openly honors 1864 Kent parentage while Beatrice acknowledges her fifteen years of craft")
                + "\n\n"
                "ALISTAIR FINCH\n"
                "Remarkable. Dual transatlantic botanical provenance verified on live instrumentation without a single forced word or bruised vanity. Does that satisfy your Kent inquiry, Beatrice?\n\n"
                "BEATRICE ASHWORTH\n"
                "It confirms Dr. Hargrave's craft completely, Alistair. It also proves England holds undeniable co-origin standing under Clause Nine while federal USDA quarantine tags still hang off her latch. Three-ten sharp inside Bramwell's Archive; I have a formal Phase Two petition to place before your bench."
            )
        },
        "player_handoff": {
            "active_dilemma": "Julian Brooks's dual assay proved shared 1864 Kent parentage AND Vivienne's 15-year frost craft, winning mutual respect between both botanists, yet Beatrice Ashworth is heading straight back to Bramwell at 3:10 PM to file a formal Phase Two Kew petition.",
            "prompt": "Return to Founders' Archive Reading Room at 3:10 PM Saturday afternoon beside unshielded Clara, Henrik, Vivienne, and Dr. Alistair Finch as Beatrice Ashworth lays her formal 1864 Kew petition before Margaret Fenwick, Eleanor Marsh, and Graham Pinckney.",
        },
    }

    # =========================================================================
    # BEAT 218: The Eighth-House Reversion (Saturday, Jan 23, 2027 | 3:10 PM)
    # [PLANTS SEASON 4 ACT II TRIGGER #2: trg_1864_kew_eighth_house_reversion_claim!]
    # =========================================================================
    move_218 = (
        "Five hours and forty minutes later at three-ten crisp Saturday afternoon inside Founders' "
        "Archive Reading Room with seven brass coastal seals ringing Clara's oak table, I stand "
        "quietly beside Henrik with empty hands and zero compulsion across one hundred and "
        "fifty-four consecutive beats while Rotating Chair Margaret Fenwick, Eleanor Marsh, "
        "Graham Pinckney in person, and four coastal screens face Dr. Alistair Finch and Philippa "
        "Grant. Watching Dr. Beatrice Ashworth lay a crimson-ribboned parchment squarely beside "
        "Julian Brooks's dual-lineage assay and her eighteen sixty-four Kew Herbarium folio, I "
        "listen steadily as England's surviving eighth house drops its formal February second "
        "terms straight across American pride."
    )
    beat_218 = {
        "turn_metadata": {
            "beat_id": 218,
            "scene_title": "The Eighth-House Reversion",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-01-23T15:10:00Z",
            "in_world_day_label": "Saturday, Jan 23, 2027 | 3:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 40 minutes",
            "calendar_check": "Advances monotonically +5h40m from 2027-01-23T09:30:00Z (Beat 217) to 2027-01-23T15:10:00Z; grounded inside Founders' Archive Reading Room.",
            "why_cut_here": "Formally plants Season 4 Act II Trigger #2 (`trg_1864_kew_eighth_house_reversion_claim`), creating a razor-sharp transatlantic crucible ahead of Monday's Alexandria federal hearing and February 2's Crown Bench with genuine, character-grounded seven-house friction.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice Ashworth wants binding transatlantic botanical protection or Kew Clause Nine reversion on Feb 2; Graham Pinckney wants zero British interference in American coastal trusts; Margaret Fenwick wants to hold all seven houses together before Monday's Alexandria hearing.",
                    "what_if_they_fail": "If American law loses Alderbrook Monday OR the Rotating Council fractures over Kew's claim, Beatrice invokes Clause Nine reversion on February 2.",
                    "why_now": "Brooks's morning assay just proved legal co-origin, locking Beatrice's Phase Two filing onto Finch's Feb 2 Compliance Bench ten days out.",
                },
                "value_charge_flip": "council_stability: hard_won_unity -> transatlantic_crucible",
                "active_opposition_and_clock": "NEW `trg_1864_kew_eighth_house_reversion_claim` (10-day clock to Feb 2 Bench) colliding directly with Monday Jan 25's Alexandria federal hearing.",
                "someone_behaves_badly": "Graham Pinckney slams his Charleston brass seal down hard on oak, snapping at Beatrice that South Carolina did not spend a century keeping British clerks out of Wharf Fourteen to bow to Kew Gardens now.",
            },
            "core_problem": "Beatrice's Kew claim is neither corrupt nor petty: it rests on verified 1864 chemistry and genuine fear that Washington federal preemption will swallow both houses' botanical legacy.",
            "pressure_and_dilemma": "Fighting Beatrice as an enemy drives her away just when her 1864 Kew Herbarium prior art is desperately needed in Washington, yet bowing to unilateral English reversion shatters Graham Pinckney's Charleston coalition.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SEVEN_AFTER_STATE_WRIT,
                {
                    "trg_crown_springhouse_treaty_compliance_bench": (
                        "firing",
                        "Phase Two opens formally as Beatrice Ashworth enters her 1864 Kew Eighth-House Reversion & Co-Custodianship Petition ahead of Feb 2.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Julian Brooks's verified morning assay gives Ashworth Herbarium ironclad scientific standing under Clause Nine of the 1864 Kew Botanical Codicil",
                        "She formally prefers an uncoerced transatlantic open botanical charter over invoking exclusive Kew reversion, yet will not let Washington patent sharks win by default",
                    ],
                    "falsely_believes": [
                        "That American coastal custodians only respond to hard legal deadlines rather than voluntary inclusion"
                    ],
                    "hides": [
                        "Genuine respect for Clara, Vivienne, and Damian's 154 clean turns beneath her brisk English formality"
                    ],
                    "must_not_know": [
                        "Isabel's Delaware UCC-3 proof that Simon Pritchard double-dipped Dominion Clearinghouse's defaulted Mill Creek bonds"
                    ],
                },
                "npc_graham_pinckney": {
                    "knows": [
                        "Beatrice Ashworth just placed a formal 1864 Kew Reversion & Co-Custodianship Petition onto Dr. Alistair Finch's February 2 Compliance Bench",
                        "Vivienne Hargrave confirmed 1864 Kent rootstock sat at the base of Alderbrook's winter cultivar",
                    ],
                    "falsely_believes": [
                        "That Beatrice Ashworth and Whitehall are quietly coordinating to pull all seven American charters back under London supervision"
                    ],
                    "hides": [
                        "Nervousness that his own Charleston trustees will roast him if he yields an inch to an English herbarium"
                    ],
                    "must_not_know": [
                        "That Beatrice rejected Simon Pritchard's £1.2M Kent buyout flatly last night"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "Beatrice's petition is legally airtight under 1864 Whitehall treaty language and cannot be waved away with Charleston bluster",
                        "She must respect Margaret Fenwick's inaugural rotating gavel rather than seizing command like old Baltimore",
                    ],
                    "falsely_believes": [
                        "That Monday's Alexandria federal hearing can be won strictly on Virginia criminal brine evidence without needing Kew's 1864 folio on the federal docket"
                    ],
                    "hides": [
                        "Grudging admiration watching Margaret Fenwick hold Pinckney in check without losing her cool"
                    ],
                    "must_not_know": [
                        "That Examiner Patricia Lindholm is preparing a six-day federal quarantine order Monday afternoon"
                    ],
                },
            },
            "cause_and_effect": "Beat 217 (Brooks's dual assay proved both 1864 Kent rootstock parentage and Vivienne's fifteen-year frost craft) -> Because Beatrice Ashworth formally dockets `trg_1864_kew_eighth_house_reversion_claim` onto Feb 2's Compliance Bench -> Pinckney erupts over British oversight while Finch binds Monday's Alexandria federal outcome straight to February 2's transatlantic verdict.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Smugly gloat over Graham Pinckney and demand immediate surrender of American keys.",
                    "original_chosen_reaction": "State flatly that she wants zero control over Charleston's wharves or Bramwell's waterworks, only an ironclad transatlantic prior-art shield protecting the 1864 rootstock if American federal courts fail Monday.",
                    "new_light_reframe": "Makes Beatrice's claim rational, dignified, and genuinely hard to dismiss.",
                    "voice_fingerprint_check": "Exact, unsentimental English scientific-legal cadence.",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Storm out of the room quitting the Rotating Council.",
                    "original_chosen_reaction": "Slam his brass seal down in sharp Lowcountry fury over English encroachment, then grudgingly stay seated strictly because Vivienne reminds him Beatrice turned down £1.2M from Pritchard last night.",
                    "new_light_reframe": "Shows authentic adult political friction that stops short of melodramatic sabotage.",
                    "voice_fingerprint_check": "Peppery Charleston patrician bite.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred fifty-four straight zero-compulsion beats intact; reads the real geometry of Beatrice's petition immediately.",
                    "whole_life_pressure": "Watching Monday's federal show-cause hearing and Feb 2's Crown Bench lock into one single hinge.",
                    "sensory_perceptions": {
                        "sight": "Graham Pinckney's heavy Charleston brass seal denting Margaret Fenwick's green blotter.",
                        "hearing": "Beatrice's dry Kent cadence refusing to flinch beneath Charleston thunder.",
                        "touch_and_kinesthetics": "Calm shoulders against carved oak; hands open.",
                        "smell": "Old cedar, sealing wax, and winter wool.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing in this exact reading room in December while six coastal houses argued severance before uniting 4-2."],
                    "emotions": {
                        "surface_emotion": "Cool, attentive stillness",
                        "hidden_underlying_emotion": "Quiet realization that Beatrice is not an enemy at all, just an unbought counterweight demanding permanent craft",
                    },
                    "needs": ["Keep everyone's eyes fixed on Monday's Alexandria hearing and Isabel's Sunday Delaware breakthrough"],
                    "intentions": "Let Fenwick, Vivienne, and Clara steady the room while tracking Finch's docket stamp.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Linnean duty to protect Dr. Edmund Ashworth's 1864 botanical legacy without taking dirty capital or cheap promises.",
                    "whole_life_pressure": "Watching the clock tick toward Monday's Alexandria federal room and April's Kent roof deadline.",
                    "sensory_perceptions": {
                        "sight": "Dr. Alistair Finch pressing his Whitehall receipt stamp cleanly onto her ribboned petition.",
                        "hearing": "Graham Pinckney's brass seal thumping hard onto the oak table.",
                        "touch_and_kinesthetics": "Crisp vellum ribbon sliding smoothly from gloved fingers.",
                        "smell": "Beeswax, wool, and herbal tea.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Sliding Simon Pritchard's £1.2M grant straight back across white linen last night."],
                    "emotions": {
                        "surface_emotion": "Crisp, immovable clarity",
                        "hidden_underlying_emotion": "Real hope that Clara and Vivienne can beat Washington Monday so she never has to enforce reversion",
                    },
                    "needs": ["Put formal Kew co-origin accountability on the Phase Two record before Monday's federal gamble"],
                    "intentions": "Docket her Clause Nine petition cleanly and confirm she will sit inside Alexandria federal court Monday morning to witness how American law answers Pritchard.",
                    "internal_monologue": "Let Charleston bang its brass seal all afternoon. I do not want Mr. Pinckney's harbor; I want proof Monday in Alexandria that American law can keep Simon Pritchard's hands off eighteen sixty-four rootstock.",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Deep Lowcountry distrust of outside oversight, whether Baltimore, Nassau, or London.",
                    "whole_life_pressure": "Answering to prickly Charleston Battery trustees who already grumbled about his January travel bills.",
                    "sensory_perceptions": {
                        "sight": "Beatrice's crimson-ribboned English petition lying squarely beside seven American brass seals.",
                        "hearing": "Vivienne bluntly informing him Beatrice turned down £1.2 million from Pritchard last night.",
                        "touch_and_kinesthetics": "Heavy Charleston brass seal cold in his palm.",
                        "smell": "Oak polish and damp overcoat wool.",
                        "taste": "Stale airport coffee.",
                    },
                    "triggered_memories": ["Stripping Victor Delacroix's padlock off Wharf Fourteen to keep Charleston sovereign."],
                    "emotions": {
                        "surface_emotion": "Bristling Lowcountry fury",
                        "hidden_underlying_emotion": "Grudging surprise learning Beatrice Ashworth threw £1.2M back in Simon Pritchard's face",
                    },
                    "needs": ["Protect Charleston's absolute local charter sovereignty while stopping Piedmont Monday"],
                    "intentions": "Challenge Kew's reversion clause hard on the record, then stay seated to see Monday's federal result.",
                    "internal_monologue": "Turned down one point two million pounds from Bayshore's London vulture while her own roof leaks? Fine, the woman has steel. That still does not mean South Carolina hands Kew Gardens a veto over American soil.",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Inaugural rotating-chair resolve determined to prove decentralized seven-house governance holds under pressure.",
                    "whole_life_pressure": "Filing the Rotating Council's federal amicus brief in Alexandria before Monday 9 AM.",
                    "sensory_perceptions": {
                        "sight": "Eleanor Marsh calmly backing her gavel without overstepping once.",
                        "hearing": "Pinckney lowering his voice by two degrees after Vivienne speaks.",
                        "touch_and_kinesthetics": "Warm fountain pen steady across her legal pad.",
                        "smell": "Cedar wood and paper ink.",
                        "taste": "Hot tea.",
                    },
                    "triggered_memories": ["Taking the rotating gavel in Nassau nineteen days ago promising equal voices."],
                    "emotions": {
                        "surface_emotion": "Steady senatorial command",
                        "hidden_underlying_emotion": "Real satisfaction watching all seven houses debate fiercely without collapsing",
                    },
                    "needs": ["Keep Beatrice's petition properly docketed while uniting everyone for Monday's Alexandria bench"],
                    "intentions": "Enter Beatrice's Phase Two notice cleanly and adjourn for Sunday's final Alexandria preparation.",
                    "internal_monologue": "Loud, messy, stubborn, and still holding together. Let Dr. Ashworth sit in Alexandria Monday; if we break Piedmont Bio-Ventures cleanly, February second solves itself.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded archival focus holding the long transatlantic chess game cleanly in view.",
                    "whole_life_pressure": "Waiting on Isabel Morales's urgent Sunday afternoon pressroom briefing on Delaware corporate filings.",
                    "sensory_perceptions": {
                        "sight": "Beatrice's 1864 Kew Herbarium Sheet resting an inch from Julian's spectrometer printout.",
                        "hearing": "Finch's crisp Whitehall stamp locking Phase Two's ten-day clock.",
                        "touch_and_kinesthetics": "Phone buzzing softly with Isabel's Sunday 2:00 PM text.",
                        "smell": "Old vellum and pine.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Watching Evelyn Reid's sunset clock dissolve in this exact room when houses chose openness."],
                    "emotions": {
                        "surface_emotion": "Clear, steady poise",
                        "hidden_underlying_emotion": "Quiet conviction that an open transatlantic prior-art commons can answer both Alexandria and Kew at once",
                    },
                    "needs": ["See what Isabel pulled from Delaware tomorrow at two before driving to Alexandria Monday"],
                    "intentions": "Accept Beatrice's filing respectfully and invite everyone to stay sharp through Monday.",
                    "internal_monologue": "Beatrice Ashworth just put a ten-day Kew reversion clock onto February second, Graham Pinckney did not walk out, and Isabel just texted 'Pressroom Sunday two PM, bring Martin Galloway.' Tomorrow we see Simon Pritchard's real books.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_patricia_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded federal-administrative rigor impatient with both Silicon-Valley-style patent lobbies and rural sentiment.",
                    "whole_life_pressure": "Reviewing two hundred pages of dense USPTO/USDA bio-security briefs in her Alexandria office on a snowy Saturday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Vivienne Hargrave's handwritten protest note on the USDA receipt sitting directly beside Kellerman's Continuity Rule brief.",
                        "hearing": "Hum of federal office HVAC down an empty Saturday hallway.",
                        "touch_and_kinesthetics": "Heavy red fountain pen marking procedural margins cleanly.",
                        "smell": "Photocopy toner and lemon tea.",
                        "taste": "Lukewarm tea.",
                    },
                    "triggered_memories": ["Throwing out an agribusiness patent grab in Iowa three winters ago while still quarantining compromised seed stock pending DOJ verification."],
                    "emotions": {
                        "surface_emotion": "Ice-dry administrative impartiality",
                        "hidden_underlying_emotion": "Sharp irritation that Shenandoah hid a Virginia state brine order from her initial ex-parte packet",
                    },
                    "needs": ["Test both sides hard Monday morning on clean federal statutory law, zero sentiment"],
                    "intentions": "Read Magistrate Fletcher's Virginia brine referral alongside Kellerman's Emergency Continuity Rule before Monday 10:30 AM.",
                    "internal_monologue": "Counselor Kellerman omitted a Virginia magistrate's criminal brine freeze, yet if Mill Creek's wild beds genuinely took brine damage, USDA Emergency Continuity statutes still tie my hands until DOJ indicts. Monday is going to be sharp.",
                    "offscreen_activity": "In Alexandria federal annex, Senior Interagency Examiner Patricia Lindholm flags Kellerman's omitted Virginia brine order while marking USDA's Emergency Continuity quarantine statute for Monday's 10:30 AM sitting.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "Seven brass coastal seals circle Clara's oak table before MARGARET FENWICK, ELEANOR MARSH, GRAHAM PINCKNEY in person, VIVIENNE HARGRAVE, unshielded CLARA, HENRIK, and Damian as BEATRICE ASHWORTH lays a crimson-ribboned parchment squarely before DR. ALISTAIR FINCH and PHILIPPA GRANT.\n\n"
                "BEATRICE ASHWORTH\n"
                "With Julian Brooks's morning assay confirming ninety-nine point six percent basal identity to my ancestor's eighteen sixty-four Kew pressing, I hereby docket Ashworth Herbarium's formal Clause Nine Eighth-House Reversion and Co-Custodianship Petition for February second's Phase Two Compliance Bench. Unless American courts defeat Piedmont's bio-security grab cleanly without coercion AND this council establishes verifiable transatlantic botanical oversight by February second, Kew Gardens claims reversionary botanical trusteeship. "
                + sc("N", "rule_or_effect", "trg_1864_kew_eighth_house_reversion_claim", 75, {"name": "1864 Kew Gardens Eighth-House Reversion & Co-Custodianship Petition (Feb 2 Bench)", "activation_status": "active", "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_beatrice_ashworth", "npc_alistair_finch", "npc_margaret_fenwick", "npc_graham_pinckney"], "cooldown_or_timer_hours": 240, "condition": "Docketed Jan 23 by Beatrice Ashworth citing Julian Brooks's dual-parentage assay and Clause Nine of Whitehall's 1864 Kew Botanical Codicil: unless Bramwell Crossing, Alderbrook Hall, and the Rotating Council defeat federal corporate bio-enclosure cleanly without coercion and establish binding transatlantic botanical governance by Feb 2, Kew claims reversionary botanical trusteeship.", "exceptions": ["Cannot touch Bramwell's 396 permanent public acres, $700,000 public endowments, Vault One, or Charleston's local harbor deeds", "Satisfied permanently if an uncoerced Transatlantic Open-Prior-Art Botanical Commons and equitable governance settlement are ratified before Feb 2"], "hard_invariants": ["Zero Halvorsen compulsion permitted on Ashworth, Finch, Grant, or any coastal trustee under permanent Clause Four and trg_hearth_threshold_covenant discipline", "Beatrice Ashworth refuses both brine-stained London arbitrage money and passive American rubber-stamping"], "intensity_driver": "season_4_act_2_trigger_2_kew_eighth_house_reversion_petition"}, "Beatrice Ashworth formally dockets her 1864 Kew Gardens Eighth-House Reversion & Co-Custodianship Petition onto Feb 2's Compliance Bench", trigger_id="trg_1864_kew_eighth_house_reversion_claim")
                + "\n\n"
                "GRAHAM PINCKNEY slams Charleston's heavy brass seal down onto oak, eyes flashing.\n\n"
                "GRAHAM PINCKNEY\n"
                "Now hold one damned minute, Dr. Ashworth! South Carolina did not throw Bay Street off Wharf Fourteen to hand Kew Gardens a British veto over American soil! Your eighteen sixty-four glue card does not touch Charleston Harbor!\n\n"
                "BEATRICE ASHWORTH\n"
                "Calm your blood pressure, Mr. Pinckney; I want zero control over your wharves or Bramwell's three hundred ninety-six public acres. I want ironclad proof that American stewardship stops patent enclosure Monday without cutting corners.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Sit down, Graham. Last night in the Blue Ridge Inn, Dr. Ashworth looked Simon Pritchard in the eye and pushed a one-point-two-million-pound grant for her own leaking Kent roof straight back across his saucer. She is not London's puppet.\n\n"
                "Pinckney freezes half a second, lowers himself slowly back into his chair, and mutters grudgingly.\n\n"
                "GRAHAM PINCKNEY\n"
                "One point two million turned down while her own Victorian roof needs four hundred twenty thousand pounds? Fine. That buys you a respectful hearing in Charleston's eyes, Dr. Ashworth, not an American council seat or a London veto.\n\n"
                "MARGARET FENWICK\n"
                "Noted cleanly on the rotating record, Graham, and nobody here is signing away a single coastal harbor key.\n\n"
                "ALISTAIR FINCH stamps the crimson ribbon crisp.\n\n"
                "ALISTAIR FINCH\n"
                "Petition docketed cleanly for February second. Miss Grant, Dr. Ashworth, and I will observe Monday's Alexandria federal sitting from the back pew. Show both capitals what honest American law looks like, Senator Fenwick.\n\n"
                "CLARA\n"
                "Isabel Morales just texted from the Chronicle pressroom: tomorrow at two sharp she opens Delaware corporate records nobody in Alexandria has seen yet. Bring Martin Galloway."
            )
        },
        "player_handoff": {
            "active_dilemma": "Beatrice Ashworth formally docketed her 1864 Kew Reversion Petition onto February 2's Crown Bench, rattling Graham Pinckney while tying Monday's Alexandria federal outcome straight to England's verdict.",
            "prompt": "Step into Isabel Morales's five-paper Bramwell Chronicle newsroom at 2:00 PM Sunday afternoon beside unshielded Clara, Henrik, and Martin Galloway to inspect what Delaware corporate filings just revealed about Simon Pritchard.",
        },
    }

    # =========================================================================
    # BEAT 219: The Paper Trail to Thames and Solent (Sunday, Jan 24, 2027 | 2:00 PM)
    # =========================================================================
    move_219 = (
        "Twenty-two hours and fifty minutes later at two o'clock bright Sunday afternoon inside "
        "the warm, ink-scented newsroom of the Bramwell Chronicle where Isabel Morales's five-"
        "paper Atlantic bureau hums toward Monday morning's front page, I stand respectfully clear "
        "of her layout lightbox beside Henrik and Investigator Martin Galloway with open hands "
        "and zero compulsion across one hundred and fifty-five consecutive beats. Listening "
        "quietly as unshielded Clara reads Delaware corporate filings laid flat beneath red "
        "grease-pencil lines while Rotating Chair Margaret Fenwick argues urgently over "
        "speakerphone, I ask Isabel dryly how many seasons of defeated creditors Simon Pritchard "
        "just stitched into one Washington patent shell."
    )
    beat_219 = {
        "turn_metadata": {
            "beat_id": 219,
            "scene_title": "The Paper Trail to Thames and Solent",
            "location_id": "loc_bramwell_chronicle_newsroom",
            "in_world_timestamp": "2027-01-24T14:00:00Z",
            "in_world_day_label": "Sunday, Jan 24, 2027 | 2:00 PM",
        },
        "author_simulation": {
            "time_step_duration": "22 hours 50 minutes",
            "calendar_check": "Advances monotonically +22h50m from 2027-01-23T15:10:00Z (Beat 218) to 2027-01-24T14:00:00Z; grounded inside Isabel Morales's five-paper Chronicle newsroom.",
            "why_cut_here": "Ties Season 2 (Dominion Clearinghouse's defaulted Mill Creek bonds), Season 3 (Bayshore Maritime's Nassau receivership), and Season 4 (Piedmont Bio-Ventures LP's federal alkaloid patent grab) into one airtight human financial conspiracy uncovered strictly by fiercely unbought journalism.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Margaret Fenwick wants Isabel to hold her Delaware exposé back and hand exclusive certified copies to coastal federal lawyers before Monday 10:30 AM; Isabel refuses flatly to embalm a five-paper front page for any committee while revealing Pritchard's double-dipped revenge motive.",
                    "what_if_they_fail": "Examiner Patricia Lindholm hears Piedmont's federal petition Monday believing Shenandoah is an ordinary pharmaceutical venture rather than a double-dipped distress-debt ambush.",
                    "why_now": "Monday's six AM five-paper print run hits Washington and Alexandria breakfast tables four hours before Examiner Lindholm bangs her 10:30 AM gavel.",
                },
                "value_charge_flip": "antagonist_motive: single_bayshore_loss -> double_dipped_cross_season_revenge",
                "active_opposition_and_clock": "Monday 10:30 AM Alexandria federal hearing (20h 30m away) + Feb 2 Crown Bench + Kew reversion petition.",
                "someone_behaves_badly": "Isabel cuts Rotating Chair Margaret Fenwick off bluntly over speakerphone, reminding her that five Atlantic mastheads never hold public corporate fraud for polite lawyers.",
            },
            "core_problem": "Simon Pritchard's Thames & Solent quietly bought BOTH Season 2's defaulted Dominion Clearinghouse Mill Creek reinsurance claims AND Season 3's burned Bayshore Maritime exposure, making Alderbrook's cold-frames a cross-season commercial retaliation target.",
            "pressure_and_dilemma": "Publishing at 6 AM Monday alerts Kellerman and Pritchard four hours ahead of Alexandria court so they can prepare a federal counter-maneuver, yet burying the truth violates every principle Isabel earned since Creek Tavern.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_WITH_KEW_HEIR),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Certified Delaware UCC-3 assignment filings prove Thames & Solent Maritime Credit bought Dominion Clearinghouse's defaulted Mill Creek reinsurance claims in December right before taking a £6.4M Bayshore Nassau hit in January",
                        "Her five-paper Atlantic bureau prints every verified document at 6:00 AM Monday across five states including Alexandria and Washington",
                    ],
                    "falsely_believes": [
                        "That exposing Pritchard's double-dipped financial conflict at 6:00 AM Monday will embarrass federal examiners into throwing Piedmont out of Alexandria by lunch"
                    ],
                    "hides": [
                        "Quiet professional thrill breaking the biggest multi-state financial story of her career completely unbought"
                    ],
                    "must_not_know": [
                        "Vampire biology or hereditary vervain compulsion immunity"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Richmond DOJ white-collar intake finally assigned an Assistant U.S. Attorney to his brine-drum and $5,000 bribe packet, yet federal forensic verification on Pritchard's wire takes another seventy-two hours",
                        "He can testify cleanly in Alexandria tomorrow strictly on Magistrate Fletcher's public state referral and Russell Dalton's notarized affidavit",
                    ],
                    "falsely_believes": [
                        "That DOJ verification will finish cleanly by Wednesday without Kellerman pulling a new federal custody stunt"
                    ],
                    "hides": [
                        "Frustration that federal criminal machinery still crawls slower than administrative preemption"
                    ],
                    "must_not_know": [
                        "That Kellerman already drafted a USDA Emergency Pathogen-Alkaloid Continuity motion exploiting Mill Creek's very brine contamination"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Simon Pritchard is recouping both Season 2's Dominion loss and Season 3's Bayshore loss straight through Alderbrook's winter cold-frames",
                        "Isabel's 6:00 AM Monday five-paper edition will sit on Alexandria federal desks before Examiner Lindholm enters Hearing Room Four",
                    ],
                    "falsely_believes": [
                        "That combining Vivienne's Cambridge logs, Brooks's assay, Fletcher's brine referral, and Isabel's Monday headline is enough to vacate Order 27-BS-14 cleanly Monday"
                    ],
                    "hides": [
                        "Deep pride watching Isabel own her five-paper bureau with zero favors owed to Halvorsen Manor"
                    ],
                    "must_not_know": [
                        "That Examiner Patricia Lindholm is already preparing an emergency six-day USDA custodial quarantine order"
                    ],
                },
            },
            "cause_and_effect": "Beat 218 (Beatrice Ashworth docketed her Feb 2 Kew Reversion Petition tying England's verdict to Monday's Alexandria hearing) -> Because Isabel exposes Thames & Solent's double-dipped Dominion-plus-Bayshore distressed debt in five-paper print for 6:00 AM Monday while Galloway notes DOJ needs seventy-two more hours -> The full human conspiracy enters Monday morning's Alexandria courtroom, setting up Kellerman's brutal midpoint counterstroke.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Agree to hold her print edition until after Monday's court hearing as a strategic favor to Margaret Fenwick.",
                    "original_chosen_reaction": "Refuse flatly with dry bite ('Five Atlantic papers print at six AM sharp, Senator; your lawyers can buy a copy at the Alexandria Metro stand like everybody else').",
                    "new_light_reframe": "Reinforces Isabel's fiercely unbought journalistic spine and creates realistic operational tension.",
                    "voice_fingerprint_check": "Razor-sharp, unsentimental investigative bureau chief.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Promise federal handcuffs for Simon Pritchard on Monday morning.",
                    "original_chosen_reaction": "Give the blunt, honest truth: DOJ finally opened a file, yet federal wire verification needs seventy-two more hours, meaning Monday in Alexandria has to be fought without federal arrest warrants yet.",
                    "new_light_reframe": "Maintains hard institutional realism and raises Monday's courtroom stakes.",
                    "voice_fingerprint_check": "Gruff, unadorned Virginia prosecutor-investigator realism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred fifty-five straight zero-compulsion beats intact; finds genuine dry amusement watching Isabel swat down a former Maryland senator.",
                    "whole_life_pressure": "Knowing DOJ wire verification lags seventy-two hours behind Monday's Alexandria gavel.",
                    "sensory_perceptions": {
                        "sight": "Red grease-pencil boxes linking Dominion Clearinghouse's December default straight to Bayshore's January collapse and Piedmont Bio-Ventures LP.",
                        "hearing": "Margaret Fenwick exhaling sharply over speakerphone while presses warm downstairs.",
                        "touch_and_kinesthetics": "Warm brick pressroom wall behind his shoulders; hands tucked easy in pockets.",
                        "smell": "Fresh printer ink, hot coffee, and winter wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in this exact pressroom in Season 1 when Isabel first drew her hard editorial line after Creek Tavern."],
                    "emotions": {
                        "surface_emotion": "Wry, appreciative calm",
                        "hidden_underlying_emotion": "Sharp tactical alertness knowing seventy-two hours of DOJ delay gives Kellerman room to maneuver Monday",
                    },
                    "needs": ["Prepare for Kellerman's counter-move in Alexandria without relying on unfinished DOJ handcuffs"],
                    "intentions": "Take Isabel's verified public citation cleanly and join Clara and Henrik for the morning drive north to Alexandria.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Unshakeable press independence forged in Season 1 and proven across five Atlantic mastheads.",
                    "whole_life_pressure": "Five regional copy editors waiting on her final Delaware footnote clearance before five PM.",
                    "sensory_perceptions": {
                        "sight": "Certified Delaware UCC-3 transfer dates glowing crisp across her acrylic lightbox.",
                        "hearing": "Fenwick attempting polite diplomatic persuasion over speakerphone.",
                        "touch_and_kinesthetics": "Ink-smudged thumb spinning her blue grease pencil cleanly.",
                        "smell": "Newsprint solvent and strong coffee.",
                        "taste": "Bitter diner roast.",
                    },
                    "triggered_memories": ["Refusing Fenwick's Nassau cable embargo in December and her Whitehall donor embargo two weeks ago."],
                    "emotions": {
                        "surface_emotion": "Fierce, unbought pride",
                        "hidden_underlying_emotion": "Deep professional fulfillment connecting every financial string from Dominion through Bayshore straight to Washington",
                    },
                    "needs": ["Lock Monday's six AM five-paper plate spotless without taking a single edit from any lawyer"],
                    "intentions": "Present the double-dipped Delaware trail plainly, refuse Fenwick's delay, and take her own press pass to Alexandria tomorrow.",
                    "internal_monologue": "Dominion's defaulted Mill Creek timber reinsurance AND Bayshore's six-point-four-million-pound Nassau hole rolled straight into one Washington bio-security petition. Five states read that over coffee at six AM sharp, Senator.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Realistic ex-prosecutor pragmatism respecting federal evidentiary speed limits.",
                    "whole_life_pressure": "Driving north to Alexandria before dawn tomorrow while his newly quiet rural office files stay locked.",
                    "sensory_perceptions": {
                        "sight": "Isabel's Delaware UCC-3 chain corroborating his Roanoke freight invoice R-4418 cleanly.",
                        "hearing": "Henrik checking Monday's interstate weather report softly beside Clara.",
                        "touch_and_kinesthetics": "Dented steel thermos warm in his left hand.",
                        "smell": "Press ink and bitter herbal tea.",
                        "taste": "Vervain tea.",
                    },
                    "triggered_memories": ["Waiting out Richmond's supervisory seal on Grant Whitaker in Season 2 without cutting a single corner."],
                    "emotions": {
                        "surface_emotion": "Gruff, realistic steadiness",
                        "hidden_underlying_emotion": "Quiet frustration that federal wire verification takes three more days, leaving Vivienne exposed Monday",
                    },
                    "needs": ["Put Fletcher's verified state referral cleanly in front of Examiner Lindholm tomorrow"],
                    "intentions": "Explain DOJ's 72-hour forensic timeline bluntly so nobody walks into Alexandria expecting instant federal cuffs.",
                    "internal_monologue": "Seventy-two hours for DOJ wire labs means Simon Pritchard walks into Alexandria tomorrow morning free in tailored wool. Make sure Clara and Vivienne know we win tomorrow on law and prior art, not wishful handcuffs.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded archival acuity absorbing both Isabel's cross-season breakthrough and Galloway's 72-hour warning.",
                    "whole_life_pressure": "Packing Vault Two's certified prior-art copies and Brooks's dual assay for tomorrow's 6:30 AM drive to Alexandria.",
                    "sensory_perceptions": {
                        "sight": "Three seasons of hostile capital linked cleanly onto one glowing press lightbox.",
                        "hearing": "Isabel's fierce laugh as Margaret Fenwick concedes the embargo battle.",
                        "touch_and_kinesthetics": "Warm linen notebook gripped steady under her arm.",
                        "smell": "Printer ink and pine cold.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Reading Isabel's first Monday Chronicle headline about Arthur Penn back in November."],
                    "emotions": {
                        "surface_emotion": "Crisp, clear-eyed resolve",
                        "hidden_underlying_emotion": "Sharp foreboding knowing seventy-two hours of DOJ lag gives Diane Kellerman a window tomorrow",
                    },
                    "needs": ["Stand rock-solid beside Vivienne in Alexandria tomorrow morning with every verified paper ready"],
                    "intentions": "Thank Isabel cleanly without asking favors and set tomorrow's dawn departure for Alexandria.",
                    "internal_monologue": "Dominion's defaulted bonds plus Bayshore's Nassau loss equal Piedmont Bio-Ventures LP, printing at six AM sharp across five states. Still, seventy-two hours before DOJ indicts means Diane Kellerman still gets one hard swing tomorrow morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Focused scientific preparation guarding her self-funded cold-frames before tomorrow's drive to Alexandria.",
                    "whole_life_pressure": "Covering her four fresh lime-and-stone masonry courses with frost tarps and logging every heated cold-frame tray before leaving Alderbrook at dawn.",
                    "sensory_perceptions": {
                        "sight": "USDA yellow compliance tags fluttering sharp on her glasshouse door latch in Goochland dusk.",
                        "hearing": "Wind rattling bare sycamores down by the James River.",
                        "touch_and_kinesthetics": "Fifteen leather-bound Cambridge and Alderbrook breeding notebooks stacked heavy inside her canvas field case.",
                        "smell": "Warm cold-frame humus and winter vervain.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Shaking Beatrice Ashworth's gloved hand over Brooks's dual assay yesterday morning."],
                    "emotions": {
                        "surface_emotion": "Iron composure",
                        "hidden_underlying_emotion": "Quiet burning anger at seeing federal plastic hung on her own latch",
                    },
                    "needs": ["Present fifteen years of airtight botanical science to Examiner Patricia Lindholm at 10:30 AM tomorrow"],
                    "intentions": "Double-check her cold-frame thermostats and drive straight north to Alexandria federal annex at dawn.",
                    "internal_monologue": "Fifteen leather notebooks, Julian's dual assay, and Raymond Cho's state seal. Let Patricia Lindholm look at real craft tomorrow morning and try calling it corporate property.",
                    "offscreen_activity": "At Alderbrook Hall, Vivienne Hargrave tarps her four self-funded lime-and-stone courses against freeze and packs all fifteen years of Cambridge and Goochland breeding logs for Monday's Alexandria hearing.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL CHRONICLE NEWSROOM - AFTERNOON\n\n"
                "Five Atlantic mastheads shine above humming presses. ISABEL taps certified Delaware UCC-3 assignment filings under red grease-pencil boxes on her lightbox before unshielded CLARA, HENRIK, INVESTIGATOR GALLOWAY, and Damian as MARGARET FENWICK crackles on speaker.\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Hold your Monday print plate twenty-four hours, Miss Morales, and hand our Alexandria federal lawyers exclusive certified copies tonight! Blindside Examiner Lindholm with an unannounced morning headline and you tip Diane Kellerman off four hours before court!\n\n"
                "ISABEL\n"
                "Third time this winter, Senator Fenwick, and my answer never changes! Five independent Atlantic newspapers do not embalm verified corporate fraud so lawyers can choreograph a courtroom surprise. Your counsel can pick up a fresh copy at the Alexandria Metro stand at six AM sharp like every other reader!\n\n"
                "Isabel swings her blue grease pencil cleanly toward Damian's dry question over the glowing Delaware flow chart.\n\n"
                "ISABEL\n"
                "Two full seasons of burned creditors stitched into one Washington patent shell, Damian. Certified Delaware UCC-three filings prove Simon Pritchard's Thames and Solent Maritime Credit did not merely lose six point four million pounds when Bayshore Maritime collapsed in Nassau on January fifth. Three weeks earlier, Pritchard quietly bought distressed reinsurance claims off Dominion Clearinghouse's defaulted Mill Creek timber bonds too! Piedmont Bio-Ventures LP is a double-dipped revenge syndicate trying to strip Vivienne Hargrave's cold-frames to pay back BOTH Richmond and Nassau! "
                + sc("M", "person_or_agent", "npc_isabel", 50, {"emotional": "fierce_unbought_triumph -> blazing_cross_season_expose", "knowledge_gained": "pritchard_thames_and_solent_bought_both_dominion_defaulted_reinsurance_and_bayshore_nassau_exposure"}, "Isabel uncovers Delaware UCC-3 proof that Simon Pritchard double-dipped both Season 2's Dominion bond default and Season 3's Bayshore receivership into Piedmont Bio-Ventures LP")
                + "\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Dominion AND Bayshore inside one shell? Well damn, Miss Morales. Print every syllable at six AM sharp; I will read it over coffee on the Beltway.\n\n"
                "INVESTIGATOR GALLOWAY sets his steel thermos down gently, face sober and unadorned.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Keep both feet on the floor before celebrating, folks. Richmond DOJ white-collar intake finally opened a formal federal file on Friday's brine drums and Russell Dalton's five-thousand-dollar bribe affidavit. Trouble is, federal forensic wire verification on Pritchard's Thames and Solent escrow needs seventy-two more hours. Nobody walks Simon Pritchard out of Alexandria in handcuffs tomorrow morning.\n\n"
                "HENRIK\n"
                "Seventy-two hours means Kellerman and Pritchard walk into Hearing Room Four tomorrow free in tailored wool with one hard federal swing left.\n\n"
                "CLARA\n"
                "Then we meet that swing standing upright at ten-thirty sharp beside Vivienne, Julian, and Margaret. Six-thirty departure tomorrow morning; let Examiner Patricia Lindholm read five Atlantic front pages alongside fifteen years of real Virginia science."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel's 6:00 AM Monday five-paper exposé links Simon Pritchard to both Dominion and Bayshore, yet DOJ wire verification needs seventy-two more hours, leaving Diane Kellerman and Pritchard free to strike inside Alexandria federal court at 10:30 AM.",
            "prompt": "Enter Alexandria's Federal USPTO/USDA Interagency Hearing Room at 10:30 AM Monday morning beside unshielded Clara, Vivienne, Julian Brooks, Margaret Fenwick, and Martin Galloway as Senior Examiner Patricia Lindholm calls Docket 27-BS-14.",
        },
    }

    # =========================================================================
    # BEAT 220: Alexandria Federal Annex (Monday, Jan 25, 2027 | 10:30 AM)
    # [SEASON 4 ACT II MIDPOINT CLASH -- "NO, AND WORSE!" CONTINUITY RULE STRIKE!]
    # =========================================================================
    move_220 = (
        "Twenty hours and thirty minutes later at ten-thirty bright Monday morning inside the "
        "steel-and-oak USPTO and USDA Interagency Hearing Room in Alexandria, Virginia with "
        "Isabel Morales's blazing five-paper Monday front page resting visibly on the press rail, "
        "I sit rock-still in the front gallery beside Henrik with both hands open on my knees and "
        "zero compulsion across one hundred and fifty-six consecutive beats. Watching unshielded "
        "Senior Interagency Examiner Patricia Lindholm frown sharply over Diane Kellerman's omitted "
        "Virginia brine-sabotage order while Dr. Alistair Finch and Beatrice Ashworth observe "
        "silently from the back row, I track Kellerman's icy shift as Vivienne, Julian Brooks, "
        "and Martin Galloway finish laying fifteen years of verified prior art across the bench."
    )
    beat_220 = {
        "turn_metadata": {
            "beat_id": 220,
            "scene_title": "Alexandria Federal Annex",
            "location_id": "loc_alexandria_federal_hearing_room",
            "in_world_timestamp": "2027-01-25T10:30:00Z",
            "in_world_day_label": "Monday, Jan 25, 2027 | 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 30 minutes",
            "calendar_check": "Advances monotonically +20h30m from 2027-01-24T14:00:00Z (Beat 219) to 2027-01-25T10:30:00Z; grounded inside Alexandria's Federal USPTO/USDA Interagency Hearing Room.",
            "why_cut_here": "Executes a razor-sharp HBO midpoint escalation ('no, and worse!'): even after unshielded Examiner Patricia Lindholm rebukes Kellerman for hiding Fletcher's Virginia order and credits Vivienne's prior art, Kellerman weaponizes USDA's Emergency Pathogen-Alkaloid Continuity Rule using Mill Creek's very brine contamination to demand immediate federal custodial quarantine over Alderbrook's beds!",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne, Clara, Brooks, and Galloway want Examiner Lindholm to dismiss Order 27-BS-14 outright for prior art and unclean hands; Kellerman and Pritchard invoke federal USDA Emergency Continuity statutes to force a federal quarantine seal over Alderbrook regardless of criminal fault.",
                    "what_if_they_fail": "Examiner Lindholm locks Alderbrook's self-funded cold-frames under federal USDA quarantine until Jan 31, putting Vivienne's life work and Kew's Feb 2 bench on a razor edge.",
                    "why_now": "DOJ criminal verification is still 72 hours out, leaving Kellerman one lethal statutory trap on the table right now.",
                },
                "value_charge_flip": "federal_momentum: clean_hands_advantage -> statutory_continuity_trap",
                "active_opposition_and_clock": "Examiner Patricia Lindholm holding midday recess before her 2:45 PM ruling; 6 days remaining to Jan 31 federal deadline.",
                "someone_behaves_badly": "Diane Kellerman shamelessly cites Mill Creek's own potassium-chloride brine contamination, caused by Piedmont's own freight contractor, as empirical proof that wild red vervain is collapsing and demands federal quarantine over Vivienne's private beds.",
            },
            "core_problem": "Non-corrupt federal administrative statutes can be turned into weapons by cynical litigators faster than criminal DOJ labs can file indictments.",
            "pressure_and_dilemma": "Examiner Patricia Lindholm is wholly unshielded and strictly bound by federal USDA Continuity statutes, meaning Damian cannot bend her mind and Vivienne cannot simply disprove Mill Creek's brine contamination when it actually happened.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_WITH_KEW_HEIR),
            "who_knows_what": {
                "npc_patricia_lindholm": {
                    "knows": [
                        "Diane Kellerman omitted Magistrate Fletcher's Jan 15 criminal brine freeze from her original petition, which visibly angers Lindholm",
                        "Isabel Morales's Monday front page links Simon Pritchard's Thames & Solent to both Dominion and Bayshore, yet DOJ has not yet returned a formal criminal indictment",
                        "USDA Emergency Continuity Rule 14-C mandates protective custodial quarantine whenever an endangered strategic alkaloid wild population suffers confirmed chemical contamination and no open public germplasm deposit exists",
                    ],
                    "falsely_believes": [
                        "That Vivienne Hargrave is keeping her breeding data wholly private rather than open to public federal germplasm deposit"
                    ],
                    "hides": [
                        "Deep professional loathing for corporate lawyers who poison a watershed and then wave federal safety codes over the aftermath"
                    ],
                    "must_not_know": [
                        "Vampire biology, hereditary vervain compulsion immunity, or Halvorsen Manor's supernatural nature"
                    ],
                },
                "npc_diane_kellerman": {
                    "knows": [
                        "Isabel's 6 AM five-paper exposé killed her bid for immediate summary patent assignment",
                        "Triggering USDA Emergency Continuity Rule 14-C still forces Lindholm by statute to lock Vivienne's Alderbrook beds under federal quarantine while buying Pritchard six more days",
                    ],
                    "falsely_believes": [
                        "That Vivienne's pride will never allow her to surrender private exclusivity into an open public germplasm commons"
                    ],
                    "hides": [
                        "Sharp sting under Examiner Lindholm's icy rebuke over omitting Magistrate Fletcher's Virginia order"
                    ],
                    "must_not_know": [
                        "That Clara is already formulating a USPTO Section 102 Transatlantic Open-Prior-Art Botanical Commons pairing Vivienne's logs with Beatrice's 1864 Kew folio"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Examiner Lindholm respected her fifteen-year Cambridge notebooks and rebuked Kellerman hard",
                        "Kellerman just twisted Friday's criminal brine dump into a statutory Continuity Rule trap demanding federal quarantine over Alderbrook's heated beds",
                    ],
                    "falsely_believes": [
                        "That Examiner Lindholm will still throw out the Continuity Rule motion after lunch on common sense alone"
                    ],
                    "hides": [
                        "Blazing outrage watching Simon Pritchard sit unblinking beside Kellerman while their own creek poison gets cited as a bio-security emergency"
                    ],
                    "must_not_know": [
                        "That Lindholm's hands are statutorily tied until DOJ confirms criminal wire attribution or an open public germplasm deposit exists"
                    ],
                },
            },
            "cause_and_effect": "Beat 219 (Isabel's 6 AM exposé hit Washington while Galloway warned DOJ needs 72 more hours) -> Because Kellerman counters Isabel's headline and Fletcher's brine referral by invoking USDA Emergency Continuity Rule 14-C over Mill Creek's very contamination -> Examiner Lindholm recesses until 2:45 PM with statutory federal quarantine hanging directly over Alderbrook Hall.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_patricia_lindholm",
                    "obvious_cliche_reaction": "Be either a corrupt Washington stooge in Pritchard's pocket or a heroic judge who immediately dismisses everything on speechifying.",
                    "original_chosen_reaction": "Rebuke Kellerman ice-cold for omitting Magistrate Fletcher's Virginia order, credit Vivienne's prior-art science plainly, AND sternly warn both sides that USDA Continuity Rule 14-C still binds her bench absent a DOJ indictment or public germplasm deposit.",
                    "new_light_reframe": "Creates a brilliant, realistic institutional obstacle straight out of *The Wire* or *Succession*.",
                    "voice_fingerprint_check": "Crisp, unadorned federal administrative-law precision.",
                },
                {
                    "character_id": "npc_diane_kellerman",
                    "obvious_cliche_reaction": "Collapse defensively when Isabel's five-paper exposé hits the bench.",
                    "original_chosen_reaction": "Concede immediate patent assignment without blinking and pivot surgically onto USDA Emergency Continuity Rule 14-C, turning Friday's brine contamination itself into her statutory clamp.",
                    "new_light_reframe": "Delivers a genuinely chilling, smart corporate-law midpoint turn.",
                    "voice_fingerprint_check": "Surgical Washington regulatory-bar poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred fifty-six straight zero-compulsion beats intact; wholly motionless beside Henrik while unshielded Examiner Lindholm weighs statutory law.",
                    "whole_life_pressure": "Watching cynical regulatory judo corner Vivienne's self-funded beds while DOJ lags seventy-two hours behind.",
                    "sensory_perceptions": {
                        "sight": "Unshielded Examiner Patricia Lindholm's red fountain pen tapping sharply against Federal Code Volume Fourteen.",
                        "hearing": "Kellerman invoking USDA Continuity Rule 14-C with icy bureaucratic polish.",
                        "touch_and_kinesthetics": "Cool laminated courtroom rail steady beneath open palms.",
                        "smell": "Floor wax, wool coats, and printer toner.",
                        "taste": "Dry courthouse air.",
                    },
                    "triggered_memories": ["Hannah Greer invoking federal Rivers Act preemption in Season 2's midpoint strike."],
                    "emotions": {
                        "surface_emotion": "Ice-calm tactical attention",
                        "hidden_underlying_emotion": "Sharp admiration for Examiner Lindholm's integrity even as Kellerman exploits the statutory loophole",
                    },
                    "needs": ["Spot the exact statutory phrase Lindholm just dropped ('no open public germplasm deposit')"],
                    "intentions": "Watch Lindholm's recess closely and track Beatrice Ashworth's reaction in the rear pew.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_patricia_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded federal administrative impartiality refusing both corporate dishonesty and emotional shortcuts.",
                    "whole_life_pressure": "Two afternoon agricultural patent appeals stacked behind Docket 27-BS-14 on her Alexandria calendar.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's fifteen worn Cambridge and Goochland breeding binders stacked neat beside Julian Brooks's dual assay.",
                        "hearing": "Kellerman pivoting smoothly onto Continuity Rule 14-C without flinching at her rebuke.",
                        "touch_and_kinesthetics": "Heavy red fountain pen resting crisp across federal statute.",
                        "smell": "Paper toner and lemon cough drop.",
                        "taste": "Lemon lozenge.",
                    },
                    "triggered_memories": ["Enforcing federal quarantine strictly by statute in Iowa three winters ago until clean documentation cleared."],
                    "emotions": {
                        "surface_emotion": "Glacial judicial crispness",
                        "hidden_underlying_emotion": "Genuine disgust at Piedmont's dirty hands tempered by iron respect for written federal code",
                    },
                    "needs": ["Write an airtight afternoon interim order that blocks private patent theft yet honors USDA Continuity Rule 14-C"],
                    "intentions": "Take midday recess and return at 2:45 PM with a strict six-day quarantine order pending DOJ confirmation or open public germplasm deposit.",
                    "internal_monologue": "Kellerman hid a state criminal freeze from my bench, and Miss Morales's morning paper makes Thames and Solent smell like bilge water. Yet Rule Fourteen-C is black-letter federal code: contaminated wild beds plus zero public germplasm deposit mandates temporary quarantine until DOJ confirms or public deposit clears.",
                },
                {
                    "character_id": "npc_diane_kellerman",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded Washington regulatory focus executing Simon Pritchard's exact midpoint contingency.",
                    "whole_life_pressure": "Keeping Simon Pritchard calm beside her while Isabel sits ten feet away taking verbatim notes.",
                    "sensory_perceptions": {
                        "sight": "Lindholm flipping straight to Rule 14-C's statutory quarantine clause.",
                        "hearing": "Vivienne's sharp intake of breath across the oak aisle.",
                        "touch_and_kinesthetics": "Cool stainless water glass resting beside her tabbed federal binder.",
                        "smell": "Wool and leather briefcase polish.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Drafting the Continuity Rule fallback at midnight after seeing Isabel's Delaware source inquiries."],
                    "emotions": {
                        "surface_emotion": "Razor-smooth regulatory poise",
                        "hidden_underlying_emotion": "Cold triumph watching Rule 14-C hook directly onto Lindholm's strict adherence to code",
                    },
                    "needs": ["Secure Lindholm's temporary USDA quarantine seal at 2:45 PM to squeeze Vivienne and Beatrice both"],
                    "intentions": "Hold Rule 14-C cleanly on the record and let Simon Pritchard work Beatrice in the corridor after lunch.",
                    "internal_monologue": "Lindholm hates us, which does not matter one bit when black-letter Rule Fourteen-C forces her hand. Lock Alderbrook's beds until Sunday five PM, and watch how fast Kent starts reconsidering Simon's cheque.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Blazing Tidewater pride colliding with cold federal administrative machinery.",
                    "whole_life_pressure": "Thinking of her heated cold-frames back in Goochland with USDA compliance officers waiting on Lindholm's call.",
                    "sensory_perceptions": {
                        "sight": "Simon Pritchard sitting silent and tailored behind Kellerman without a flicker of shame.",
                        "hearing": "Examiner Lindholm naming USDA Emergency Continuity Rule 14-C aloud.",
                        "touch_and_kinesthetics": "Fingers pressed taut against her worn Cambridge binder spine.",
                        "smell": "Courthouse varnish and dry winter air.",
                        "taste": "Bitter tension.",
                    },
                    "triggered_memories": ["Standing in her kitchen Friday morning rushing out with Henrik's iron bar to save Mill Creek's wild roots from Piedmont's brine."],
                    "emotions": {
                        "surface_emotion": "Controlled white-hot anger",
                        "hidden_underlying_emotion": "Cold dread realizing federal statute may lock her own life's work for six days off Piedmont's own crime",
                    },
                    "needs": ["Keep her voice razor-clear so Lindholm never mistakes anger for evasion"],
                    "intentions": "Highlight her fifteen-year notebooks and wait through recess for 2:45 PM.",
                    "internal_monologue": "They poisoned Mill Creek's wild ditch Friday, and Monday morning they cite that exact contamination under federal code to lock my heated beds. If I live to be a hundred, I will never forget this room.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded archival brilliance catching the single open escape hatch inside Lindholm's own statutory citation.",
                    "whole_life_pressure": "Glancing back toward Beatrice Ashworth's stern posture in the rear bench beside Dr. Finch.",
                    "sensory_perceptions": {
                        "sight": "Examiner Lindholm underlining the phrase 'absent open public germplasm deposit' right across her bench pad.",
                        "hearing": "Galloway muttering low beside Margaret Fenwick over federal timing.",
                        "touch_and_kinesthetics": "Silver fountain pen hovering crisp over her yellow legal pad.",
                        "smell": "Old oak and wool.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Reading USPTO Section 102 public prior-art clauses on Sunday night while packing for Alexandria."],
                    "emotions": {
                        "surface_emotion": "Alert, electric steadiness",
                        "hidden_underlying_emotion": "Sudden fierce clarity spotting the exact phrase that can dismantle both Rule 14-C and corporate patents forever",
                    },
                    "needs": ["Survive Lindholm's 2:45 PM interim order cleanly and bring Beatrice and Vivienne together over USPTO Section 102"],
                    "intentions": "Note Lindholm's exact statutory wording before the 2:45 PM gavel falls.",
                    "internal_monologue": "Wait a second. Examiner Lindholm just handed us the key without even meaning to: Rule Fourteen-C only clamps private exclusivity where no open public germplasm deposit exists. Pair Vivienne's logs with Beatrice's eighteen sixty-four Kew sheet in an open transatlantic commons and Piedmont's patent dies forever.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Steady permanent Bramwell Sheriff focus guarding home ground while everyone is in Alexandria.",
                    "whole_life_pressure": "Tracking down the Roanoke freight driver listed on invoice R-4418 alongside Virginia State Police.",
                    "sensory_perceptions": {
                        "sight": "State Police fax confirming freight driver Dennis Halstead's Roanoke address matching invoice R-4418.",
                        "hearing": "Quiet Channel One county dispatch humming across snowy Bramwell.",
                        "touch_and_kinesthetics": "Warm steering wheel rolling past Halvorsen's quiet springhouse trailhead.",
                        "smell": "Snowmelt and patrol-car coffee.",
                        "taste": "Diner coffee.",
                    },
                    "triggered_memories": ["Logging Friday's cloudy brine jars cleanly onto Channel One at dawn."],
                    "emotions": {
                        "surface_emotion": "Calm Blue Ridge resolve",
                        "hidden_underlying_emotion": "Satisfaction helping State Police locate the exact driver who hauled Piedmont's brine drums",
                    },
                    "needs": ["Get State Police to serve the Roanoke freight driver cleanly for Galloway's DOJ packet"],
                    "intentions": "Coordinate with Roanoke State Police while keeping Bramwell's 396 public acres and Vault One spotless.",
                    "internal_monologue": "Vault One double-bolted, springhouse snow untouched, and State Police just pulled the Roanoke driver's name off invoice R-four-four-one-eight. Hold the line in Alexandria, folks; Virginia is closing the back door.",
                    "offscreen_activity": "Back in Virginia, Sheriff Cole Harlan coordinates with State Police to locate and subpoena the Roanoke freight driver named on Thames & Solent invoice R-4418.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. ALEXANDRIA FEDERAL HEARING ROOM - MORNING\n\n"
                "Isabel's blazing five-paper Monday front page sits beside fifteen worn Cambridge breeding notebooks before Senior Interagency Examiner PATRICIA LINDHOLM, fifty-three, sharp and wholly unshielded. VIVIENNE HARGRAVE, JULIAN BROOKS, MARGARET FENWICK, INVESTIGATOR GALLOWAY, and unshielded CLARA face DIANE KELLERMAN, DR. MARCUS ALDRIDGE, and SIMON PRITCHARD while Damian and HENRIK sit motionless in row one ahead of DR. ALISTAIR FINCH and BEATRICE ASHWORTH.\n\n"
                "PATRICIA LINDHOLM\n"
                "Before you utter one word of rebuttal, Counselor Kellerman, explain why your original federal petition omitted Magistrate Boyd Fletcher's January fifteenth Virginia criminal brine-sabotage order AND failed to disclose that Thames and Solent Maritime Credit holds distressed bond exposure tied to two prior litigations against this county! "
                + sc("W", "person_or_agent", "npc_patricia_lindholm", 50, {"location": "alexandria_federal_hearing_room", "age": 53, "role": "senior_interagency_uspto_usda_biosecurity_examiner", "vervain_protected": False, "emotional": "glacial_federal_impartiality -> sharp_procedural_rebuke"}, "Unshielded Senior Examiner Patricia Lindholm rebukes Diane Kellerman hard for omitting Fletcher's Virginia brine freeze and Thames & Solent's financial conflict")
                + "\n\n"
                "DIANE KELLERMAN\n"
                "My apologies for any procedural oversight, Examiner; Piedmont withdraws our motion for immediate summary patent assignment today, recognizing Dr. Hargrave's fifteen-year notebooks and Mr. Brooks's assay require full review. However, turn cleanly to USDA Emergency Pathogen-Alkaloid Continuity Rule Fourteen-C.\n\n"
                "VIVIENNE HARGRAVE\n"
                "You are joking! You dumped potassium-chloride brine into Mill Creek's wild beds Friday, got barred off Bramwell County by Magistrate Fletcher for criminal sabotage, and now you cite your own creek poisoning to lock my self-funded glasshouse?\n\n"
                "DIANE KELLERMAN\n"
                "Regardless of unindicted local allegations still awaiting Department of Justice verification, Examiner, Mr. Raymond Cho's own certified state report confirms acute chemical contamination across Mill Creek's wild Verbena sanguinea watershed! Under mandatory federal Rule Fourteen-C, where wild strategic alkaloid beds suffer verified ecological compromise and zero open public germplasm deposit exists, this agency MUST impose immediate custodial quarantine over the sole surviving frost-hardy propagation beds until federal adjudication closes Sunday at five PM!\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Examiner Lindholm, Virginia State Police already matched those broken brine drums straight to Thames and Solent's Washington freight escrow; give federal labs seventy-two hours before letting a criminal petitioner lock an innocent botanist's beds!\n\n"
                "PATRICIA LINDHOLM lowers her red fountain pen slowly, staring ice-cold at Kellerman, then grimly across at Vivienne and Clara.\n\n"
                "PATRICIA LINDHOLM\n"
                "Clever regulatory cynicism, Counselor, and unfortunately for this room, Rule Fourteen-C is written in plain mandatory English. Absent either a confirmed federal DOJ indictment disqualifying petitioner OR an irrevocable open public germplasm deposit extinguishing private bottleneck risk, statute ties this bench. Midday recess until two-forty-five sharp for my interim order. "
                + sc("M", "person_or_agent", "npc_clara", 25, {"knowledge_gained": "lindholm_rule_14c_quarantine_extinguished_by_open_public_germplasm_deposit_or_doj_indictment"}, "Clara catches Examiner Lindholm's exact statutory escape hatch inside USDA Continuity Rule 14-C")
                + "\n\n"
                "In the rear pew, BEATRICE ASHWORTH exchanges one grave, razor-clear glance with Dr. Alistair Finch."
            )
        },
        "player_handoff": {
            "active_dilemma": "Even after rebuking Diane Kellerman's dirty hands, unshielded Examiner Patricia Lindholm's hands are tied by mandatory USDA Continuity Rule 14-C, threatening an immediate federal quarantine seal over Alderbrook Hall at 2:45 PM.",
            "prompt": "Return to Alexandria's Federal Hearing Room at 2:45 PM Monday afternoon beside unshielded Clara, Vivienne, and Henrik as Examiner Patricia Lindholm delivers her brutal six-day federal quarantine order and Simon Pritchard makes his move in the marble corridor.",
        },
    }

    return [
        (move_217, beat_217),
        (move_218, beat_218),
        (move_219, beat_219),
        (move_220, beat_220),
    ]


def _build_chunk_16_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 221-224 (The Six-Day Quarantine Order, Warm Skin Beneath January Snow, The Open-Prior-Art Counterstroke, Two Clocks in the Snow)."""

    # =========================================================================
    # BEAT 221: The Six-Day Quarantine Order (Monday, Jan 25, 2027 | 2:45 PM)
    # =========================================================================
    move_221 = (
        "Four hours and fifteen minutes later at two-forty-five cold Monday afternoon back "
        "inside Alexandria's Federal USPTO and USDA Interagency Hearing Room as heavy clouds "
        "darken the Potomac skyline beyond the tall windows, I sit utterly still in row one "
        "beside Henrik with both hands flat on the rail and zero compulsion across one hundred "
        "and fifty-seven consecutive beats. Watching unshielded Senior Interagency Examiner "
        "Patricia Lindholm step back onto the bench holding her freshly stamped six-day interim "
        "quarantine order, I track Vivienne Hargrave's rigid pride and keep one eye on Simon "
        "Pritchard turning smoothly toward Beatrice Ashworth the exact second the gavel falls."
    )
    beat_221 = {
        "turn_metadata": {
            "beat_id": 221,
            "scene_title": "The Six-Day Quarantine Order",
            "location_id": "loc_alexandria_federal_hearing_room",
            "in_world_timestamp": "2027-01-25T14:45:00Z",
            "in_world_day_label": "Monday, Jan 25, 2027 | 2:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h15m from 2027-01-25T10:30:00Z (Beat 220) to 2027-01-25T14:45:00Z; grounded inside Alexandria's Federal Hearing Room and marble corridor.",
            "why_cut_here": "Delivers the genuine Season 4 Act II midpoint blow: non-corrupt Examiner Patricia Lindholm rejects Shenandoah's patent theft yet seals Alderbrook's self-funded cold-frames under a six-day USDA custodial quarantine until Sunday Jan 31 at 5 PM, handing Pritchard fresh leverage to needle Beatrice Ashworth.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Examiner Lindholm enforces statutory USDA quarantine pending either DOJ criminal confirmation or an irrevocable public germplasm deposit; Simon Pritchard presses Beatrice Ashworth in the corridor to reconsider his £1.2M Kent roof cheque.",
                    "what_if_they_fail": "On Sunday Jan 31 at 5 PM, federal compulsory licensing strips Alderbrook's winter cultivar out of Vivienne's hands AND Kew invokes Clause Nine reversion on Feb 2.",
                    "why_now": "USDA compliance marshals are already rolling down Route Six to place federal quarantine seals on Alderbrook's cold-frame doors before sunset.",
                },
                "value_charge_flip": "alderbrook_custody: threatened -> federally_quarantined",
                "active_opposition_and_clock": "6-day federal USDA Cold-Frame Quarantine Order expiring Sunday Jan 31 at 5:00 PM + Feb 2 Crown Bench + Kew Reversion Petition.",
                "someone_behaves_badly": "Simon Pritchard steps smoothly across Beatrice Ashworth's path in the federal corridor, reminding her silkily that American courts just locked Vivienne's glasshouse anyway while his £1.2M Kent cheque stays warm.",
            },
            "core_problem": "Honest administrative law just locked Vivienne's self-funded cold-frames behind federal quarantine seals off the very creek contamination Piedmont engineered.",
            "pressure_and_dilemma": "Waiting passively for DOJ wire labs risks losing Alderbrook before Sunday 5 PM, yet opening Vivienne's fifteen-year breeding notebooks into public federal germplasm requires Vivienne and Beatrice to give up private exclusivity forever.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_WITH_KEW_HEIR),
            "who_knows_what": {
                "npc_patricia_lindholm": {
                    "knows": [
                        "She formally denied Shenandoah's immediate patent assignment while imposing an Emergency Six-Day USDA Cold-Frame Custodial Quarantine Order through Sunday Jan 31 at 5:00 PM",
                        "She wrote two explicit statutory exits into her order: (1) confirmed DOJ felony attribution disqualifying Piedmont, OR (2) an irrevocable USPTO Section 102 open public germplasm deposit extinguishing private bottleneck risk",
                    ],
                    "falsely_believes": [
                        "That both sides will simply wait for Richmond DOJ labs rather than build a voluntary transatlantic open germplasm deposit inside five days"
                    ],
                    "hides": [
                        "Quiet respect for Vivienne Hargrave's composure accepting an infuriating statutory freeze without yelling at the bench"
                    ],
                    "must_not_know": [
                        "Vampire biology or hereditary vervain lore"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "USDA marshals are sealing her self-funded Alderbrook cold-frame doors under federal quarantine through Sunday Jan 31 at 5:00 PM",
                        "Examiner Lindholm explicitly cited an irrevocable open public germplasm deposit as a clean statutory cure",
                    ],
                    "falsely_believes": [
                        "That giving up private breeding exclusivity over fifteen years of Cambridge work feels like surrendering her family's last wall"
                    ],
                    "hides": [
                        "Raw, aching fury watching federal law lock her cold-frames while Simon Pritchard strolls free out into the marble hall"
                    ],
                    "must_not_know": [
                        "That Sheriff Harlan and State Police are already closing in on the Roanoke freight driver from invoice R-4418"
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Examiner Lindholm just locked Alderbrook's heated beds under six-day federal quarantine despite spotless prior art and Isabel's morning five-paper exposé",
                        "Simon Pritchard just tried again in the corridor to dangle his £1.2M Kent roof grant over her head",
                    ],
                    "falsely_believes": [
                        "That American patent politics may force her to invoke Clause Nine Kew reversion on February 2 unless Clara and Vivienne propose something far bolder than standard litigation"
                    ],
                    "hides": [
                        "Cold fury at Simon Pritchard daring to follow her down a federal corridor"
                    ],
                    "must_not_know": [
                        "That Clara is already drafting a Transatlantic Open-Prior-Art Botanical Commons pairing Vivienne's logs with Sheet K-1864-VIII"
                    ],
                },
            },
            "cause_and_effect": "Beat 220 (Kellerman triggered mandatory USDA Continuity Rule 14-C using Mill Creek's own brine contamination) -> Because Examiner Lindholm seals Alderbrook's beds under a six-day federal quarantine order through Jan 31 while naming public germplasm deposit as a clean statutory cure -> Vivienne absorbs the brutal midpoint sting while Clara locks onto the exact open-prior-art counterstroke that can unite Vivienne and Beatrice by Wednesday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Break down in tears outside the courtroom blaming Damian for not compelling Patricia Lindholm.",
                    "original_chosen_reaction": "Stand dry-eyed and iron-spined as Lindholm's gavel drops, sharply reject Margaret Fenwick's rushed appeal talk, and tell Clara quietly she needs one night in Bramwell snow to weigh what opening fifteen years of breeding logs truly costs.",
                    "new_light_reframe": "Honors Vivienne's monumental dignity and sets up her real, deeply earned choice in Beat 223.",
                    "voice_fingerprint_check": "Dry, flinty Tidewater scientist discipline.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Slap Simon Pritchard across the face in the federal corridor.",
                    "original_chosen_reaction": "Tell Pritchard in clipped, lethal Kent English that his £1.2M cheque still smells of potassium chloride, then warn Clara coldly she has forty-eight hours to show Kent a real statutory cure before February second.",
                    "new_light_reframe": "Maintains razor-sharp adult tension from both Pritchard and Beatrice simultaneously.",
                    "voice_fingerprint_check": "Ice-dry Linnean Society command.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred fifty-seven straight zero-compulsion beats intact; feels the real sting of watching an honest friend's life's work locked under federal plastic without touching one unshielded mind.",
                    "whole_life_pressure": "Knowing five days remain until Sunday Jan 31 at 5 PM and six days until Feb 2.",
                    "sensory_perceptions": {
                        "sight": "Examiner Lindholm's heavy brass stamp landing crimson on the six-day USDA quarantine order.",
                        "hearing": "Simon Pritchard's smooth City-of-London voice murmuring beside Beatrice's elbow outside the oak doors.",
                        "touch_and_kinesthetics": "Cold mahogany rail beneath calm, empty hands.",
                        "smell": "Floor wax, damp winter wool, and bitter air.",
                        "taste": "Dry tension.",
                    },
                    "triggered_memories": ["Watching U.S. Marshals lock Vivienne's Fourth Seal box into federal escrow on Season 2's midpoint Tuesday."],
                    "emotions": {
                        "surface_emotion": "Steely, unruffled poise",
                        "hidden_underlying_emotion": "Sharp protective anger kept tightly channeled into breaking Pritchard strictly through daylight law",
                    },
                    "needs": ["Get Clara, Henrik, and Vivienne safely back west through the snow and build Clara's open-prior-art counterstroke"],
                    "intentions": "Watch Pritchard's corridor gambit cleanly without stepping into Beatrice's space and escort Vivienne and Clara west.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_patricia_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Strict adherence to black-letter USDA code paired with quiet disdain for Piedmont's tactics.",
                    "whole_life_pressure": "Moving onto her three-thirty afternoon appeal docket with zero tolerance for courtroom theater.",
                    "sensory_perceptions": {
                        "sight": "Vivienne Hargrave absorbing the quarantine order dry-eyed and upright.",
                        "hearing": "Kellerman whispering briskly to Simon Pritchard behind the defense table.",
                        "touch_and_kinesthetics": "Cool wooden gavel striking cleanly once.",
                        "smell": "Ink and lemon lozenge.",
                        "taste": "Tart lemon.",
                    },
                    "triggered_memories": ["Seeing honest farmers outlast corporate lobbyists by using public federal prior-art rules."],
                    "emotions": {
                        "surface_emotion": "Crisp federal authority",
                        "hidden_underlying_emotion": "Quiet hope that Dr. Hargrave and Miss Reid actually read sentence three of her statutory cure",
                    },
                    "needs": ["Keep her docket airtight against federal circuit reversal while leaving the lawful open-germplasm door wide open"],
                    "intentions": "Read the six-day quarantine order plainly, highlight both statutory exits, and adjourn until Sunday Jan 31.",
                    "internal_monologue": "Six-day custodial quarantine through Sunday five PM, patent assignment denied, and I practically underlined open public germplasm deposit in bright red ink. Let us see whether Bramwell reads the statute.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Tidewater pride absorbing a brutal institutional hit without cracking in front of Simon Pritchard.",
                    "whole_life_pressure": "USDA compliance marshals locking her heated Alderbrook cold-frames before dusk while her four fresh stone courses stand in winter rain.",
                    "sensory_perceptions": {
                        "sight": "Yellow quarantine notice carbon resting cold beside her fifteen worn breeding binders.",
                        "hearing": "Pritchard's silky voice offering Beatrice £1.2 million ten feet away.",
                        "touch_and_kinesthetics": "Leather binder corners pressing crisp against dry palms.",
                        "smell": "Courthouse polish and wet wool.",
                        "taste": "Bitter iron calm.",
                    },
                    "triggered_memories": ["Standing over burnt glasshouse iron two months ago swearing nobody would ever own her garden again."],
                    "emotions": {
                        "surface_emotion": "Dry-eyed iron stillness",
                        "hidden_underlying_emotion": "Fierce internal struggle over whether giving fifteen years of private breeding into public commons saves Alderbrook or costs her last sanctuary",
                    },
                    "needs": ["Think clearly overnight in Bramwell without anyone pressuring her choice"],
                    "intentions": "Accept the interim order cleanly and drive west to Bramwell to examine Clara's open-prior-art strategy.",
                    "internal_monologue": "Federal plastic over my heated beds until Sunday five PM, and Lindholm's cleanest exit means putting fifteen years of my Cambridge notebooks into open public prior art forever. Give me one quiet night in Virginia snow to weigh that.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought Kent pride doubly alarmed watching federal agencies seal Alderbrook anyway.",
                    "whole_life_pressure": "Six days to February 2's Compliance Bench and April's £420,000 Kent glasshouse roof deadline.",
                    "sensory_perceptions": {
                        "sight": "Simon Pritchard stepping smoothly across the marble hall holding his Savile Row lapel.",
                        "hearing": "Lindholm's gavel sealing Alderbrook's beds until Sunday 5 PM.",
                        "touch_and_kinesthetics": "Plain silver vervain tin gripped tight inside her tweed pocket.",
                        "smell": "Cold marble and expensive cologne.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Dr. Edmund Ashworth's 1864 Kew Codicil warning against private commercial monopoly on either ocean."],
                    "emotions": {
                        "surface_emotion": "Ice-cold English scorn toward Pritchard",
                        "hidden_underlying_emotion": "Sober alarm that American courts just proved why Kew's Clause Nine exists",
                    },
                    "needs": ["Cut Pritchard off cleanly and demand a real transatlantic statutory answer from Clara and Vivienne within forty-eight hours"],
                    "intentions": "Reject Pritchard again on marble and tell Clara she will listen once more Wednesday morning at eleven-twenty.",
                    "internal_monologue": "American courts just put federal locks on Dr. Hargrave's beds off Piedmont's own creek poisoning, and Simon Pritchard hovers like a crow over my rafters. Clara Reid gets Wednesday morning at eleven-twenty to put a real transatlantic cure on oak.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded strategic clarity locking straight onto Examiner Lindholm's open-germplasm exit clause.",
                    "whole_life_pressure": "Holding Vivienne's trust, Beatrice's 48-hour clock, and Margaret Fenwick's seven houses together through dark winter snow.",
                    "sensory_perceptions": {
                        "sight": "Damian meeting her eyes across the aisle with steady, unshaken calm across 157 clean turns.",
                        "hearing": "Beatrice slicing Simon Pritchard down in two crisp English sentences.",
                        "touch_and_kinesthetics": "Highlighted copy of USPTO Section 102 tucked tight inside her coat.",
                        "smell": "Cold marble and wet wool.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Deeding 312 timber acres into Bramwell's public waterworks so Richmond could never hold the town hostage again."],
                    "emotions": {
                        "surface_emotion": "Clear-eyed archival steel",
                        "hidden_underlying_emotion": "Fierce conviction that turning private scarcity into public transatlantic prior art beats Simon Pritchard forever",
                    },
                    "needs": ["Draft the Transatlantic Open-Prior-Art Botanical Commons with Julian Brooks and Vivienne before Wednesday morning"],
                    "intentions": "Accept Beatrice's Wednesday 11:20 AM sitting calmly and take Vivienne back west through the snow.",
                    "internal_monologue": "We beat Catherine Caldwell by giving three hundred twelve timber acres to Bramwell's waterworks so no banker could ever foreclose on them. Now we beat Simon Pritchard by giving eighteen sixty-four Kew and Alderbrook's breeding lineage to open transatlantic prior art so no corporation on earth can ever patent a single leaf.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Dogged ex-prosecutor grit racing straight back to Richmond DOJ offices the second Lindholm's gavel falls.",
                    "whole_life_pressure": "Driving down I-95 in sleet to press the Assistant U.S. Attorney on Sheriff Harlan's newly located Roanoke freight driver.",
                    "sensory_perceptions": {
                        "sight": "Windshield wipers sweeping wet sleet across dark highway asphalt.",
                        "hearing": "Sheriff Cole Harlan confirming State Police just served the Roanoke freight driver cleanly.",
                        "touch_and_kinesthetics": "Cold steering wheel gripped steady with both hands.",
                        "smell": "Wet highway grit and steel-thermos vervain tea.",
                        "taste": "Bitter herbal tea.",
                    },
                    "triggered_memories": ["Running down Dean Carver on Old Mill Creek Bridge cleanly without cutting one statutory corner."],
                    "emotions": {
                        "surface_emotion": "Grim operational focus",
                        "hidden_underlying_emotion": "Fierce satisfaction knowing the Roanoke driver is about to flip on Marcus Aldridge before Friday",
                    },
                    "needs": ["Lock the Roanoke driver's federal proffer and Thames & Solent escrow match by Wednesday night"],
                    "intentions": "Spend Tuesday inside Richmond DOJ forensics labs pushing the wire match straight onto Friday's arrest docket.",
                    "internal_monologue": "Lindholm gave them six days of federal plastic, and Sheriff Harlan just handed State Police the exact Roanoke driver who hauled Pritchard's blue brine drums. Forty-eight hours in Richmond labs, and Simon Pritchard's Savile Row suit meets federal cuffs.",
                    "offscreen_activity": "Investigator Martin Galloway races south to Richmond DOJ labs after Sheriff Harlan and State Police serve a subpoena on the Roanoke freight driver from invoice R-4418.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. ALEXANDRIA FEDERAL HEARING ROOM - AFTERNOON\n\n"
                "Dark Potomac clouds press against tall windows. PATRICIA LINDHOLM stamps her crimson interim order sharp before VIVIENNE HARGRAVE, unshielded CLARA, JULIAN BROOKS, MARGARET FENWICK, DIANE KELLERMAN, SIMON PRITCHARD, HENRIK, and Damian, while DR. ALISTAIR FINCH and BEATRICE ASHWORTH rise in the rear pew.\n\n"
                "PATRICIA LINDHOLM\n"
                "Interim ruling on Docket Twenty-Seven-B-S-Fourteen. First, Piedmont Bio-Ventures' request for immediate patent assignment is DENIED; Dr. Hargrave's fifteen-year breeding logs and Miss Morales's verified conflict reporting preclude summary private title. Second, however, under mandatory USDA Emergency Continuity Rule Fourteen-C, Mill Creek's confirmed wild brine contamination requires an immediate Six-Day Federal Cold-Frame Custodial Quarantine over Alderbrook Hall's heated propagation beds through Sunday, January thirty-first at five PM sharp. That quarantine lifts early ONLY upon confirmed federal DOJ criminal disqualification OR an irrevocable USPTO Section One-Zero-Two open public germplasm deposit extinguishing private bottleneck risk. Court recessed! "
                + sc("N", "rule_or_effect", "trg_federal_alderbrook_biosecurity_preemption", 75, {"activation_status": "firing", "intensity_level": "six_day_usda_cold_frame_custodial_quarantine_through_jan_31_5pm"}, "Examiner Patricia Lindholm seals Vivienne's Alderbrook cold-frames under a six-day federal USDA custodial quarantine order through Jan 31 at 5 PM", trigger_id="trg_federal_alderbrook_biosecurity_preemption")
                + "\n\n"
                "Gavel cracks crisp. VIVIENNE HARGRAVE lifts her fifteen worn notebooks dry-eyed and iron-spined.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Six days of federal plastic over my own four stone courses because Piedmont poisoned Mill Creek, and USDA marshals already driving down Route Six to tag my latch. Save the rushed circuit-appeal chatter, Margaret; give me one quiet night in Virginia snow to weigh what Section One-Zero-Two really asks of fifteen winters of my work.\n\n"
                "MARGARET FENWICK\n"
                "Take tonight cleanly, Vivienne. Not one of our seven houses will push your hand, and Julian is already printing every technical requirement of federal germplasm deposit for morning.\n\n"
                "Out by the double doors, SIMON PRITCHARD steps smoothly across BEATRICE ASHWORTH's sleeve.\n\n"
                "SIMON PRITCHARD\n"
                "See how quickly American regulators lock private cold-frames anyway, Dr. Ashworth? Six days until Sunday five PM, winter rain still hitting Kent's eighteen-forties rafters, and my one-point-two-million-pound Kent roof cheque stays remarkably warm.\n\n"
                "BEATRICE ASHWORTH\n"
                "Step out of my path, Mr. Pritchard. Your cheque still reeks of potassium chloride and five-thousand-dollar porch bribes, and I would sooner glaze Kent in tin sheets than touch Thames and Solent capital. Still, Miss Reid, he is right about one unpleasant fact: American courts just sealed your beds anyway.\n\n"
                "CLARA\n"
                "Then listen to Examiner Lindholm's exact third sentence, Dr. Ashworth: an irrevocable open public germplasm deposit kills both Rule Fourteen-C AND every corporate patent on earth forever. Eleven-twenty Wednesday morning inside Founders' Archive; let Vivienne, Julian, and me lay our answer across oak."
            )
        },
        "player_handoff": {
            "active_dilemma": "Examiner Lindholm sealed Vivienne's self-funded Alderbrook cold-frames under six-day federal USDA quarantine through Sunday Jan 31 at 5 PM, leaving Clara forty-eight hours to convince both Vivienne and Beatrice to build an irrevocable Transatlantic Open-Prior-Art Botanical Commons.",
            "prompt": "Spend Tuesday night upstairs in Halvorsen Manor's firelit bedroom with unshielded Clara after driving west past federal quarantine tags on Alderbrook's gate, ahead of Wednesday morning's pivotal 11:20 AM Archive sitting.",
        },
    }

    # =========================================================================
    # BEAT 222: Warm Skin Beneath January Snow (Tuesday, Jan 26, 2027 | 10:45 PM)
    # [NON-GRAPHIC SOFT-EROTIC ADULT SENSUAL PROSE -- 50% HALF #2 | 158 ZERO-COMPULSION STREAK]
    # =========================================================================
    move_222 = (
        "Thirty-two hours later at ten-forty-five quiet Tuesday night upstairs in Halvorsen "
        "Manor's firelit bedroom after driving west past yellow USDA quarantine tags flapping "
        "on Vivienne's Alderbrook gates and spending all of Tuesday drafting transatlantic "
        "prior-art clauses beside Julian Brooks while Henrik patrols our snowy springhouse "
        "trail below, I hang my dark wool coat inside the oak wardrobe behind one hundred and "
        "fifty-eight consecutive zero-compulsion beats. Crossing slowly to unshielded Clara "
        "beside the warm stone hearth with zero swagger and zero shortcuts taken on Patricia "
        "Lindholm or Simon Pritchard, I lift both gentle hands to cup her warm cheeks and admit "
        "softly that watching yellow federal plastic locked onto a friend's glasshouse tested "
        "every old impatient instinct in my blood."
    )
    beat_222 = {
        "turn_metadata": {
            "beat_id": 222,
            "scene_title": "Warm Skin Beneath January Snow",
            "location_id": "loc_halvorsen_manor_upstairs_bedroom",
            "in_world_timestamp": "2027-01-26T22:45:00Z",
            "in_world_day_label": "Tuesday, Jan 26, 2027 | 10:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "32 hours",
            "calendar_check": "Advances monotonically +32h from 2027-01-25T14:45:00Z (Beat 221) to 2027-01-26T22:45:00Z; grounded upstairs in Halvorsen Manor's firelit bedroom after Tuesday's drafting day.",
            "why_cut_here": "Delivers the non-graphic soft-erotic adult sensual prose half of Chunk 16's 50/50 adult intimacy balance right after Season 4 Act II's harshest midpoint setback, deepening Damian and unshielded Clara's earned emotional-sensual bond at 158 straight zero-compulsion beats before Wednesday's breakthrough.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants honest refuge from the ache of watching federal plastic seal Alderbrook while holding 158 clean turns; Clara wants to meet his unarmored vulnerability with unhurried, consenting sensual closeness before tomorrow's 11:20 AM gamble.",
                    "what_if_they_fail": "Old cynicism creeps back when lawful craft absorbs hard institutional blows.",
                    "why_now": "Tuesday night sits between Monday's quarantine setback and Wednesday morning's Transatlantic Open-Prior-Art Commons proposal.",
                },
                "value_charge_flip": "midpoint_bruise: aching_restraint -> deep_chosen_sensual_anchor",
                "active_opposition_and_clock": "5 days left on USDA Alderbrook quarantine (Jan 31 5 PM) + 7 days to Feb 2 Crown Bench & Kew Reversion Petition.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Choosing real human patience over supernatural shortcuts hurts most when cynical enemies use lawful technicalities to lock down someone you respect.",
            "pressure_and_dilemma": "Tomorrow asks Vivienne Hargrave to release fifteen years of private breeding into open transatlantic prior art and asks Beatrice Ashworth to trust American stewardship; tonight offers the warmth that makes that patience worth every mile.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_WITH_KEW_HEIR),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian kept all 158 consecutive beats wholly free of compulsion even watching unshielded Examiner Patricia Lindholm lock Vivienne's beds and Simon Pritchard smirk in the corridor",
                        "Vivienne spent Tuesday afternoon quietly checking every page of Clara's draft Transatlantic Open-Prior-Art Botanical Commons and agreed to bring her final answer at 11:20 AM tomorrow",
                    ],
                    "falsely_believes": [
                        "That Beatrice Ashworth will sign onto the Transatlantic Open-Prior-Art Botanical Commons without demanding a permanent governance seat on the Rotating Council"
                    ],
                    "hides": [
                        "Quiet tenderness feeling how honestly Damian confesses when restraint actually stings"
                    ],
                    "must_not_know": [
                        "That Beatrice plans to demand an equal Eighth Transatlantic Seat on the Rotating Council tomorrow morning",
                        "That Kellerman and Pritchard are drafting an emergency 48-hour federal seed-transfer motion",
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "The 84-acre springhouse trail stays quiet under heavy snow while his scarred left shoulder aches in the cold",
                        "Sheriff Harlan texted that State Police brought the Roanoke freight driver in for questioning tonight",
                    ],
                    "falsely_believes": [
                        "That once DOJ indicts Aldridge and Pritchard on Friday, federal quarantine lifts immediately without another corporate stunt"
                    ],
                    "hides": [
                        "Quiet awe watching Damian and Clara anchor each other through every storm"
                    ],
                    "must_not_know": [
                        "Kellerman's secret emergency 48-hour seed-transfer petition to a private Maryland bio-contractor"
                    ],
                },
            },
            "cause_and_effect": "Beat 221 (Examiner Lindholm sealed Alderbrook's beds under six-day federal quarantine while Pritchard taunted Beatrice in the corridor) -> Because Damian and Clara meet that midpoint bruise with unhurried, unarmored sensual presence across 158 clean turns -> Both enter Wednesday morning's 11:20 AM Archive sitting wholly grounded for the Open-Prior-Art Counterstroke.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Reassure him with empty platitudes that everything will magically work out tomorrow.",
                    "original_chosen_reaction": "Validate honestly how maddening those yellow federal tags looked on Vivienne's latch, remind him that sitting beside unshielded Lindholm and Pritchard with empty hands proved who he really is, and draw him into slow, warm, consenting sensuality.",
                    "new_light_reframe": "Grounds non-graphic soft-erotic intimacy in real shared stakes and mutual adult parity.",
                    "voice_fingerprint_check": "Warm, direct, unhurried Clara cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred fifty-eight consecutive zero-compulsion beats intact; lingering sting of seeing yellow USDA plastic on Alderbrook melting cleanly under Clara's unshielded warmth.",
                    "whole_life_pressure": "Five days left until Sunday Jan 31's federal quarantine cutoff and seven days until Feb 2.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight warming the curve of Clara's cheek and dark knit slipping gently off her shoulder.",
                        "hearing": "Soft oak crackle in the hearth and snow hushing dark glass.",
                        "touch_and_kinesthetics": "Warm skin beneath patient palms along her waist and ribs, steady pulse beneath his lips along her unshielded throat.",
                        "smell": "Cedar smoke, clean linen, and rain-fresh winter night.",
                        "taste": "Warmth of her mouth and soft salt.",
                    },
                    "triggered_memories": ["Standing on Beat One's wet limestone steps ten weeks ago never imagining honest stillness could feel richer than control."],
                    "emotions": {
                        "surface_emotion": "Tender, unhurried devotion",
                        "hidden_underlying_emotion": "Profound quiet peace knowing his restraint is no longer a rule held over him, simply the man he chose to become",
                    },
                    "needs": ["Hold unshielded Clara close without rush or shadow before Wednesday's battle"],
                    "intentions": "Meet her unhurried caresses in complete patient restraint.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sovereign unshielded devotion completely anchored in 158 straight zero-compulsion turns.",
                    "whole_life_pressure": "Tomorrow morning's 11:20 AM Archive sitting with Vivienne, Beatrice Ashworth, and Dr. Alistair Finch.",
                    "sensory_perceptions": {
                        "sight": "Amber hearthlight softening Damian's dark eyes as tension leaves his shoulders.",
                        "hearing": "His slow, steady exhale warming the side of her neck.",
                        "touch_and_kinesthetics": "His warm palms curving steady along her waist and spine as his lips trace unhurriedly down her jaw and collarbone.",
                        "smell": "Cedar woodsmoke and dark wool.",
                        "taste": "Warmth against her lips.",
                    },
                    "triggered_memories": ["Looking across Alexandria Hearing Room Four at Damian sitting motionless with empty hands while Simon Pritchard smirked."],
                    "emotions": {
                        "surface_emotion": "Luminous, unhurried tenderness",
                        "hidden_underlying_emotion": "Fierce, quiet certainty choosing every honest inch of this man and this home",
                    },
                    "needs": ["Draw Damian completely out of courtroom frustration into warm skin, steady breath, and chosen closeness"],
                    "intentions": "Initiate slow, consensual, non-graphic sensual intimacy beside the hearth until morning.",
                    "internal_monologue": "One hundred and fifty-eight straight turns, even staring at yellow federal plastic on Vivienne's glasshouse latch while unshielded Simon Pritchard stood six feet away. Tonight there are no judges, no arbitrageurs, and no brass shields between us, only warm skin and chosen ground.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Deep scholarly resolve weighing fifteen years of private craft against permanent public freedom.",
                    "whole_life_pressure": "Checking her fifteen worn Cambridge and Goochland breeding binders page by page inside Halvorsen's east guest room.",
                    "sensory_perceptions": {
                        "sight": "Her 2012-2027 germination logs resting open beside Clara's draft Transatlantic Open-Prior-Art Botanical Commons.",
                        "hearing": "Winter snow tapping softly against guest-wing glass.",
                        "touch_and_kinesthetics": "Cool silver fountain pen resting steady between sap-stained fingers.",
                        "smell": "Old ink, linen paper, and bitter vervain tea.",
                        "taste": "Hot black tea.",
                    },
                    "triggered_memories": ["Watching Bramwell Crossing deed 312 timber acres into permanent public waterworks so no Richmond shark could ever hold them hostage again."],
                    "emotions": {
                        "surface_emotion": "Grave, clear-eyed resolve",
                        "hidden_underlying_emotion": "Quiet liberation realizing open science kills pharmaceutical monopoly forever while keeping Alderbrook's soil wholly hers",
                    },
                    "needs": ["Confirm every breeding lineage line is accurate before releasing her notebooks into open transatlantic prior art tomorrow"],
                    "intentions": "Sign Clara's draft at eleven-twenty tomorrow morning on equal footing with Beatrice Ashworth.",
                    "internal_monologue": "Give fifteen years of private genetics into open transatlantic prior art so neither Piedmont nor any patent shark on earth can ever lock my glasshouse again. Thomas Hargrave and Evelyn Reid would both approve.",
                    "offscreen_activity": "In Halvorsen Manor's east guest room, Vivienne Hargrave verifies her fifteen-year breeding logs and resolves to open them into Clara's Transatlantic Open-Prior-Art Botanical Commons tomorrow morning.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\n"
                "Soft January snow hushes dark panes while oak logs glow warm inside the stone hearth. Unshielded CLARA leans effortlessly into Damian's cupped palms, lifting both warm hands to unfasten the top of his dark linen collar with dry, radiant tenderness.\n\n"
                "CLARA\n"
                "Let it sting honestly, Damian. Seeing yellow federal plastic taped onto Vivienne's own stone gate after Piedmont poisoned our creek would test a saint, never mind a man who spent a century winning every table by force. Yet look what you actually did inside Alexandria Hearing Room Four: unshielded Patricia Lindholm on the bench, unshielded Simon Pritchard six feet away, and one hundred fifty-eight straight turns without reaching once for a shortcut. Come here.\n\n"
                "Her fingertips glide warmly into the dark hair at his nape as she rises gently onto her toes, drawing his mouth down to hers in a slow, lingering kiss rich with quiet heat and chosen ease.\n\n"
                "CLARA\n"
                "Slow down, love. Keep your hands warm right along my waist and ribs while this soft knit slips off my shoulder. Henrik is watching the snowy springhouse road, Vivienne is reading every word of our prior-art draft across the hall, and every federal stamp in Washington can wait behind frost until sunrise. Right now I want only your lips moving unhurriedly along my jaw and throat while the fire stays low.\n\n"
                "Amber hearthlight glides softly across warm skin as Damian's mouth traces in patient restraint from her lips along the curve of her neck down to the steady pulse above her collarbone, every caress unhurried and gentle while her breath warms his cheek and her palms slide slowly down his spine. "
                + sc("M", "person_or_agent", "pc_damian", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "grounded_150_beat_parity -> anchored_158_beat_sensual_devotion"}, "Damian releases Alexandria's quarantine sting into unhurried, patient closeness beside unshielded Clara across 158 clean turns")
                + sc("M", "person_or_agent", "npc_clara", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "luminous_earned_calm -> deep_chosen_sensual_certainty"}, "Unshielded Clara meets Damian in unhurried, consenting sensual warmth ahead of Wednesday's breakthrough")
                + "\n\n"
                "CLARA\n"
                "Right there. Stay wholly close against me while winter snow seals Mill Creek quiet outside our shutters. Zero brass lockets resting cold between us, zero hollow parlor games, zero shortcuts left between two stubborn adults who built a real home worth guarding. Only warm skin, steady breath, your lips lingering softly along my collarbone, your fingers sliding gently through my hair, and chosen ground. Hold me close until morning.\n\n"
                "Her mouth finds his again in slow, deep warmth as hearthlight softens the curve of her shoulder and he draws her gently across the pale linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Grounded by 158 unbroken zero-compulsion turns, Damian, Clara, and Vivienne enter Founders' Archive Reading Room at 11:20 AM Wednesday to unveil the Transatlantic Open-Prior-Art Botanical Commons before Beatrice Ashworth and Dr. Alistair Finch.",
            "prompt": "Step into Founders' Archive Reading Room at 11:20 AM Wednesday morning beside unshielded Clara, Vivienne, Henrik, Julian Brooks, and Rotating Chair Margaret Fenwick to lay the Open-Prior-Art Counterstroke squarely in front of Beatrice Ashworth and Graham Pinckney.",
        },
    }

    # =========================================================================
    # BEAT 223: The Open-Prior-Art Counterstroke (Wednesday, Jan 27, 2027 | 11:20 AM)
    # =========================================================================
    move_223 = (
        "Twelve hours and thirty-five minutes across the fade-to-black to eleven-twenty bright "
        "Wednesday morning inside Founders' Archive Reading Room beside Vault Two's untouched "
        "dormant seed vial and County Asset Tag four-oh-nine, I stand quietly behind Henrik "
        "with open hands and zero compulsion across one hundred and fifty-nine consecutive "
        "beats. Watching unshielded Clara, Dr. Vivienne Hargrave, and Chief Conservation Chemist "
        "Julian Brooks lay the draft Transatlantic Open-Prior-Art Botanical Commons squarely "
        "between Beatrice Ashworth's eighteen sixty-four Kew Herbarium folio and Rotating Chair "
        "Margaret Fenwick's gavel while Graham Pinckney listens live on speakerphone, I hold "
        "steady to see what exact price Kent names before signing."
    )
    beat_223 = {
        "turn_metadata": {
            "beat_id": 223,
            "scene_title": "The Open-Prior-Art Counterstroke",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-01-27T11:20:00Z",
            "in_world_day_label": "Wednesday, Jan 27, 2027 | 11:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 35 minutes",
            "calendar_check": "Advances monotonically +12h35m from 2027-01-26T22:45:00Z (Beat 222) to 2027-01-27T11:20:00Z; grounded inside Founders' Archive Reading Room.",
            "why_cut_here": "Delivers Season 4 Act II's brilliant non-coercive institutional reversal: Vivienne voluntarily pairs her 15-year Cambridge logs with Beatrice's 1864 Kew Sheet K-1864-VIII into an irrevocable USPTO Section 102 Transatlantic Open-Prior-Art Botanical Commons, killing private alkaloid patents AND USDA Rule 14-C quarantine forever, yet Beatrice drives a hard, grounded adult bargain demanding an equal Eighth Permanent Seat on the Rotating Council, detonating fresh Charleston friction!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Vivienne, and Brooks want Beatrice Ashworth to co-deposit Sheet K-1864-VIII into an irrevocable USPTO Section 102 Open-Prior-Art Commons breaking Washington's quarantine; Beatrice agrees on science YET demands Ashworth Herbarium of Kent receive an equal Eighth Permanent Seat on the Rotating Council before her ink dries.",
                    "what_if_they_fail": "Without Beatrice's co-signature, Kew's Feb 2 reversion claim stays hostile; admitting Kent without 7-0 American ratification fractures Graham Pinckney's Charleston coalition.",
                    "why_now": "Four days remain until Sunday Jan 31's federal quarantine cutoff and six days until Feb 2's Crown Compliance Bench.",
                },
                "value_charge_flip": "strategic_invention: federal_trap -> brilliant_commons_with_steep_governance_price",
                "active_opposition_and_clock": "4 days to Jan 31 federal USDA quarantine cutoff + 6 days to Feb 2 Crown Bench & Eighth-Seat ratification battle.",
                "someone_behaves_badly": "Graham Pinckney explodes straight over speakerphone refusing to hand England an equal eighth seat on the Rotating Council while Eleanor Marsh tartly points out seven American houses cannot claim transatlantic prior art while locking Kew out the door.",
            },
            "core_problem": "The smartest non-coercive weapon against corporate patent monopoly (open transatlantic prior art) forces a historic institutional cost: sharing rotating governance across the Atlantic with an Eighth House.",
            "pressure_and_dilemma": "Rejecting Beatrice's Eighth Seat keeps Charleston happy yet leaves Kew's Feb 2 reversion trigger cocked; supporting the Eighth Seat unites Kent and Alderbrook against Washington yet risks fracturing the newly minted Rotating Seven-House Council.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_WITH_KEW_HEIR),
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "By voluntarily releasing her 15-year Cambridge cold-frame breeding lineage alongside Beatrice's 1864 Kew Sheet K-1864-VIII into an irrevocable USPTO Section 102 Open-Prior-Art Botanical Commons deposited jointly with USDA National Plant Germplasm, Kew Gardens, and the Rotating Council, NO pharmaceutical corporation on earth can ever patent Verbena sanguinea hyemalis",
                        "Her Alderbrook soil, four self-funded stone courses, and private glasshouse remain 100% hers with zero debt",
                    ],
                    "falsely_believes": [
                        "That once the Open-Prior-Art Commons hits Examiner Patricia Lindholm's desk Friday morning, Diane Kellerman has no procedural weapon left"
                    ],
                    "hides": [
                        "Deep, quiet pride turning fifteen years of lonely frost notebooks into an unpatentable shield for both continents"
                    ],
                    "must_not_know": [
                        "That Diane Kellerman and Simon Pritchard are already drafting an emergency 48-hour federal seed-transfer petition to haul Vivienne's quarantined beds into a private Maryland bio-lab before DOJ arrests land"
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Clara and Vivienne's Transatlantic Open-Prior-Art Botanical Commons satisfies every scientific and moral principle Dr. Edmund Ashworth wrote into the 1864 Kew Codicil",
                        "Demanding an equal Eighth Permanent Seat on the Rotating Transatlantic Council (with equal dues, zero veto over American wharves, and mutual heritage-craft fellowship funding) lets her withdraw Clause Nine reversion with honor while keeping Kent inside the council",
                    ],
                    "falsely_believes": [
                        "That Graham Pinckney's loud explosion is pure stubbornness rather than real political pressure from Charleston trustees"
                    ],
                    "hides": [
                        "Quiet exhilaration realizing this Open-Prior-Art Commons gives her Kent herbarium permanent transatlantic scholarly standing that unlocks clean UK National Heritage matching grants without taking a penny of dirty corporate cash"
                    ],
                    "must_not_know": [
                        "That Simon Pritchard's federal seed-transfer motion is about to hit Alexandria tonight"
                    ],
                },
                "npc_graham_pinckney": {
                    "knows": [
                        "Vivienne and Beatrice just drafted a preliminary Open-Prior-Art Commons that kills Washington's patent grab cleanly",
                        "Beatrice made her final Kew withdrawal contingent on admitting Ashworth Herbarium of Kent as an equal Eighth Rotating Seat by February 2",
                    ],
                    "falsely_believes": [
                        "That admitting an English house onto the Rotating Council is the thin edge of London reclaiming colonial oversight over Charleston Wharf Fourteen"
                    ],
                    "hides": [
                        "Grudging respect for how smart Clara's Section 102 open-prior-art weapon actually is"
                    ],
                    "must_not_know": [
                        "That Galloway's DOJ wire lab just matched Pritchard's escrow and flipped the Roanoke freight driver"
                    ],
                },
            },
            "cause_and_effect": "Beat 222 (Damian and Clara anchored 158 zero-compulsion turns while Vivienne finalized her breeding logs) -> Because Vivienne and Clara unveil the USPTO Section 102 Transatlantic Open-Prior-Art Botanical Commons and Beatrice counter-offers to withdraw Kew reversion in exchange for an equal Eighth Rotating Seat -> Both botanists initial the preliminary commons draft cleanly while triggering an immediate 7-house vs. 8-house constitutional clash ahead of tonight's twin Act II curtain shocks.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Reluctantly give up her notebooks as a martyr while asking Damian to protect her.",
                    "original_chosen_reaction": "Lay all fifteen Cambridge notebooks cleanly onto oak with blazing pride ('No corporation can ever patent what belongs to open transatlantic science, and my stone walls stay mine').",
                    "new_light_reframe": "Turns generosity and open craft into the sharpest strategic weapon in Season 4.",
                    "voice_fingerprint_check": "Commanding, unsentimental Tidewater-Cambridge clarity.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Withdraw her 1864 Kew petition unconditionally out of warm gratitude.",
                    "original_chosen_reaction": "Initial the preliminary Open-Prior-Art Commons immediately with real respect, then state crisply that withdrawing Clause Nine permanently requires admitting Ashworth Herbarium of Kent as an equal Eighth Rotating Seat with equal dues and zero veto over American wharves.",
                    "new_light_reframe": "Honors Beatrice's institutional pride and fuels a rich, realistic Act III governance crisis.",
                    "voice_fingerprint_check": "Crisp, exact Kent scientist-negotiator cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred fifty-nine consecutive zero-compulsion beats intact; genuine delight watching an open-science jujitsu throw disarm a forty-million-dollar corporate patent without a single forced mind.",
                    "whole_life_pressure": "Watching Graham Pinckney and Eleanor Marsh collide over Beatrice's Eighth Seat demand with six days left to Feb 2.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's silver fountain pen and Beatrice's steel nib both initialing the preliminary Transatlantic Open-Prior-Art Commons draft.",
                        "hearing": "Graham Pinckney's sharp Lowcountry protest rattling Margaret Fenwick's speakerphone.",
                        "touch_and_kinesthetics": "Hands tucked calm behind his back beside Henrik.",
                        "smell": "Fresh ink, cedar shelves, and winter pine.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Deeding 312 timber acres to Bramwell's waterworks in Season 1 so no banker could ever weaponize scarcity again."],
                    "emotions": {
                        "surface_emotion": "Dry, bright admiration",
                        "hidden_underlying_emotion": "Quiet exhilaration seeing pure open craft outmaneuver both Washington lobbyists and old rivalries",
                    },
                    "needs": ["Keep the preliminary Commons protected until Friday's Alexandria filing while letting the Rotating Council wrestle honestly with Seat Eight"],
                    "intentions": "Stand steady beside Henrik and Clara as Alistair Finch logs the preliminary Commons onto the Phase Two docket.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Sovereign Tidewater mastery choosing open craft over defensive hoarding.",
                    "whole_life_pressure": "Four days left on USDA quarantine over her heated cold-frames back in Goochland.",
                    "sensory_perceptions": {
                        "sight": "Her fifteen leather breeding notebooks resting side by side with Beatrice's 1864 Kew Herbarium Sheet K-1864-VIII.",
                        "hearing": "Julian Brooks explaining USPTO Section 102 public prior-art preclusion crisply to Alistair Finch.",
                        "touch_and_kinesthetics": "Cool silver pen steady as she initials the preliminary Commons margin.",
                        "smell": "Old leather bindings and fresh rag paper.",
                        "taste": "Crisp tea.",
                    },
                    "triggered_memories": ["Shaking Beatrice's gloved hand over steaming cold-frame glass four mornings ago."],
                    "emotions": {
                        "surface_emotion": "Luminous, unsentimental steel",
                        "hidden_underlying_emotion": "Deep freedom realizing Simon Pritchard can never patent one stem of open transatlantic science",
                    },
                    "needs": ["File the verified Open-Prior-Art Commons straight onto Examiner Patricia Lindholm's Alexandria desk before Sunday 5 PM"],
                    "intentions": "Initial the preliminary Commons beside Beatrice and push back mildly on Pinckney's knee-jerk Charleston alarm.",
                    "internal_monologue": "Fifteen winters of frost notes paired straight with Kent's eighteen sixty-four folio inside public USDA and Kew germplasm registries. Try patenting public prior art now, Simon Pritchard.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Linnean Society pride aligned cleanly with real transatlantic craft.",
                    "whole_life_pressure": "Securing genuine transatlantic scholarly standing that lets her Kent herbarium qualify cleanly for UK National Heritage roof matching grants.",
                    "sensory_perceptions": {
                        "sight": "Her own crisp black initials drying right beside Vivienne Hargrave's silver-nib signature.",
                        "hearing": "Graham Pinckney erupting over speakerphone while Eleanor Marsh tartly answers him.",
                        "touch_and_kinesthetics": "Plain silver specimen tin warm inside her tweed pocket.",
                        "smell": "Fresh ink and cedar wood.",
                        "taste": "Dry winter calm.",
                    },
                    "triggered_memories": ["Dr. Edmund Ashworth shipping live frost-hardy rhizomes across the Atlantic in 1864 hoping both coasts would guard them cleanly."],
                    "emotions": {
                        "surface_emotion": "Crisp, formidable poise",
                        "hidden_underlying_emotion": "Real warmth recognizing Vivienne and Clara just built something worthy of eighteen sixty-four",
                    },
                    "needs": ["Lock an equal Eighth Rotating Seat for Ashworth Herbarium of Kent before withdrawing Clause Nine reversion on Feb 2"],
                    "intentions": "Initial the preliminary Open-Prior-Art Commons cleanly while naming her firm governance condition for February 2.",
                    "internal_monologue": "An open transatlantic prior-art commons breaks Piedmont's patent forever AND earns Kew's authentic heritage grant match back in Kent cleanly. Now let Charleston chew on an equal Eighth Seat before February second.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded archival mastery executing the cleanest legal counterstroke of Season 4.",
                    "whole_life_pressure": "Navigating four days to Alexandria's Jan 31 cutoff and six days to Feb 2's eight-house ratification vote.",
                    "sensory_perceptions": {
                        "sight": "Both botanists' initials gleaming dry beside Julian Brooks's spectrometer appendix.",
                        "hearing": "Alistair Finch praising the elegance of USPTO Section 102 prior-art preemption.",
                        "touch_and_kinesthetics": "Warm parchment folio tucked solid beneath her palm.",
                        "smell": "Ink, cedar, and snow air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Examiner Patricia Lindholm underlining 'open public germplasm deposit' on her Alexandria bench pad two days ago."],
                    "emotions": {
                        "surface_emotion": "Radiant, focused poise",
                        "hidden_underlying_emotion": "Quiet exhilaration watching craft and openness turn the entire Season 4 board",
                    },
                    "needs": ["Get Margaret Fenwick to convene all seven houses on the Eighth Seat before Feb 2 while rushing the Commons toward Alexandria"],
                    "intentions": "Log the preliminary Open-Prior-Art Commons cleanly and invite Vivienne and Beatrice up to Halvorsen Manor's porch tonight to finalize technical appendices.",
                    "internal_monologue": "Vivienne and Beatrice both initialed the preliminary Commons, Section One-Zero-Two kills Piedmont's patent cold, and now seven American houses have six days to decide whether fear of England beats real transatlantic unity.",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine Oxford admiration watching uncoerced law solve a 163-year-old treaty riddle.",
                    "whole_life_pressure": "Managing Graham Pinckney's sharp Lowcountry backlash alongside Eleanor Marsh's procedural friction ahead of Feb 2.",
                    "sensory_perceptions": {
                        "sight": "Vivienne Hargrave and Beatrice Ashworth standing shoulder to shoulder over one shared parchment.",
                        "hearing": "Margaret Fenwick hammering her rotating gavel briskly over Charleston static.",
                        "touch_and_kinesthetics": "Silver fountain pen poised crisp over his Phase Two docket.",
                        "smell": "Old paper and chamomile-vervain.",
                        "taste": "Warm tisane.",
                    },
                    "triggered_memories": ["Unsealing the 1864 Kew Codicil beside Halvorsen's springhouse stone eight nights ago."],
                    "emotions": {
                        "surface_emotion": "Dry Oxford warmth",
                        "hidden_underlying_emotion": "Sober realism knowing an 8-house constitutional vote in six days will test every single coastal ego",
                    },
                    "needs": ["Record the preliminary Commons and issue formal Phase Two Eighth-Seat notice to all seven American houses"],
                    "intentions": "Enter both botanists' preliminary initials onto the Crown Bench record cleanly.",
                    "internal_monologue": "An open transatlantic prior-art commons extinguishing corporate monopoly AND USDA Rule Fourteen-C in one stroke. Truly magnificent craft. Now let us see whether Charleston and Baltimore survive six days of arguing over Seat Eight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_kellerman",
                    "entity_type": "human",
                    "unconscious_effects": "Desperate regulatory instinct reacting instantly when Simon Pritchard learns Richmond DOJ just flipped the Roanoke freight driver.",
                    "whole_life_pressure": "Filing an emergency 48-hour federal seed-transfer motion in Alexandria before Friday's DOJ arrest warrants land.",
                    "sensory_perceptions": {
                        "sight": "Emergency Transfer Motion 27-BS-14-M2 uploading straight onto Alexandria's electronic clerk portal.",
                        "hearing": "Simon Pritchard barking clipped instructions over an encrypted line from Georgetown.",
                        "touch_and_kinesthetics": "Fingers flying hard across a glowing laptop keyboard.",
                        "smell": "Stale office coffee and ozone.",
                        "taste": "Cold espresso.",
                    },
                    "triggered_memories": ["Hearing Patricia Lindholm warn about DOJ disqualification Monday afternoon."],
                    "emotions": {
                        "surface_emotion": "Ice-cold panic masked by speed",
                        "hidden_underlying_emotion": "Sharp dread knowing if DOJ arrests Aldridge Friday, moving Alderbrook's physical rootstock into a private Maryland bio-contractor vault is their very last card",
                    },
                    "needs": ["Secure a 48-hour emergency physical seed-transfer writ before Galloway's federal warrants drop"],
                    "intentions": "File Emergency Transfer Motion 27-BS-14-M2 citing 'winter cold-frame thermal failure risk' before 5 PM today.",
                    "internal_monologue": "The Roanoke driver flipped to State Police this morning. If we wait until Sunday five PM, Simon gets cuffed and Alderbrook walks free. Move the quarantined beds into our private Maryland contractor vault inside forty-eight hours before DOJ signs a warrant.",
                    "offscreen_activity": "Tipped off that State Police flipped the Roanoke freight driver, Diane Kellerman and Simon Pritchard file an emergency 48-hour Alexandria petition to physically relocate Vivienne's quarantined Alderbrook rootstock into a private Maryland bio-lab.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - MORNING\n\n"
                "Morning light brightens Vault Two's untouched herbarium glass. VIVIENNE HARGRAVE lays her fifteen Cambridge breeding notebooks right beside BEATRICE ASHWORTH's 1864 Kew Herbarium Sheet K-1864-VIII as unshielded CLARA, JULIAN BROOKS, MARGARET FENWICK, ELEANOR MARSH, DR. ALISTAIR FINCH, HENRIK, and Damian gather while GRAHAM PINCKNEY listens live on speaker.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Read Examiner Lindholm's third sentence again, Dr. Ashworth. Under USPTO Section One-Zero-Two AND USDA Rule Fourteen-C, if I voluntarily release my fifteen-year breeding lineage paired with your eighteen sixty-four Kew Herbarium Sheet into an irrevocable Transatlantic Open-Prior-Art Botanical Commons deposited jointly with the USDA National Plant Germplasm System, Kew Gardens, and this council, private bottleneck quarantine collapses AND no pharmaceutical syndicate on earth can EVER patent Verbena sanguinea hyemalis! My four stone courses and Alderbrook's soil stay wholly mine, and open science buries Simon Pritchard forever. "
                + sc("W", "object", "obj_transatlantic_open_prior_art_commons", 75, {"ownership_possession": "joint_alderbrook_ashworth_rotating_council", "spatial_location": "founders_archive_reading_room", "physical_condition": "preliminary_transatlantic_open_prior_art_commons_initialed_by_hargrave_and_ashworth"}, "Vivienne Hargrave and Beatrice Ashworth initial the preliminary Transatlantic Open-Prior-Art Botanical Commons pairing 1864 Kew prior art with 15 years of Alderbrook breeding")
                + "\n\n"
                "BEATRICE ASHWORTH studies Clara's crisp parchment three silent seconds, picks up her steel nib, and draws crisp black initials cleanly beside Vivienne's silver ink.\n\n"
                "BEATRICE ASHWORTH\n"
                "Brilliant, clean, and utterly faithful to Dr. Edmund Ashworth's eighteen sixty-four codicil. That preliminary commons earns my signature AND unlocks honest UK Heritage roof matching grants back in Kent without touching one dirty corporate penny. However, before I permanently withdraw Clause Nine Kew reversion on February second, understand my sole governance condition: Ashworth Herbarium of Kent enters this Rotating Council as an equal Eighth Permanent Transatlantic Seat, paying equal dues with zero veto over American wharves.\n\n"
                "GRAHAM PINCKNEY (V.O.)\n"
                "An equal EIGHTH seat for England?! Have you all lost your minds up in Virginia snow?! Charleston will NOT hand British trustees a permanent rotating vote on an American sanctuary council, Margaret!\n\n"
                "ELEANOR MARSH\n"
                "Stop shouting at the microphone, Graham! You cannot use Kent's eighteen sixty-four Herbarium Sheet to defeat Washington federal preemption on Friday and then slam the council door straight in Dr. Ashworth's face on Tuesday!\n\n"
                "MARGARET FENWICK\n"
                "Both of you, hold fire! I am calling an emergency full-council constitutional caucus ahead of February second. Until then, Clara, get Julian's technical appendices locked onto that Open-Prior-Art Commons tonight; four days left on Alexandria's clock!"
            )
        },
        "player_handoff": {
            "active_dilemma": "Vivienne and Beatrice both initialed the game-changing Transatlantic Open-Prior-Art Botanical Commons, yet Beatrice's demand for an equal Eighth Transatlantic Seat ignited an immediate clash between Graham Pinckney and Eleanor Marsh ahead of tonight's porch gathering.",
            "prompt": "Step out onto Halvorsen Manor's snow-dusted white-oak west portico at 9:40 PM Wednesday night beside unshielded Clara, Henrik, Vivienne, and Beatrice Ashworth as Sheriff Harlan, Martin Galloway, Isabel Morales, and Dr. Alistair Finch arrive with Season 4 Act II's twin curtain shocks.",
        },
    }

    # =========================================================================
    # BEAT 224: Two Clocks in the Snow (Wednesday, Jan 27, 2027 | 9:40 PM)
    # [SEASON 4 ACT II CURTAIN CLIFFHANGER | 160 CONSECUTIVE ZERO-COMPULSION BEATS!]
    # =========================================================================
    move_224 = (
        "Ten hours and twenty minutes later at nine-forty crisp Wednesday night out on Halvorsen "
        "Manor's snow-dusted white-oak west portico overlooking our three hundred twelve orange-"
        "staked municipal waterworks acres and eighty-four-acre north-orchard springhouse trail, "
        "I stand calmly beside unshielded Clara, Henrik, Vivienne Hargrave, and Beatrice Ashworth "
        "with open hands and zero compulsion across one hundred and sixty consecutive beats while "
        "two warm brass storm lanterns light the finalized technical appendices of our Transatlantic "
        "Open-Prior-Art Botanical Commons. Turning evenly as Sheriff Cole Harlan and Investigator "
        "Martin Galloway climb the snowy stairs directly ahead of a wind-flushed Isabel Morales "
        "and a sober Dr. Alistair Finch, I wait without flinching as Season Four's Act Two curtain "
        "ignites on both fronts."
    )
    beat_224 = {
        "turn_metadata": {
            "beat_id": 224,
            "scene_title": "Two Clocks in the Snow",
            "location_id": "loc_halvorsen_manor_west_portico",
            "in_world_timestamp": "2027-01-27T21:40:00Z",
            "in_world_day_label": "Wednesday, Jan 27, 2027 | 9:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 20 minutes",
            "calendar_check": "Advances monotonically +10h20m from 2027-01-27T11:20:00Z (Beat 223) to 2027-01-27T21:40:00Z; grounded on Halvorsen Manor's rebuilt white-oak west portico overlooking all 396 permanent public acres.",
            "why_cut_here": "Seals Season 4 Act II (Chunk 16, Beat 224) at an unbroken 160-beat zero-compulsion streak with twin high-wire Act III cliffhangers: (1) DOJ just cleared Galloway's brine-escrow trace AND flipped the Roanoke freight driver on Aldridge/Pritchard, triggering Kellerman's desperate 48-hour emergency petition to physically haul Vivienne's quarantined Alderbrook rootstock into a private Maryland bio-contractor vault before Friday arrests; AND (2) Finch delivers formal notice that Charleston and Baltimore have deadlocked over admitting Ashworth Herbarium as the Rotating Council's Eighth Equal Seat six days before February 2's Crown Compliance Bench!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Galloway and Harlan bring the federal DOJ criminal breakthrough; Isabel exposes Kellerman's desperate 48-hour emergency seed-transfer strike to move Alderbrook's rootstock into Maryland before Friday arrests; Dr. Alistair Finch delivers formal notice of the 7-house constitutional deadlock over Kent's Eighth Seat six days before Feb 2.",
                    "what_if_they_fail": "Private Maryland contractors physically strip Alderbrook's quarantined winter stock inside 48 hours OR the Rotating Council splits down the middle ahead of February 2's Compliance Bench.",
                    "why_now": "48 hours to block Kellerman's emergency Maryland seed-transfer strike, 4 days to Jan 31's federal quarantine ruling, and 6 days to Feb 2's Crown Compliance Bench!",
                },
                "value_charge_flip": "breakthrough_hope: commons_ready -> razor_48_hour_seed_race_and_eighth_seat_split",
                "active_opposition_and_clock": "48-hour emergency federal seed-transfer petition (Jan 29) + 4-day Jan 31 USDA quarantine ruling + 6-day Feb 2 Crown Compliance Bench & Eighth-Seat vote.",
                "someone_behaves_badly": "Isabel cuts off celebration cleanly, reminding everyone her five-paper press alert broke Kellerman's Maryland contractor shell while Galloway's federal wire was still printing, and Beatrice refuses to soften her Eighth Seat condition even with federal trucks threatening Alderbrook.",
            },
            "core_problem": "Cornered corporate syndicates strike hardest in the final forty-eight hours before federal handcuffs close, while historic allies still argue over constitutional sovereignty with six days left.",
            "pressure_and_dilemma": "Stopping Kellerman's 48-hour Maryland seed-transfer strike requires filing Vivienne and Beatrice's Transatlantic Open-Prior-Art Commons in Alexandria immediately, yet finalizing the permanent Commons requires resolving Charleston's fierce deadlock over Beatrice's Eighth Seat before February 2.",
            "active_triggers_and_rules_audit": _audit_triggers(
                EIGHT_WITH_KEW_HEIR,
                {
                    "trg_federal_alderbrook_biosecurity_preemption": (
                        "firing",
                        "Cornered by DOJ's flipped Roanoke driver and escrow match, Kellerman and Pritchard file an emergency 48-hour petition to physically transfer Alderbrook's quarantined cold-frame stock to a private Maryland bio-lab before Friday arrests.",
                    ),
                    "trg_1864_kew_eighth_house_reversion_claim": (
                        "firing",
                        "Six days before Feb 2's Crown Compliance Bench, Charleston and Baltimore deadlock over Beatrice Ashworth's demand for an equal Eighth Transatlantic Seat on the Rotating Council.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Richmond DOJ forensics just certified the wire match linking Thames & Solent's Washington escrow directly to Friday's brine drums",
                        "State Police flipped the subpoenaed Roanoke freight driver off invoice R-4418, who named Dr. Marcus Aldridge directly, putting federal arrest warrants onto Friday's docket",
                    ],
                    "falsely_believes": [
                        "That Examiner Lindholm will freeze any seed transfer automatically once she reads Friday's arrest warrants"
                    ],
                    "hides": [
                        "Deep satisfaction that his exiled Blue Ridge office and quiet $14 radiator just brought down a third transatlantic syndicate"
                    ],
                    "must_not_know": [
                        "Exact details of the eight-house constitutional charter dispute inside the Rotating Council"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Tipped off by the Roanoke driver's subpoena, Diane Kellerman and Simon Pritchard filed Emergency Transfer Motion 27-BS-14-M2 at 4:50 PM demanding immediate 48-hour physical relocation of Vivienne's quarantined Alderbrook rootstock into a private Maryland bio-contractor vault citing winter thermal risk",
                        "Her five-paper Atlantic bureau already matched the Maryland bio-contractor's LLC registered agent to a former Dominion Clearinghouse logistics director",
                    ],
                    "falsely_believes": [
                        "That Beatrice Ashworth is strictly a British botanical museum director rather than an 1864 treaty heir with hereditary vervain knowledge"
                    ],
                    "hides": [
                        "Quiet fierce admiration watching Bramwell Crossing never once blink under pressure across four seasons"
                    ],
                    "must_not_know": [
                        "Vampire biology or hereditary vervain compulsion immunity"
                    ],
                },
                "npc_alistair_finch": {
                    "knows": [
                        "Charleston's Graham Pinckney and Savannah's nervous board just deadlocked 3-3 with Annapolis, Baltimore, and Cape May over admitting Ashworth Herbarium of Kent as an equal Eighth Transatlantic Seat, leaving Bramwell Crossing's seventh voice and six days to resolve the tie before February 2",
                        "Damian Halvorsen has now achieved 160 straight zero-compulsion turns across Seasons 2, 3, and Season 4 Acts I-II",
                    ],
                    "falsely_believes": [
                        "That only an in-person seven-house plus Kent summit before February 2 can break Charleston's deadlock cleanly"
                    ],
                    "hides": [
                        "Quiet admiration for Damian, Clara, Vivienne, and Beatrice holding the line together under falling snow"
                    ],
                    "must_not_know": [
                        "What exact move Simon Pritchard will attempt if Friday's federal handcuffs arrive before Maryland trucks reach Alderbrook"
                    ],
                },
            },
            "cause_and_effect": "Beat 223 (Vivienne and Beatrice initialed the Open-Prior-Art Commons while Beatrice demanded an equal Eighth Rotating Seat) -> Because DOJ flips the Roanoke driver and matches Pritchard's escrow, triggering Kellerman's desperate 48-hour Maryland seed-transfer strike AND Finch delivers notice of the 3-3 coastal deadlock over Seat Eight -> Season 4 Act II closes at 160 unbroken zero-compulsion turns launching straight into Act III's twin race against 48-hour seed seizure and Feb 2's eight-house ratification!",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Immediately drop her Eighth Seat condition out of panic over Kellerman's 48-hour truck threat.",
                    "original_chosen_reaction": "Stand completely steady beside Vivienne in the Virginia snow: agree immediately to fly her sworn Sheet K-1864-VIII deposit straight into Alexandria tomorrow morning to stop Kellerman's Maryland trucks, while keeping her firm Eighth Seat governance call squarely on February 2's table.",
                    "new_light_reframe": "Proves Beatrice separates immediate solidarity against corporate thieves from serious constitutional negotiation.",
                    "voice_fingerprint_check": "Crisp, courageous Kent scientist integrity.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Vow to physically fight Maryland bio-trucks on Alderbrook's driveway.",
                    "original_chosen_reaction": "Flex his scarred Season 1 shoulder quietly under wool and observe cleanly that one hundred sixty uncompelled turns, 396 open public acres, and honest science brought every single enemy down to bare desperation.",
                    "new_light_reframe": "Anchors Season 4 Act II's close in earned Season 1-4 continuity and permanent real costs.",
                    "voice_fingerprint_check": "Quiet, grounded elder-brother steadiness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred sixty consecutive zero-compulsion beats complete across Seasons 2, 3, and Season 4 Acts I-II; wholly clear-headed and unarmored.",
                    "whole_life_pressure": "Forty-eight hours to block Maryland bio-trucks from Alderbrook, four days to Jan 31, and six days to break the 3-3 coastal deadlock over Seat Eight.",
                    "sensory_perceptions": {
                        "sight": "Snow drifting through warm brass lantern glow over 396 permanent public acres below Henrik's rebuilt white-oak rail.",
                        "hearing": "Isabel's rapid five-paper report beside Galloway's gruff DOJ confirmation and Finch's crisp English notice.",
                        "touch_and_kinesthetics": "Clara's warm gloved fingers resting light on his dark wool sleeve; both hands empty.",
                        "smell": "Fresh mountain snow, lantern oil, and cedar joinery.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing on Beat One's wet steps, Beat 64's rain, Beat 128's snow, Beat 192's homecoming, and Beat 208's springhouse lanterns."],
                    "emotions": {
                        "surface_emotion": "Razor-clear, unhurried readiness",
                        "hidden_underlying_emotion": "Deep quiet pride seeing honest craft drive Simon Pritchard down to his final desperate card",
                    },
                    "needs": ["Block Kellerman's 48-hour Maryland seed-transfer strike in Alexandria AND help forge an uncoerced 8-house accord before Feb 2"],
                    "intentions": "Stand beside Clara, Henrik, Vivienne, and Beatrice heading straight into Season 4 Act III.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Ex-prosecutor triumph tempered immediately by Isabel's 48-hour warning.",
                    "whole_life_pressure": "Keeping the Roanoke driver safely under State Police witness protection ahead of Friday's federal grand-jury warrants.",
                    "sensory_perceptions": {
                        "sight": "Two brass lanterns illuminating snow-dusted white oak and five steady faces.",
                        "hearing": "Isabel naming the Maryland bio-contractor's Dominion-era registered agent.",
                        "touch_and_kinesthetics": "Warm steel thermos tucked inside his heavy wool coat.",
                        "smell": "Cold snow and cedar.",
                        "taste": "Bitter vervain tea.",
                    },
                    "triggered_memories": ["Silencing his exiled office radiator for fourteen dollars and building airtight state chains."],
                    "emotions": {
                        "surface_emotion": "Gruff, razor-sharp focus",
                        "hidden_underlying_emotion": "Grim satisfaction knowing federal cuffs are forty-eight hours from Marcus Aldridge and Simon Pritchard",
                    },
                    "needs": ["Get DOJ's certified wire match straight to Examiner Patricia Lindholm tomorrow morning before Maryland trucks move"],
                    "intentions": "Deliver his DOJ breakthrough cleanly and pair straight up with Clara's morning Alexandria filing.",
                    "internal_monologue": "Roanoke driver flipped on Aldridge, wire lab matched Thames and Solent's Washington escrow, and Friday brings federal cuffs. Now we beat Kellerman's forty-eight-hour Maryland truck stunt tomorrow morning.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought investigative adrenaline running high as five Atlantic states prepare Thursday's lead.",
                    "whole_life_pressure": "Filing Thursday's 6 AM five-paper expose exposing the Maryland bio-contractor's Dominion Clearinghouse tie.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's eyes flashing steel at the mention of private Maryland bio-trucks.",
                        "hearing": "Sheriff Harlan confirming Goochland State Police have Alderbrook's iron gate logged on watch.",
                        "touch_and_kinesthetics": "Chilled fingers gripping her glowing bureau wire printouts.",
                        "smell": "Snowmelt and newsprint ink.",
                        "taste": "Cold mountain night.",
                    },
                    "triggered_memories": ["Breaking Dominion's arson wire in Season 2 and Hugh Albury's bail surrender in Season 3."],
                    "emotions": {
                        "surface_emotion": "Crisp, unsentimental urgency",
                        "hidden_underlying_emotion": "Fierce journalistic joy catching a cornered London syndicate red-handed one more time",
                    },
                    "needs": ["Put the Maryland bio-contractor's Dominion link onto five Atlantic front pages at 6 AM sharp"],
                    "intentions": "Drop Kellerman's 48-hour transfer filing cleanly and race back to her pressroom.",
                    "internal_monologue": "Cornered financiers always grab the physical asset before cuffs hit. My five-paper Thursday edition exposes their Maryland contractor's Dominion roots at six AM sharp, zero favors owed.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Blazing Tidewater steel now reinforced by genuine transatlantic solidarity with Beatrice Ashworth.",
                    "whole_life_pressure": "Four courses of self-funded Alderbrook stonework standing in winter dark with federal quarantine tags on her latch.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Ashworth stepping cleanly beside her shoulder without a trace of hesitation.",
                        "hearing": "Isabel naming a former Dominion logistics director behind the Maryland bio-lab.",
                        "touch_and_kinesthetics": "Finalized Open-Prior-Art Commons appendices clasped steady against her coat.",
                        "smell": "Winter snow and lantern oil.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Building four lime-and-stone courses out of burnt iron ash strictly on her own budget."],
                    "emotions": {
                        "surface_emotion": "Incandescent Tidewater composure",
                        "hidden_underlying_emotion": "Profound gratitude seeing Beatrice Ashworth stand shoulder-to-shoulder with her against Maryland trucks",
                    },
                    "needs": ["File the joint Open-Prior-Art Commons before Examiner Lindholm tomorrow morning to stop Maryland trucks dead"],
                    "intentions": "Stand beside Beatrice in Alexandria tomorrow morning while keeping Alderbrook's gate watched lawfully.",
                    "internal_monologue": "A former Dominion logistics shell wants forty-eight hours to haul my cold-frames into Maryland before DOJ cuffs Simon Pritchard. Not on my stone, and not with Beatrice Ashworth walking beside me into Alexandria tomorrow.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought Kent honor separating immediate solidarity against corporate thieves from serious constitutional bargaining.",
                    "whole_life_pressure": "Six days left to February 2's Compliance Bench and the 3-3 American coastal deadlock over Seat Eight.",
                    "sensory_perceptions": {
                        "sight": "Snow gilding 396 permanent public acres below Henrik's hand-mortised white-oak rail.",
                        "hearing": "Dr. Alistair Finch reporting the 3-3 coastal split over Kent's Eighth Seat.",
                        "touch_and_kinesthetics": "Plain silver specimen tin steady inside her tweed pocket.",
                        "smell": "Snow, cedar, and lantern smoke.",
                        "taste": "Crisp mountain night.",
                    },
                    "triggered_memories": ["Turning down Simon Pritchard's £1.2M Kent roof cheque on principle five nights ago."],
                    "emotions": {
                        "surface_emotion": "Iron Kent clarity",
                        "hidden_underlying_emotion": "Quiet admiration realizing Bramwell Crossing truly lives by open daylight",
                    },
                    "needs": ["Stop Kellerman's Maryland trucks dead tomorrow morning AND face Charleston cleanly before February 2"],
                    "intentions": "Commit her sworn Sheet K-1864-VIII deposit for Alexandria tomorrow while holding Seat Eight squarely on Feb 2's docket.",
                    "internal_monologue": "Tomorrow morning Vivienne and I stop Pritchard's Maryland trucks cold with open transatlantic science. Then Charleston and I settle Seat Eight face to face before February second.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded poise fully anchored across 160 consecutive zero-compulsion turns.",
                    "whole_life_pressure": "Forty-eight hours to crush Maryland's seed-transfer stunt, four days to Jan 31, and six days to break the 3-3 coastal tie over Seat Eight.",
                    "sensory_perceptions": {
                        "sight": "Damian standing calm and empty-handed beside Henrik's scarred shoulder beneath two warm storm lanterns.",
                        "hearing": "Sheriff Harlan's steady voice beside Galloway's quiet grit.",
                        "touch_and_kinesthetics": "Damian's warm wool sleeve solid under her gloved fingers.",
                        "smell": "Fresh January snow and lantern oil.",
                        "taste": "Clean winter night.",
                    },
                    "triggered_memories": ["Standing beneath these exact storm lanterns eight nights ago as Season 4 Act I closed."],
                    "emotions": {
                        "surface_emotion": "Luminous, unflinching clarity",
                        "hidden_underlying_emotion": "Deep quiet certainty heading into Season 4 Act III with zero shortcuts and fierce allies",
                    },
                    "needs": ["Drive straight to Alexandria at dawn with Vivienne, Beatrice, and Galloway's DOJ match, then break the 3-3 Seat Eight tie cleanly"],
                    "intentions": "Name both converging clocks plainly and step with Damian straight into Season 4 Act III.",
                    "internal_monologue": "One hundred and sixty consecutive turns without forcing one living mind. Forty-eight hours to kill Kellerman's Maryland seed-transfer strike before DOJ cuffs Pritchard Friday, and six days to break Charleston's three-to-three deadlock over Kent's Eighth Seat. Bring on Act Three.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned Rotating Chair determination fighting to pull Graham Pinckney and Savannah back to the table before February 2.",
                    "whole_life_pressure": "Working late-night calls between Annapolis, Charleston, Savannah, and Baltimore to break the 3-3 Eighth-Seat deadlock.",
                    "sensory_perceptions": {
                        "sight": "Six coastal charter ledgers stacked open beside her brass rotating gavel.",
                        "hearing": "Winter wind brushing Chesapeake glass.",
                        "touch_and_kinesthetics": "Warm Earl Grey mug resting beside her phone.",
                        "smell": "Hot tea and bitter vervain.",
                        "taste": "Earl Grey.",
                    },
                    "triggered_memories": ["Watching all seven houses vote 7-0 ten days ago once real proof hit oak."],
                    "emotions": {
                        "surface_emotion": "Crisp senatorial grit",
                        "hidden_underlying_emotion": "Quiet faith that once Bramwell and Kent crush Pritchard in Alexandria tomorrow, even Charleston will listen",
                    },
                    "needs": ["Summon all seven houses plus Beatrice Ashworth back to Bramwell by Sunday for the constitutional Eighth-Seat vote"],
                    "intentions": "Prepare the emergency Eight-House Transatlantic Charter amendment ahead of Monday's showdown.",
                    "internal_monologue": "Three to three with Bramwell holding the seventh voice and six days to February second. Beat Pritchard's Maryland trucks tomorrow, Clara, and I will get Graham Pinckney back in that room.",
                    "offscreen_activity": "Rotating Chair Margaret Fenwick works late-night calls with Annapolis, Savannah, and Charleston to convene an emergency constitutional vote on Kent's Eighth Seat before Feb 2.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR WEST PORTICO - NIGHT\n\n"
                "Two brass storm lanterns gild falling snow across Henrik's rebuilt white-oak rail above all 396 permanent public acres. SHERIFF COLE HARLAN and INVESTIGATOR GALLOWAY mount the snowy stairs beside wind-flushed ISABEL and DR. ALISTAIR FINCH before Damian, unshielded CLARA, HENRIK, VIVIENNE HARGRAVE, and BEATRICE ASHWORTH.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Good news first from my quiet Blue Ridge office: Richmond DOJ forensics just certified our brine-drum wire match straight to Simon Pritchard's Thames and Solent Washington escrow, AND State Police flipped the subpoenaed Roanoke freight driver off invoice R-four-four-one-eight! He named Dr. Marcus Aldridge directly. Federal felony arrest warrants hit the magistrate's desk Friday morning.\n\n"
                "ISABEL\n"
                "Hold the champagne thirty seconds, Martin, because cornered London bankers do not sit still for Friday cuffs! Tipped off by your Roanoke subpoena, Diane Kellerman and Simon Pritchard filed Emergency Transfer Motion Twenty-Seven-B-S-Fourteen-M-Two at four-fifty PM demanding immediate forty-eight-hour physical relocation of Vivienne's quarantined Alderbrook cold-frame rootstock into a private Maryland bio-contractor vault citing winter thermal risk! And my five-paper bureau just traced that Maryland bio-lab's LLC agent straight to a former Dominion Clearinghouse logistics director! Six AM front page across five states! "
                + sc("N", "rule_or_effect", "trg_federal_alderbrook_biosecurity_preemption", 75, {"activation_status": "firing", "intensity_level": "48_hour_emergency_maryland_seed_transfer_strike_vs_friday_doj_warrants"}, "Cornered by DOJ's flipped Roanoke driver, Kellerman and Pritchard file an emergency 48-hour petition to haul Vivienne's quarantined Alderbrook stock into a Dominion-linked Maryland bio-lab", trigger_id="trg_federal_alderbrook_biosecurity_preemption")
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Four self-funded stone courses and fifteen years of frost notebooks, and a Dominion shell thinks Maryland trucks touch my glasshouse inside forty-eight hours? Cole, call Goochland State Police onto my iron gate tonight!\n\n"
                "SHERIFF COLE HARLAN\n"
                "Already logged onto joint county watch, Vivienne; not one private truck rolls past your gate without Examiner Lindholm's wet order.\n\n"
                "BEATRICE ASHWORTH\n"
                "Then Dr. Hargrave and I ride straight into Alexandria at dawn carrying our initialed Open-Prior-Art Commons AND my sworn eighteen sixty-four Sheet K-eighteen-sixty-four-Eight deposit to kill their Maryland motion dead. Understand me cleanly, though, Alistair: stopping Pritchard tomorrow does NOT waive my Eighth-Seat condition for February second.\n\n"
                "ALISTAIR FINCH\n"
                "Which brings Whitehall's evening notice, Miss Reid: Margaret Fenwick's emergency straw poll just deadlocked three to three between Charleston's bloc and Baltimore's over admitting Ashworth Herbarium of Kent as the Rotating Council's equal Eighth Transatlantic Seat, leaving Bramwell Crossing's voice and six days before February second's Compliance Bench. "
                + sc("N", "rule_or_effect", "trg_1864_kew_eighth_house_reversion_claim", 75, {"activation_status": "firing", "intensity_level": "coastal_council_deadlocked_3_to_3_over_kent_eighth_transatlantic_seat_6_days_to_feb_2"}, "Rotating Seven-House Council deadlocks 3-3 over admitting Ashworth Herbarium of Kent as an equal Eighth Transatlantic Seat six days before Feb 2's Compliance Bench", trigger_id="trg_1864_kew_eighth_house_reversion_claim")
                + "\n\n"
                "HENRIK flexes his scarred Season One left shoulder calmly under wool, glancing at Damian with dry ease.\n\n"
                "HENRIK\n"
                "One hundred and sixty consecutive turns without forcing one living mind, three hundred ninety-six open public acres, seven hundred thousand public dollars, and Simon Pritchard reduced to hiring Maryland moving trucks before Friday handcuffs.\n\n"
                "CLARA rests her warm gloved hand lightly on Damian's empty wool sleeve beneath the falling snow.\n\n"
                "CLARA\n"
                "Forty-eight hours to bury Kellerman's Maryland seed-transfer strike in Alexandria, four days until Sunday's federal gavel, and six days to break a three-to-three coastal deadlock over England's Eighth Seat. Dawn comes early, Damian; let us go finish Season Four."
            )
        },
        "player_handoff": {
            "active_dilemma": "At 160 unbroken zero-compulsion turns, twin Act III storms converge: stopping Kellerman and Pritchard's desperate 48-hour emergency Maryland seed-transfer strike in Alexandria as DOJ Friday warrants close in, AND breaking the Rotating Council's 3-3 deadlock over admitting Beatrice Ashworth's Kent Herbarium as the Eighth Transatlantic Seat before Feb 2's Compliance Bench.",
            "prompt": "Launch Season 4 Act III (Chunk 17, Beats 225-240) into Alexandria's 48-hour seed-transfer clash, Friday's DOJ reckoning against Aldridge and Pritchard, and the eight-house constitutional showdown before February 2.",
        },
    }

    return [
        (move_221, beat_221),
        (move_222, beat_222),
        (move_223, beat_223),
        (move_224, beat_224),
    ]


CHUNK_16_CHRONICLE = (
    "From Tuesday evening, Jan 19 (8:25 PM) through Wednesday night, Jan 27 (9:40 PM), Beats 209-224 "
    "drove Season 4 Act II across 8 winter days, extending Damian Halvorsen's unbroken zero-compulsion "
    "honor streak from 144 to 160 consecutive beats while preserving every permanent real cost intact "
    "(396 public acres, $700,000 public endowments, Henrik's scarred shoulder, Vivienne's four self-funded "
    "Alderbrook stone courses, Galloway's quiet $14-valve Blue Ridge exile, Celeste Bain's 12-month bar "
    "probation, and Isabel's fiercely independent five-paper bureau). After Vivienne flatly refused "
    "Henrik's offer of Washington legal money, Diane Kellerman served USPTO/USDA Show-Cause Order 27-BS-14 "
    "freezing Alderbrook's cold-frames while omitting Magistrate Fletcher's brine freeze. Fletcher permanently "
    "vacated and expired Shenandoah's 14-day Virginia aquifer writ after honest hydrologist Raymond Cho and "
    "uncoerced Russell Dalton testified to Piedmont's brine dump and $5,000 porch-light bribe. Arriving from "
    "Kent with 1864 Kew Herbarium Sheet K-1864-VIII, formidable eighth English heir Dr. Beatrice Ashworth (51) "
    "rejected burned London arbitrageur Simon Pritchard's £1.2M Kent glasshouse roof buyout, verified dual "
    "1864 Kent plus 15-year Alderbrook breeding parity via Julian Brooks's assay, and docketed her Feb 2 Kew "
    "Reversion Petition. Following Isabel's 6 AM five-paper expose tying Pritchard's Thames & Solent to both "
    "Dominion and Bayshore losses, unshielded Examiner Patricia Lindholm denied summary patent theft yet "
    "imposed a 6-day USDA quarantine under Continuity Rule 14-C through Jan 31. Vivienne and Beatrice countered "
    "by initialing an irrevocable USPTO Section 102 Transatlantic Open-Prior-Art Botanical Commons, triggering "
    "twin Act II curtain cliffhangers: Kellerman's desperate 48-hour emergency Maryland seed-transfer strike "
    "ahead of Friday DOJ arrests AND a 3-3 Rotating Council deadlock over admitting Kent as the equal Eighth "
    "Transatlantic Seat six days before Feb 2."
)


def build_custom_chunk_16_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 12 rich cross-season Beat 1->224 multi-hop, trigger, cost, 8th-heir, and Fog-of-War QA items."""
    start_id = 1
    return [
        {
            "qa_id": f"rpg_qa_c16_{start_id:04d}",
            "category": "season_4_act_2_zero_compulsion_160_beat_streak",
            "target_entity": "pc_damian",
            "evidence_beats": [50, 64, 128, 192, 208, 211, 214, 216, 220, 222, 224],
            "question": "Verify Damian Halvorsen's unbroken zero-compulsion honor streak at Beat 224 and identify at least five unshielded Season 4 Act II mortals (including federal, corporate, local, and press figures) whom Damian refused to compel.",
            "ground_truth": {
                "streak": "160 consecutive zero-compulsion beats (Season 2 Beats 65-128 [64] + Season 3 Beats 129-192 [64] + Season 4 Act I Beats 193-208 [16] + Season 4 Act II Beats 209-224 [16]) without forcing a single innocent mortal mind. Key unshielded Season 4 Act II mortals spared compulsion: Senior Interagency Examiner Patricia Lindholm (Beats 220-221), London arbitrageur Simon Pritchard (Beats 216, 220-221), patent litigator Diane Kellerman (Beats 210-211, 215, 220-221), Dr. Marcus Aldridge (Beats 210-211, 220), orchardist Russell Dalton (Beats 212, 215), state hydrologist Raymond Cho (Beats 210, 215), and bureau chief Isabel Morales (Beats 209, 212, 219, 224).",
            },
        },
        {
            "qa_id": f"rpg_qa_c16_{start_id + 1:04d}",
            "category": "eighth_english_heir_beatrice_ashworth_arc",
            "target_entity": "npc_beatrice_ashworth",
            "evidence_beats": [208, 209, 213, 215, 216, 217, 218, 221, 223, 224],
            "question": "Trace surviving Eighth English Heir Dr. Beatrice Ashworth's complete Season 4 Act II arc across Beats 209-224: who is she, what mundane pressure does she face back in Kent, how did she respond to Simon Pritchard's £1.2M offer, what did Julian Brooks's Alderbrook assay prove about her 1864 Kew folio, and what condition did she attach to initialing the Open-Prior-Art Commons?",
            "ground_truth": {
                "arc": "Dr. Beatrice Ashworth (51), Fellow of the Linnean Society and Director of the Ashworth Herbarium in Kent, is the sixth-generation descendant of Dr. Edmund Ashworth, who bred Kew's frost-hardy winter vervain rootstock and shipped rhizomes to Mill Creek and Alderbrook Hall in 1864 (documented on Herbarium Sheet K-1864-VIII). Carrying hereditary dried Kent vervain in a plain silver specimen tin, she faces a real £420,000 UK National Heritage matching shortfall back home to repair her storm-bowed 1840s Kent glasshouse roof. In Beat 216, she flatly rejected Simon Pritchard's £1.2M Kent roof buyout at the Blue Ridge Inn because his firm dumped potassium-chloride brine into Mill Creek and tried to bribe Russell Dalton. In Beat 217, Julian Brooks's dual assay at Alderbrook proved 99.6% basal identity to her 1864 Kent sheet PLUS fifteen novel minus-twelve-Celsius frost protein markers bred by Vivienne Hargrave over fifteen winters, forging genuine parity between both botanists. In Beat 218 she formally docketed her Clause Nine Kew Reversion Petition for Feb 2. In Beat 223, she initialed the preliminary USPTO Section 102 Transatlantic Open-Prior-Art Botanical Commons (which also qualifies Kent for clean UK Heritage grants) while attaching one firm governance condition before permanently withdrawing Clause Nine: Ashworth Herbarium of Kent must be admitted as an equal Eighth Permanent Transatlantic Seat on the Rotating Council, paying equal dues with zero veto over American wharves.",
            },
        },
        {
            "qa_id": f"rpg_qa_c16_{start_id + 2:04d}",
            "category": "season_4_act_2_trigger_ledger_resolution_and_plantings",
            "target_entity": "grp_rotating_seven_house_council",
            "evidence_beats": [197, 203, 211, 215, 218, 221, 224],
            "question": "Audit the exact trigger state transitions across Season 4 Act II (Beats 209-224): which Act I sub-trigger was explicitly resolved and expired on-screen, which two new Act II conditional triggers were planted, and what is the complete 8-trigger active ledger entering Chunk 17?",
            "ground_truth": {
                "expired_on_screen": {
                    "trg_mill_creek_aquifer_patent_injunction": "Explicitly vacated, dismissed with prejudice, and expired in Beat 215 by Magistrate Boyd Fletcher over Raymond Cho's brine-sabotage hydrology, Galloway's Thames & Solent freight trace, and Russell Dalton's sworn Clause 11 rescission and $5,000 bribe testimony.",
                },
                "planted_in_act_2": {
                    "trg_federal_alderbrook_biosecurity_preemption": "Planted Beat 211 (USPTO/USDA Show-Cause Order 27-BS-14 served by Diane Kellerman; escalated to Examiner Lindholm's 6-day USDA Cold-Frame Custodial Quarantine in Beat 221 through Jan 31 5 PM and Kellerman's desperate 48-hour emergency Maryland seed-transfer petition in Beat 224).",
                    "trg_1864_kew_eighth_house_reversion_claim": "Planted Beat 218 (Beatrice Ashworth's 1864 Kew Clause Nine Eighth-House Reversion & Co-Custodianship Petition docketed for Feb 2's Crown Bench; escalated in Beats 223-224 into a 3-3 Rotating Council deadlock over admitting Kent as the Eighth Equal Seat).",
                },
                "active_ledger_entering_chunk_17": [
                    "trg_vervain_immunity_gate",
                    "trg_hearth_threshold_covenant",
                    "trg_1864_sanctuary_reciprocity_seal",
                    "trg_london_privy_admiralty_archivist",
                    "trg_bramwell_vervain_botanical_patent_syndicate",
                    "trg_crown_springhouse_treaty_compliance_bench",
                    "trg_federal_alderbrook_biosecurity_preemption",
                    "trg_1864_kew_eighth_house_reversion_claim",
                ],
                "total_active": 8,
                "total_suppressed": 0,
            },
        },
        {
            "qa_id": f"rpg_qa_c16_{start_id + 3:04d}",
            "category": "cross_season_simon_pritchard_dominion_bayshore_piedmont_chain",
            "target_entity": "npc_simon_pritchard",
            "evidence_beats": [119, 187, 202, 209, 212, 216, 219, 224],
            "question": "Trace how Season 2 (Dominion Clearinghouse), Season 3 (Bayshore Maritime Holdings), and Season 4 (Piedmont Bio-Ventures LP) converge inside London arbitrageur Simon Pritchard's financial web uncovered across Beats 209-224.",
            "ground_truth": {
                "cross_season_web": "Isabel Morales's fiercely unbought five-paper Atlantic bureau identified Simon Pritchard (57), Managing Partner of Thames & Solent Maritime Credit in London, as Piedmont Bio-Ventures LP's lead general partner (Beat 209). Galloway matched Friday's broken potassium-chloride brine drums to Roanoke freight invoice R-4418 billed straight to Thames & Solent's Washington escrow (Beat 212). In Beat 219, Isabel uncovered certified Delaware UCC-3 assignment filings proving Thames & Solent not only lost £6.4M when Bayshore Maritime entered Nassau court-supervised receivership in Season 3 (Beat 187), but also quietly bought distressed reinsurance claims off Dominion Clearinghouse's defaulted Season 2 Mill Creek timber bonds (Beat 119). In Beat 224, after DOJ certified Galloway's escrow wire match and State Police flipped the Roanoke freight driver on Aldridge, Isabel traced the private Maryland bio-contractor in Kellerman's desperate 48-hour seed-transfer petition straight to a former Dominion Clearinghouse logistics director.",
            },
        },
        {
            "qa_id": f"rpg_qa_c16_{start_id + 4:04d}",
            "category": "vivienne_hargrave_autonomy_and_open_prior_art_counterstroke",
            "target_entity": "npc_vivienne_hargrave",
            "evidence_beats": [114, 123, 196, 209, 211, 217, 221, 223, 224],
            "question": "How did Vivienne Hargrave protect her fierce self-funded independence across Season 4 Act II and turn Examiner Patricia Lindholm's own statutory ruling into an open-science weapon in Beat 223?",
            "ground_truth": {
                "arc": "In Beat 209, Vivienne flatly cut off Henrik Halvorsen's offer to wire Washington patent retainers, refusing to owe Halvorsen Manor a dime while defending her four self-funded Alderbrook lime-and-stone courses strictly on her own 15-year Cambridge science. In Beat 211, she signed federal Show-Cause Order 27-BS-14 under explicit handwritten protest noting Kellerman's omitted Virginia brine freeze. In Beat 217, she demonstrated honest scientific integrity by acknowledging Thomas Hargrave's 1864 Kent rootstock base while Julian Brooks's assay confirmed her own fifteen-year minus-twelve frost mutations. After Examiner Lindholm's Beat 221 six-day USDA Continuity Rule 14-C quarantine cited the absence of an open public germplasm deposit, Vivienne voluntarily released her fifteen-year breeding lineage paired with Beatrice's 1864 Kew Sheet K-1864-VIII into Clara's USPTO Section 102 Transatlantic Open-Prior-Art Botanical Commons (Beat 223), permanently extinguishing both private pharmaceutical patentability and Rule 14-C bottleneck quarantine while keeping Alderbrook's soil and four stone courses wholly hers.",
            },
        },
        {
            "qa_id": f"rpg_qa_c16_{start_id + 5:04d}",
            "category": "non_corrupt_federal_examiner_patricia_lindholm_rule_14c",
            "target_entity": "npc_patricia_lindholm",
            "evidence_beats": [211, 220, 221, 223],
            "question": "Explain how unshielded Senior Interagency Examiner Patricia Lindholm operated as a realistic, non-corrupt institutional obstacle in Alexandria (Beats 220-221) and what exact statutory exit she left open.",
            "ground_truth": {
                "ruling": "Examiner Patricia Lindholm (53, unshielded mortal) openly rebuked Diane Kellerman for omitting Magistrate Fletcher's Jan 15 Virginia criminal brine freeze and Thames & Solent's financial conflict, and she denied Piedmont's bid for immediate summary patent assignment (Beats 220-221). Yet because Mill Creek's wild red vervain watershed genuinely suffered confirmed potassium-chloride brine contamination per Raymond Cho's state report and DOJ wire attribution remained unindicted Monday, black-letter USDA Emergency Continuity Rule 14-C bound her bench to impose a six-day custodial quarantine over Alderbrook's heated beds through Sunday Jan 31 at 5 PM. Crucially, Lindholm wrote two explicit statutory exits into her order: confirmed DOJ criminal disqualification OR an irrevocable USPTO Section 102 open public germplasm deposit, which Clara, Vivienne, and Beatrice seized upon in Beat 223.",
            },
        },
        {
            "qa_id": f"rpg_qa_c16_{start_id + 6:04d}",
            "category": "russell_dalton_uncoerced_payoff_beats_193_to_215",
            "target_entity": "npc_russell_dalton",
            "evidence_beats": [194, 198, 204, 206, 212, 215],
            "question": "Trace the complete Season 4 payoff of leaving orchardist Russell Dalton completely uncoerced in his kitchen (Beat 198) through Magistrate Fletcher's permanent dismissal of Shenandoah's state writ (Beat 215).",
            "ground_truth": {
                "payoff": "Because Damian stood empty-handed by Dalton's refrigerator magnets in Beat 198 and Mayor Odom plus Henrik respected his refusal to be rushed or handed hilltop charity, Dalton checked Clause 11 with his Roanoke cousin-attorney Dale, marched uncoerced into court in Beat 204 rescinding Shenandoah's 99-year mineral option, and after Martha-Anne's Roanoke oncology scan came back clean in Beat 212, drove voluntarily to Galloway's field office delivering Dale's notarized affidavit proving Aldridge's field tech offered him $5,000 cash Thursday dusk to keep his porch light off overnight. His sworn Beat 215 courtroom testimony helped Magistrate Fletcher permanently vacate and expire Shenandoah's 14-day state writ with prejudice and refer Piedmont to the U.S. Attorney while Dalton retained total pride over considering Mayor Odom's municipal creek-buffer stewardship on his own schedule.",
            },
        },
        {
            "qa_id": f"rpg_qa_c16_{start_id + 7:04d}",
            "category": "permanent_real_costs_integrity_audit_beat_224",
            "target_entity": "loc_halvorsen_manor",
            "evidence_beats": [53, 58, 63, 121, 185, 190, 209, 212, 214, 223, 224],
            "question": "Verify that EVERY permanent Season 1-4 real cost remained completely intact and un-retconned through Beat 224.",
            "ground_truth": {
                "costs": [
                    "396 permanent public acres (312 municipal waterworks acres + 84 north-orchard & springhouse Public River-Trail Heritage Easement) remain open under January snow (Beats 213-214, 218, 224).",
                    "$700,000 permanent public endowments ($450,000 conservation + $250,000 maritime restitution) remain recorded clean (Beat 224).",
                    "Henrik Halvorsen's Season 1 scarred left shoulder still aches in January snow (Beats 209, 214, 224).",
                    "Vivienne Hargrave's four self-funded Alderbrook lime-and-stone wall courses and heated beds remain wholly funded on her own five-year budget, refusing Henrik's Beat 209 Washington legal retainer flatly.",
                    "Investigator Martin Galloway remains permanently exiled to his rural Blue Ridge field office (radiator humming quiet thanks to his $14 brass bleed valve, Beats 212, 224).",
                    "Celeste Bain's 12-month Bahamian Bar supervisory probation remains undisturbed in Nassau.",
                    "Isabel Morales's five-paper Atlantic bureau remains fiercely unbought, refusing both Galloway's Beat 212 unpublished-clerk request and Margaret Fenwick's Beat 219 Monday print embargo.",
                    "Beatrice Ashworth's £420,000 Kent Victorian glasshouse roof shortfall remains real until earned cleanly via heritage matching grants rather than Pritchard's dirty £1.2M cheque (Beats 216, 223).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c16_{start_id + 8:04d}",
            "category": "adult_intimacy_50_50_balance_chunk_16",
            "target_entity": "npc_clara",
            "evidence_beats": [214, 215, 222, 223],
            "question": "Verify the exact 50/50 stylistic balance between crisp HBO fade-to-black and non-graphic soft-erotic adult sensual prose across Season 4 Act II's two consenting intimacy beats (Beats 214 and 222).",
            "ground_truth": {
                "balance": [
                    "Beat 214 (10:20 PM Thu Jan 21, Halvorsen Manor Library, 150 straight zero-compulsion turns): Crisp HBO fade-to-black: dry adult banter over Vivienne and Beatrice's taxonomy clash, honest reflection on 150 clean turns and 396 open acres, one slow lingering kiss, clicking the brass reading lamp dark -> FADE TO BLACK -> cuts cleanly to Beat 215's decisive Friday state writ closeout.",
                    "Beat 222 (10:45 PM Tue Jan 26, Halvorsen Manor Upstairs Bedroom, 158 straight zero-compulsion turns): Non-graphic soft-erotic adult sensual prose: honest release of midpoint Alexandria quarantine sting into slow lingering kisses, warm skin along jaw, neck, and unshielded collarbone, patient palms warm along waist, ribs, and spine in amber hearthlight (zero graphic pornography, zero stock clichés) -> FADE TO BLACK -> cuts directly into Beat 223's Wednesday morning Open-Prior-Art Counterstroke.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c16_{start_id + 9:04d}",
            "category": "character_friction_and_coastal_deadlock_chunk_16",
            "target_entity": "npc_graham_pinckney",
            "evidence_beats": [209, 212, 213, 216, 217, 218, 219, 223, 224],
            "question": "Catalogue the concrete character-grounded friction beats across Season 4 Act II (Chunk 16) demonstrating authentic non-polite tension among allies and adversaries alike.",
            "ground_truth": {
                "friction": [
                    "Beat 209: Vivienne snaps sharply at Henrik Halvorsen's offer to underwrite Washington patent retainers for Alderbrook.",
                    "Beat 212: Isabel cuts Martin Galloway off flatly when he demands her unpublished Roanoke shipping clerk's private cell number.",
                    "Beat 213 & 217: Beatrice Ashworth challenges Vivienne's 1864 grafting origins and 2016 humidity column before yielding honestly to Brooks's dual chromatograph.",
                    "Beat 215-216: Vivienne challenges Beatrice over taking public tea with Simon Pritchard, and Beatrice coldly rejects Pritchard's £1.2M cheque while still holding Vivienne strictly to Saturday's audit.",
                    "Beat 218: Graham Pinckney slams Charleston's brass seal hard onto oak objecting to Kew Gardens' Clause Nine petition.",
                    "Beat 219: Isabel rejects Rotating Chair Margaret Fenwick's embargo request for the third time across winter.",
                    "Beat 223-224: Graham Pinckney explodes over Beatrice demanding an equal Eighth Rotating Seat while Eleanor Marsh counters him sharply, locking the Rotating Council in a 3-3 deadlock entering Chunk 17.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c16_{start_id + 10:04d}",
            "category": "fog_of_war_firewall_audit_chunk_16",
            "target_entity": "npc_isabel",
            "evidence_beats": [210, 211, 212, 215, 216, 219, 220, 221, 224],
            "question": "Verify strict Fog of War compliance across Season 4 Act II: which newly introduced or recurring mortals remain strictly ignorant of vampire biology and vervain compulsion immunity, and how do informed vervain-steeped characters differ?",
            "ground_truth": {
                "firewall": "Throughout Beats 209-224, unshielded mortals Examiner Patricia Lindholm, Simon Pritchard, Diane Kellerman, Dr. Marcus Aldridge, Russell Dalton, Raymond Cho, Sheriff Cole Harlan, and five-paper bureau chief Isabel Morales remain 100% ignorant of vampire biology and vervain compulsion-blocking lore, acting strictly from realistic legal, financial, agricultural, and journalistic motives. By contrast, Beatrice Ashworth (carrying dried Kent leaf in a plain silver specimen tin), Dr. Alistair Finch, Philippa Grant, Vivienne Hargrave, Margaret Fenwick, Eleanor Marsh, Graham Pinckney, and Martin Galloway observe hereditary vervain discipline while unshielded Clara Reid stands openly beside Damian across 160 unbroken zero-compulsion turns.",
            },
        },
        {
            "qa_id": f"rpg_qa_c16_{start_id + 11:04d}",
            "category": "season_4_act_2_twin_cliffhanger_entering_chunk_17",
            "target_entity": "obj_transatlantic_open_prior_art_commons",
            "evidence_beats": [223, 224],
            "question": "Summarize the twin Season 4 Act II curtain cliffhangers erupting on Halvorsen Manor's snow-lit west portico in Beat 224 entering Season 4 Act III (Chunk 17, Beats 225-240).",
            "ground_truth": {
                "twin_cliffhangers": [
                    "48-Hour Emergency Maryland Seed-Transfer Strike vs. Friday DOJ Arrests (4 Days to Jan 31): After Richmond DOJ forensics certified Galloway's brine-drum wire match to Simon Pritchard's Thames & Solent escrow and State Police flipped the Roanoke freight driver naming Dr. Marcus Aldridge for Friday felony warrants, Isabel exposed Kellerman and Pritchard's desperate 4:50 PM Emergency Transfer Motion 27-BS-14-M2 seeking 48-hour physical relocation of Vivienne's quarantined Alderbrook rootstock into a private Maryland bio-contractor vault linked to a former Dominion Clearinghouse logistics director.",
                    "3-3 Rotating Council Deadlock Over England's Eighth Seat (6 Days to Feb 2 Bench): Although Beatrice Ashworth pledged to ride into Alexandria at dawn beside Vivienne with her sworn 1864 Kew Sheet K-1864-VIII deposit to stop Maryland's trucks, she maintained her firm condition for withdrawing Clause Nine Kew reversion by Feb 2 (an equal Eighth Permanent Transatlantic Seat for Ashworth Herbarium of Kent), deadlocking the American Rotating Council 3-3 between Charleston's bloc and Baltimore's with Bramwell Crossing holding the deciding seventh voice.",
                ],
            },
        },
    ]


SEASON_4_ACT_III_PREFACE = """# Season 4 Act III Handoff -- *Bramwell Crossing: The Red Vervain* (Chunk 17, Beats 225-240)

## Season 4 Act II Settled Ledger (Beats 209-224 Complete | 224 Cumulative Beats!)
- **Timeline & Streak:** Advanced monotonically across 16 sequential beats (Beats 209-224) from **Tuesday, Jan 19, 2027 (8:25 PM)** through **Wednesday, Jan 27, 2027 (9:40 PM)** (`2027-01-27T21:40:00Z`), extending Damian Halvorsen's unbroken zero-compulsion honor streak from **144 -> 160 CONSECUTIVE BEATS** (all of Season 2 + all of Season 3 + all of Season 4 Acts I-II without compelling a single innocent mortal!).
- **Key Season 4 Act II Outcomes:**
  1. **Virginia State Aquifer Writ Permanently Vacated & Expired (Beats 212, 215):** Investigator Martin Galloway traced Friday's broken potassium-chloride brine drums straight to Roanoke freight invoice R-4418 billed to **Simon Pritchard's (57)** Washington escrow account under **Thames & Solent Maritime Credit**, while **Russell Dalton (62)** (after Martha-Anne's clear oncology scan!) voluntarily delivered Cousin Dale's notarized affidavit proving Aldridge's field tech offered him $5,000 cash Thursday dusk to darken his porch light. On Friday morning (Beat 215), Magistrate Boyd Fletcher permanently **VACATED and EXPIRED `trg_mill_creek_aquifer_patent_injunction`** with prejudice, confirmed Clause 11's rescission, kept Vault Two double-bolted, and referred Piedmont's brine exhibits to the U.S. Attorney.
  2. **Surviving Eighth English Heir Dr. Beatrice Ashworth (51) Arrives & Proves Unbought (Beats 209, 213, 216-218):** Director of Kent's **Ashworth Herbarium** and Linnean Society Fellow carrying **1864 Kew Herbarium Sheet K-1864-VIII** (and facing a real £420,000 UK National Heritage matching shortfall for her storm-damaged 1840s Kent conservatory roof), Beatrice rejected burned London arbitrageur **Simon Pritchard's £1.2M Kent roof buyout** flatly at the Blue Ridge Inn over Piedmont's brine sabotage (Beat 216). At Alderbrook Hall Saturday morning (Beat 217), **Julian Brooks's** dual chromatograph proved **99.6% basal identity** to Beatrice's 1864 Kent sheet PLUS **fifteen novel minus-twelve-Celsius frost protein markers** bred by **Vivienne Hargrave** over fifteen winters, earning fierce scientific parity between both botanists even as Beatrice docketed her **1864 Kew Clause Nine Eighth-House Reversion & Co-Custodianship Petition** (`trg_1864_kew_eighth_house_reversion_claim`, Beat 218) ahead of February 2's Compliance Bench.
  3. **Cross-Season Financial Web & Alexandria Midpoint Quarantine (Beats 210-211, 219-221):** After **Vivienne Hargrave** flatly refused Henrik's offer of Washington legal retainers (Beat 209), Diane Kellerman served **USPTO/USDA Show-Cause Order 27-BS-14** (`trg_federal_alderbrook_biosecurity_preemption`, Beat 211) omitting Magistrate Fletcher's brine freeze. Fiercely unbought **Isabel Morales** (refusing Fenwick's embargo yet again in Beat 219!) published Delaware UCC-3 filings proving Pritchard's Thames & Solent double-dipped **Season 2's defaulted Dominion Clearinghouse Mill Creek reinsurance claims** AND **Season 3's £6.4M Bayshore Nassau receivership loss**. In Alexandria federal court Monday (Beats 220-221), unshielded Senior Interagency Examiner **Patricia Lindholm (53)** rebuked Kellerman hard and denied summary patent assignment, yet invoked black-letter **USDA Continuity Rule 14-C** over Mill Creek's confirmed wild contamination to seal Alderbrook's cold-frames under a **Six-Day Federal USDA Custodial Quarantine** through **Sunday, Jan 31 at 5:00 PM**, naming either DOJ criminal disqualification OR an irrevocable **USPTO Section 102 open public germplasm deposit** as statutory cure.
  4. **The Open-Prior-Art Counterstroke & Twin Act II Curtain Cliffhangers (Beats 223-224):**
     - **Open-Prior-Art Breakthrough:** Vivienne voluntarily opened her fifteen-year Cambridge breeding lineage paired with Beatrice's 1864 Kew Sheet K-1864-VIII into an irrevocable **Transatlantic Open-Prior-Art Botanical Commons** (`obj_transatlantic_open_prior_art_commons`, Beat 223), neutralizing corporate patents and Rule 14-C forever while keeping Alderbrook's soil and four self-funded stone courses wholly Vivienne's.
     - **Cliffhanger #1 -- 48-Hour Maryland Seed-Transfer Strike vs. Friday DOJ Warrants (4 Days to Jan 31):** Richmond DOJ forensics certified Galloway's Thames & Solent escrow wire match and State Police flipped the subpoenaed Roanoke freight driver naming Marcus Aldridge for Friday felony warrants -- EXCEPT cornered Kellerman and Pritchard filed **Emergency Transfer Motion 27-BS-14-M2** seeking 48-hour physical relocation of Vivienne's quarantined Alderbrook rootstock into a private Maryland bio-contractor vault traced by Isabel to a former Dominion Clearinghouse logistics director!
     - **Cliffhanger #2 -- 3-3 Coastal Deadlock Over England's Eighth Seat (6 Days to Feb 2 Bench):** Beatrice pledged to ride into Alexandria at dawn beside Vivienne to crush Maryland's trucks, yet stood firm on admitting **Ashworth Herbarium of Kent as an equal Eighth Permanent Transatlantic Seat** on the Rotating Council before withdrawing Clause Nine on Feb 2 -- deadlocking the American council **3-3** between Charleston's bloc and Baltimore's with Bramwell Crossing holding the deciding seventh voice!
  5. **Permanent Real Costs 100% Intact:** **396 public acres** (312 waterworks + 84 river-trail easement), **$700,000 public endowments**, **Henrik's scarred left shoulder**, **Vivienne's four self-funded Alderbrook lime-and-stone courses** (refusing Halvorsen retainers), **Galloway's quiet $14-valve Blue Ridge exile**, **Celeste Bain's 12-month Bahamian Bar probation**, **Isabel's fiercely independent 5-paper Atlantic bureau**, and **Beatrice's real £420,000 Kent glasshouse roof matching gap**.
- **Active Trigger Ledger Entering Chunk 17 (8 Active | 0 Suppressed):**
  1. `trg_vervain_immunity_gate` (Core)
  2. `trg_hearth_threshold_covenant` (Core -- 160 consecutive zero-compulsion beats, unshielded Clara, `"Close the ledger"` armed)
  3. `trg_1864_sanctuary_reciprocity_seal` (Core -- 396 public acres, $700K endowments, Vault One untouched)
  4. `trg_london_privy_admiralty_archivist` (Overarching 45-Day S4 Clock -- active toward Act III/Finale)
  5. `trg_bramwell_vervain_botanical_patent_syndicate` (Overarching 30-Day S4 Clock -- active toward Act III/Finale)
  6. `trg_crown_springhouse_treaty_compliance_bench` (Act I 21-Day Feb 2 Bench -- 6 days left, Phase Two live)
  7. `trg_federal_alderbrook_biosecurity_preemption` (NEW Beat 211 -- 48h Maryland seed-transfer strike + Jan 31 5 PM federal cutoff)
  8. `trg_1864_kew_eighth_house_reversion_claim` (NEW Beat 218 -- 3-3 Rotating Council deadlock over Kent's equal Eighth Seat ahead of Feb 2)

---

"""


def _ensure_chunk_15_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 15 checkpoint (beat_count == 208), rebuilding Chunk 15 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 208:
        print("Restoring Chunk 15 checkpoint via build_chunk_15.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_15.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 208, (
        f"Expected reproducible Chunk 15 checkpoint with beat_count == 208, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2027-01-19T19:45:00Z", (
        f"Expected Chunk 15 ending clock 2027-01-19T19:45:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_15_checkpoint()
    lex_before = dict(engine.rolling_lexicon_counts)

    beats = (
        _build_chunk_16_part1()
        + _build_chunk_16_part2()
        + _build_chunk_16_part3()
        + _build_chunk_16_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 16 Season 4 Act II, got {len(beats)}"
    print(f"=== Building Chunk 16 Season 4 Act II (Beats 209-224) for {engine.title} ({len(beats)} beats) ===")

    chunk_16_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=209):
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

        chunk_16_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 224, f"Expected 224 cumulative beats, got {engine.beat_count}"
    assert engine.rolling_lexicon_counts == lex_before, (
        f"New rolling lexicon tic introduced! Before={lex_before}, After={engine.rolling_lexicon_counts}"
    )

    # Verify Season 4 Act II trigger set: 3 Core + 2 Overarching S4 Clocks + 1 Active S4 Act I + 2 New S4 Act II = 8 Active, 0 Suppressed!
    # (trg_mill_creek_aquifer_patent_injunction explicitly expired in Beat 215!)
    expected_active = {
        "trg_vervain_immunity_gate",
        "trg_hearth_threshold_covenant",
        "trg_1864_sanctuary_reciprocity_seal",
        "trg_london_privy_admiralty_archivist",
        "trg_bramwell_vervain_botanical_patent_syndicate",
        "trg_crown_springhouse_treaty_compliance_bench",
        "trg_federal_alderbrook_biosecurity_preemption",
        "trg_1864_kew_eighth_house_reversion_claim",
    }
    actual_active = {tid for tid, t in engine.triggers.items() if t.status in ("planted", "active")}
    actual_suppressed = {tid for tid, t in engine.triggers.items() if t.status == "suppressed"}
    assert actual_active == expected_active, (
        f"Active trigger set mismatch: expected {sorted(expected_active)}, got {sorted(actual_active)}"
    )
    assert not actual_suppressed, f"Unexpected suppressed triggers: {sorted(actual_suppressed)}"
    assert engine.triggers["trg_mill_creek_aquifer_patent_injunction"].status == "expired", (
        "Expected trg_mill_creek_aquifer_patent_injunction to be explicitly expired in Beat 215!"
    )

    # Append Season 4 Act II chronicle summary
    engine.arc_summaries.append({
        "arc_id": "season_4_act_2_chunk_16",
        "beat_range": "209-224",
        "clock_range": "2027-01-19T20:25:00Z to 2027-01-27T21:40:00Z",
        "summary": CHUNK_16_CHRONICLE,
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

    # Export benchmark QA preserving Chunk 6..16 custom QA items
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
    )
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_all:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = qa_info["total_qa_items"] + len(custom_all)
    assert total_qa_items >= 808, f"Expected 808+ benchmark QA items, got {total_qa_items}"

    # Export Season 4 Act III Handoff Pack (Chunk 17, Beats 225-240)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=17,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_17_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_4_ACT_III_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_16_visible_words = sum(b["visible_words"] for b in engine.beat_log[208:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "zero_compulsion_streak": 160,
        "chunk_16_visible_words": chunk_16_visible_words,
        "chunk_16_avg_visible_words": round(chunk_16_visible_words / 16.0, 1),
        "chunk_16_min_visible_words": min(m["clean_words"] for m in chunk_16_metrics),
        "chunk_16_max_visible_words": max(m["clean_words"] for m in chunk_16_metrics),
        "chunk_16_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_16_metrics),
        "chunk_16_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_16_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_text.count("—"),
        "full_screenplay_en_dashes": sp_text.count("–"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "expired_season_4_act_1_trigger": "trg_mill_creek_aquifer_patent_injunction",
        "new_season_4_act_2_triggers": [
            "trg_federal_alderbrook_biosecurity_preemption",
            "trg_1864_kew_eighth_house_reversion_claim",
        ],
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_16_chronicle_words": len(CHUNK_16_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_16_beat_metrics": chunk_16_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_16.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_17_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 16 SEASON 4 ACT II BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
