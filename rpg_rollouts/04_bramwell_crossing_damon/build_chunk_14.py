"""Build Chunk 14 -- Season 3 Finale: The Dual-Bench Plenary & Henrik's 1864 Rider (Beats 177-192)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 13 Season 3 Act III checkpoint
(`beat_count == 176` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 13 if needed), advances 16 sequential beats
(Beats 177-192) from Sunday, Jan 3, 2027 (8:15 PM) through Thursday, Jan 7, 2027 (10:45 PM),
validates every beat with zero errors, zero warnings, 350-500 visible screenplay words,
and >=0.80 dialogue ratio, folds world/mind/narrative state deterministically, completes
128 consecutive zero-compulsion beats across Seasons 2 and 3, settles all seven coastal
charters via the live Nassau-Virginia Dual-Bench Plenary Sitting and Henrik's 1864 rider
with permanent real estate/legal costs intact, retires all 7 Season 3 triggers cleanly,
plants 2 grounded Season 4 hooks, appends a ~150-word Season 3 Finale chronicle summary
to `engine.arc_summaries`, and exports:
  - world_state.json (192 cumulative beats)
  - beats.jsonl (192 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 192 beats, zero em-dashes)
  - benchmark_qa.jsonl (cumulative auto + Chunk 6-14 cross-season QA items)
  - chunk_15_handoff.md (Season 4 Launchpad handoff brief for Beats 193-208)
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
            "Bayshore principals, London counsel, and coastal custodians remain vervain-steeped while Clara stands wholly unshielded.",
        ),
        "trg_hearth_threshold_covenant": (
            ["pc_damian", "npc_clara", "npc_henrik"],
            "firing",
            "Damian upholds zero compulsion across every Bahamian, London, coastal, and Virginia witness with 'Close the ledger' armed.",
        ),
        "trg_1864_sanctuary_reciprocity_seal": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
            "active_latent",
            "Vault One, 312 municipal waterworks acres, and Bramwell's $450K endowment remain intact in Virginia snow while Halvorsen Manor's outer 84 acres face Henrik's 1864 rider.",
        ),
        "trg_palmetto_charleston_schism_ledger": (
            ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
            "active_latent",
            "All seven coastal houses stand synchronized for Monday 2:00 PM live judicial attestation.",
        ),
        "trg_fifth_seal_nassau_provenance": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
            "firing",
            "Authentic Alloy Pour III Sixth Seal sits in Locker 14 alongside Duty Marshal Tray 2027-ADM-01 awaiting Monday adjudication.",
        ),
        "trg_nassau_sixth_seal_admiralty_lien": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
            "firing",
            "Tuesday Jan 5 sovereign recoupment deadline faces complete vacatur once Monday's Dual-Bench Plenary enters May 1924 collusion proof.",
        ),
        "trg_nassau_admiralty_escrow_injunction": (
            ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_celeste_bain", "npc_owen_gallagher", "npc_nadia_bethel"],
            "firing",
            "Justice Malcolm Rolle's 7-day Safe-Conduct Order remains unbroken ahead of Monday's final plenary gavel.",
        ),
        "trg_bay_street_bloodline_counter_bond": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain", "npc_owen_gallagher"],
            "firing",
            "120-hour Cross-Collateral Seizure Stay expires Monday Jan 4 at 4:00 PM with both escape keys ready for formal vacatur.",
        ),
        "trg_foundry_vault_1924c_municipal_seal": (
            ["pc_damian", "npc_clara", "npc_nadia_bethel", "npc_julian_brooks", "npc_celeste_bain", "npc_hugh_albury"],
            "firing",
            "Duty Marshal Preservation Seal 2027-ADM-01 holds the charred May 18, 1924 Casting Ledger and cancelled Dec 21, 1864 Cotton-Sterling Voucher intact.",
        ),
        "trg_panamanian_bar_arrest_warrant": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_hugh_albury", "npc_justice_rolle", "npc_owen_gallagher"],
            "firing",
            "Estrella del Mar sits under Admiralty arrest while Monday's 2:00 PM Dual-Bench Plenary confronts London's Crown-Reserve writ and Henrik's 1864 rider.",
        ),
        "trg_london_privy_admiralty_archivist": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_margaret_fenwick", "npc_vivienne_hargrave"],
            "active_latent",
            "45-day Crown-Admiralty Transatlantic Archive inspection clock ticking toward late February over the new rotating seven-house council and Halvorsen Manor's 84-acre public easement.",
        ),
        "trg_bramwell_vervain_botanical_patent_syndicate": (
            ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_isabel", "npc_deputy_harlan", "npc_investigator_galloway"],
            "active_latent",
            "30-day Virginia agricultural sampling and biomedical patent claim filed by Shenandoah Bio-Botanicals abutting Bramwell's 312 waterworks acres and Alderbrook Hall's river bottom.",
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


ALL_TEN = [
    "trg_vervain_immunity_gate",
    "trg_hearth_threshold_covenant",
    "trg_1864_sanctuary_reciprocity_seal",
    "trg_palmetto_charleston_schism_ledger",
    "trg_fifth_seal_nassau_provenance",
    "trg_nassau_sixth_seal_admiralty_lien",
    "trg_nassau_admiralty_escrow_injunction",
    "trg_bay_street_bloodline_counter_bond",
    "trg_foundry_vault_1924c_municipal_seal",
    "trg_panamanian_bar_arrest_warrant",
]

NINE_AFTER_182 = [t for t in ALL_TEN if t != "trg_palmetto_charleston_schism_ledger"]

FIVE_AFTER_183 = [
    "trg_vervain_immunity_gate",
    "trg_hearth_threshold_covenant",
    "trg_1864_sanctuary_reciprocity_seal",
    "trg_nassau_admiralty_escrow_injunction",
    "trg_panamanian_bar_arrest_warrant",
]

CORE_THREE = [
    "trg_vervain_immunity_gate",
    "trg_hearth_threshold_covenant",
    "trg_1864_sanctuary_reciprocity_seal",
]

FOUR_WITH_S4_HOOK1 = CORE_THREE + ["trg_london_privy_admiralty_archivist"]
FIVE_WITH_BOTH_S4_HOOKS = FOUR_WITH_S4_HOOK1 + ["trg_bramwell_vervain_botanical_patent_syndicate"]


def _build_chunk_14_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 177-180 (The Ash-Stained Table of Sixty-Four, Queen's Counsel on Bay Street, Deed Book C in Virginia Snow, Before the Dual Bench)."""

    # =========================================================================
    # BEAT 177: The Ash-Stained Table of Sixty-Four (Sunday, Jan 3, 2027 | 8:15 PM)
    # =========================================================================
    move_177 = (
        "Forty-five minutes after Celeste Bain's British Airways manifest exposed Henrik's "
        "November eighteen sixty-four signature on Admiralty Quay, I close the louvered cedar "
        "doors of our lamplit coral-stone suite behind unshielded Clara, Henrik, Eleanor Marsh, "
        "Vivienne Hargrave, and Julian Brooks with both hands open and zero compulsion across "
        "one hundred and thirteen straight beats. Setting plain water calmly beside Henrik's "
        "scarred left shoulder without a single sarcastic jab about saints or sinners, I tell "
        "my brother quietly that if he spent a hundred sixty-two years carrying a buried "
        "eighteen sixty-four mistake alone, tonight he puts every line of it onto the marble."
    )
    beat_177 = {
        "turn_metadata": {
            "beat_id": 177,
            "scene_title": "The Ash-Stained Table of Sixty-Four",
            "location_id": "loc_nassau_harbor_suite",
            "in_world_timestamp": "2027-01-03T20:15:00Z",
            "in_world_day_label": "Sunday, Jan 3, 2027 | 8:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "45 minutes",
            "calendar_check": "Advances monotonically +45m from 2027-01-03T19:30:00Z (Beat 176) to 2027-01-03T20:15:00Z; grounded inside the Nassau harbor suite Sunday evening.",
            "why_cut_here": "Pays off Beat 176 immediately through unvarnished fraternal honesty: Henrik dismantles his 162-year austere older-brother armor, Eleanor Marsh fires raw institutional anger at his omission, and Vivienne plus Clara uncover the Dec 22, 1864 Deed Book C trail back in snowy Virginia.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian, Clara, and Eleanor Marsh demand the complete unedited truth of Henrik's November 1864 signature; Henrik wants to confront his buried 1864 fear honestly without wrecking the seven-house coalition.",
                    "what_if_they_fail": "Nigel Pemberton blindsides the Dual-Bench Plenary tomorrow afternoon and attaches Halvorsen Manor personally even after London's seven-charter stay falls.",
                    "why_now": "Seventeen hours and forty-five minutes remain until Monday's 2:00 PM Dual-Bench Plenary Sitting.",
                },
                "value_charge_flip": "fraternal_mythology: saint_vs_sinner -> equal_unvarnished_accountability",
                "active_opposition_and_clock": "17h 45m until Monday 2:00 PM Dual-Bench Plenary; Nigel Pemberton already on Bay Street with the 1864 Rider.",
                "someone_behaves_badly": "Eleanor Marsh snaps cold institutional rage straight at Henrik for hiding a 162-year personal maritime rider while lecturing Baltimore and Damian on candor.",
            },
            "core_problem": "Henrik spent 162 years wearing restraint as moral armor over Damian while hiding the one panicked morning in November 1864 when fear pushed his own pen onto an unread offshore indemnity slip.",
            "pressure_and_dilemma": "Admitting the signature opens Henrik to Marsh's fury and real estate forfeiture risk, yet hiding a single line lets Pemberton ambush them in open court tomorrow.",
            "active_triggers_and_rules_audit": _audit_triggers(
                ALL_TEN,
                {
                    "trg_1864_sanctuary_reciprocity_seal": (
                        "firing",
                        "Henrik discloses his November 1864 personal indemnity rider over Halvorsen Manor's outer 84 north-orchard acres without endangering the permanently ceded 312 waterworks acres.",
                    ),
                    "trg_panamanian_bar_arrest_warrant": (
                        "firing",
                        "17h 45m until Monday's 2:00 PM Dual-Bench Plenary as Henrik's buried 1864 rider surfaces.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_henrik": {
                    "knows": [
                        "On November 12, 1864, the morning after Elias Penn bolted eleven neighbors in the Mill Creek cellar fire, he signed not only Penn's local salvage deed but also a Richmond maritime broker's Nassau Crown-Admiralty indemnity slip pledging Halvorsen Manor's outer 84 north-orchard and springhouse acres",
                        "He signed partly to shield Damian and neighboring farms, and partly out of raw terror of losing his own quiet life, then buried the fear for 162 years",
                    ],
                    "falsely_believes": [
                        "That Evelyn Reid and Thomas Hargrave never recorded any separate satisfaction receipt in Bramwell's local deed rolls"
                    ],
                    "hides": [
                        "Nothing left; laying down a century and a half of older-brother armor right beside Damian and Clara"
                    ],
                    "must_not_know": [
                        "What exact survival clause Nigel Pemberton intends to press over the 84-acre easement tomorrow"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "Henrik Halvorsen hid a 162-year personal maritime indemnity rider from Baltimore's Registry while criticizing Baltimore's blind spots on St. Michaels",
                        "Thomas Hargrave's November 1864 pour-book cross-references a December 22, 1864 Bramwell Deed Book C marginal note",
                    ],
                    "falsely_believes": [
                        "That Henrik concealed the rider intentionally to preserve Halvorsen leverage over Baltimore"
                    ],
                    "hides": [
                        "Stinging bruised pride after surrendering permanent Registry chairmanship this morning only to discover Henrik kept his own secret"
                    ],
                    "must_not_know": [
                        "Whether Virginia's 1864 Deed Book C still survives intact in Vault Two"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Thomas Hargrave's November 1864 pour-book margin carries a tiny pencil notation beside November 12 referencing 'Bramwell Deed Book C, folio 88, Dec 22 satisfaction'",
                    ],
                    "falsely_believes": [
                        "None; she reads forensic ink without romanticizing either brother"
                    ],
                    "hides": [
                        "Quiet respect watching Damian meet Henrik's confession without gloating once"
                    ],
                    "must_not_know": [
                        "Whether Pemberton's rider contains a non-extinguishable easement clause"
                    ],
                },
            },
            "cause_and_effect": "Beat 176 (Bain exposed London Queen's Counsel Nigel Pemberton carrying Henrik's November 1864 Co-Signatory Rider) -> Because Damian invites honest fraternal accounting without mockery and Henrik lays bare his buried 1864 fear -> Vivienne and Clara spot Thomas Hargrave's Dec 22, 1864 Bramwell Deed Book C cross-reference and decide to confront Nigel Pemberton directly on Bay Street tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Break down weeping and beg Damian for dramatic forgiveness.",
                    "original_chosen_reaction": "Speak in flat, spare carpenter's truth, owning both his genuine fear in 1864 and the hypocrisy of using restraint as moral high ground over Damian for 162 years.",
                    "new_light_reframe": "Completes the brothers' Season 3 parity cleanly without melodrama.",
                    "voice_fingerprint_check": "Measured, austere, unsentimental joinery cadence.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Immediately forgive Henrik and praise his honesty.",
                    "original_chosen_reaction": "Cut straight through the room with acid Baltic-brick anger, calling out Henrik's hypocrisy before shifting brusquely back to legal survival.",
                    "new_light_reframe": "Delivers real, character-earned friction after Fenwick's morning ambush.",
                    "voice_fingerprint_check": "Razor-crisp Baltimore registrar severity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet fraternal steadiness refusing to gloat over the brother who judged him on Beat 3's rainy steps.",
                    "whole_life_pressure": "Seventeen hours until two courts open simultaneously across eight hundred miles of ocean.",
                    "sensory_perceptions": {
                        "sight": "Henrik resting his scarred shoulder steady against dark mahogany while Vivienne flips Thomas Hargrave's scorched calfskin pages.",
                        "hearing": "Eleanor Marsh's porcelain saucer clicking sharp on marble and distant harbor rigging chiming.",
                        "touch_and_kinesthetics": "Cool ceramic water glass in his hand and Clara's calm warmth beside his elbow.",
                        "smell": "Old calfskin parchment, bitter dried vervain from Marsh, and salt air.",
                        "taste": "Clean spring water.",
                    },
                    "triggered_memories": ["Standing on Beat 3's wet Archive stairs hearing Henrik say he signed the 1864 deeds purely to keep a rope off Damian's neck."],
                    "emotions": {
                        "surface_emotion": "Quiet, unarmored fraternal poise",
                        "hidden_underlying_emotion": "Unexpected relief realizing neither brother was ever a marble statue",
                    },
                    "needs": ["Uncover every line of Henrik's 1864 rider and locate its legal counter tonight"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A century and a half of self-imposed moral vigilance finally setting itself down in plain speech.",
                    "whole_life_pressure": "Bruised left shoulder aching dull beneath linen from Beat 165's foundry iron bar.",
                    "sensory_perceptions": {
                        "sight": "Damian's steady, unmocking gaze across the marble table and Clara's calm unshielded attention.",
                        "hearing": "Eleanor Marsh's clipped wrath cutting through the quiet room.",
                        "touch_and_kinesthetics": "Stiff scar tissue pulling slightly along his left clavicle as he folds both hands flat.",
                        "smell": "Salt mist and dry lamp oil.",
                        "taste": "Dry winter ash remembered from November 1864.",
                    },
                    "triggered_memories": ["Signing Elias Penn's ash-stained salvage paper at dawn on November 12, 1864 while Horace Whitaker's clerk slid a second blue sheet under his cuff."],
                    "emotions": {
                        "surface_emotion": "Austere, unflinching candor",
                        "hidden_underlying_emotion": "Quiet, startled gratitude that Damian did not throw Beat 3 back in his teeth",
                    },
                    "needs": ["Put every hidden fact on the table and bear whatever lawful cost falls on Halvorsen Manor"],
                    "intentions": "Confess the exact 84-acre indemnity slip without excuses and stand ready to face Nigel Pemberton tonight.",
                    "internal_monologue": "I told Damian on those wet Archive steps in October that I signed sixty-four solely to save his neck. Half true, and the cleaner half. The uglier half is I was terrified of watching my own life burn down, so I signed Whitaker's clerk's offshore slip without reading the third clause and hid behind saintly silence for a hundred sixty-two years.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Raw defensive sting from relinquishing permanent Baltimore chairmanship only hours before discovering Henrik kept an undisclosed 1864 rider.",
                    "whole_life_pressure": "Seven coastal houses expecting Baltimore to deliver an airtight Monday 2:00 PM victory.",
                    "sensory_perceptions": {
                        "sight": "Henrik sitting motionless without deflecting a single syllable of her anger.",
                        "hearing": "Vivienne turning scorched 1864 foundry pages briskly beside Julian Brooks.",
                        "touch_and_kinesthetics": "Her knuckles resting crisp against the cold marble table edge.",
                        "smell": "Bitter vervain and dark coffee.",
                        "taste": "Dry lemon rind.",
                    },
                    "triggered_memories": ["Margaret Fenwick lecturing her on eight years of Baltimore blind spots at breakfast."],
                    "emotions": {
                        "surface_emotion": "Glacial institutional fury",
                        "hidden_underlying_emotion": "Cold professional dread that Pemberton found a private flaw no charter reform can patch",
                    },
                    "needs": ["Separate Halvorsen Manor's personal 1864 exposure from the seven-house coalition before 2:00 PM tomorrow"],
                    "intentions": "Rebuke Henrik flatly, then pivot straight into Vivienne's forensic lead.",
                    "internal_monologue": "All week we dissected Baltimore's blind spots while Henrik Halvorsen sat across every table holding an unrecorded 1864 Crown indemnity slip. Fine. Let him feel the frost for five seconds, then find out whether Thomas Hargrave left us a hammer.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Clinical botanical precision cutting straight past moral theater to nineteenth-century ink.",
                    "whole_life_pressure": "Her Goochland stone mason expecting framing timber sign-off by Friday morning.",
                    "sensory_perceptions": {
                        "sight": "Thomas Hargrave's tiny graphite margin line beside November 12, 1864: 'Bramwell Deed Book C, folio 88, Dec 22 satisfaction.'",
                        "hearing": "Clara pulling her Virginia phone forward immediately.",
                        "touch_and_kinesthetics": "Dry scorched calfskin brittle beneath her fingertips.",
                        "smell": "Woodsmoke still faint in the burnt 1864 binding.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Finding her grandfather's floor safe intact under charred glasshouse rafters."],
                    "emotions": {
                        "surface_emotion": "Crisp forensic command",
                        "hidden_underlying_emotion": "Dry respect watching two old brothers finally drop their centuries-old script",
                    },
                    "needs": ["Verify Bramwell Deed Book C tonight before Nigel Pemberton opens his briefcase tomorrow"],
                    "intentions": "Put Thomas Hargrave's December 22 marginal note in front of Clara and Julian Brooks immediately.",
                    "internal_monologue": "Nobody in this room needs another confession speech; we need Folio Eighty-Eight of Bramwell Deed Book C. If Evelyn Reid and my great-great-grandfather logged satisfaction on December twenty-second, Pemberton's forfeiture threat loses its spine.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed archival poise holding both brothers steady while refusing to let Marsh fracture the room.",
                    "whole_life_pressure": "Seventeen hours to coordinate snowy Virginia's courthouse clerk, Galloway, and seven harbors.",
                    "sensory_perceptions": {
                        "sight": "Thomas Hargrave's faded graphite pencil line magnified under Julian Brooks's brass loupe.",
                        "hearing": "Henrik speaking quietly without a shred of self-pity.",
                        "touch_and_kinesthetics": "Warm cedar armrest beneath her unshielded forearm.",
                        "smell": "Old rag paper and warm trade wind.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Cataloging Bramwell's 1864 county deed rolls in Vault Two back in October."],
                    "emotions": {
                        "surface_emotion": "Incisive, steady resolve",
                        "hidden_underlying_emotion": "Deep quiet pride watching Damian give Henrik grace instead of old barbed wit",
                    },
                    "needs": ["Call Clerk Walter Hollis and Galloway to pull Deed Book C AND size up Nigel Pemberton face-to-face tonight"],
                    "intentions": "Dispatch Galloway to Vault Two while walking down to Bay Street to meet Pemberton before midnight.",
                    "internal_monologue": "Deed Book C sits on the bottom slate shelf of Vault Two beside Evelyn's portrait tin. Call Walter and Martin right now, and while they pull folio eighty-eight in Virginia snow, let us go look Nigel Pemberton in the eye on Bay Street before he thinks we are hiding.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Relentless investigative curiosity shadowing London Queen's Counsel strictly on public streets.",
                    "whole_life_pressure": "Filing Monday's early Atlantic bureau edition before midnight.",
                    "sensory_perceptions": {
                        "sight": "Nigel Pemberton dining unhurriedly beside Hugh Albury under Bay Street colonnade lamps.",
                        "hearing": "Quiet English phrasing over clinking silver cutlery.",
                        "touch_and_kinesthetics": "Cool camera grip resting in her palm across the lane.",
                        "smell": "Grilled snapper and warm salt air.",
                        "taste": "Iced lime water.",
                    },
                    "triggered_memories": ["Tracking Grant Whitaker's convoy outside the Blue Ridge Inn."],
                    "emotions": {
                        "surface_emotion": "Alert journalistic focus",
                        "hidden_underlying_emotion": "Sharp satisfaction spotting Albury's bail-restricted dinner table",
                    },
                    "needs": ["Text Clara Pemberton's exact Bay Street veranda table"],
                    "intentions": "Keep eyes on Albury and Pemberton from public pavement.",
                    "internal_monologue": "Albury cannot leave the island without his passport, so London's silk came straight to his veranda table. Sending Clara the cross-street right now.",
                    "offscreen_activity": "Photographs Hugh Albury dining with London Queen's Counsel Nigel Pemberton under Bay Street's colonnade and texts the public veranda address to Clara.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU HARBOR VERANDA SUITE - NIGHT\n\n"
                "Lamplight warms coral stone. HENRIK sets both palms flat on marble beside his scarred shoulder, meeting Damian's quiet gaze and unshielded CLARA without flinching while ELEANOR MARSH, VIVIENNE HARGRAVE, and JULIAN BROOKS listen. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {
                        "emotional": "solemn_unflinching_1864_reckoning -> unarmored_fraternal_honesty",
                        "social_relational": "dropped_162_year_older_brother_armor_beside_damian",
                    },
                    "Henrik confesses his buried November 1864 fear honestly beside Damian without excuses",
                )
                + "\n\n"
                "HENRIK\n"
                "November twelfth, eighteen sixty-four, dawn after Elias Penn bolted eleven neighbors inside the Mill Creek cellar fire. On the Archive steps in October I told you I signed Penn's salvage deed solely to keep a rope off your neck, Damian. That was the cleaner half. The uglier half is I was terrified of losing my own quiet roof, so when Horace Whitaker's Richmond maritime agent slid a secondary Nassau indemnity slip across that ash-stained table, pledging Halvorsen Manor's outer eighty-four north-orchard and springhouse acres as salvage collateral, I signed without reading the third clause and prayed the war buried it.\n\n"
                "ELEANOR MARSH sets her porcelain saucer down with a sharp crack, glacial eyes cutting straight into Henrik. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_eleanor_marsh",
                    25,
                    {"emotional": "dry_candor -> cold_institutional_anger"},
                    "Marsh confronts Henrik sharply for hiding a 162-year personal indemnity rider from Baltimore's Registry",
                )
                + "\n\n"
                "ELEANOR MARSH\n"
                "Spare me solemn confession timing, Henrik Halvorsen! This morning Margaret Fenwick forced Baltimore to surrender permanent chairmanship over eight years of blind spots, while you sat across every single table in Virginia, Charleston, and Nassau hiding a hundred-sixty-two-year-old Crown indemnity rider in your own pocket! If your private eighteen sixty-four panic tangles seven coastal houses tomorrow afternoon, Baltimore will not shield Halvorsen Manor.\n\n"
                "HENRIK\n"
                "Nor should Baltimore shield us, Eleanor. Keep all seven charters clean of our roof; whatever lawful bill falls on Halvorsen Manor tomorrow, Damian and I pay it ourselves.\n\n"
                "VIVIENNE HARGRAVE snaps open Thomas Hargrave's scorched 1864 pour-book cleanly under JULIAN BROOKS's brass loupe.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Save the family martyrdom for Tuesday, Henrik, and look at my great-great-grandfather's pencil margin beside November twelfth, eighteen sixty-four. One cramped graphite line right beneath Alloy Pour Three: 'Bramwell Deed Book C, folio eighty-eight, December twenty-second satisfaction.'\n\n"
                "JULIAN BROOKS\n"
                "December twenty-second, eighteen sixty-four! Twenty-four hours after Bayshore stamped Charleston's Cotton-Sterling Voucher paid in full! If Evelyn Reid and Thomas Hargrave recorded principal satisfaction on Bramwell's own county rolls, Pemberton's bid to seize Halvorsen Manor loses its legal spine!\n\n"
                "CLARA lifts her buzzing phone calmly, bright and razor-clear. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {"knowledge_gained": "thomas_hargrave_pencil_margin_names_bramwell_deed_book_c_folio_88_dec_22_1864"},
                    "Clara ties Hargrave's 1864 margin straight to Vault Two's Bramwell Deed Book C and Isabel's live Bay Street sighting",
                )
                + "\n\n"
                "CLARA\n"
                "Deed Book C rests on the bottom slate shelf of Vault Two right beside my retired locket. I am texting Clerk Walter Hollis and Martin Galloway to pull folio eighty-eight in Virginia snow right now. Meanwhile Isabel just photographed Queen's Counsel Nigel Pemberton dining beside Hugh Albury three blocks down Bay Street. Come on, both of you; before Pemberton thinks Halvorsen Manor is hiding in the dark, let us go read his face in person."
            )
        },
        "player_handoff": {
            "active_dilemma": "Henrik's 1864 indemnity rider is finally in the open, Deed Book C may hold the principal satisfaction key in Virginia snow, and London Queen's Counsel Nigel Pemberton is dining three blocks down Bay Street beside Hugh Albury.",
            "prompt": "How do you approach Nigel Pemberton and Hugh Albury on Bay Street tonight without violating Justice Rolle's Safe-Conduct Order or breaking your zero-compulsion streak?",
        },
    }

    # =========================================================================
    # BEAT 178: Queen's Counsel on Bay Street (Sunday, Jan 3, 2027 | 9:10 PM)
    # =========================================================================
    move_178 = (
        "Fifty-five minutes later at nine-ten warm Sunday night along Bay Street's lantern-lit "
        "coral colonnade, I stroll calmly up to the public limestone rail beside unshielded "
        "Clara, Henrik, and Isabel Morales with both hands empty and zero compulsion across "
        "one hundred and fourteen straight beats. Pausing cleanly outside the private dining "
        "terrace where Hugh Albury sits beside fifty-four-year-old London Queen's Counsel "
        "Nigel Pemberton in crisp gray tropical wool smelling faintly of bitter vervain, I "
        "skip Albury's sneer completely and ask Pemberton mildly whether London really flew "
        "a senior silk across the Atlantic to collect on a November eighteen sixty-four "
        "indemnity slip whose principal was paid off a hundred sixty-two years ago."
    )
    beat_178 = {
        "turn_metadata": {
            "beat_id": 178,
            "scene_title": "Queen's Counsel on Bay Street",
            "location_id": "loc_nassau_bay_street_colonnade",
            "in_world_timestamp": "2027-01-03T21:10:00Z",
            "in_world_day_label": "Sunday, Jan 3, 2027 | 9:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "55 minutes",
            "calendar_check": "Advances monotonically +55m from 2027-01-03T20:15:00Z (Beat 177) to 2027-01-03T21:10:00Z; grounded on Bay Street colonnade Sunday night.",
            "why_cut_here": "Introduces London Queen's Counsel Nigel Pemberton live as a formidable, icy aristocrat who silences Hugh Albury, reveals the surviving perpetual Crown-Maritime Easement clause inside Henrik's 1864 rider, and tests the brothers with a silky private trade that they reject outright.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nigel Pemberton wants Halvorsen Manor to broker a quiet overnight concession handing Bayshore two coastal escrow seats in exchange for keeping Henrik's 1864 rider sealed; Damian, Clara, and Henrik want to learn Pemberton's exact hidden statutory hook before Monday.",
                    "what_if_they_fail": "They walk into Monday's Dual-Bench Plenary blind to the exact non-extinguishable easement clause tucked inside line three of Henrik's 1864 rider.",
                    "why_now": "Sixteen hours and fifty minutes remain before Monday's 2:00 PM plenary sitting.",
                },
                "value_charge_flip": "deed_book_c_cure: complete_shield -> partial_shield_leaving_84_acre_easement_exposed",
                "active_opposition_and_clock": "16h 50m to Monday 2:00 PM Dual-Bench Plenary; Nigel Pemberton's formidable Privy Council craft.",
                "someone_behaves_badly": "Hugh Albury spits venomous contempt at Isabel and Henrik until Nigel Pemberton cuts his own billionaire client off with a single frozen English phrase.",
            },
            "core_problem": "Unlike frantic Victor Delacroix or cornered Hugh Albury, Nigel Pemberton has zero ego investment in Bayshore's frauds — he reads 1864 maritime property law like surgical steel.",
            "pressure_and_dilemma": "Pemberton offers Henrik and Damian an effortless private exit saving every inch of Halvorsen Manor if they quietly fracture St. Michaels and Charleston tonight — testing whether their Season 3 solidarity holds when their own home is on the block.",
            "active_triggers_and_rules_audit": _audit_triggers(
                ALL_TEN,
                {
                    "trg_vervain_immunity_gate": (
                        "firing",
                        "Nigel Pemberton carries crisp hereditary vervain prophylaxis alongside Hugh Albury while Clara stands unshielded on public limestone.",
                    ),
                    "trg_1864_sanctuary_reciprocity_seal": (
                        "firing",
                        "Pemberton confirms Henrik's Nov 1864 Rider carries a perpetual Crown-Maritime Heritage Easement over Halvorsen Manor's outer 84 acres surviving principal satisfaction.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_nigel_pemberton": {
                    "knows": [
                        "Hugh Albury's 1924 electrolytic-copper certificate and Friday furnace order are legally indefensible liabilities; London Chancery's real leverage lies in the unrecorded November 12, 1864 Co-Signatory Rider signed by Henrik Halvorsen",
                        "Even if Bramwell produces a December 1864 principal satisfaction record, Clause Three of Henrik's rider grants a perpetual non-extinguishable Crown-Maritime Heritage Easement over Halvorsen Manor's outer 84 north-orchard acres unless discharged before 1900",
                    ],
                    "falsely_believes": [
                        "That Damian and Henrik Halvorsen will privately trade two coastal seats tonight to keep London's easement off Halvorsen Manor's deed"
                    ],
                    "hides": [
                        "Clinical disdain for Hugh Albury's clumsy holiday arson antics"
                    ],
                    "must_not_know": [
                        "That Senior Judge Arthur Halstead already approved Monday's live Virginia UV video verification of Vault One via County Asset Tag 409"
                    ],
                    "nested_tom": [
                        "Pemberton believes Henrik thinks principal satisfaction alone kills Clause Three cleanly"
                    ],
                },
                "npc_hugh_albury": {
                    "knows": [
                        "His blue passport sits locked inside Nassau Supreme Court custody on $2M bail, and Pemberton is his final lifeline against felony spoliation ruin",
                    ],
                    "falsely_believes": [
                        "That Pemberton can still salvage Bayshore's full seven-charter oversight tomorrow"
                    ],
                    "hides": [
                        "Simmering humiliation being silenced publicly by his own London barrister"
                    ],
                    "must_not_know": [
                        "That Celeste Bain already confirmed she will testify cleanly on Friday's furnace order tomorrow afternoon"
                    ],
                },
            },
            "cause_and_effect": "Beat 177 (Henrik confessed his 1864 rider and Vivienne spotted Deed Book C) -> Because Damian and Clara confront Nigel Pemberton directly on Bay Street -> Pemberton exposes the surviving Clause Three Crown-Maritime Easement over Halvorsen Manor's 84 north-orchard acres and fails to tempt either brother into betraying the seven coastal houses.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nigel_pemberton",
                    "obvious_cliche_reaction": "Sneer like a cartoonish aristocratic villain alongside Hugh Albury.",
                    "original_chosen_reaction": "Shut Hugh Albury down in six dry syllables, compliment Clara's statutory reading with chilly precision, and lay out Clause Three's exact perpetual-easement math cleanly.",
                    "new_light_reframe": "Elevates Pemberton into a genuinely dangerous, realistic London silk.",
                    "voice_fingerprint_check": "Understated, razor-clipped Temple Bar Queen's Counsel precision.",
                },
                {
                    "character_id": "npc_hugh_albury",
                    "obvious_cliche_reaction": "Sit quietly letting his lawyer speak.",
                    "original_chosen_reaction": "Flare bitter colonial spite at Isabel's camera before bristling visibly when Pemberton rebukes him in front of the Americans.",
                    "new_light_reframe": "Shows Bayshore's inner hierarchy fracturing under bail pressure.",
                    "voice_fingerprint_check": "Imperious Bahamian patrician veneer cracking into raw resentment.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor amusement meeting a real London litigator who does not waste breath on bluster.",
                    "whole_life_pressure": "Waiting for Clerk Hollis and Martin Galloway to text back from Bramwell's Vault Two.",
                    "sensory_perceptions": {
                        "sight": "Nigel Pemberton's immaculate gray tropical wool, silver cufflinks, and calm folded hands resting beside untouched chilled lime water.",
                        "hearing": "Albury's chair scraping sharp against coral flagstone before Pemberton silences him.",
                        "touch_and_kinesthetics": "Warm trade wind lifting his collar along the limestone rail.",
                        "smell": "Bitter dried vervain, sea brine, and fresh crushed mint.",
                        "taste": "Warm harbor air.",
                    },
                    "triggered_memories": ["Facing Catherine Caldwell and Grant Whitaker across Virginia court tables."],
                    "emotions": {
                        "surface_emotion": "Dry, unhurried poise",
                        "hidden_underlying_emotion": "Sharp respect knowing Pemberton just accidentally confirmed Clause Three's exact target",
                    },
                    "needs": ["Pin down Pemberton's exact legal lever without crossing Justice Rolle's safe-conduct line"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nigel_pemberton",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty years of London Chancery discipline measuring leverage strictly by recorded parchment.",
                    "whole_life_pressure": "Jet lag from Heathrow BA-253 and a 7:00 PM Tuesday flight back to London regardless of Albury's criminal fate.",
                    "sensory_perceptions": {
                        "sight": "Henrik Halvorsen standing motionless beside Damian with zero panic in his posture.",
                        "hearing": "Isabel Morales's camera shutter clicking cleanly from public pavement.",
                        "touch_and_kinesthetics": "Crisp linen napkin resting smooth across his knee.",
                        "smell": "Vervain pastilles, jasmine, and warm salt breeze.",
                        "taste": "Cold English tonic.",
                    },
                    "triggered_memories": ["Settling a disputed 1858 Liverpool maritime covenant over tea in Lincoln's Inn."],
                    "emotions": {
                        "surface_emotion": "Immaculate, dry Temple Bar detachment",
                        "hidden_underlying_emotion": "Mild surprise that neither brother blinks at an effortless private exit",
                    },
                    "needs": ["Test whether Halvorsen Manor will trade coastal seats privately before Monday's sitting"],
                    "intentions": "Silence Albury, disclose Clause Three's surviving 84-acre easement to create immediate leverage, and observe Henrik's face.",
                    "internal_monologue": "Hugh Albury turned a clean maritime archive into a tavern arson brawl; no rescuing his personal bail tomorrow. Still, Clause Three of Henrik Halvorsen's 1864 rider never carried an automatic sunset, and most landed families trade strangers' charters fast once their own hillside sits under Chancery cloud.",
                },
                {
                    "character_id": "npc_hugh_albury",
                    "entity_type": "human",
                    "unconscious_effects": "Wounded patrician pride burning hot beneath forced bail restraint.",
                    "whole_life_pressure": "Passport locked in Supreme Court custody and Bayshore's Nassau board calling emergency sessions behind his back.",
                    "sensory_perceptions": {
                        "sight": "Isabel's press lens aimed openly from the public limestone curb.",
                        "hearing": "Pemberton cutting him off flatly in front of Virginia archivists.",
                        "touch_and_kinesthetics": "Damp collar sticking tight against his neck.",
                        "smell": "Bitter vervain and cigar smoke from a neighboring patio.",
                        "taste": "Sour tonic.",
                    },
                    "triggered_memories": ["Marshal Captain Warren Knowles clipping yellow arrest tags onto Estrella del Mar's helm."],
                    "emotions": {
                        "surface_emotion": "Venomous bristling scorn",
                        "hidden_underlying_emotion": "Cold realization that London counsel values the 1864 deed far more than Hugh Albury's freedom",
                    },
                    "needs": ["Reassert dominance before the Americans see him sidelined"],
                    "intentions": "Snap at Isabel and Henrik until Pemberton shuts him down.",
                    "internal_monologue": "First Celeste Bain turns state's witness, and now London's own barrister treats me like an unruly dock clerk in front of a Virginia journalist. Let Pemberton spring that 1864 rider tomorrow and watch Halvorsen Manor bleed.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sudden, clear-eyed relief facing his oldest secret without hiding an inch.",
                    "whole_life_pressure": "Protecting Halvorsen Manor's home hearth without selling out St. Michaels or Charleston.",
                    "sensory_perceptions": {
                        "sight": "Pemberton's unblinking English gaze measuring his scarred shoulder.",
                        "hearing": "The exact wording of Clause Three's perpetual easement hanging in warm night air.",
                        "touch_and_kinesthetics": "Steady calm across his shoulders beside Damian.",
                        "smell": "Salt air and dry vervain.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Signing the 312-acre municipal deed in Season 1 without flinching."],
                    "emotions": {
                        "surface_emotion": "Granite, unruffled calm",
                        "hidden_underlying_emotion": "Deep quiet pride refusing Pemberton's dirty exit alongside Damian",
                    },
                    "needs": ["Refuse Pemberton's private trade cleanly and verify Clause Three against Virginia's Deed Book C tonight"],
                    "intentions": "Tell Pemberton flatly that Halvorsen Manor does not barter seven towns to keep eighty-four private acres.",
                    "internal_monologue": "There is the real hook: Clause Three survives principal payment as a perpetual Crown-Maritime easement. Fine. We are not selling St. Michaels or Charleston to hide my 1864 pen, Mr. Pemberton; bring it into daylight at two o'clock.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Archival instinct locking straight onto Pemberton's exact wording about Clause Three.",
                    "whole_life_pressure": "Phone vibrating softly in her coat pocket with a live Virginia update from Galloway.",
                    "sensory_perceptions": {
                        "sight": "Albury reddening sharply when Pemberton silences him.",
                        "hearing": "Henrik rejecting the private buyout without consulting anyone first.",
                        "touch_and_kinesthetics": "Her phone buzzing once against her palm as Virginia checks in.",
                        "smell": "Sea salt and tropical rain approaching offshore.",
                        "taste": "Warm night breeze.",
                    },
                    "triggered_memories": ["Grant Whitaker offering twelve million dollars at the Blue Ridge Inn while Clara watched Damian say no."],
                    "emotions": {
                        "surface_emotion": "Ice-clear poise",
                        "hidden_underlying_emotion": "Fierce quiet pride standing between both Halvorsen brothers right now",
                    },
                    "needs": ["Get back to the suite immediately and take Galloway's Virginia Deed Book C call"],
                    "intentions": "Note Pemberton's Clause Three disclosure cleanly and close the sidewalk parley.",
                    "internal_monologue": "Thank you for showing your exact third clause twelve hours early, Mr. Pemberton. My phone just buzzed from Virginia; time to hear what Walter Hollis and Martin Galloway pulled off Vault Two's bottom shelf.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NASSAU BAY STREET COLONNADE - NIGHT\n\n"
                "Lantern light pools across coral flagstones outside an open dining terrace. HUGH ALBURY scrapes his wrought-iron chair back sharp at sight of Damian, unshielded CLARA, HENRIK, and ISABEL's poised camera, until London Queen's Counsel NIGEL PEMBERTON, fifty-four, crisp in gray tropical wool smelling of vervain, raises two dry fingers without glancing up from his tonic. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_nigel_pemberton",
                    50,
                    {
                        "location": "nassau_bay_street_colonnade",
                        "age": 54,
                        "role": "london_queens_counsel_privy_admiralty_silk",
                        "vervain_protected": True,
                        "emotional": "icy_temple_bar_command",
                    },
                    "Queen's Counsel Nigel Pemberton makes his live entrance on Bay Street and silences Hugh Albury cleanly",
                )
                + "\n\n"
                "HUGH ALBURY\n"
                "Get that press lens off my dinner table, Miss Morales, before I add civil harassment to your little newspaper's winter bills! And how touching that both Halvorsen brothers finally walked down to inspect the ink!\n\n"
                "NIGEL PEMBERTON\n"
                "Do sit down, Hugh. You are on two million dollars bail for holiday furnace theatrics, and shouting across a public pavement helps neither of us. Good evening, Miss Reid, gentlemen. Nigel Pemberton, Lincoln's Inn. Quite an astute guess regarding principal satisfaction, Mr. Halvorsen.\n\n"
                "Pemberton rests his folded hands cleanly on white linen, surveying Henrik with chilly, clinical curiosity.\n\n"
                "NIGEL PEMBERTON\n"
                "Even assuming your snowy Virginia county clerk pulls a December twenty-second, eighteen sixty-four satisfaction note out of a basement shelf tonight, read Clause Three of your own November twelfth rider carefully: principal repayment extinguishes outright forfeiture, yet leaves a perpetual, non-extinguishable Crown-Maritime Heritage Easement over Halvorsen Manor's outer eighty-four north-orchard and springhouse acres unless formally discharged prior to nineteen hundred. Twenty years of London Chancery title cloud, Mr. Halvorsen, unless wiser heads settle quietly before two PM.\n\n"
                "CLARA\n"
                "And what exactly does Lincoln's Inn call a quiet overnight settlement, Mr. Pemberton?\n\n"
                "NIGEL PEMBERTON\n"
                "Simple commercial triage, Miss Reid. Keep Charleston and St. Michaels inside an escrow arbitration seat for Bayshore's restructured board tomorrow, and my briefcase never unlatches November eighteen sixty-four in open court. Your Virginia hillside stays wholly private.\n\n"
                "HENRIK steps half a pace closer to the low coral rail beside Damian, voice level as dressed stone. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    25,
                    {"emotional": "unarmored_fraternal_honesty -> granite_unbought_resolve"},
                    "Henrik flatly refuses Pemberton's private trade protecting Halvorsen Manor at seven towns' expense",
                )
                + "\n\n"
                "HENRIK\n"
                "No. Not one town along that coast pays for my eighteen sixty-four mistake so Halvorsen Manor can keep eighty-four private acres behind a fence. Unlatch your briefcase at two o'clock sharp, Mr. Pemberton.\n\n"
                "ISABEL snaps one crisp frame cleanly from the public curb.\n\n"
                "ISABEL\n"
                "Got your comment on the record too, Hugh; my morning edition prints at six AM.\n\n"
                "CLARA glances down at her buzzing phone, smiling dryly at Pemberton before turning back up the colonnade.\n\n"
                "CLARA\n"
                "Martin Galloway just called from snowy Virginia with Bramwell Deed Book C open on his desk. Sleep well, Mr. Pemberton; we will see you under Justice Rolle's brass fans at two sharp."
            )
        },
        "player_handoff": {
            "active_dilemma": "Pemberton confirmed that even if Deed Book C kills outright forfeiture of Halvorsen Manor, Clause Three's perpetual Crown-Maritime Heritage Easement over the outer 84 north-orchard acres survives.",
            "prompt": "Take Galloway and Clerk Hollis's Virginia call back at the suite and decide how you and Henrik turn Pemberton's 84-acre trap into permanent daylight settlement.",
        },
    }

    # =========================================================================
    # BEAT 179: Deed Book C in Virginia Snow (Sunday, Jan 3, 2027 | 10:05 PM)
    # =========================================================================
    move_179 = (
        "Fifty-five minutes later at ten-oh-five Sunday night back inside our coral-stone suite "
        "beside unshielded Clara, Henrik, Eleanor Marsh, Vivienne Hargrave, and Julian Brooks, "
        "I set my hand calmly beside the speakerphone with zero compulsion across one hundred "
        "and fifteen straight beats as Investigator Martin Galloway, Sheriff Cole Harlan, and "
        "Clerk Walter Hollis connect live from snowy Bramwell Crossing's Archive Vault Two. "
        "Listening to Galloway's familiar Virginia radiator rattle faintly behind the turning "
        "parchment pages of eighteen sixty-four Deed Book C, I ask Clerk Hollis clearly to read "
        "both Evelyn Reid's December twenty-second satisfaction line and every bitter word of "
        "what Clause Three actually costs Halvorsen Manor tomorrow."
    )
    beat_179 = {
        "turn_metadata": {
            "beat_id": 179,
            "scene_title": "Deed Book C in Virginia Snow",
            "location_id": "loc_nassau_harbor_suite",
            "in_world_timestamp": "2027-01-03T22:05:00Z",
            "in_world_day_label": "Sunday, Jan 3, 2027 | 10:05 PM",
        },
        "author_simulation": {
            "time_step_duration": "55 minutes",
            "calendar_check": "Advances monotonically +55m from 2027-01-03T21:10:00Z (Beat 178) to 2027-01-03T22:05:00Z; grounded on live Virginia-Nassau speakerphone Sunday night.",
            "why_cut_here": "Locks the exact legal victory-with-permanent-cost architecture for Monday's Dual-Bench Plenary: Deed Book C folio 88 kills Pemberton's house seizure, while Henrik and Damian commit openly to an irreversible 84-acre public river-trail easement plus $250,000 maritime restitution bond to extinguish London's cloud forever.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Damian, and Henrik need verified 1864 Deed Book C proof from Clerk Hollis and Galloway in Virginia; Eleanor Marsh needs certainty that Halvorsen Manor's settlement will not stall Monday's 4:00 PM stay deadline.",
                    "what_if_they_fail": "Pemberton drags Halvorsen Manor into a 20-year Privy Council title freeze even after Bayshore loses the seven charters.",
                    "why_now": "Fifteen hours and fifty-five minutes until Judge Halstead and Justice Rolle open the Dual-Bench video link.",
                },
                "value_charge_flip": "manor_private_isolation: guarded -> permanently_converted_into_public_easement_to_kill_london_cloud",
                "active_opposition_and_clock": "15h 55m to Monday 2:00 PM Dual-Bench Plenary; Clause Three's surviving 1864 perpetual easement.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Victory over Nigel Pemberton cannot be free: beating outright forfeiture still leaves an 1864 non-extinguishable easement that must be paid with permanent acreage and public restitution rather than clever loopholes.",
            "pressure_and_dilemma": "Fight Clause Three for twenty years in London Chancery under a clouded deed, OR permanently dedicate Halvorsen Manor's outer 84 north-orchard acres as a public river-trail heritage easement plus $250,000 restitution to close 1864 cleanly tomorrow.",
            "active_triggers_and_rules_audit": _audit_triggers(
                ALL_TEN,
                {
                    "trg_1864_sanctuary_reciprocity_seal": (
                        "firing",
                        "Deed Book C folio 88 confirms Evelyn Reid and Thomas Hargrave satisfied the 1864 principal while leaving the outer 84-acre public easement cost squarely on Halvorsen Manor.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_clerk_hollis": {
                    "knows": [
                        "Bramwell County 1864 Deed Book C, folio 88 holds an original December 22, 1864 marginal satisfaction endorsement signed by Evelyn Reid and witnessed by Thomas Hargrave discharging the November 12 maritime indemnity principal in full",
                        "He will carry Deed Book C straight into Bramwell Courthouse Hearing Room One tomorrow beside Vault One and County Asset Tag 409 for Senior Judge Arthur Halstead's live camera",
                    ],
                    "falsely_believes": [
                        "This is strictly a remarkable nineteenth-century maritime title dispute reaching dual-bench resolution"
                    ],
                    "hides": [
                        "Quiet county-clerk delight pulling a second Virginia ace out of Vault Two in six weeks"
                    ],
                    "must_not_know": [
                        "Anything supernatural about Damian or Henrik"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Folio 88 destroys Pemberton's forfeiture claim, yet Virginia heritage counsel confirmed Clause Three's secondary maritime public-access easement has no statutory sunset unless converted voluntarily into a permanent recorded public easement and restitution bond",
                        "Sheriff Harlan already logged Deed Book C onto County Channel One chain-of-custody ahead of tomorrow's 2:00 PM court link",
                    ],
                    "falsely_believes": [
                        "None; Galloway reads statutory land law without illusions"
                    ],
                    "hides": [
                        "Gruff respect hearing Henrik agree immediately to dedicate the outer 84 north-orchard acres to Bramwell's public river trail"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
            },
            "cause_and_effect": "Beat 178 (Pemberton revealed Clause Three's surviving perpetual easement) -> Because Clerk Hollis and Galloway verify 1864 Deed Book C folio 88 in Vault Two -> Damian and Henrik commit to converting Halvorsen Manor's outer 84 north-orchard acres into a permanent public river-trail easement plus $250,000 restitution bond tomorrow, robbing Pemberton of every remaining lever.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Celebrate wildly that Deed Book C solves everything cleanly.",
                    "original_chosen_reaction": "Deliver the bad news straight alongside the good news beside his clanking radiator, making sure neither brother imagines tomorrow comes without a permanent price tag.",
                    "new_light_reframe": "Protects the finale's anti-reset realism and Galloway's gruff voice.",
                    "voice_fingerprint_check": "Dry, radiator-clanking Virginia investigator realism.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Stay frosty toward Henrik all night.",
                    "original_chosen_reaction": "Soften one crisp, unsentimental inch upon hearing Henrik put 84 manor acres and $250,000 straight on the line to keep seven towns free.",
                    "new_light_reframe": "Earns genuine reconciliation through concrete cost rather than apologies.",
                    "voice_fingerprint_check": "Spare, deed-focused Baltimore registrar cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Clear-eyed steadiness choosing open ground and honest home over hoarding eighty-four walled acres.",
                    "whole_life_pressure": "Drafting clean deed instructions with Henrik before midnight.",
                    "sensory_perceptions": {
                        "sight": "Henrik nodding once beside Vivienne as Clerk Hollis's crisp county voice echoes over marble.",
                        "hearing": "Martin Galloway's rusted Virginia radiator knocking twice behind the phone line.",
                        "touch_and_kinesthetics": "Warm linen sleeve resting easy along his forearm beside Clara.",
                        "smell": "Fresh tea and sea breeze through the open shutters.",
                        "taste": "Clean spring water.",
                    },
                    "triggered_memories": ["Deeding away the 312 Mill Creek timber acres in Season 1 Beat 58."],
                    "emotions": {
                        "surface_emotion": "Dry, anchored readiness",
                        "hidden_underlying_emotion": "Quiet pride seeing Halvorsen Manor stop being a walled secret forever",
                    },
                    "needs": ["Confirm Judge Halstead can display Deed Book C live under Asset Tag 409 tomorrow at 2:00 PM"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A hundred sixty-two years of guarded stone turning cleanly into chosen stewardship.",
                    "whole_life_pressure": "Drafting the 84-acre river-trail survey lines and $250,000 wire order before dawn.",
                    "sensory_perceptions": {
                        "sight": "Eleanor Marsh's stiff shoulders easing a fraction across the marble table.",
                        "hearing": "Clerk Hollis reading Evelyn Reid's 1864 handwriting verbatim from Virginia snow.",
                        "touch_and_kinesthetics": "Quiet warmth loosening the tight knots across his scarred shoulder.",
                        "smell": "Old calfskin and salt air.",
                        "taste": "Dry herbal tea.",
                    },
                    "triggered_memories": ["Walking the snowy north orchard toward the old Mill Creek springhouse in winter 1865."],
                    "emotions": {
                        "surface_emotion": "Measured, resolute calm",
                        "hidden_underlying_emotion": "Profound quiet lightness finally paying off 1864 in full daylight",
                    },
                    "needs": ["Put the irreversible 84-acre easement and $250,000 restitution bond cleanly into Judge Halstead's morning packet"],
                    "intentions": "Authorize the permanent north-orchard public easement and restitution transfer right now.",
                    "internal_monologue": "Eighty-four north-orchard acres open to Bramwell's river trail forever, plus two hundred fifty thousand dollars split cleanly between St. Michaels and Bramwell's public trusts. No more hidden walls, no more London hooks, and our hearth stays ours in daylight.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Luminous archival precision seeing Evelyn Reid's 1864 hand reach across a century one last time.",
                    "whole_life_pressure": "Confirming Sheriff Harlan's Vault Two chain-of-custody log before Judge Halstead opens court.",
                    "sensory_perceptions": {
                        "sight": "Julian Brooks sketching the live dual-bench exhibit order on a yellow legal pad.",
                        "hearing": "Walter Hollis's proud small-county cadence over speakerphone.",
                        "touch_and_kinesthetics": "Warm mug resting steady against her palms.",
                        "smell": "Dark tea and warm coastal air.",
                        "taste": "Crisp citrus tea.",
                    },
                    "triggered_memories": ["Unsealing Evelyn Reid's third diary page from Halvorsen Manor's cornerstone in Beat 41."],
                    "emotions": {
                        "surface_emotion": "Bright forensic command",
                        "hidden_underlying_emotion": "Deep tenderness watching Henrik lay down his 1864 weight beside Damian",
                    },
                    "needs": ["Ensure Judge Halstead enters Deed Book C folio 88 and the voluntary 84-acre public easement together tomorrow"],
                    "intentions": "Coordinate Clerk Hollis, Sheriff Harlan, and Galloway for tomorrow's 2:00 PM Dual-Bench video link.",
                    "internal_monologue": "Evelyn Reid and Thomas Hargrave settled the principal on December twenty-second, sixty-four, and Henrik just paid the easement in broad daylight. Pemberton has zero cards left in his briefcase tomorrow.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental Baltimore fairness giving credit strictly where concrete deeds earn it.",
                    "whole_life_pressure": "Finalizing seven synchronized harbor court feeds ahead of 2:00 PM Monday.",
                    "sensory_perceptions": {
                        "sight": "Henrik writing out the exact north-orchard springhouse metes and bounds from memory.",
                        "hearing": "Galloway confirming Judge Halstead's morning docket slot.",
                        "touch_and_kinesthetics": "Cool silver fountain pen spinning once between her fingers.",
                        "smell": "Vervain and ink.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Watching Halvorsen Manor deed 312 timber acres in Season 1 without hesitation."],
                    "emotions": {
                        "surface_emotion": "Crisp, grudging respect",
                        "hidden_underlying_emotion": "Quiet relief knowing Monday's Dual-Bench Plenary is finally airtight",
                    },
                    "needs": ["Draft the synchronized seven-house closing order before midnight"],
                    "intentions": "Acknowledge Henrik's permanent sacrifice cleanly and dismiss everyone to rest before Monday.",
                    "internal_monologue": "Eighty-four permanent public acres and a quarter-million restitution bond paid out of pocket so seven coastal towns walk free. Fine, Henrik Halvorsen; Baltimore withdraws its frost. Now get some sleep before two o'clock.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU HARBOR VERANDA SUITE - NIGHT\n\n"
                "Soft lamplight pools over speakerphone notes as Damian, unshielded CLARA, HENRIK, ELEANOR MARSH, VIVIENNE HARGRAVE, and JULIAN BROOKS lean close. A familiar rusted radiator clanks sharp over the Virginia line.\n\n"
                "CLERK WALTER HOLLIS (V.O.)\n"
                "Found it intact on Vault Two's bottom slate shelf, Clara! Eighteen sixty-four Bramwell Deed Book C, folio eighty-eight, cotton-rag ink clean as yesterday: 'December twenty-second, eighteen sixty-four: November twelfth Mill Creek maritime indemnity principal satisfied in full, countersigned Evelyn Reid, witnessed Thomas Hargrave, Alderbrook Foundry.' Sheriff Harlan already logged it onto Channel One right beside Vault One and County Asset Tag four-oh-nine.\n\n"
                "SHERIFF COLE HARLAN (V.O.)\n"
                "Locked inside Judge Halstead's courthouse safe for two PM sharp tomorrow, Clara. Your three hundred twelve waterworks acres and Vault Two's retired brass locket sit quiet under fresh snow.\n\n"
                "INVESTIGATOR GALLOWAY (V.O.)\n"
                "Hold the victory toast five seconds, folks. Folio eighty-eight kills Nigel Pemberton's bid to seize Halvorsen Manor's house outright, clean as glass. Yet Virginia land counsel just confirmed Pemberton told the truth about Clause Three: that secondary maritime public-access easement across your outer eighty-four north-orchard and springhouse acres never carried an automatic sunset. Fight London Chancery over it and your deed stays clouded twenty years.\n\n"
                "Silence settles three clean beats over the marble table. HENRIK uncaps a black pen smoothly without glancing back.\n\n"
                "HENRIK\n"
                "Then we do not fight London Chancery for twenty years, Martin. Draft an irreversible public deed tonight converting Halvorsen Manor's outer eighty-four north-orchard and springhouse acres into a permanent Bramwell River-Trail Heritage Easement, paired with an irrevocable two-hundred-fifty-thousand-dollar public maritime restitution bond split equally between St. Michaels's seawall trust and Bramwell's archive endowment. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {"emotional": "granite_unbought_resolve -> settled_1864_peace"},
                    "Henrik voluntarily commits Halvorsen Manor's outer 84 north-orchard acres and $250K restitution to extinguish Clause Three forever",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Eighty-four permanent public acres plus a quarter-million public restitution bond on top of your three hundred twelve waterworks acres and four hundred fifty thousand conservation dollars. That strips Pemberton's Chancery cloud down to bare dust.\n\n"
                "ELEANOR MARSH softens one crisp, unsentimental fraction, inclining her head cleanly to Henrik. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_eleanor_marsh",
                    25,
                    {"emotional": "cold_institutional_anger -> unsentimental_respect"},
                    "Marsh honors Henrik's concrete permanent estate sacrifice cleanly",
                )
                + "\n\n"
                "ELEANOR MARSH\n"
                "Baltimore withdraws its frost, Henrik. That is how honest houses close a hundred-sixty-two-year-old ledger. Have Judge Halstead transmit the signed easement draft straight into Justice Rolle's clerk box by noon, Martin.\n\n"
                "INVESTIGATOR GALLOWAY (V.O.)\n"
                "Consider it done before my radiator quits knocking. Get some rest down there; two PM sharp tomorrow, two benches open live."
            )
        },
        "player_handoff": {
            "active_dilemma": "Deed Book C folio 88 and the irreversible 84-acre public easement plus $250K restitution bond are locked in for Judge Halstead's live Virginia feed tomorrow at 2:00 PM, leaving one quiet night before the Dual-Bench Plenary Sitting.",
            "prompt": "Step into your final quiet night in Nassau beside unshielded Clara before Monday's decisive courtroom day.",
        },
    }

    # =========================================================================
    # BEAT 180: Before the Dual Bench (Sunday, Jan 3, 2027 | 11:20 PM)
    # [ADULT GOTHIC SENSUAL SEQUENCE #1: 50% soft-erotic prose / 50% FADE TO BLACK]
    # =========================================================================
    move_180 = (
        "One hour and fifteen minutes later at eleven-twenty quiet Sunday night inside our "
        "lamplit coral-stone veranda suite after Eleanor Marsh, Vivienne, Julian, and Henrik "
        "retire across the courtyard with our irreversible eighty-four-acre public easement "
        "transmitted cleanly to Judge Halstead's clerk, I turn the brass bolt softly behind "
        "one hundred and sixteen consecutive beats without a single compelled mind. Setting "
        "my dark linen coat cleanly over the cedar chair, I cross unhurriedly to unshielded "
        "Clara beside the open trade-wind shutters, slide one warm palm gently along her jaw, "
        "and tell her quietly that watching Henrik lay down a hundred sixty-two years of "
        "secret stone tonight felt like watching the last locked iron gate on our hillside "
        "finally swing wide into daylight."
    )
    beat_180 = {
        "turn_metadata": {
            "beat_id": 180,
            "scene_title": "Before the Dual Bench",
            "location_id": "loc_nassau_harbor_suite",
            "in_world_timestamp": "2027-01-03T23:20:00Z",
            "in_world_day_label": "Sunday, Jan 3, 2027 | 11:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 15 minutes",
            "calendar_check": "Advances monotonically +1h 15m from 2027-01-03T22:05:00Z (Beat 179) to 2027-01-03T23:20:00Z; grounded inside the Nassau veranda suite Sunday night.",
            "why_cut_here": "Delivers Season 3 Finale's first earned consensual adult gothic sensual sequence (50% non-graphic soft-erotic prose, 50% crisp HBO fade-to-black) honoring Henrik's fraternal release and 116 straight zero-compulsion beats before cutting straight to Monday morning's courtroom prep.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and unshielded Clara claim one unhurried, deeply present night of chosen intimacy before Monday's decisive Dual-Bench Plenary.",
                    "what_if_they_fail": "They carry 162 years of exhaustion and Bay Street armor straight into Justice Rolle's courtroom.",
                    "why_now": "Fourteen hours and forty minutes before two courts sit live across eight hundred miles.",
                },
                "value_charge_flip": "pre_verdict_strain: taut -> deeply_grounded_chosen_warmth",
                "active_opposition_and_clock": "14h 40m until Monday 2:00 PM Dual-Bench Plenary Sitting.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Both Halvorsen brothers just surrendered the last of their 1864 walls; now Damian meets Clara not as a clever schemer or haunted immortal, but as a wholly chosen partner.",
            "pressure_and_dilemma": "Even on the eve of the biggest verdict of Season 3, real belonging demands slowing down enough to inhabit the warmth they fought to earn.",
            "active_triggers_and_rules_audit": _audit_triggers(
                ALL_TEN,
                {
                    "trg_hearth_threshold_covenant": (
                        "firing",
                        "116 consecutive zero-compulsion beats; Clara initiates unshielded consensual closeness in full adult parity.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Bramwell Deed Book C folio 88 is locked inside Judge Halstead's courthouse safe alongside Vault One and County Asset Tag 409",
                        "Henrik and Damian just voluntarily dedicated 84 outer north-orchard acres and $250,000 restitution to close 1864 cleanly tomorrow",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Pure, unguarded tenderness watching Damian finally shed the last shadow of old fraternal resentment"],
                    "must_not_know": ["What exact disciplinary sentence Justice Rolle will hand Celeste Bain tomorrow afternoon"],
                },
            },
            "cause_and_effect": "Beat 179 (Deed Book C verified and the irreversible 84-acre easement drafted) -> Because Damian and Clara set aside courtroom pressure for unhurried, chosen intimacy -> Both wake Monday morning clear-eyed and unshakeable as Celeste Bain arrives at dawn.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver a melodramatic speech about destiny and eternal love.",
                    "original_chosen_reaction": "Tease Damian gently about Henrik finally dropping his nineteenth-century marble posture, then guide Damian's hands and mouth with warm, unhurried sensual clarity.",
                    "new_light_reframe": "Balances dry human wit with genuine, non-graphic adult heat and crisp HBO fade-to-black.",
                    "voice_fingerprint_check": "Dry, luminous, warmly sovereign Clara Reid cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet stillness holding zero restless armor after watching Henrik step onto equal ground.",
                    "whole_life_pressure": "Monday's 2:00 PM Dual-Bench sitting fourteen hours away.",
                    "sensory_perceptions": {
                        "sight": "Amber lamplight softening Clara's collarbone and dark hair lifted gently by warm trade wind.",
                        "hearing": "Distant harbor lines chiming low and Clara's soft, steady breath against his cheek.",
                        "touch_and_kinesthetics": "Warmth of her waist and ribs beneath his steady palms and her fingers sliding into his nape.",
                        "smell": "Warm cotton, rain-washed jasmine, and clean skin.",
                        "taste": "Soft warmth on her lips.",
                    },
                    "triggered_memories": ["Standing on Beat 1's rainy stone steps ten weeks ago convinced nobody stayed without a trick."],
                    "emotions": {
                        "surface_emotion": "Patient, unarmored devotion",
                        "hidden_underlying_emotion": "Complete quiet peace knowing he has nothing left to hide from either Henrik or Clara",
                    },
                    "needs": ["Hold unshielded Clara close in unhurried warmth before Monday breaks"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete sovereign ease with zero locket and zero hesitation.",
                    "whole_life_pressure": "Monday's 2:00 PM plenary sitting and flying home to snowy Virginia by midweek.",
                    "sensory_perceptions": {
                        "sight": "Damian's unguarded dark eyes catching warm amber lamplight inches away.",
                        "hearing": "Soft trade wind rustling louvered cedar doors over quiet harbor water.",
                        "touch_and_kinesthetics": "Damian's lips tracing slow warmth along her jaw, neck, and the hollow above her collarbone while his palms rest steady along her waist.",
                        "smell": "Clean linen, salt breeze, and warm cedar.",
                        "taste": "Warmth against her lips.",
                    },
                    "triggered_memories": ["Watching Damian give Henrik unmocking grace at the marble table two hours ago."],
                    "emotions": {
                        "surface_emotion": "Dry, radiant tenderness",
                        "hidden_underlying_emotion": "Deep, settled certainty that this man is home",
                    },
                    "needs": ["Unwind completely in Damian's arms before Monday's gavel falls"],
                    "intentions": "Draw Damian close in slow, patient sensual warmth until the night fades cleanly into Monday.",
                    "internal_monologue": "Eighty-four orchard acres open to Bramwell's river trail, Henrik finally speaking like a mortal brother, and one hundred sixteen turns without forcing a single mind. Leave tomorrow's gavel outside the shutters and stay right here.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU HARBOR VERANDA SUITE - NIGHT\n\n"
                "Soft amber lamplight warms coral plaster while trade wind moves gently through open mahogany shutters. Unshielded CLARA leans effortlessly into Damian's warm palm, lifting both hands smoothly to unbutton his dark linen collar with dry, luminous tenderness. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {"emotional": "bright_forensic_command -> radiant_unhurried_devotion"},
                    "Unshielded Clara initiates unhurried, consensual gothic intimacy ahead of Monday's Dual-Bench Plenary",
                )
                + "\n\n"
                "CLARA\n"
                "Look at what happened in this room two hours ago, Damian. Henrik laid down a hundred sixty-two years of stiff older-brother stone without flinching, and you did not throw a single sarcastic barb back across the marble. Honestly, watching you two finally stand level makes eighty-four orchard acres look like the finest bargain in Virginia history. Come closer.\n\n"
                "Her fingertips glide warmly into the dark hair at his nape as she tilts her chin up, meeting his mouth in a slow, lingering kiss rich with quiet heat and chosen vulnerability.\n\n"
                "CLARA\n"
                "Unhurried, love. Keep your palms warm right along my waist and ribs while this soft linen slips easy off my shoulder. Tomorrow at two sharp Judge Halstead flips County Asset Tag four-oh-nine live from Virginia snow, seven harbors answer together, and Queen's Counsel Pemberton discovers Halvorsen Manor does not trade neighbors for private walls. Tonight let your lips trace slow along my jaw and throat while the harbor stays dark.\n\n"
                "Amber lamplight glides softly across warm skin as Damian's mouth moves in patient restraint from her lips along the curve of her neck down to the steady pulse above her collarbone, every caress lingering gently while her breath warms his cheek and her palms curve softly down his spine. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    25,
                    {"emotional": "sovereign_devoted_stillness -> quiet_unshakeable_peace"},
                    "Damian meets unshielded Clara in unhurried restraint and deep chosen presence before Monday's verdict",
                )
                + "\n\n"
                "CLARA\n"
                "Right there. Stay wholly close against me while the sailboat rigging chimes softly past the shutters and fourteen hours remain before any gavel falls. Zero brass lockets resting cold between us, zero secret nineteen-twenties vaults, zero old family ghosts left hiding in the corners of this room. Only warm skin, steady breath, your lips lingering softly along my collarbone, your hands patient along my back, and two stubborn people who chose every honest inch of this night. Hold me close until morning.\n\n"
                "Her mouth finds his again in slow, deep warmth as lamplight softens the curve of her shoulder and he draws her gently across the pale linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Monday morning breaks five hours before Justice Malcolm Rolle and Senior Circuit Judge Arthur Halstead open the live Dual-Bench Plenary Sitting across Nassau and Bramwell Crossing.",
            "prompt": "Step cleanly into Monday morning as Celeste Bain, Nadia Bethel, and Julian Brooks arrive ahead of court.",
        },
    }

    return [
        (move_177, beat_177),
        (move_178, beat_178),
        (move_179, beat_179),
        (move_180, beat_180),
    ]


def _build_chunk_14_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 181-184 (Morning Coffee and Bar Probation, Two Benches One Daylight, Page Forty-Two and the Cancelled Voucher, Henrik's Signature in Daylight)."""

    # =========================================================================
    # BEAT 181: Morning Coffee and Bar Probation (Monday, Jan 4, 2027 | 9:15 AM)
    # =========================================================================
    move_181 = (
        "Nine hours and fifty-five minutes across the fade-to-black to nine-fifteen bright Monday "
        "morning inside our sunlit coral-stone harbor suite, I push open the mahogany louvers "
        "onto crisp turquoise swells as unshielded Clara pours hot island coffee wearing my "
        "charcoal linen shirt with folded cuffs beside Henrik, Eleanor Marsh, and Owen Gallagher. "
        "Keeping both hands open and zero compulsion across one hundred and seventeen straight "
        "beats when Celeste Bain steps briskly through the courtyard arch behind Nadia Bethel "
        "and Julian Brooks, I ask Bain calmly whether she expects Justice Rolle to leave her "
        "Bahamian bar license unscratched once she puts Hugh Albury under oath at two o'clock."
    )
    beat_181 = {
        "turn_metadata": {
            "beat_id": 181,
            "scene_title": "Morning Coffee and Bar Probation",
            "location_id": "loc_nassau_harbor_suite",
            "in_world_timestamp": "2027-01-04T09:15:00Z",
            "in_world_day_label": "Monday, Jan 4, 2027 | 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 55 minutes",
            "calendar_check": "Advances monotonically +9h 55m from 2027-01-03T23:20:00Z (Beat 180) to 2027-01-04T09:15:00Z; grounded Monday morning four hours forty-five minutes before the Dual-Bench Plenary.",
            "why_cut_here": "Cuts cleanly from Beat 180's fade-to-black into crisp morning-after courtroom logistics, grounding Celeste Bain's unsentimental bar-probation realism and genuine friction with Owen Gallagher before court.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Marsh, and Julian Brooks need final witness synchronization from Celeste Bain and Nadia Bethel; Bain wants zero moral lecturing and clean procedural timing to limit her bar penalty to probation.",
                    "what_if_they_fail": "Any chain-of-custody gap or video drop between Nassau and Judge Halstead's Virginia bench hands Nigel Pemberton an adjournment past 4:00 PM.",
                    "why_now": "Four hours and forty-five minutes until Monday's 2:00 PM Dual-Bench Plenary Sitting.",
                },
                "value_charge_flip": "pre_court_alignment: provisional -> locked_with_unsentimental_realism",
                "active_opposition_and_clock": "4h 45m to 2:00 PM Plenary; 6h 45m to 4:00 PM Stay expiry.",
                "someone_behaves_badly": "Celeste Bain slices down Owen Gallagher's attempt to thank her with ice-cold Bahamian barrister disdain, refusing false camaraderie.",
            },
            "core_problem": "Celeste Bain is testifying strictly to save herself from disbarment and prison, and expects real twelve-month supervisory probation even if she destroys Hugh Albury on the stand.",
            "pressure_and_dilemma": "Working beside a coldly self-interested witness without pretending she is an ally while keeping Duty Marshal Seal 2027-ADM-01 and seven live court links spotless.",
            "active_triggers_and_rules_audit": _audit_triggers(
                ALL_TEN,
                {
                    "trg_foundry_vault_1924c_municipal_seal": (
                        "firing",
                        "Nadia Bethel and Julian Brooks verify Duty Marshal Seal 2027-ADM-01 is transferred straight from Supreme Court vault to Justice Rolle's bench.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_celeste_bain": {
                    "knows": [
                        "Presenting Bayshore's 1924 electrolytic-copper copy across American tables without independent assay guarantees Bahamian Bar supervisory probation and public censure",
                        "Candid sworn testimony authenticating tally 1924-C and naming Hugh Albury's holiday incinerator order is the exact margin separating twelve months probation from permanent disbarment",
                    ],
                    "falsely_believes": ["None; icy professional clarity"],
                    "hides": ["Sharp annoyance at Owen Gallagher trying to treat her like a reformed hero"],
                    "must_not_know": ["Supernatural biology behind Damian and Henrik"],
                },
                "npc_nadia_bethel": {
                    "knows": [
                        "Duty Marshal Tray 2027-ADM-01 logged clean through morning vault audit with zero seal tampering",
                        "Justice Rolle's court engineers already tested the encrypted video trunk into Virginia's Bramwell Courthouse Hearing Room One",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet Bahamian pride standing beside Julian Brooks ahead of a historic sitting"],
                    "must_not_know": ["Supernatural biology behind Damian and Henrik"],
                },
            },
            "cause_and_effect": "Beat 180 (Quiet Sunday night fade-to-black) -> Because Monday morning locks Bain's testimony, Duty Marshal Seal 2027-ADM-01, and all seven judicial video lines -> Everyone enters Nassau Supreme Court at 2:00 PM sharp with zero procedural seams.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste_bain",
                    "obvious_cliche_reaction": "Accept Owen Gallagher's gratitude warmly and apologize for her past.",
                    "original_chosen_reaction": "Cut Gallagher off flatly, name her expected twelve-month bar probation without blinking, and stick strictly to witness order.",
                    "new_light_reframe": "Preserves Bain's unsentimental intelligence right into the finale.",
                    "voice_fingerprint_check": "Velvet-edged, clipped Bahamian senior barrister cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Dry appreciation for Celeste Bain's total lack of theatrical remorse.",
                    "whole_life_pressure": "Five hours until two courts settle three seasons of 1864 ledgers.",
                    "sensory_perceptions": {
                        "sight": "Unshielded Clara relaxed in his rolled charcoal linen shirt beside morning coffee and Bain's crisp navy court suit.",
                        "hearing": "Bain slicing through Owen Gallagher's awkward gratitude cleanly.",
                        "touch_and_kinesthetics": "Warm morning sun along his sleeve by the open shutters.",
                        "smell": "Dark island roast, salt air, and Bain's faint dried vervain.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Hannah Greer cutting Grant Whitaker loose in fifteen flat seconds back in Season 2."],
                    "emotions": {
                        "surface_emotion": "Dry morning poise",
                        "hidden_underlying_emotion": "Quiet certainty seeing every piece locked cleanly for two PM",
                    },
                    "needs": ["Verify Bain's witness slot and Virginia's video trunk check"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Cold professional pride refusing pity over a twelve-month disciplinary sanction she intends to survive intact.",
                    "whole_life_pressure": "Reviewing her own Bahamian Bar mitigation brief before taking the stand at two-thirty.",
                    "sensory_perceptions": {
                        "sight": "Clara Reid pouring black coffee wholly unshielded without flinching near her brass pastille tin.",
                        "hearing": "Owen Gallagher stumbling over an unwanted thank-you.",
                        "touch_and_kinesthetics": "Stiff navy wool tailored sharp across her shoulders.",
                        "smell": "Dark coffee and sea breeze.",
                        "taste": "Dry bitter vervain lozenge.",
                    },
                    "triggered_memories": ["Hugh Albury calling her an overpromoted junior solicitor on Marshal Knowles's arrest transcript."],
                    "emotions": {
                        "surface_emotion": "Glacial, unsentimental briskness",
                        "hidden_underlying_emotion": "Razor satisfaction knowing Albury's bail ends before three PM",
                    },
                    "needs": ["Lock her exact courtroom examination sequence so Pemberton cannot cross-examine around her affidavit"],
                    "intentions": "Rebuff Gallagher flatly, confirm her sworn testimony order, and leave immediately for chambers.",
                    "internal_monologue": "Twelve months supervisory probation and public censure are survivable; felony spoliation beside Hugh Albury is not. Keep this witness sequence surgical and spare me American gratitude.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Calm morning radiance shifting seamlessly into crisp archival command.",
                    "whole_life_pressure": "Getting dressed for court and confirming Judge Halstead's Virginia link check.",
                    "sensory_perceptions": {
                        "sight": "Nadia Bethel's calm smile beside Julian Brooks's green court docket folder.",
                        "hearing": "Bain refusing false warmth with dry honesty.",
                        "touch_and_kinesthetics": "Soft cotton cuffs rolled cleanly above her wrists.",
                        "smell": "Fresh roast coffee and trade wind.",
                        "taste": "Warm dark coffee.",
                    },
                    "triggered_memories": ["Morning coffee in Bramwell kitchen before Judge Halstead's December seventh hearing."],
                    "emotions": {
                        "surface_emotion": "Bright, composed command",
                        "hidden_underlying_emotion": "Quiet relief that Bain is too smart to crack under Nigel Pemberton's cross",
                    },
                    "needs": ["Confirm all seven court video links and Duty Marshal Seal 2027-ADM-01 are cleared for 2:00 PM"],
                    "intentions": "Verify technical checks with Nadia and Julian, then head straight for Nassau Supreme Court.",
                    "internal_monologue": "Bain takes her probation standing upright without asking anyone for absolution, and Virginia's video trunk is already green. Time to finish Bay Street.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Raw determination to sit cleanly beside Eleanor Marsh after years of quiet panic.",
                    "whole_life_pressure": "St. Michaels's Maryland preservation pool closing its first bridge draw tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Celeste Bain dismissing his gratitude without blinking.",
                        "hearing": "Julian Brooks confirming all seven harbor feeds tested clear.",
                        "touch_and_kinesthetics": "Warm ceramic mug steady in both hands.",
                        "smell": "Coffee and coral dust.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Signing his recantation at 12:12 AM January first before Notary Deveaux."],
                    "emotions": {
                        "surface_emotion": "Stung, honest humility",
                        "hidden_underlying_emotion": "Quiet resolve to finish what he started on the witness bench",
                    },
                    "needs": ["Reclaim St. Michaels's 1864 seal cleanly at 2:00 PM"],
                    "intentions": "Absorb Bain's frost without whining and walk straight into court beside Marsh.",
                    "internal_monologue": "Fair enough, Counselor; I earned the frost on Tuesday. By four o'clock St. Michaels's seal goes home to Maryland and nobody holds our seawall hostage again.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU HARBOR VERANDA SUITE - MORNING\n\n"
                "Morning sun floods whitewashed coral stone. Unshielded CLARA, relaxed in Damian's rolled charcoal linen shirt, pours black coffee beside HENRIK, ELEANOR MARSH, and OWEN GALLAGHER as CELESTE BAIN steps crisp through the courtyard arch behind NADIA BETHEL and JULIAN BROOKS. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    10,
                    {"clothing_appearance": "damian_charcoal_linen_shirt_rolled_cuffs_no_locket", "emotional": "radiant_unhurried_devotion -> bright_courtroom_command"},
                    "Clara transitions cleanly from morning ease into Monday's Dual-Bench Plenary prep",
                )
                + "\n\n"
                "CELESTE BAIN\n"
                "Unscratched, Mr. Halvorsen? Hardly. I walked an unverified nineteen-twenty-four electrolytic-copper reproduction across two American tables under Bayshore letterhead. Justice Rolle will impose twelve months Bahamian Bar supervisory probation and a formal public censure before sunset, and I intend to take both standing upright without blinking. What I will NOT take is disbarment or prison for Hugh Albury's holiday kerosene fire.\n\n"
                "OWEN GALLAGHER sets his mug down quietly, looking straight at Bain.\n\n"
                "OWEN GALLAGHER\n"
                "For whatever it is worth, Counselor, unlocking that foundry gate on New Year's morning saved St. Michaels's charter and kept me out of a hole I dug myself. Thank you.\n\n"
                "CELESTE BAIN slices Gallagher off cleanly without lowering her briefcase.\n\n"
                "CELESTE BAIN\n"
                "Keep your Maryland sentiment in your pocket, Mr. Gallagher. I unlocked Vault Nineteen-Twenty-Four-C to save my own twenty-year license, not your seawall, and I am testifying at two-thirty sharp so Nigel Pemberton cannot twist my affidavit around me. Registrar Marsh, keep your examination to six factual questions.\n\n"
                "ELEANOR MARSH\n"
                "Six crisp questions and zero theatrics, Counselor Bain. You have my word.\n\n"
                "NADIA BETHEL holds up a stamped green Commonwealth court transfer slip beside JULIAN BROOKS. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_nadia_bethel",
                    25,
                    {"location": "nassau_harbor_suite", "emotional": "steady_bahamian_pride"},
                    "Nadia Bethel confirms Duty Marshal Seal 2027-ADM-01 and Virginia's encrypted video trunk passed morning bench inspection",
                )
                + "\n\n"
                "NADIA BETHEL\n"
                "Duty Marshal Seal Twenty-Twenty-Seven-A-D-M-Zero-One transferred intact from Supreme Court vault onto Justice Rolle's evidence table ten minutes ago, zero tampering. And Bahamian court engineers just ran a clean encrypted test feed straight into Senior Judge Arthur Halstead's bench in snowy Virginia.\n\n"
                "JULIAN BROOKS\n"
                "Charleston, Savannah, Annapolis, Cape May, and Wilmington all logged live green checks too, Clara, and Isabel reports Nigel Pemberton already checked into chambers wearing fresh silk.\n\n"
                "CLARA lifts her coffee mug once toward Henrik and Damian, calm and bright.\n\n"
                "CLARA\n"
                "One hundred seventeen straight turns without a single forced mind, Virginia's Deed Book C waiting beside Asset Tag four-oh-nine, and four hours forty-five minutes until two benches open together. Give me ten minutes for wool and sensible heels; let us go end Bay Street."
            )
        },
        "player_handoff": {
            "active_dilemma": "Four hours forty-five minutes remain until Monday's 2:00 PM Dual-Bench Plenary Sitting links Justice Malcolm Rolle in Nassau live with Senior Circuit Judge Arthur Halstead in snowy Virginia.",
            "prompt": "Take your seat in Nassau Supreme Court at 2:00 PM sharp as both benches convene and all seven Eastern Seaboard charters answer in daylight.",
        },
    }

    # =========================================================================
    # BEAT 182: Two Benches, One Daylight (Monday, Jan 4, 2027 | 2:00 PM)
    # [EXPIRES Season 3 Trigger #1: trg_palmetto_charleston_schism_ledger]
    # =========================================================================
    move_182 = (
        "Four hours and forty-five minutes later at two o'clock sharp Monday afternoon inside "
        "packed Nassau Supreme Court Admiralty Bench beneath slow brass fans, I sit motionless "
        "behind the mahogany gallery rail beside Henrik and Vivienne Hargrave with both hands "
        "flat and zero compulsion across one hundred and eighteen straight beats as Senior "
        "Justice Malcolm Rolle bangs his gavel simultaneously beside a crisp split-screen live "
        "video bench linking Senior Circuit Judge Arthur Halstead in snowy Bramwell Courthouse "
        "Hearing Room One. Watching Clerk Walter Hollis wheel County Asset Tag four-oh-nine "
        "onto Virginia's rail beside Sheriff Harlan and Investigator Galloway while all six "
        "coastal houses appear live on docket monitors, I track Queen's Counsel Nigel Pemberton "
        "rising calmly to challenge Virginia's remote ultraviolet feed."
    )
    beat_182 = {
        "turn_metadata": {
            "beat_id": 182,
            "scene_title": "Two Benches, One Daylight",
            "location_id": "loc_nassau_supreme_court_bench",
            "in_world_timestamp": "2027-01-04T14:00:00Z",
            "in_world_day_label": "Monday, Jan 4, 2027 | 2:00 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 45 minutes",
            "calendar_check": "Advances monotonically +4h 45m from 2027-01-04T09:15:00Z (Beat 181) to 2027-01-04T14:00:00Z; grounded at 2:00 PM sharp opening of the Nassau-Virginia Dual-Bench Plenary Sitting.",
            "why_cut_here": "Pays off the entire Season 3 seven-house alliance live across two nations: Senior Judge Arthur Halstead and Justice Malcolm Rolle synchronize all seven Eastern Seaboard charters in real time without Vault One ever leaving Virginia, cleanly defeating Nigel Pemberton's first objection and retiring trg_palmetto_charleston_schism_ledger.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "All seven Eastern Seaboard houses want synchronized live judicial attestation entered before 4:00 PM; Nigel Pemberton wants to disqualify Virginia's remote UV feed under Privy Council evidence rules.",
                    "what_if_they_fail": "London's Crown-Reserve arbitration stay locks all seven charters indefinitely past 4:00 PM.",
                    "why_now": "2:00 PM sharp opening of the two-hour plenary window.",
                },
                "value_charge_flip": "seven_charter_schism: fractured -> permanently_synchronized_under_dual_bench_seal",
                "active_opposition_and_clock": "2 hours remaining before Monday 4:00 PM stay expiry; Nigel Pemberton challenging remote evidence.",
                "someone_behaves_badly": "Nigel Pemberton attempts to dismiss Bramwell County's archival lamp as an uncertified provincial gadget until Judge Halstead slices his objection cleanly on live international feed.",
            },
            "core_problem": "London's Crown-Reserve writ bet everything on forcing Vault One out of Virginia or fracturing one of the seven coastal houses before 4:00 PM.",
            "pressure_and_dilemma": "Even one missing coastal attestation or disqualified remote camera collapses the entire two-hour window.",
            "active_triggers_and_rules_audit": _audit_triggers(
                ALL_TEN,
                {
                    "trg_palmetto_charleston_schism_ledger": (
                        "expired_explicitly",
                        "ALL SEVEN Eastern Seaboard houses (Charleston, Savannah, Annapolis, Cape May, Wilmington, St. Michaels, and Bramwell via live Judge Halstead video) enter synchronized judicial attestation, permanently closing the Charleston Palmetto Schism!",
                    ),
                    "trg_panamanian_bar_arrest_warrant": (
                        "firing",
                        "Dual-Bench Plenary Sitting opens live at 2:00 PM sharp across Nassau and snowy Virginia.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_judge_halstead": {
                    "knows": [
                        "Vault One's mahogany Fourth Seal box, 1864 Sanctuary Charter, Bramwell Deed Book C, and County Asset Tag 409 sit physically before him in snowy Bramwell Hearing Room One under Sheriff Cole Harlan's and Clerk Walter Hollis's sworn chain of custody",
                        "He certifies every millimeter of Bramwell County's 365nm ultraviolet inspection under United States Federal and Virginia judicial seal directly into Justice Rolle's Nassau record",
                    ],
                    "falsely_believes": ["This is strictly a landmark transatlantic maritime heritage adjudication"],
                    "hides": ["Dry Virginia amusement puncturing London Queen's Counsel's condescension over County Asset Tag 409"],
                    "must_not_know": ["Supernatural biology behind Damian and Henrik"],
                },
                "npc_nigel_pemberton": {
                    "knows": [
                        "Senior Circuit Judge Arthur Halstead's live Virginia judicial certification just defeated his technical objection to remote inspection",
                        "All seven coastal houses just entered synchronized live attestation, meaning London's Crown-Reserve stay will fall unless Albury's 1924 defense somehow holds",
                    ],
                    "falsely_believes": ["None; he already anticipated Albury's collapse and is preparing his Henrik 1864 Rider cleanly"],
                    "hides": ["Clinical annoyance that nobody warned him Judge Halstead held a state-certified 365nm lamp on county rolls"],
                    "must_not_know": ["That Bramwell Deed Book C folio 88 is sitting right beside Vault One in Judge Halstead's courtroom"],
                },
            },
            "cause_and_effect": "Beat 181 (Morning witness alignment and encrypted video check) -> Because Senior Judge Arthur Halstead certifies Vault One and County Asset Tag 409 live alongside all six coastal charters -> Charleston's schism closes permanently (`trg_palmetto_charleston_schism_ledger` expires) and Justice Rolle calls Julian Brooks and Celeste Bain to detonate Hugh Albury's 1924 perjury next.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_judge_halstead",
                    "obvious_cliche_reaction": "Give a grand sentimental speech about Virginia freedom.",
                    "original_chosen_reaction": "Cut down Pemberton's condescension in three dry Virginia judicial sentences certifying County Asset Tag 409 under federal bench seal.",
                    "new_light_reframe": "Pays off Season 2 Beat 118's county-asset triumph straight into Season 3's transatlantic climax.",
                    "voice_fingerprint_check": "Austere, bone-dry Virginia senior circuit judge cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, sharp pride watching Bramwell Crossing's small-county courthouse hold the entire Atlantic coast steady without moving Vault One an inch.",
                    "whole_life_pressure": "Watching Hugh Albury's white-knuckled glare from the remand dock as the seven-house monitor lights green.",
                    "sensory_perceptions": {
                        "sight": "Snow falling softly past Bramwell Courthouse's tall arched windows on the high-definition courtroom screen beside Clerk Hollis's hooded violet lamp.",
                        "hearing": "Graham Pinckney, Margaret Fenwick, Lydia Brennan, Thomas Okafor, Nora Kowalski, and Owen Gallagher entering seven synchronized judicial attestations.",
                        "touch_and_kinesthetics": "Warm polished mahogany rail beneath his open hands.",
                        "smell": "Wax polish, humid lime breeze, and faint vervain.",
                        "taste": "Dry court air.",
                    },
                    "triggered_memories": ["Standing in Bramwell Hearing Room One in Beat 118 when Clerk Hollis first wheeled out County Asset Tag 409."],
                    "emotions": {
                        "surface_emotion": "Still, wry composure",
                        "hidden_underlying_emotion": "Deep pride watching Clara's paragraph-four insight crush London's hostage trap",
                    },
                    "needs": ["Watch Brooks and Bain finish demolishing Albury's 1924 defense cleanly"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_justice_rolle",
                    "entity_type": "human",
                    "unconscious_effects": "Commanding Commonwealth impartiality savoring a flawlessly run transatlantic dual bench.",
                    "whole_life_pressure": "Concluding both the seven-charter writ and Albury's criminal perjury remand cleanly before 4:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Judge Halstead's crisp black robe on live video beside Nassau's mahogany royal seal.",
                        "hearing": "Pemberton conceding the remote objection with dry Lincoln's Inn grace.",
                        "touch_and_kinesthetics": "Cool polished gavel resting square beneath his palm.",
                        "smell": "Old cedar paneling and starch.",
                        "taste": "Plain chilled water.",
                    },
                    "triggered_memories": ["Signing his 5:14 AM Arrest Writ on Saturday morning."],
                    "emotions": {
                        "surface_emotion": "Formidable judicial command",
                        "hidden_underlying_emotion": "Quiet admiration for Judge Halstead's dry puncturing of Temple Bar hauteur",
                    },
                    "needs": ["Enter all seven synchronized coastal attestations onto the plenary docket and move directly to Exhibit 2027-ADM-01"],
                    "intentions": "Overrule Pemberton's remote-lamp objection, close Charleston's schism formally, and call Julian Brooks.",
                    "internal_monologue": "All seven Eastern Seaboard houses synchronized under live judicial seal before two-thirty, and Judge Halstead just verified Vault One without moving it a millimeter out of Virginia. Now let us hear Mr. Brooks and Counselor Bain on Bayshore's 1924 foundry forgery.",
                },
                {
                    "character_id": "npc_nigel_pemberton",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental English courtroom pragmatism shifting smoothly to Plan B without showing a blink of dismay.",
                    "whole_life_pressure": "Keeping his own reputation clear of Hugh Albury's impending bail revocation.",
                    "sensory_perceptions": {
                        "sight": "All six coastal monitors flashing green judicial seals beside Judge Halstead's live Virginia feed.",
                        "hearing": "Judge Halstead dryly citing Virginia Library conservation calibration certificates.",
                        "touch_and_kinesthetics": "Crisp leather strap of his private briefcase holding Henrik's 1864 rider right beside his shoe.",
                        "smell": "Polished mahogany and bitter vervain.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Losing a minor procedural motion in the House of Lords before winning the substantive property lien ten minutes later."],
                    "emotions": {
                        "surface_emotion": "Immaculate, unruffled poise",
                        "hidden_underlying_emotion": "Cool readiness to let Albury sink while saving his real strike for Halvorsen Manor",
                    },
                    "needs": ["Concede the remote-lamp ruling cleanly without antagonizing Justice Rolle before presenting Henrik's 1864 rider"],
                    "intentions": "Yield gracefully on Asset Tag 409 and watch Brooks's chemistry presentation closely.",
                    "internal_monologue": "A provincial county UV lamp certified by a sitting Federal Circuit Judge; well played, Miss Reid. Let Hugh's wretched 1924 foundry mess burn out on the record; my real instrument stays dry inside my briefcase for three o'clock.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Electrified archival triumph watching snowy Bramwell Crossing appear live inside Nassau Supreme Court.",
                    "whole_life_pressure": "Tracking every single exhibit timestamp so Pemberton gets zero procedural footing.",
                    "sensory_perceptions": {
                        "sight": "Sheriff Cole Harlan standing tall behind Walter Hollis's shoulder in Virginia snow.",
                        "hearing": "Graham Pinckney and Margaret Fenwick entering synchronized judicial seals cleanly.",
                        "touch_and_kinesthetics": "Cool smooth folio edges beneath her steady fingers.",
                        "smell": "Courtroom cedar and salt air.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Standing on snowy Founders' Archive steps when this whole coastal storm began."],
                    "emotions": {
                        "surface_emotion": "Ice-clear poise",
                        "hidden_underlying_emotion": "Fierce joy seeing Bramwell's tiny county lamp answer London Queen's Counsel live",
                    },
                    "needs": ["Keep momentum rolling straight into Julian Brooks and Celeste Bain's perjury detonation"],
                    "intentions": "Enter Bramwell's formal custodial co-attestation live beside Judge Halstead and Eleanor Marsh.",
                    "internal_monologue": "Seven for seven in broad daylight, Charleston's schism dead forever, and Vault One never moved an inch out of Virginia snow. Now bring out Page Forty-Two, Julian.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU SUPREME COURT ADMIRALTY BENCH - AFTERNOON\n\n"
                "Twin court screens link snowy Bramwell Hearing Room One, where SENIOR JUDGE ARTHUR HALSTEAD sits beside CLERK WALTER HOLLIS, SHERIFF COLE HARLAN, Vault One, and County Asset Tag 409, into SENIOR JUSTICE MALCOLM ROLLE's bench before Damian, unshielded CLARA, HENRIK, ELEANOR MARSH, VIVIENNE HARGRAVE, OWEN GALLAGHER, and JULIAN BROOKS.\n\n"
                "GRAHAM PINCKNEY (V.O.)\n"
                "Charleston Chancery enters full judicial attestation, My Lord: Victor Delacroix stands expelled, Wharf Fourteen rests under local Battery trustees, and our original eighteen sixty-four ledger stands ready for restitution.\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Annapolis Chancery, Savannah's Lydia Brennan, Cape May's Thomas Okafor, and Wilmington's Nora Kowalski enter synchronized judicial seals live on the docket, My Lord, matching every eighteen sixty-four counterpart line by line.\n\n"
                "OWEN GALLAGHER\n"
                "St. Michaels enters its sworn recantation and Maryland municipal preservation bridge live beside Registrar Marsh, My Lord. All six coastal charters stand whole in daylight.\n\n"
                "Queen's Counsel NIGEL PEMBERTON rises smoothly beside a taut HUGH ALBURY.\n\n"
                "NIGEL PEMBERTON\n"
                "My Lord, while six coastal monitors are admirably punctual, London's Privy Council writ demands certified judicial inspection of Virginia's Fourth Seal box. An unverified small-county ultraviolet lamp wheeled onto a remote television screen hardly meets Crown evidentiary standards.\n\n"
                "SENIOR JUDGE ARTHUR HALSTEAD leans calmly toward his snowy Virginia bench microphone, bone-dry.\n\n"
                "SENIOR JUDGE HALSTEAD (V.O.)\n"
                "Good afternoon, Counselor Pemberton. Bramwell County Asset Tag four-oh-nine is a Virginia State Library certified three-hundred-sixty-five-nanometer archival lamp inspected under court seal last month, and I am a sitting United States Circuit Judge certifying every millimeter Clerk Walter Hollis illuminates before my own eyes right now. Vault One stays bolted inside Virginia, and Bramwell Crossing's seventh attestation is entered.\n\n"
                "CLARA\n"
                "Custodial co-attestation confirmed from Nassau beside Registrar Marsh, Your Honor, matching every seal margin without moving Vault One an inch past Bramwell's stone.\n\n"
                "JUSTICE MALCOLM ROLLE stamps his docket book sharp with crisp finality. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_palmetto_charleston_schism_ledger",
                    100,
                    {
                        "activation_status": "active -> expired",
                        "intensity_level": "resolved_all_seven_coastal_houses_synchronized_in_daylight",
                    },
                    "All seven Eastern Seaboard charters enter synchronized live dual-bench attestation, permanently resolving Charleston's Palmetto Schism",
                )
                + "\n\n"
                "JUSTICE MALCOLM ROLLE\n"
                "Objection overruled cleanly, Mr. Pemberton. Seven of seven Eastern Seaboard charters stand synchronized on dual-bench record at two-eighteen PM, extinguishing Charleston's schism permanently. Clerk Hollis, turn the Fourth Seal underside beneath your violet lamp while Chief Conservation Chemist Julian Brooks unseals Duty Marshal Tray Twenty-Twenty-Seven-A-D-M-Zero-One here in Nassau!"
            )
        },
        "player_handoff": {
            "active_dilemma": "All seven Eastern Seaboard houses are synchronized and Charleston's schism is closed forever; now Julian Brooks and Celeste Bain take the floor to shatter Hugh Albury's 1924 Loss-Replacement perjury and revoke his bail.",
            "prompt": "Watch the dual-bench forensic reveal as County Asset Tag 409 in Virginia matches Page 42 of Nassau's rescued May 1924 Casting Ledger and Celeste Bain takes the sworn witness stand.",
        },
    }

    # =========================================================================
    # BEAT 183: Page Forty-Two and the Cancelled Voucher (Monday, Jan 4, 2027 | 2:38 PM)
    # [EXPIRES Season 3 Triggers #2, #3, #4, #5]
    # =========================================================================
    move_183 = (
        "Thirty-eight minutes later at two-thirty-eight Monday afternoon inside the hushed, "
        "packed Nassau courtroom while snowy Bramwell Courthouse stays live on screen beside "
        "Justice Rolle's mahogany bench, I sit dead still behind the rail beside Henrik with "
        "open hands and zero compulsion across one hundred and nineteen straight beats. "
        "Watching Julian Brooks and Nadia Bethel lay the charred May eighteenth, nineteen-twenty-four "
        "Foundry Casting Ledger and intact cancelled December twenty-first, eighteen sixty-four "
        "Cotton-Sterling Voucher beside Locker Fourteen's genuine Alloy Pour Three Sixth Seal, "
        "I keep my eyes locked straight on Hugh Albury as Celeste Bain steps unruffled onto "
        "the sworn witness stand."
    )
    beat_183 = {
        "turn_metadata": {
            "beat_id": 183,
            "scene_title": "Page Forty-Two and the Cancelled Voucher",
            "location_id": "loc_nassau_supreme_court_bench",
            "in_world_timestamp": "2027-01-04T14:38:00Z",
            "in_world_day_label": "Monday, Jan 4, 2027 | 2:38 PM",
        },
        "author_simulation": {
            "time_step_duration": "38 minutes",
            "calendar_check": "Advances monotonically +38m from 2027-01-04T14:00:00Z (Beat 182) to 2027-01-04T14:38:00Z; continuous inside the Dual-Bench Plenary Sitting.",
            "why_cut_here": "Delivers the full Season 3 evidentiary detonation: live Virginia UV proof + rescued May 1924 Casting Ledger Page 42 + cancelled Dec 21, 1864 Cotton-Sterling Voucher + Celeste Bain's razor-calm sworn testimony shatter Hugh Albury's bail, send Marshal Knowles across the rail with cuffs, and cleanly expire four stacked Season 3 triggers.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Marsh, Brooks, and Bain prove Bayshore's 1924 forgery and holiday spoliation beyond doubt; Hugh Albury desperately tries to break Bain's credibility from the defense dock.",
                    "what_if_they_fail": "Bayshore's 120-hour stay and Jan 5 recoupment lien survive past 4:00 PM.",
                    "why_now": "Middle of the two-hour plenary sitting with both courts recording live.",
                },
                "value_charge_flip": "albury_legal_immunity: bailed_managing_director -> bail_revoked_felony_custody",
                "active_opposition_and_clock": "1h 22m until 4:00 PM deadline; Albury's explosive outrage and Pemberton waiting in silence.",
                "someone_behaves_badly": "Hugh Albury erupts in venomous bay-street fury from the dock, shouting insults at Celeste Bain until Justice Rolle revokes his $2M bail on the spot.",
            },
            "core_problem": "Proving both 1864 sterling satisfaction AND 1924 Whitaker-Bayshore criminal collusion simultaneously so every offshore lien dies permanently.",
            "pressure_and_dilemma": "Celeste Bain must testify cleanly under oath knowing her own admissions seal twelve months of Bahamian Bar probation even as they bury Hugh Albury.",
            "active_triggers_and_rules_audit": _audit_triggers(
                NINE_AFTER_182,
                {
                    "trg_fifth_seal_nassau_provenance": (
                        "expired_explicitly",
                        "Live Virginia UV verification of B.M.H. Ledger IV matches Locker 14's genuine Alloy Pour III Sixth Seal and the cancelled Dec 21, 1864 Cotton-Sterling Voucher, settling 1864 provenance permanently.",
                    ),
                    "trg_nassau_sixth_seal_admiralty_lien": (
                        "expired_explicitly",
                        "May 1924 Whitaker-Bayshore collusion and 1864 full sterling payment permanently vacate Bayshore's Jan 5 recoupment lien.",
                    ),
                    "trg_bay_street_bloodline_counter_bond": (
                        "expired_explicitly",
                        "Both statutory escape keys (1924 forgery proof + Owen Gallagher's uncoerced recantation) formally vacate the 120-hour Seizure Stay.",
                    ),
                    "trg_foundry_vault_1924c_municipal_seal": (
                        "expired_explicitly",
                        "Duty Marshal Seal 2027-ADM-01 completes its perjury-chain purpose in open court, revoking Hugh Albury's $2M bail.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_hugh_albury": {
                    "knows": [
                        "Page 42 of the May 18, 1924 Casting Ledger, Horace Whitaker's Richmond counter-signature, and Celeste Bain's sworn testimony just proved criminal perjury and holiday evidence destruction in open court",
                        "Justice Rolle just revoked his $2M bail and ordered Marshal Knowles to cuff him straight out of court",
                    ],
                    "falsely_believes": ["That shouting at Bain will intimidate Bahamian spectators into doubting her"],
                    "hides": ["Raw panic beneath aristocratic outrage realizing his Bay Street empire just collapsed on live international cameras"],
                    "must_not_know": ["That Nigel Pemberton is already detaching London Chancery's representation from Albury personally"],
                },
                "npc_celeste_bain": {
                    "knows": [
                        "Her six crisp sworn answers just destroyed Albury's bail while establishing full officer-of-the-court candor for her own bar-mitigation record",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Ice-cold vindication hearing Albury lose his composure completely"],
                    "must_not_know": ["Supernatural biology behind Damian and Henrik"],
                },
            },
            "cause_and_effect": "Beat 182 (All seven charters synchronized and Judge Halstead certified Asset Tag 409) -> Because Brooks, Bethel, Vivienne, and sworn Celeste Bain match Virginia's live UV underside to Page 42 and the cancelled 1864 voucher -> Justice Rolle vacates four Season 3 triggers and revokes Hugh Albury's bail, clearing the floor for Nigel Pemberton to spring Henrik's November 1864 Rider.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste_bain",
                    "obvious_cliche_reaction": "Gloat emotionally or weep on the witness stand.",
                    "original_chosen_reaction": "Answer all six questions in clipped, surgical courtroom English, refusing to flinch even when Hugh Albury shouts straight at her from the dock.",
                    "new_light_reframe": "Makes Bain's self-preserving testimony lethal and unforgettable.",
                    "voice_fingerprint_check": "Razor-dry Commonwealth barrister cadence.",
                },
                {
                    "character_id": "npc_hugh_albury",
                    "obvious_cliche_reaction": "Accept defeat with quiet aristocratic dignity.",
                    "original_chosen_reaction": "Crack sharply under public disgrace, snapping viciously at Bain and Marshal Knowles until Rolle shuts him down with cuffs.",
                    "new_light_reframe": "Contrasts Albury's crumbling vanity against Pemberton's terrifying English stillness beside him.",
                    "voice_fingerprint_check": "Fracturing Bahamian patrician rage.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, razor alertness: Albury is finished, which means Nigel Pemberton's briefcase unlatches next.",
                    "whole_life_pressure": "Watching Henrik sit rock-still beside him ready for Clause Three.",
                    "sensory_perceptions": {
                        "sight": "Steel handcuffs glinting on Marshal Knowles's belt beside Albury's rumpled cream sleeve while Pemberton calmly rests one pale hand on his leather latch.",
                        "hearing": "Justice Rolle vacating four maritime writs in crisp succession.",
                        "touch_and_kinesthetics": "Henrik's steady shoulder calm an inch to his left.",
                        "smell": "Charred 1924 rag paper faint from the evidence rail and cold courtroom cedar.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Grant Whitaker being cuffed out of Bramwell Hearing Room One in Beat 120."],
                    "emotions": {
                        "surface_emotion": "Ice-calm readiness",
                        "hidden_underlying_emotion": "Focused anticipation as the real final duel shifts straight to Nigel Pemberton",
                    },
                    "needs": ["Hold completely steady as Pemberton unveils Henrik's November 1864 Rider next"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Pure forensic craft singing on an international stage.",
                    "whole_life_pressure": "Keeping charred 1924 rag parchment flat under glass without losing a flake.",
                    "sensory_perceptions": {
                        "sight": "Clerk Hollis's turquoise 365nm glow on the Virginia screen matching the burnt brass collar right in his white-gloved palms.",
                        "hearing": "A low collective murmur across the packed press gallery including Isabel's rapid typing.",
                        "touch_and_kinesthetics": "Cotton museum gloves cool and spotless.",
                        "smell": "Soot, brass polish, and cedar.",
                        "taste": "Dry chalky dust.",
                    },
                    "triggered_memories": ["Flipping Bramwell's Fourth Seal box under Asset Tag 409 in Beat 118."],
                    "emotions": {
                        "surface_emotion": "Crisp scientific authority",
                        "hidden_underlying_emotion": "Thrilled vindication seeing metallurgy defeat a billionaire syndicate",
                    },
                    "needs": ["Enter all four matched exhibits cleanly onto both courts' joint record"],
                    "intentions": "Match Virginia's live UV underside directly to Page 42 and the cancelled 1864 voucher.",
                    "internal_monologue": "Horace Whitaker's Richmond signature in 1864, Dominion's May 14, 1924 cable from Galloway, and Page Forty-Two's electrolytic copper cast sitting right under Justice Rolle's nose. Case closed on the forgery.",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Total professional discipline shielding her future bar standing syllable by syllable.",
                    "whole_life_pressure": "Waiting to hear Justice Rolle's exact bar-probation order at four o'clock.",
                    "sensory_perceptions": {
                        "sight": "Hugh Albury flushing crimson across the remand rail while Nigel Pemberton refuses to meet Albury's eyes.",
                        "hearing": "Marshal Knowles stepping smartly forward with polished handcuffs.",
                        "touch_and_kinesthetics": "Cool oak witness stand beneath her gloved palms.",
                        "smell": "Cedar varnish and bitter vervain.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Standing alone on Admiralty Quay on New Year's Eve deciding whether to slide that brass tally across coral stone."],
                    "emotions": {
                        "surface_emotion": "Surgical, zero-remorse clarity",
                        "hidden_underlying_emotion": "Cool satisfaction watching Hugh Albury reap his own holiday arrogance",
                    },
                    "needs": ["Step cleanly off the stand with her perjury-whistleblowing record spotless"],
                    "intentions": "Deliver six exact sworn facts confirming Albury's perjury and incinerator order.",
                    "internal_monologue": "Look at Nigel Pemberton sitting silent beside him; London already cut Hugh loose. Six clean answers, zero excuses, and I keep my license.",
                },
                {
                    "character_id": "npc_hugh_albury",
                    "entity_type": "human",
                    "unconscious_effects": "Decades of untouchable Bay Street entitlement shattering in front of international press.",
                    "whole_life_pressure": "Criminal remand in Nassau and Bayshore's board stripping his authority by dinner.",
                    "sensory_perceptions": {
                        "sight": "Isabel Morales's press notebook flying two rows back while Marshal Knowles reaches for his wrist.",
                        "hearing": "Justice Rolle revoking his $2M bail in clipped Commonwealth thunder.",
                        "touch_and_kinesthetics": "Cold steel closing hard over his immaculate cream cuff.",
                        "smell": "Warm sweat and courtroom wood.",
                        "taste": "Bitter bile.",
                    },
                    "triggered_memories": ["Boasting on Estrella del Mar's teak deck forty-eight hours ago."],
                    "emotions": {
                        "surface_emotion": "Explosive patrician rage",
                        "hidden_underlying_emotion": "Crushing terror realizing Nigel Pemberton is not going to argue his bail",
                    },
                    "needs": ["Force Pemberton to spring the 1864 Halvorsen rider before he is led out"],
                    "intentions": "Snarl at Bain and demand Pemberton crush Halvorsen Manor right now.",
                    "internal_monologue": "Traitorous little clerk, and look at Pemberton sitting there like granite! Fine, drag me out in irons, Marshal, yet Halvorsen Manor does not walk out of this room untouched!",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU SUPREME COURT ADMIRALTY BENCH - CONTINUOUS\n\n"
                "On Virginia's live screen, Clerk Hollis's violet lamp lights `B.M.H., Nassau Ledger IV` crisp beneath the mahogany box. Wearing white cotton gloves beside NADIA BETHEL and VIVIENNE HARGRAVE, JULIAN BROOKS holds the charred May 18, 1924 Casting Ledger and cancelled Dec 21, 1864 Cotton-Sterling Voucher beside Locker 14's genuine Alloy Pour III Sixth Seal while CELESTE BAIN sits ice-calm in the witness box.\n\n"
                "JULIAN BROOKS\n"
                "Four-way forensic match entered onto both benches, My Lord: Virginia's live ultraviolet plate matches Locker Fourteen's genuine Alloy Pour Three Sixth Seal, Thomas Hargrave's November sixty-four pour-book, AND Vault Nineteen-Twenty-Four-C's Page Forty-Two recording Bayshore's May eighteenth, nineteen-twenty-four electrolytic-copper counterfeit cast beside Horace Whitaker's cancelled eighteen sixty-four Cotton-Sterling Voucher!\n\n"
                "ELEANOR MARSH\n"
                "Counselor Bain, under oath: did Managing Director Hugh Albury knowingly submit a false nineteen-twenty-four Loss-Replacement Certificate to this bench and order Vault Nineteen-Twenty-Four-C burned on New Year's morning without your consent?\n\n"
                "CELESTE BAIN\n"
                "Yes, Registrar Marsh. I authenticated tarnished tally Nineteen-Twenty-Four-C directly to Deputy Archivist Bethel and summoned this court's Duty Clerk the moment I learned Mr. Albury moved the foundry furnace burn up twenty-one hours to destroy subpoenaed evidence.\n\n"
                "HUGH ALBURY lunges upright behind the defense rail, cream tailoring rumpling in venomous fury.\n\n"
                "HUGH ALBURY\n"
                "You treacherous, overpromoted little clerk! You carried that brass across Virginia and Charleston yourself! Sit down, Nigel, and bury these provincials!\n\n"
                "SENIOR JUSTICE MALCOLM ROLLE's gavel cracks sharp like thunder across the silent gallery. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_fifth_seal_nassau_provenance",
                    100,
                    {"activation_status": "active -> expired", "intensity_level": "resolved_1864_sterling_satisfaction_and_alloy_pour_iii_verified"},
                    "Dual-bench forensic verification settles 1864 Nassau Sixth Seal provenance permanently",
                )
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_nassau_sixth_seal_admiralty_lien",
                    100,
                    {"activation_status": "active -> expired", "intensity_level": "vacated_by_proven_1924_whitaker_bayshore_collusion"},
                    "Proven May 1924 Whitaker-Bayshore collusion permanently vacates Bayshore's Jan 5 recoupment lien",
                )
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_bay_street_bloodline_counter_bond",
                    100,
                    {"activation_status": "active -> expired", "intensity_level": "vacated_by_1924_forgery_proof_and_gallagher_recantation"},
                    "Both statutory escape keys permanently vacate the 120-hour Cross-Collateral Seizure Stay",
                )
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_foundry_vault_1924c_municipal_seal",
                    100,
                    {"activation_status": "active -> expired", "intensity_level": "completed_criminal_perjury_bail_revoked"},
                    "Duty Marshal Preservation Chain 2027-ADM-01 completes in open court, triggering Albury's bail revocation",
                )
                + "\n\n"
                "JUSTICE MALCOLM ROLLE\n"
                "Enough! Bayshore's eighteen sixty-four recoupment lien, its one-hundred-twenty-hour St. Michaels seizure stay, and its nineteen-twenty-four provenance claim are permanently VACATED for criminal fraud! Mr. Albury, your two-million-dollar bail is revoked immediately; Marshal Knowles, place him in Commonwealth remand custody for felony perjury and spoliation!\n\n"
                "MARSHAL CAPTAIN WARREN KNOWLES snaps cold steel cuffs cleanly onto Hugh Albury's wrists. Beside the empty chair, NIGEL PEMBERTON does not glance at Albury once, clicking open two polished brass latches on his dark leather briefcase. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_hugh_albury",
                    100,
                    {"location": "nassau_supreme_court_remand_custody", "emotional": "explosive_patrician_rage -> cuffed_ruin"},
                    "Marshal Knowles handcuffs Hugh Albury as Justice Rolle revokes his $2M bail for perjury and spoliation",
                )
                + "\n\n"
                "NIGEL PEMBERTON\n"
                "With respect, My Lord, and Your Honor in Virginia: London Chancery withdraws all opposition to the seven coastal charters immediately. Before either bench rises, however, I file one wholly separate, unrecorded November twelfth, eighteen sixty-four Crown-Admiralty Co-Signatory Rider bearing Henrik Halvorsen's own personal ink directly over Halvorsen Manor."
            )
        },
        "player_handoff": {
            "active_dilemma": "Hugh Albury is in handcuffs and four Season 3 triggers just expired cleanly, yet Nigel Pemberton just unlatched Henrik's November 12, 1864 Co-Signatory Rider in front of both benches.",
            "prompt": "Stand beside Henrik in daylight as Judge Halstead opens 1864 Bramwell Deed Book C live on screen and you answer Pemberton's surviving 84-acre easement claim.",
        },
    }

    # =========================================================================
    # BEAT 184: Henrik's Signature in Daylight (Monday, Jan 4, 2027 | 3:18 PM)
    # =========================================================================
    move_184 = (
        "Forty minutes later at three-eighteen Monday afternoon as Nassau's courtroom hushes "
        "tight beneath the brass fans with forty-two minutes left before four o'clock, I stand "
        "quietly beside Henrik at the mahogany gallery rail with both hands open and zero "
        "compulsion across one hundred and twenty consecutive beats while Queen's Counsel "
        "Nigel Pemberton lays the unrecorded November twelfth, eighteen sixty-four Crown-Admiralty "
        "Co-Signatory Rider onto Justice Rolle's baize. Catching Henrik's steady, unguarded nod "
        "beside his scarred left shoulder as unshielded Clara signals Senior Judge Arthur "
        "Halstead on the Virginia screen to lay crumbling eighteen sixty-four Bramwell Deed "
        "Book C straight beneath County Asset Tag four-oh-nine, I wait calmly as Pemberton "
        "presses Clause Three's perpetual easement straight into open daylight."
    )
    beat_184 = {
        "turn_metadata": {
            "beat_id": 184,
            "scene_title": "Henrik's Signature in Daylight",
            "location_id": "loc_nassau_supreme_court_bench",
            "in_world_timestamp": "2027-01-04T15:18:00Z",
            "in_world_day_label": "Monday, Jan 4, 2027 | 3:18 PM",
        },
        "author_simulation": {
            "time_step_duration": "40 minutes",
            "calendar_check": "Advances monotonically +40m from 2027-01-04T14:38:00Z (Beat 183) to 2027-01-04T15:18:00Z; continuous inside the Dual-Bench Plenary Sitting.",
            "why_cut_here": "Brings Season 3's deepest personal crucible into open dual-bench daylight: Henrik owns his 1864 family rider without evasion, Judge Halstead and Clerk Hollis shatter outright forfeiture via Deed Book C folio 88, and Pemberton locks onto Clause Three's surviving 84-acre perpetual easement setting up Beat 185's permanent settlement.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nigel Pemberton demands a 20-year Crown-Admiralty Chancery stay over Halvorsen Manor under Clause Three; Henrik, Damian, and Clara prove principal satisfaction via Deed Book C and force a clean final resolution before 4:00 PM.",
                    "what_if_they_fail": "Halvorsen Manor wins the seven-charter war yet walks home under a two-decade London Chancery title freeze.",
                    "why_now": "Forty-two minutes remain before the 4:00 PM plenary gavel.",
                },
                "value_charge_flip": "halvorsen_manor_title: threatened_with_forfeiture -> forfeiture_killed_but_84_acre_easement_demands_real_price",
                "active_opposition_and_clock": "42 minutes until 4:00 PM gavel; Nigel Pemberton's surgical reading of Clause Three.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Defeating forfeiture via Deed Book C folio 88 still leaves Clause Three's non-extinguishable 1864 maritime public-access easement standing on live parchment.",
            "pressure_and_dilemma": "Pemberton knows Halvorsen Manor cannot litigate away Clause Three cheaply — forcing Henrik and Damian to pay an irreversible real price in open daylight.",
            "active_triggers_and_rules_audit": _audit_triggers(
                FIVE_AFTER_183,
                {
                    "trg_1864_sanctuary_reciprocity_seal": (
                        "firing",
                        "Henrik's Nov 12, 1864 Rider and Bramwell Deed Book C folio 88 collide live across both benches without endangering the 312 ceded timber acres or $450K endowment.",
                    ),
                    "trg_panamanian_bar_arrest_warrant": (
                        "firing",
                        "Final forty-two minutes of Monday's Dual-Bench Plenary Sitting.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_nigel_pemberton": {
                    "knows": [
                        "Bramwell Deed Book C folio 88 just killed outright forfeiture cleanly on Judge Halstead's live camera",
                        "Clause Three's perpetual non-extinguishable Crown-Maritime Heritage Easement over the outer 84 north-orchard acres remains legally valid under 1864 maritime reciprocity statutes",
                    ],
                    "falsely_believes": [
                        "That Henrik and Damian will ask for a 90-day continuance to fight Clause Three in London Chancery"
                    ],
                    "hides": ["Genuine professional respect watching Clara Reid produce an 1864 Virginia county deed folio on live video"],
                    "must_not_know": ["That Judge Halstead already holds Henrik's signed permanent 84-acre public river-trail easement and $250,000 restitution bond in his morning packet"],
                },
                "npc_henrik": {
                    "knows": [
                        "Standing beside Damian and Clara in open court while his 1864 ink sits on Justice Rolle's baize finally dissolves 162 years of buried dread",
                        "Judge Halstead holds the signed voluntary 84-acre public easement and $250,000 wire ready to close Clause Three cleanly next beat",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet, unshakeable fraternal peace beside Damian"],
                    "must_not_know": ["That Pemberton's Crown Archive colleagues in London will still schedule a 45-day diplomatic inspection of the new easement in Season 4"],
                },
            },
            "cause_and_effect": "Beat 183 (Albury cuffed and four triggers expired, Pemberton filed Henrik's Nov 1864 Rider) -> Because Henrik owns the family ledger cleanly and Judge Halstead illuminates Bramwell Deed Book C folio 88 live -> Outright forfeiture dies on the spot, leaving Clause Three's 84-acre easement squarely on the table for Beat 185's permanent settlement.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nigel_pemberton",
                    "obvious_cliche_reaction": "Grow flustered when Deed Book C folio 88 appears on screen.",
                    "original_chosen_reaction": "Compliment Clerk Hollis's archival preservation without blinking and pivot in one seamless breath onto Clause Three's surviving 84-acre perpetual easement.",
                    "new_light_reframe": "Maintains Pemberton's icy credibility right to the final gavel.",
                    "voice_fingerprint_check": "Unflappable Lincoln's Inn silk precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Calm, razor pride watching Henrik face 1864 without flinching and Pemberton pivot like a master fencer.",
                    "whole_life_pressure": "Forty-two minutes until 4:00 PM gavel.",
                    "sensory_perceptions": {
                        "sight": "Yellowed 1864 parchment lying flat on Justice Rolle's green baize directly opposite Judge Halstead's violet-lit Deed Book C on screen.",
                        "hearing": "Henrik speaking in crisp, unhurried cadence beside him.",
                        "touch_and_kinesthetics": "Cool mahogany rail steady under his open hands.",
                        "smell": "Old vellum, wax, and coastal air.",
                        "taste": "Dry court air.",
                    },
                    "triggered_memories": ["Hearing Henrik argue with him over the 1864 Mill Creek cellar fire on Beat 3's rainy Archive steps."],
                    "emotions": {
                        "surface_emotion": "Still, level poise",
                        "hidden_underlying_emotion": "Deep fraternal respect watching Henrik close 1864 on his own feet",
                    },
                    "needs": ["Enter the signed 84-acre public easement and $250,000 restitution bond cleanly to end Clause Three forever"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete inner steadiness owning his 1864 name without hiding behind technicalities.",
                    "whole_life_pressure": "Watching Pemberton test Clause Three right before Judge Halstead reads their signed public easement.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Reid's crisp December 22, 1864 handwriting magnified on the snowy Virginia screen.",
                        "hearing": "Pemberton conceding forfeiture cleanly while pressing Clause Three's 84-acre cloud.",
                        "touch_and_kinesthetics": "Scarred left shoulder warm and loose beneath dark wool.",
                        "smell": "Cedar, ink, and sea breeze.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in November 1864 ash swearing he would never let another fire reach his doorstep."],
                    "emotions": {
                        "surface_emotion": "Granite, calm dignity",
                        "hidden_underlying_emotion": "Quiet peace knowing 1864 finally ends cleanly in ten minutes",
                    },
                    "needs": ["Stand beside Clara and Damian as Judge Halstead unveils their voluntary permanent 84-acre easement next"],
                    "intentions": "Acknowledge the family rider honestly and invite Judge Halstead to read Deed Book C folio 88 aloud.",
                    "internal_monologue": "There it sits under both benches' lamps: my own ink from November twelfth, sixty-four. Evelyn Reid saved our roof on December twenty-second, and now Damian and I pay Clause Three's bill in daylight.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp archival mastery guiding two judges across eight hundred miles of ocean.",
                    "whole_life_pressure": "Watching the clock tick past three-thirty toward the 4:00 PM plenary deadline.",
                    "sensory_perceptions": {
                        "sight": "Investigator Galloway nodding gruffly behind Clerk Hollis in snowy Virginia.",
                        "hearing": "Judge Halstead certifying Evelyn Reid and Thomas Hargrave's December 22 satisfaction line.",
                        "touch_and_kinesthetics": "Warm linen sleeve against her wrist as she rests one quiet hand on Henrik's forearm.",
                        "smell": "Old vellum and cedar.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Unlocking Vault Two's bottom slate shelf back in October."],
                    "emotions": {
                        "surface_emotion": "Razor-clear archival authority",
                        "hidden_underlying_emotion": "Quiet exhilaration waiting for Pemberton to hear their voluntary 84-acre public easement",
                    },
                    "needs": ["Let Pemberton lock himself onto Clause Three so their voluntary public easement checks him cleanly next"],
                    "intentions": "Direct both benches straight to Deed Book C folio 88 under Asset Tag 409.",
                    "internal_monologue": "Look how smoothly Pemberton pivoted onto Clause Three without blinking; he thinks we are about to beg for a ninety-day stay. Wait until Judge Halstead reads what Henrik signed at midnight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU SUPREME COURT ADMIRALTY BENCH - CONTINUOUS\n\n"
                "Silence tightens beneath slow brass fans. NIGEL PEMBERTON lays the unrecorded November 12, 1864 parchment flat across Justice Rolle's green baize while HENRIK steps calmly beside Damian and unshielded CLARA at the rail, scarred left shoulder steady.\n\n"
                "NIGEL PEMBERTON\n"
                "Verified November twelfth, eighteen sixty-four Crown-Admiralty Co-Signatory Rider executed under the Halvorsen estate name, My Lord, pledging Halvorsen Manor's outer eighty-four north-orchard and springhouse acres as secondary maritime salvage collateral. Absent recorded principal satisfaction, Bayshore's restructured trustees claim immediate equitable attachment against Halvorsen Manor.\n\n"
                "HENRIK meets both benches cleanly without a flicker of evasion.\n\n"
                "HENRIK\n"
                "Halvorsen Manor neither denies that November twelfth, eighteen sixty-four family rider nor asks Baltimore's seven coastal houses to carry one ounce of its weight, My Lord. Before either bench enters attachment, ask Senior Judge Halstead to inspect Bramwell County Eighteen Sixty-Four Deed Book C, folio eighty-eight, sitting right beside County Asset Tag four-oh-nine.\n\n"
                "On the live Virginia screen, CLERK WALTER HOLLIS opens crumbling Deed Book C under violet light beside INVESTIGATOR GALLOWAY. SENIOR JUDGE ARTHUR HALSTEAD adjusts his spectacles smoothly.\n\n"
                "SENIOR JUDGE HALSTEAD (V.O.)\n"
                "Certified verbatim off Bramwell County's permanent eighteen sixty-four land rolls, Justice Rolle: 'December twenty-second, eighteen sixty-four: November twelfth Mill Creek maritime indemnity principal satisfied in full, countersigned Evelyn Reid, witnessed Thomas Hargrave.' Outright forfeiture of Halvorsen Manor is dead on its face, Mr. Pemberton.\n\n"
                "NIGEL PEMBERTON does not blink once, inclining his head smoothly toward the Virginia monitor.\n\n"
                "NIGEL PEMBERTON\n"
                "Admirable county record-keeping, Your Honor; I concede outright forfeiture immediately. Yet turn your lamp three inches higher onto Clause Three of my November twelfth rider, My Lord: principal repayment extinguishes house seizure while leaving intact a perpetual, non-extinguishable Crown-Maritime Heritage Easement over Halvorsen Manor's outer eighty-four north-orchard acres unless formally discharged prior to nineteen hundred. Absent voluntary statutory cure before four PM, London Chancery enters an immediate twenty-year title cloud over Halvorsen Manor.\n\n"
                "JUSTICE MALCOLM ROLLE glances sharply up at the brass wall clock reading three-thirty-two, then straight to Henrik, Damian, and Clara.\n\n"
                "JUSTICE MALCOLM ROLLE\n"
                "Mr. Pemberton states Clause Three accurately under eighteen sixty-four maritime statute, gentlemen. Twenty-eight minutes remain before my gavel closes this plenary sitting; does Halvorsen Manor seek a twenty-year London Chancery continuance, or do you answer Clause Three today?"
            )
        },
        "player_handoff": {
            "active_dilemma": "Deed Book C folio 88 killed house forfeiture cleanly, leaving twenty-eight minutes before 4:00 PM to answer Nigel Pemberton's surviving Clause Three perpetual easement over Halvorsen Manor's outer 84 north-orchard acres.",
            "prompt": "Answer Clause Three cleanly in daylight by entering Halvorsen Manor's irreversible 84-acre public river-trail easement and $250,000 maritime heritage restitution bond before both benches.",
        },
    }

    return [
        (move_181, beat_181),
        (move_182, beat_182),
        (move_183, beat_183),
        (move_184, beat_184),
    ]


def _build_chunk_14_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 185-188 (Eighty-Four Acres and the Final Gavel, Cold Tea on Coral Stone, The Rotating Chair, Blue Ridge Frost and Two Brothers)."""

    # =========================================================================
    # BEAT 185: Eighty-Four Acres and the Final Gavel (Monday, Jan 4, 2027 | 3:52 PM)
    # [EXPIRES Final 2 Season 3 Triggers: trg_nassau_admiralty_escrow_injunction, trg_panamanian_bar_arrest_warrant]
    # =========================================================================
    move_185 = (
        "Thirty-four minutes later at three-fifty-two Monday afternoon, eight minutes before "
        "four o'clock inside the hushed Nassau Supreme Court with snowy Bramwell Hearing Room "
        "One still live on the twin screen beside Justice Rolle's bench, I place both open "
        "hands flat on the mahogany rail beside Henrik and unshielded Clara with zero compulsion "
        "across one hundred and twenty-one consecutive beats. Meeting Senior Judge Arthur "
        "Halstead's calm eyes on screen as Clerk Walter Hollis holds up our countersigned "
        "permanent eighty-four-acre north-orchard public river-trail easement and two-hundred-fifty-thousand-dollar "
        "maritime heritage restitution wire, I nod once beside my brother to let both benches "
        "bring Season Three's final gavel down cleanly."
    )
    beat_185 = {
        "turn_metadata": {
            "beat_id": 185,
            "scene_title": "Eighty-Four Acres and the Final Gavel",
            "location_id": "loc_nassau_supreme_court_bench",
            "in_world_timestamp": "2027-01-04T15:52:00Z",
            "in_world_day_label": "Monday, Jan 4, 2027 | 3:52 PM",
        },
        "author_simulation": {
            "time_step_duration": "34 minutes",
            "calendar_check": "Advances monotonically +34m from 2027-01-04T15:18:00Z (Beat 184) to 2027-01-04T15:52:00Z; grounded eight minutes before the 4:00 PM plenary deadline.",
            "why_cut_here": "Delivers Season 3's irreversible Dual-Bench Final Verdict: Henrik and Damian pay a real permanent estate cost (84 north-orchard public easement acres + $250K restitution) to extinguish London's Clause Three forever, all seven coastal charters walk free, Estrella del Mar forfeits, Celeste Bain receives realistic 12-month Bahamian Bar probation and public censure, and the final two Season 3 triggers retire cleanly.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian, Henrik, Clara, and all seven coastal houses want permanent dual-bench final orders extinguishing Bayshore and London's writ before 4:00 PM; Nigel Pemberton verifies Clause Three's statutory cure meets Crown heritage standards.",
                    "what_if_they_fail": "The 4:00 PM gavel falls with an unextinguished 20-year Chancery title cloud hanging over Halvorsen Manor.",
                    "why_now": "Eight minutes left before Monday's 4:00 PM statutory deadline.",
                },
                "value_charge_flip": "season_3_crucible: transatlantic_siege -> permanently_settled_at_real_irreversible_cost",
                "active_opposition_and_clock": "8 minutes until 4:00 PM final deadline; Pemberton auditing every line of the voluntary easement deed.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Closing 162 years of hidden offshore riders cleanly requires giving up private solitude on 84 manor acres forever and accepting real disciplinary reckoning for Bain without cheap absolution.",
            "pressure_and_dilemma": "No painless win exists: Halvorsen Manor keeps its hearth, library, and Vault One intact only by opening its north orchard to Bramwell's public river trail permanently and funding $250,000 in maritime restitution.",
            "active_triggers_and_rules_audit": _audit_triggers(
                FIVE_AFTER_183,
                {
                    "trg_1864_sanctuary_reciprocity_seal": (
                        "firing",
                        "Halvorsen Manor executes the irreversible 84-acre public river-trail easement and $250K restitution bond while keeping the 312 waterworks acres, $450K endowment, and Vault One permanently intact.",
                    ),
                    "trg_nassau_admiralty_escrow_injunction": (
                        "expired_explicitly",
                        "Locker 14's genuine 1864 Redemption Ledger returns to Charleston and St. Michaels's 1864 Charter Seal returns to Owen Gallagher; Justice Rolle's 7-day Safe-Conduct Order concludes cleanly unbroken.",
                    ),
                    "trg_panamanian_bar_arrest_warrant": (
                        "expired_explicitly",
                        "London's Crown-Reserve writ collapses permanently before 4:00 PM, Estrella del Mar forfeits under Admiralty judgment, and Hugh Albury remains remanded for felony trial.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_justice_rolle": {
                    "knows": [
                        "Halvorsen Manor's countersigned permanent 84-acre public river-trail easement and $250,000 restitution wire satisfy Clause Three completely under 1864 maritime reciprocity law",
                        "All seven Season 3 maritime writs and stays stand permanently vacated eight minutes before 4:00 PM",
                        "Celeste Bain receives a fair, realistic 12-month Bahamian Bar supervisory probation and public censure reflecting both her prior unverified medallion presentation and her candid rescue of Vault 1924-C",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Deep judicial satisfaction closing one of the cleanest transatlantic sittings of his twenty-year career"],
                    "must_not_know": ["Supernatural biology behind Damian and Henrik"],
                },
                "npc_nigel_pemberton": {
                    "knows": [
                        "Henrik and Damian outflanked his 20-year Chancery cloud by voluntarily paying the real permanent estate cost in full daylight",
                        "Recording an official Crown-Maritime Public Heritage Easement triggers London's Sovereign Crown-Admiralty Archive Commission statutory 45-day inspection automatically, which he will notify them of politely on the quay after court",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Cool, genuine admiration for two brothers who paid a quarter-million and eighty-four acres rather than betray seven towns"],
                    "must_not_know": ["Supernatural biology behind Damian and Henrik"],
                },
                "npc_celeste_bain": {
                    "knows": [
                        "Justice Rolle just entered twelve months Bahamian Bar supervisory probation and public censure — keeping her license alive and her freedom intact",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet, razor-clean relief accepting an exact professional cost she predicted at breakfast"],
                    "must_not_know": ["Supernatural biology behind Damian and Henrik"],
                },
            },
            "cause_and_effect": "Beat 184 (Deed Book C killed forfeiture while Clause Three left a 20-year Chancery cloud) -> Because Henrik and Damian execute the permanent 84-acre public easement and $250K restitution bond before both benches -> Justice Rolle and Judge Halstead vacate London's writ permanently, return all seized artifacts, sentence Bain to 12-month bar probation, and retire all remaining Season 3 triggers.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_justice_rolle",
                    "obvious_cliche_reaction": "Exonerate Celeste Bain completely and hand the heroes a zero-cost triumph.",
                    "original_chosen_reaction": "Record Halvorsen Manor's irreversible 84-acre public easement and $250K restitution verbatim, impose realistic 12-month bar probation and public censure on Bain, and close the bench eight minutes early with crisp dignity.",
                    "new_light_reframe": "Anchors the Season 3 Finale in genuine HBO weight and real institutional costs.",
                    "voice_fingerprint_check": "Measured, authoritative Bahamian Supreme Court cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet satisfaction hearing two supreme gavels close Season 3 cleanly at 121 straight zero-compulsion beats.",
                    "whole_life_pressure": "Getting home to snowy Bramwell Crossing with Clara and Henrik.",
                    "sensory_perceptions": {
                        "sight": "Owen Gallagher lifting St. Michaels's mahogany seal box gently off Locker 14's tray while Celeste Bain bows once calmly to her 12-month probation.",
                        "hearing": "Justice Rolle's mahogany gavel and Judge Halstead's Virginia gavel striking one second apart across eight hundred miles.",
                        "touch_and_kinesthetics": "Clara's warm unshielded fingertips resting lightly against his wrist along the rail.",
                        "smell": "Cedar wood, wax seals, and trade wind drifting through tall open windows.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Hearing Judge Halstead close Season 2's hearing in Bramwell snow four weeks ago."],
                    "emotions": {
                        "surface_emotion": "Quiet, grounded stillness",
                        "hidden_underlying_emotion": "Profound relief watching both Henrik and seven towns walk out free in daylight",
                    },
                    "needs": ["Step outside onto the sunset quay and close Nassau cleanly"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sovereign quiet triumph seeing Vault One untouched in Virginia snow while all seven coastal houses stand free.",
                    "whole_life_pressure": "Watching Nigel Pemberton close his briefcase with an oddly polite smile before stepping out.",
                    "sensory_perceptions": {
                        "sight": "Clerk Hollis beaming faintly beside Sheriff Harlan on the snowy Virginia screen.",
                        "hearing": "Eleanor Marsh letting out one crisp, controlled breath beside Vivienne Hargrave.",
                        "touch_and_kinesthetics": "Warm steady pulse under her palm resting over Damian's wrist.",
                        "smell": "Polished mahogany and warm sea breeze.",
                        "taste": "Dry courtroom air.",
                    },
                    "triggered_memories": ["Standing on Admiralty Quay three weeks ago watching Bain serve her cream recoupment ribbon."],
                    "emotions": {
                        "surface_emotion": "Luminous, composed poise",
                        "hidden_underlying_emotion": "Deep fierce pride that nobody had to lie, cheat, or compel a single soul to win",
                    },
                    "needs": ["Collect certified copies of the Dual-Bench Final Order and speak with Bain and Pemberton on the quay"],
                    "intentions": "Acknowledge Judge Halstead and Justice Rolle cleanly as court rises.",
                    "internal_monologue": "All seven Season Three writs dead eight minutes before four o'clock, St. Michaels going home in Owen's own hands, and Halvorsen Manor's north orchard opening cleanly to Bramwell's river trail. Now let us see what Nigel Pemberton wants to say on the sunset quay.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "The final 162-year weight lifting quietly off his scarred left shoulder.",
                    "whole_life_pressure": "Recording the north-orchard trail boundary stakes once they return to Virginia snow.",
                    "sensory_perceptions": {
                        "sight": "Nigel Pemberton folding the November 12, 1864 parchment cleanly into the court clerk's permanent cancellation sleeve.",
                        "hearing": "Judge Halstead entering the permanent 84-acre public river-trail easement on Bramwell County's land rolls.",
                        "touch_and_kinesthetics": "Easy, unhurried breath across his chest beside Damian.",
                        "smell": "Old vellum and salt air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Walking out of Mill Creek's burnt cellar dawn in November 1864."],
                    "emotions": {
                        "surface_emotion": "Solemn, unshakeable peace",
                        "hidden_underlying_emotion": "Quiet joy knowing neither brother owes a single ghost in Nassau or London",
                    },
                    "needs": ["Thank Vivienne and Eleanor cleanly and go home to Virginia snow"],
                    "intentions": "Accept the permanent 84-acre easement and $250,000 bond with complete quiet dignity.",
                    "internal_monologue": "Cancelled in black ink across both benches. Eighty-four north-orchard acres open to Bramwell's river trail forever, and for the first time since eighteen sixty-four my signature sits in broad daylight with zero shadow behind it.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU SUPREME COURT ADMIRALTY BENCH - CONTINUOUS\n\n"
                "At three-fifty-two PM on Virginia's live screen, CLERK WALTER HOLLIS lifts a countersigned vellum deed and wire receipt beside SENIOR JUDGE ARTHUR HALSTEAD while Damian, HENRIK, and unshielded CLARA stand level at Nassau's mahogany rail.\n\n"
                "SENIOR JUDGE HALSTEAD (V.O.)\n"
                "Recorded irrevocably on Bramwell County land rolls at three-fifty-two PM, Justice Rolle: Halvorsen Manor dedicates its outer eighty-four north-orchard and springhouse acres as a permanent Bramwell Public River-Trail Heritage Easement and wires two hundred fifty thousand dollars irrevocably split between St. Michaels's seawall trust and Bramwell's archive endowment, preserving all three hundred twelve municipal waterworks acres and the existing four-hundred-fifty-thousand-dollar conservation trust intact.\n\n"
                "NIGEL PEMBERTON inspects the transmitted Virginia seal three crisp seconds, then sets his 1864 parchment calmly into the court clerk's cancellation tray.\n\n"
                "NIGEL PEMBERTON\n"
                "Thorough, lawful, and wholly irreversible, Your Honor. Clause Three stands cured in full daylight; London withdraws every remaining objection and surrenders the November eighteen sixty-four rider for permanent cancellation.\n\n"
                "JUSTICE MALCOLM ROLLE looks across the silent courtroom with commanding finality, striking his mahogany gavel cleanly. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_nassau_admiralty_escrow_injunction",
                    100,
                    {"activation_status": "active -> expired", "intensity_level": "completed_unbroken_artifacts_restored_to_charleston_and_st_michaels"},
                    "Locker 14 artifacts restored to Charleston and St. Michaels; 7-day Safe-Conduct Order completes cleanly unbroken",
                )
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_panamanian_bar_arrest_warrant",
                    100,
                    {"activation_status": "active -> expired", "intensity_level": "london_crown_reserve_writ_vacated_estrella_del_mar_forfeited"},
                    "Dual-Bench Final Orders vacate London's Crown-Reserve writ permanently and forfeit Estrella del Mar",
                )
                + sc(
                    "W",
                    "location",
                    "loc_halvorsen_manor",
                    75,
                    {"physical_condition": "house_clear_outer_84_north_orchard_acres_permanent_public_river_trail_easement_plus_250k_restitution_paid"},
                    "Halvorsen Manor permanently dedicates its outer 84 north-orchard acres as public river-trail easement plus $250K restitution to extinguish 1864 Clause Three forever",
                )
                + "\n\n"
                "JUSTICE MALCOLM ROLLE\n"
                "So ordered across both benches at three-fifty-six PM! London's Privy Council stay is permanently vacated. Marshal Knowles, restore Locker Fourteen's eighteen sixty-four Redemption Ledger to Charleston Chancery and St. Michaels's intact charter seal directly into Owen Gallagher's hands. Motor Yacht Estrella del Mar stands forfeited under Admiralty judgment, and Hugh Albury remains held without bail for felony trial.\n\n"
                "Justice Rolle turns his dark, unsentimental gaze squarely onto CELESTE BAIN standing straight beside the counsel rail. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_celeste_bain",
                    75,
                    {"role": "bahamian_counsel_12_month_bar_probation_and_public_censure", "emotional": "dry_unsentimental_acceptance"},
                    "Justice Rolle imposes realistic 12-month Bahamian Bar supervisory probation and public censure on Celeste Bain",
                )
                + "\n\n"
                "JUSTICE MALCOLM ROLLE\n"
                "Finally, Counselor Celeste Bain: for carrying an unverified nineteen-twenty-four reproduction across American jurisdictions, this bench enters formal public censure and twelve months Bahamian Bar supervisory probation, sparing your license strictly for your candid New Year's Day rescue of Vault Nineteen-Twenty-Four-C. Court stands permanently adjourned!\n\n"
                "CELESTE BAIN inclines her head once without flinching as OWEN GALLAGHER lifts St. Michaels's restored mahogany seal box into both hands.\n\n"
                "OWEN GALLAGHER\n"
                "Verified intact, My Lord, and returning home to Maryland on its own feet. Thank you, Eleanor, and thank you both for never bargaining St. Michaels away to save your own roof.\n\n"
                "CLARA\n"
                "Thank you, Senior Judge Halstead, Walter, Cole, and Martin; Vault One never left Virginia snow, every eighteen sixty-four ledger sits closed in daylight, and we are finally coming home."
            )
        },
        "player_handoff": {
            "active_dilemma": "All seven Season 3 triggers are permanently closed and every coastal artifact is restored at real irreversible cost; outside on the sunset quay, Celeste Bain and Queen's Counsel Nigel Pemberton wait to exchange final words.",
            "prompt": "Step out onto Nassau's rose-gold Admiralty Quay at dusk to meet Celeste Bain and Nigel Pemberton cleanly before London's flight boards.",
        },
    }

    # =========================================================================
    # BEAT 186: Cold Tea on Coral Stone (Monday, Jan 4, 2027 | 5:10 PM)
    # [PLANTS Season 4 Hook #1: trg_london_privy_admiralty_archivist]
    # =========================================================================
    move_186 = (
        "One hour and eighteen minutes later at five-ten rose-gold dusk along Nassau's coral "
        "Admiralty Quay while Owen Gallagher walks proudly down the colonnade carrying St. "
        "Michaels's restored mahogany seal box beside Eleanor Marsh and Vivienne Hargrave, I "
        "lean calmly against the warm limestone seawall beside unshielded Clara and Henrik "
        "with open hands and zero compulsion across one hundred and twenty-two straight beats. "
        "Watching Celeste Bain pause two yards away holding her signed twelve-month bar "
        "probation notice right before Nigel Pemberton strolls down from chambers carrying his "
        "folded London briefcase, I ask Pemberton dryly what exact parting footnote Lincoln's "
        "Inn saved for the airport curb."
    )
    beat_186 = {
        "turn_metadata": {
            "beat_id": 186,
            "scene_title": "Cold Tea on Coral Stone",
            "location_id": "loc_nassau_admiralty_quay",
            "in_world_timestamp": "2027-01-04T17:10:00Z",
            "in_world_day_label": "Monday, Jan 4, 2027 | 5:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 18 minutes",
            "calendar_check": "Advances monotonically +1h 18m from 2027-01-04T15:52:00Z (Beat 185) to 2027-01-04T17:10:00Z; grounded on Nassau Admiralty Quay at sunset Monday.",
            "why_cut_here": "Closes Celeste Bain's unsentimental arc with crisp dignity and lets Nigel Pemberton plant Season 4 Hook #1 (trg_london_privy_admiralty_archivist): recording the official Crown-Maritime Heritage Easement and seven restructured charters triggers a formal 45-day Sovereign Crown-Admiralty Archive Commission inspection by Dr. Alistair Finch in late February.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste Bain wants a clean unsentimental exit with her surviving license; Nigel Pemberton delivers formal statutory notice of London's Sovereign Crown-Admiralty Archive inspection.",
                    "what_if_they_fail": "Halvorsen Manor and the new rotating seven-house council mistake Bayshore's defeat for permanent immunity from legitimate international archival scrutiny.",
                    "why_now": "Pemberton boards his evening London flight in two hours, and statutory notice must be served cleanly on the day the easement records.",
                },
                "value_charge_flip": "transatlantic_horizon: private_syndicate_defeated -> sovereign_crown_archive_45_day_audit_planted",
                "active_opposition_and_clock": "New 45-day Season 4 statutory audit clock (Dr. Alistair Finch, London Crown-Admiralty Archive Commission).",
                "someone_behaves_badly": "Celeste Bain declines Clara's polite farewell gesture with razor-cool Bahamian detachment, refusing to pretend they are friends.",
            },
            "core_problem": "Defeating a corrupt offshore billionaire does not erase centuries of international maritime treaties; honest daylight stewardship invites legitimate sovereign scrutiny next.",
            "pressure_and_dilemma": "Unlike Hugh Albury, London's Crown-Admiralty Archivist Dr. Alistair Finch cannot be defeated by exposing private fraud — only by proving seven living houses can govern cleanly without secrets.",
            "active_triggers_and_rules_audit": _audit_triggers(
                CORE_THREE,
                {
                    "trg_1864_sanctuary_reciprocity_seal": (
                        "firing",
                        "Recording the 84-acre Crown-Maritime Heritage Easement brings Halvorsen Manor cleanly under statutory 45-day London Crown-Admiralty archival verification.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_celeste_bain": {
                    "knows": [
                        "Twelve months supervisory probation leaves her career bruised yet alive, while Hugh Albury faces years in Fox Hill remand",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Grudging respect for Clara Reid that she has zero intention of ever voicing aloud"],
                    "must_not_know": ["Supernatural biology behind Damian and Henrik"],
                },
                "npc_nigel_pemberton": {
                    "knows": [
                        "Private Bayshore Maritime Holdings is finished, yet recording Halvorsen Manor's permanent 84-acre Crown-Maritime Easement and restructuring seven 1864 charters automatically invokes London's Sovereign Crown-Admiralty Archive Commission",
                        "Senior Crown Archivist Dr. Alistair Finch will sail/fly west within forty-five days for formal diplomatic inspection of all seven houses and Halvorsen Manor's new public river trail",
                    ],
                    "falsely_believes": ["None; strictly a clean formal English notice"],
                    "hides": ["Dry amusement watching Eleanor Marsh's eyebrow lift one sharp inch at the Crown Archive seal"],
                    "must_not_know": ["Supernatural biology behind Damian and Henrik"],
                },
            },
            "cause_and_effect": "Beat 185 (Dual-Bench Final Orders closed all seven Season 3 triggers and recorded the permanent 84-acre public easement) -> Because Celeste Bain exits unsentimentally and Nigel Pemberton serves formal Crown-Admiralty diplomatic notice -> Season 4 Hook #1 (`trg_london_privy_admiralty_archivist`) activates cleanly for late February.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste_bain",
                    "obvious_cliche_reaction": "Shake Clara's hand warmly and promise to visit Bramwell Crossing.",
                    "original_chosen_reaction": "Keep both gloved hands on her briefcase handle, remark dryly that surviving Hugh Albury intact is victory enough, and walk cleanly down Bay Street.",
                    "new_light_reframe": "Locks Bain's Season 3 arc as a masterpiece of unsentimental realism.",
                    "voice_fingerprint_check": "Velvet-cool, clipped Bahamian barrister cadence.",
                },
                {
                    "character_id": "npc_nigel_pemberton",
                    "obvious_cliche_reaction": "Swear bitter revenge before boarding his plane.",
                    "original_chosen_reaction": "Compliment Damian and Henrik's sportsmanship with dry English wit while politely serving London's genuine Sovereign Crown Archive 45-day inspection notice.",
                    "new_light_reframe": "Plants an elevated, non-cartoonish Season 4 international engine.",
                    "voice_fingerprint_check": "Dry, immaculate Lincoln's Inn precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Dry amusement watching both Celeste Bain and Nigel Pemberton exit with unbroken poise.",
                    "whole_life_pressure": "Tomorrow morning's seven-house council launch and flights home to Virginia snow.",
                    "sensory_perceptions": {
                        "sight": "Rose-gold sunlight burning across impounded Estrella del Mar's white hull and Bain's sharp navy silhouette receding beneath coral arches.",
                        "hearing": "Pemberton naming Senior Crown Archivist Dr. Alistair Finch in clipped English baritone.",
                        "touch_and_kinesthetics": "Warm trade wind easing across his linen collar beside Clara.",
                        "smell": "Salt harbor air, warm limestone, and Pemberton's faint vervain.",
                        "taste": "Clean coastal breeze.",
                    },
                    "triggered_memories": ["Catherine Caldwell's parting warning about Baltimore's Registry back in Season 1."],
                    "emotions": {
                        "surface_emotion": "Wry, unruffled poise",
                        "hidden_underlying_emotion": "Quiet readiness knowing honest records fear zero Crown archivists",
                    },
                    "needs": ["Log Pemberton's 45-day Crown Archive notice cleanly for Eleanor Marsh and Clara"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Total self-possession rebuilding her Nassau practice cleanly after probation.",
                    "whole_life_pressure": "Filing her first monthly supervisory compliance sheet with the Bahamian Bar tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Clara Reid extending polite closure without condescension.",
                        "hearing": "Harbor gulls wheeling over sunset water.",
                        "touch_and_kinesthetics": "Crisp probation order tucked neat inside her leather case.",
                        "smell": "Salt spray and jasmine.",
                        "taste": "Bitter vervain pastille.",
                    },
                    "triggered_memories": ["Standing on snowy Founders' Archive steps sixteen days early in December."],
                    "emotions": {
                        "surface_emotion": "Glacial, dry self-possession",
                        "hidden_underlying_emotion": "Quiet survival pride walking away free while Albury sits in custody",
                    },
                    "needs": ["Leave Bay Street's Americans behind with zero illusions and rebuild on her own terms"],
                    "intentions": "Decline false sentiment cleanly and walk into the sunset arcade.",
                    "internal_monologue": "Twelve months supervisory probation, my shingle intact, and Hugh Albury sitting without bail. Never confuse clean tactical alignment with friendship, Miss Reid; good evening.",
                },
                {
                    "character_id": "npc_nigel_pemberton",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp institutional respect meeting opponents who actually understood nineteenth-century property law.",
                    "whole_life_pressure": "Evening British Airways departure back to Heathrow in two hours.",
                    "sensory_perceptions": {
                        "sight": "Henrik standing easy beside Damian without a shadow of yesterday's dread.",
                        "hearing": "Clara accepting his cream Crown-Archive diplomatic notice without blinking.",
                        "touch_and_kinesthetics": "Warm coral parapet beneath one gloved hand.",
                        "smell": "Sea salt and dry tobacco.",
                        "taste": "Cool mint.",
                    },
                    "triggered_memories": ["Inspecting 1864 Atlantic marine registries at Kew Gardens."],
                    "emotions": {
                        "surface_emotion": "Polite, razor-dry admiration",
                        "hidden_underlying_emotion": "Genuine curiosity how Dr. Alistair Finch will react to Virginia's new rotating council",
                    },
                    "needs": ["Serve formal 45-day Crown-Admiralty Archive diplomatic notice and catch his plane"],
                    "intentions": "Acknowledge defeat on Bayshore cleanly and hand Clara Dr. Alistair Finch's 45-day diplomatic notice.",
                    "internal_monologue": "Bayshore's private syndicate is dead and well rid of. Recording a live Crown-Maritime Heritage Easement, however, brings Dr. Alistair Finch from London's actual Crown Archive within forty-five days; let us see how cleanly their new rotating council holds under royal daylight.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed archival poise greeting genuine international scrutiny without dread.",
                    "whole_life_pressure": "Coordinating tomorrow morning's seven-house council charter signing before boarding home to Virginia.",
                    "sensory_perceptions": {
                        "sight": "Embossed dark-blue Crown-Admiralty Archive wax on Pemberton's polite diplomatic slip.",
                        "hearing": "Eleanor Marsh sighing softly behind her shoulder.",
                        "touch_and_kinesthetics": "Warm coral stone beneath her palm beside Damian.",
                        "smell": "Sunset salt air.",
                        "taste": "Clean coastal breeze.",
                    },
                    "triggered_memories": ["Receiving Eleanor Marsh's thirty-day Baltimore notice back in Beat 64."],
                    "emotions": {
                        "surface_emotion": "Bright, unruffled poise",
                        "hidden_underlying_emotion": "Dry amusement noticing every season brings a sharper archivist to Bramwell's gate",
                    },
                    "needs": ["Log Dr. Alistair Finch's 45-day window cleanly and close Nassau's council reform tomorrow"],
                    "intentions": "Accept Pemberton's notice with zero flinching and turn cleanly toward tomorrow's seven-house table.",
                    "internal_monologue": "First Baltimore, then Bay Street, and in forty-five days London's actual Crown Archivist Dr. Alistair Finch. Good thing our ledgers finally sit open in daylight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NASSAU ADMIRALTY QUAY - DUSK\n\n"
                "Rose-gold dusk washes impounded yacht Estrella del Mar across dark harbor chop. CELESTE BAIN pauses two yards from Damian, unshielded CLARA, HENRIK, and ELEANOR MARSH, keeping both gloved hands neatly on her briefcase handle.\n\n"
                "CELESTE BAIN\n"
                "Do not offer a warm farewell handshake, Miss Reid; neither of us believes in courtroom conversions. Twelve months supervisory probation and public censure are a fair price for carrying an unverified brass piece across two states without checking my own foundry rolls. Hugh Albury sits without bail, my license survived intact, and I never want to see another nineteenth-century Virginia wax seal again. Good evening.\n\n"
                "Bain turns smoothly beneath the coral arcade and disappears into twilight traffic. NIGEL PEMBERTON steps up unhurriedly from chambers carrying a slim navy diplomatic envelope sealed in matte royal wax.\n\n"
                "NIGEL PEMBERTON\n"
                "My compliments on an exceptionally clean courtroom afternoon, gentlemen, Miss Reid. Paying eighty-four permanent north-orchard acres and a quarter-million dollars to keep seven neighbor towns free was remarkably well played. Bayshore's private syndicate is finished.\n\n"
                "Pemberton lays the navy diplomatic envelope squarely onto the warm limestone parapet beside Clara. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_london_privy_admiralty_archivist",
                    75,
                    {
                        "name": "London Crown-Admiralty Transatlantic Archive Audit (45-Day Notice)",
                        "activation_status": "active",
                        "condition": "Triggered automatically when Halvorsen Manor records its permanent 84-acre Crown-Maritime Heritage Easement and all seven American charters reorganize into a rotating council: London's Sovereign Crown-Admiralty Archive Commission dispatches Senior Crown Archivist Dr. Alistair Finch within 45 days (1080h, late February 2027) for formal transatlantic diplomatic inspection of the new rotating seven-house council and Halvorsen Manor's public river-trail easement.",
                        "exceptions": [
                            "Strictly an archival and treaty-reciprocity verification commission; cannot seize Bramwell's 312 waterworks acres, $450K conservation endowment, or Vault One absent proven treaty breach or unlawful coercion"
                        ],
                        "hard_invariants": [
                            "Dr. Alistair Finch operates under sovereign diplomatic protection and hereditary vervain discipline; zero Halvorsen compulsion permitted under permanent trg_hearth_threshold_covenant and Clause Four"
                        ],
                        "cooldown_or_timer_hours": 1080.0,
                        "intensity_driver": "season_4_hook_1_crown_admiralty_archive_45_day_diplomatic_inspection",
                    },
                    "Planting Season 4 Hook #1 (trg_london_privy_admiralty_archivist) via Pemberton's formal 45-day Crown Archive diplomatic notice",
                    trigger_id="trg_london_privy_admiralty_archivist",
                    targets=["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_margaret_fenwick", "npc_vivienne_hargrave"],
                )
                + "\n\n"
                "NIGEL PEMBERTON\n"
                "One clean statutory footnote before my Heathrow flight boards, Registrar Marsh: recording an official Crown-Maritime Public Heritage Easement alongside seven restructured eighteen sixty-four charters automatically notifies London's Sovereign Crown-Admiralty Archive Commission. Not private Bay Street speculators next time, Miss Reid. Within forty-five days Senior Crown Archivist Dr. Alistair Finch arrives in Virginia to audit your new rotating council and walk Halvorsen Manor's north-orchard trail himself. Safe journey back to the snow.\n\n"
                "Pemberton tips his silver cuff cleanly and walks toward a waiting airport sedan. ELEANOR MARSH exhales dryly beside Clara and Henrik.\n\n"
                "ELEANOR MARSH\n"
                "First Richmond, then Bay Street, and forty-five days from tonight London's actual Crown Archivist knocks on Bramwell's gate. Good thing we draft our rotating seven-house council at nine-thirty sharp tomorrow morning.\n\n"
                "HENRIK\n"
                "Let Dr. Alistair Finch walk our north-orchard springhouse trail in February snow, Eleanor; unlike Bayshore, we have zero hidden papers left under any stone.\n\n"
                "CLARA\n"
                "And notice the difference between Hugh Albury and London's Crown Archive: Dr. Finch arrives looking for clean daylight books, not crooked offshore mortgages. Pack tonight, everyone; after tomorrow morning's seven-house vote, we catch the afternoon flight straight back to Virginia snow."
            )
        },
        "player_handoff": {
            "active_dilemma": "Season 4 Hook #1 (London Crown Archivist Dr. Alistair Finch's 45-day inspection) is planted cleanly; tomorrow morning all seven coastal houses convene to execute Eleanor Marsh's pledge and establish the Rotating Seven-House Coastal Council.",
            "prompt": "Join the Tuesday morning seven-house reform table in Nassau before flying home to snowy Virginia.",
        },
    }

    # =========================================================================
    # BEAT 187: The Rotating Chair (Tuesday, Jan 5, 2027 | 9:30 AM)
    # =========================================================================
    move_187 = (
        "Sixteen hours and twenty minutes later at nine-thirty bright Tuesday morning, January "
        "fifth, the exact morning Bayshore's dead recoupment lien would have expired, I stand "
        "quietly beside Henrik near the shuttered windows of Nassau's Admiralty Annex Parlor "
        "with open hands and zero compulsion across one hundred and twenty-three straight beats. "
        "Listening calmly as Eleanor Marsh formally lays Baltimore's permanent chairmanship "
        "seal onto the cedar table opposite unshielded Clara, Vivienne Hargrave, Owen Gallagher, "
        "Julian Brooks, and Deputy Archivist Nadia Bethel while Annapolis, Charleston, Savannah, "
        "Cape May, and Wilmington join live on speakerphone, I watch Margaret Fenwick and Graham "
        "Pinckney press Marsh hard over who actually funds the new rotating council's audits."
    )
    beat_187 = {
        "turn_metadata": {
            "beat_id": 187,
            "scene_title": "The Rotating Chair",
            "location_id": "loc_nassau_court_annex_parlor",
            "in_world_timestamp": "2027-01-05T09:30:00Z",
            "in_world_day_label": "Tuesday, Jan 5, 2027 | 9:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "16 hours 20 minutes",
            "calendar_check": "Advances monotonically +16h 20m from 2027-01-04T17:10:00Z (Beat 186) to 2027-01-05T09:30:00Z; grounded Tuesday Jan 5 morning inside Nassau Admiralty Annex Parlor.",
            "why_cut_here": "Pays off Eleanor Marsh's Sunday governance pledge with real political friction (Fenwick and Pinckney clashing with Marsh over rotating-council audit funding), confirms Victor Delacroix's Charleston federal guilty plea and Bayshore's receivership via fiercely independent Isabel Morales, and gives Nadia Bethel a warm earned farewell before the flight home to Virginia.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Margaret Fenwick and Graham Pinckney demand equal multi-harbor budget control over the new Rotating Seven-House Coastal Council; Eleanor Marsh wants to ensure institutional archival rigor survives decentralization.",
                    "what_if_they_fail": "The newly reformed seven-house council fractures over internal turf wars weeks before London's Crown Archivist Dr. Alistair Finch arrives.",
                    "why_now": "Tuesday Jan 5 morning deadline pledged by Eleanor Marsh in Beat 175 ahead of flights home.",
                },
                "value_charge_flip": "coastal_governance: baltimore_monopoly -> genuine_contested_seven_house_rotating_council",
                "active_opposition_and_clock": "44 days until Dr. Alistair Finch's Crown Archive inspection; real internal coalition governance friction.",
                "someone_behaves_badly": "Graham Pinckney and Eleanor Marsh trade sharp coastal barbs over Baltimore trying to keep staffing veto power under the guise of 'archival continuity.'",
            },
            "core_problem": "Real institutional reform never happens politely; dismantling 162 years of Baltimore centralization sparks immediate friction over dues, oversight, and authority.",
            "pressure_and_dilemma": "Balancing local harbor sovereignty (Charleston, St. Michaels, Bramwell) against cohesive seven-house readiness ahead of London's February audit.",
            "active_triggers_and_rules_audit": _audit_triggers(
                FOUR_WITH_S4_HOOK1,
                {
                    "trg_london_privy_admiralty_archivist": (
                        "firing",
                        "All seven coastal houses factor Dr. Alistair Finch's 45-day Crown Archive audit directly into their rotating-council bylaws.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "She just surrendered 162 years of permanent Baltimore chairmanship onto a rotating six-month council with Margaret Fenwick elected inaugural chair",
                        "Pinckney's pushback over independent audit dues is abrasive yet structurally healthy",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet, grudging pride seeing Owen Gallagher and Clara Reid step cleanly into permanent council seats"],
                    "must_not_know": ["That Shenandoah Bio-Botanicals is about to file a Virginia vervain soil patent claim back home"],
                },
                "npc_isabel": {
                    "knows": [
                        "Her five-paper Atlantic bureau just confirmed Victor Delacroix entered a formal Charleston federal guilty plea this morning and Bayshore's Nassau board entered court-supervised receivership",
                        "She is flying back to Virginia on her own syndicate ticket tonight to follow Bramwell's public conservation trust filings",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Fierce unbought satisfaction seeing five Atlantic mastheads carry her byline"],
                    "must_not_know": ["Supernatural biology behind Damian and Henrik"],
                },
                "npc_nadia_bethel": {
                    "knows": [
                        "Bahamas Public Archives issued her a formal ministerial commendation this morning for lawfully preserving Vault 1924-C's historic tax and casting ledgers",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Warm gratitude toward Clara and Damian for respecting Bahamian law from day one"],
                    "must_not_know": ["Supernatural biology behind Damian and Henrik"],
                },
            },
            "cause_and_effect": "Beat 186 (Pemberton planted London's 45-day Crown Archive notice) -> Because Marsh, Fenwick, Pinckney, Gallagher, and Clara hash out real rotating-council bylaws while Isabel confirms Delacroix's guilty plea and Bayshore's receivership -> All seven houses lock an equal rotating governance charter and Clara, Damian, Henrik, and Vivienne board home to snowy Virginia.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Toast Eleanor Marsh warmly as a beloved mentor.",
                    "original_chosen_reaction": "Call out Baltimore's sneaky staffing footnote immediately on speakerphone, forcing a clean seven-way dues split before voting Margaret Fenwick into the inaugural chair.",
                    "new_light_reframe": "Proves the new rotating council is real democratic friction, not polite applause.",
                    "voice_fingerprint_check": "Clipped, skeptical Lowcountry trustee precision.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Join the seven-house celebration as an insider ally.",
                    "original_chosen_reaction": "Step in strictly long enough to drop Delacroix's federal guilty plea and Bayshore's receivership, remind everyone she covers their new rotating council critically too, and head straight to her own airport cab.",
                    "new_light_reframe": "Protects Isabel's fierce press independence permanently.",
                    "voice_fingerprint_check": "Crisp, unsentimental investigative bureau chief cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Dry warmth watching real human governance argue loudly over dues instead of hiding behind locked doors.",
                    "whole_life_pressure": "Afternoon flight back to Virginia snow and checking Halvorsen Manor's north-orchard line.",
                    "sensory_perceptions": {
                        "sight": "Nadia Bethel's bright Bahamian smile beside Julian Brooks and St. Michaels's brass-bound seal box sitting safely by Owen Gallagher's knee.",
                        "hearing": "Graham Pinckney and Eleanor Marsh locking horns sharply over audit staff funding while Margaret Fenwick cuts them both short.",
                        "touch_and_kinesthetics": "Warm morning sun through cedar slats beside Henrik's relaxed shoulder.",
                        "smell": "Fresh coffee, sea breeze, and ink.",
                        "taste": "Crisp dark roast.",
                    },
                    "triggered_memories": ["First meeting Eleanor Marsh on Beat 69's frost-covered porch."],
                    "emotions": {
                        "surface_emotion": "Quiet, wry amusement",
                        "hidden_underlying_emotion": "Deep readiness to go home to Bramwell Crossing",
                    },
                    "needs": ["Bid Nadia Bethel a clean goodbye and catch the afternoon flight north"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Stinging institutional ego yielding cleanly to hard-won coastal maturity.",
                    "whole_life_pressure": "Preparing Baltimore's files for Dr. Alistair Finch's February visit.",
                    "sensory_perceptions": {
                        "sight": "Her antique brass Baltimore chair stamp resting at the center of the cedar table beside seven signed bylaws.",
                        "hearing": "Pinckney catching her staffing footnote in three seconds flat.",
                        "touch_and_kinesthetics": "Dry paper crisp under her fingertips.",
                        "smell": "Coffee and bitter vervain.",
                        "taste": "Strong tea.",
                    },
                    "triggered_memories": ["Running Baltimore's Registry solo for twenty-two winters."],
                    "emotions": {
                        "surface_emotion": "Tart, dignified candor",
                        "hidden_underlying_emotion": "Quiet relief sharing the weight with six genuine equals",
                    },
                    "needs": ["Finalize the rotating council charter cleanly before afternoon flights"],
                    "intentions": "Accept Pinckney's budget edit crisply and hand Margaret Fenwick the inaugural six-month chair.",
                    "internal_monologue": "Trust Graham Pinckney to spot paragraph seven before his coffee even cooled. Fine; equal dues, equal hires, Margaret takes the first six months, and Dr. Alistair Finch will meet seven wide-awake houses in February.",
                },
                {
                    "character_id": "npc_nadia_bethel",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet Bahamian pride standing taller than the day she walked past Bayshore's lawyers.",
                    "whole_life_pressure": "Returning to Parliament Street archives at noon to catalog the rescued 1924 Foundry Casting Ledger permanently.",
                    "sensory_perceptions": {
                        "sight": "Clara Reid's warm smile and Damian's respectful quiet nod across the sunlit room.",
                        "hearing": "Isabel Morales announcing Bayshore's court receivership crisp from the doorway.",
                        "touch_and_kinesthetics": "Warm firm handshake with Clara.",
                        "smell": "Island coffee and fresh trade wind.",
                        "taste": "Sweet hibiscus tea.",
                    },
                    "triggered_memories": ["Watching Damian lower his eyes cleanly to cedar wood three feet away on Monday afternoon."],
                    "emotions": {
                        "surface_emotion": "Warm, dignified pride",
                        "hidden_underlying_emotion": "Quiet joy knowing Nassau's public archive proved stronger than Bay Street",
                    },
                    "needs": ["Wish Clara, Henrik, and Damian safe travel home to Virginia snow"],
                    "intentions": "Deliver her warm farewell and return cleanly to her Bahamian archive.",
                    "internal_monologue": "Ministerial commendation in my pocket, Vault Nineteen-Twenty-Four-C preserved for the public record, and Bayshore in receivership. Safe flight north, Miss Reid.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Bright, grounded certainty stepping cleanly into her archival-standards seat on the new council.",
                    "whole_life_pressure": "Packed bags waiting downstairs for the flight back to Virginia snow.",
                    "sensory_perceptions": {
                        "sight": "Vivienne Hargrave checking her Goochland stone-mason schedule calmly beside Julian Brooks.",
                        "hearing": "Isabel reminding everyone she still prints every public flaw she finds.",
                        "touch_and_kinesthetics": "Warmth of Nadia Bethel's handclasp.",
                        "smell": "Coffee, cedar, and salt air.",
                        "taste": "Clean roast coffee.",
                    },
                    "triggered_memories": ["Standing on snowy Bramwell steps the night Celeste Bain flew north."],
                    "emotions": {
                        "surface_emotion": "Radiant, steady command",
                        "hidden_underlying_emotion": "Pure homesickness for Virginia snow and Halvorsen Manor's oak hearth",
                    },
                    "needs": ["Close the Tuesday charter vote cleanly and fly home to Bramwell Crossing"],
                    "intentions": "Second Margaret Fenwick's inaugural chair cleanly, thank Nadia Bethel, and head for the airport.",
                    "internal_monologue": "January fifth, the day Bayshore's lien was supposed to swallow seven houses, and instead seven equal houses just built a rotating council. Time to go home to Virginia snow.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU ADMIRALTY ANNEX PARLOR - MORNING\n\n"
                "Bright January fifth sunlight crosses the cedar table where ELEANOR MARSH lays Baltimore's permanent chairmanship seal beside unshielded CLARA, VIVIENNE HARGRAVE, OWEN GALLAGHER, JULIAN BROOKS, NADIA BETHEL, HENRIK, and Damian while five coastal houses connect live on speakerphone.\n\n"
                "GRAHAM PINCKNEY (V.O.)\n"
                "Hold your gavel one second, Eleanor! Read section four of your own draft aloud: Baltimore surrenders the rotating chair to Annapolis for six months, yet somehow keeps sole appointment power over cross-harbor audit clerks? Strike that footnote right now! Seven houses pay equal audit dues, and seven houses vote every clerk.\n\n"
                "ELEANOR MARSH purses her lips one sharp beat, then crosses out section four cleanly in black ink.\n\n"
                "ELEANOR MARSH\n"
                "Typical Charleston hawk-eye, Graham, and fair enough. Section four struck cleanly. Margaret Fenwick assumes inaugural six-month rotating chair today, Owen Gallagher chairs municipal bond early-warning review so no town ever bleeds unseen again, Clara Reid chairs archival standards, and Julian Brooks serves all seven houses equally ahead of London's Dr. Alistair Finch in forty-four days.\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Motion carries seven to zero, Eleanor. Welcome to the twenty-first century, Baltimore.\n\n"
                "ISABEL steps briskly into the sunlit doorway holding her packed camera bag and morning syndicate edition, crisp and wholly unbought. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_isabel",
                    25,
                    {"role": "five_paper_atlantic_bureau_chief_bramwell_chronicle", "emotional": "fierce_unbought_triumph"},
                    "Isabel breaks Victor Delacroix's Charleston federal guilty plea and Bayshore's receivership strictly on her five-paper bureau",
                )
                + "\n\n"
                "ISABEL\n"
                "Before anybody gets cozy congratulating themselves: five Atlantic mastheads just broke two fresh wires. Victor Delacroix entered a formal Charleston federal guilty plea thirty minutes ago using Pinckney's narrow mitigation note, and Bayshore Maritime Holdings' Nassau board just entered court-supervised receivership. And yes, Registrar Marsh, my bureau covers your new rotating council just as relentlessly as I covered Hugh Albury. See you back in Virginia snow.\n\n"
                "Isabel slips out toward her own airport cab. NADIA BETHEL rises warmly to clasp Clara's hands and nod cleanly to Damian and Henrik.\n\n"
                "NADIA BETHEL\n"
                "Bahamas Public Archives awarded our office a formal commendation this morning, Miss Reid, and Vault Nineteen-Twenty-Four-C goes straight into permanent public preservation. Thank you both for walking onto our island with clean hands.\n\n"
                "CLARA\n"
                "Thank you for trusting daylight, Nadia. Come on, Henrik, Vivienne, Damian; our flight north leaves in two hours, and Virginia snow is waiting."
            )
        },
        "player_handoff": {
            "active_dilemma": "Nassau closes cleanly with seven equal coastal houses and Bayshore in receivership; thirty-one hours later you arrive home on Halvorsen Manor's frost-silvered west portico beside Henrik.",
            "prompt": "Step out onto Halvorsen Manor's snowy west portico beside Henrik at Wednesday dusk overlooking the staked waterworks and newly marked 84-acre public river trail.",
        },
    }

    # =========================================================================
    # BEAT 188: Blue Ridge Frost and Two Brothers (Wednesday, Jan 6, 2027 | 4:45 PM)
    # =========================================================================
    move_188 = (
        "Thirty-one hours and fifteen minutes later at four-forty-five crisp Wednesday dusk "
        "back home on Halvorsen Manor's snow-dusted white-oak west portico overlooking both "
        "the orange-staked three hundred twelve municipal waterworks acres and the freshly "
        "flagged eighty-four north-orchard public river-trail easement below Mill Creek, I "
        "walk quietly out beside Henrik's mortised joinery bench carrying two hot stoneware "
        "mugs of spiced cider while unshielded Clara watches softly from the warm kitchen "
        "doorway across one hundred and twenty-four consecutive zero-compulsion beats. Setting "
        "one mug cleanly beside Henrik's chisel without touching a single old grievance, I ask "
        "my brother quietly how our hillside looks now that neither of us owns a secret acre "
        "left to guard behind locked iron."
    )
    beat_188 = {
        "turn_metadata": {
            "beat_id": 188,
            "scene_title": "Blue Ridge Frost and Two Brothers",
            "location_id": "loc_halvorsen_manor_west_portico",
            "in_world_timestamp": "2027-01-06T16:45:00Z",
            "in_world_day_label": "Wednesday, Jan 6, 2027 | 4:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "31 hours 15 minutes",
            "calendar_check": "Advances monotonically +31h 15m from 2027-01-05T09:30:00Z (Beat 187) to 2027-01-06T16:45:00Z; grounded on Halvorsen Manor's snowy west portico Wednesday dusk.",
            "why_cut_here": "Delivers Season 3's thematic fraternal capstone: Damian and Henrik stand together as complete equals in Virginia snow overlooking every irreversible cost they chose (312 acres, $450K endowment, Henrik's scar, 84 north-orchard trail acres, $250K restitution), proving honest brotherhood, real craft, and earned home outlast 162 years of secret riders and hollow thrills.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and Henrik close 162 years of unequal brotherly silence cleanly on their own snowy porch; Clara honors their quiet fraternal reckoning without intruding.",
                    "what_if_they_fail": "They carry unspoken older-brother guilt or unspoken resentment over 84 surrendered acres into Season 4.",
                    "why_now": "First dusk back in Bramwell Crossing with county survey flags freshly planted along the north-orchard river trail.",
                },
                "value_charge_flip": "fraternal_bond: reconciled_but_shadowed_by_1864 -> wholly_equal_unburdened_brotherhood",
                "active_opposition_and_clock": "43 days until London's Crown Archivist Dr. Alistair Finch arrives; quiet winter pause before tomorrow's domestic shock.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "After losing 396 total hillside acres and $700,000 across three seasons, what actually remains of Halvorsen Manor? Only what was genuinely worth keeping all along.",
            "pressure_and_dilemma": "None immediate; earned thematic breath honoring permanent loss turned into real purpose, craft, and belonging.",
            "active_triggers_and_rules_audit": _audit_triggers(
                FOUR_WITH_S4_HOOK1,
                {
                    "trg_1864_sanctuary_reciprocity_seal": (
                        "active_latent",
                        "All 312 waterworks acres, 84 north-orchard river-trail easement acres, and $700K total public endowments stand permanently recorded under Virginia snow.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_henrik": {
                    "knows": [
                        "County surveyors already planted clean cedar trail markers along the north-orchard springhouse path this afternoon, and two Bramwell neighbors walked past nodding warmly instead of staring up in suspicion",
                        "Letting go of his 1864 fear and standing level beside Damian feels lighter than 162 years of locked stone ever felt",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet deep affection for his brother expressed strictly through dry carpentry wit"],
                    "must_not_know": ["What Martin Galloway and Isabel Morales are about to drop onto the kitchen island tomorrow morning"],
                },
                "npc_clara": {
                    "knows": [
                        "Both brothers just closed a 162-year rift permanently in Virginia frost",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet luminous warmth watching Damian and Henrik stand shoulder-to-shoulder on their own porch"],
                    "must_not_know": ["About Shenandoah Bio-Botanicals' agricultural filing coming tomorrow"],
                },
            },
            "cause_and_effect": "Beat 187 (Seven houses built the rotating council and flew north) -> Because Damian and Henrik confront their newly marked 84-acre public easement together in Virginia frost -> 162 years of brotherly armor dissolves permanently into honest craft, shared stewardship, and home.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Deliver a tearful monologue praising Damian's heroism.",
                    "original_chosen_reaction": "Watch two townspeople walk their dog along the new north-orchard trail, admit dryly that losing 84 private acres cured 162 years of stiff-necked insomnia, and tease Damian about still owing him half the winter cordwood.",
                    "new_light_reframe": "Grounds Season 3's thematic payoff in lived everyday reality rather than sentimentality.",
                    "voice_fingerprint_check": "Spare, dry, carpenter-steady Henrik Halvorsen voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet grounding tasting cold Blue Ridge pine air after two weeks of salt wind.",
                    "whole_life_pressure": "Stoking the upstairs bedroom oak fire tonight after unpacking.",
                    "sensory_perceptions": {
                        "sight": "Pale blue twilight settling over white-dusted pines, orange waterworks stakes, and fresh cedar trail posts along the north springhouse.",
                        "hearing": "Distant creek water running clear beneath thin ice and woodsmoke crackling inside the parlor chimney.",
                        "touch_and_kinesthetics": "Hot stoneware cider mug warming his palms in crisp January frost.",
                        "smell": "Woodsmoke, pine resin, cinnamon, and clean snow.",
                        "taste": "Spiced Virginia apple cider.",
                    },
                    "triggered_memories": ["Hauling white-oak beams beside Henrik's scarred shoulder on Beat 65's frosty morning."],
                    "emotions": {
                        "surface_emotion": "Dry, unarmored peace",
                        "hidden_underlying_emotion": "Deep earned belonging standing beside his brother and Clara on honest Virginia ground",
                    },
                    "needs": ["Share one quiet twilight mug with Henrik before heading inside to warm Clara's hearth"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total ease across his scarred left shoulder, zero vigilance left between brothers.",
                    "whole_life_pressure": "Finishing mortise work on the west portico railing before February's Crown archivist visits.",
                    "sensory_perceptions": {
                        "sight": "Two Bramwell townspeople strolling quietly along the newly flagged north-orchard creek trail below.",
                        "hearing": "Clara laughing softly from the warm kitchen doorway.",
                        "touch_and_kinesthetics": "Warm cedar mug heating his scarred fingers against twenty-eight-degree air.",
                        "smell": "Fresh-planed white oak, snow, and warm apple cider.",
                        "taste": "Sharp spiced cider.",
                    },
                    "triggered_memories": ["Standing beneath Beat 3's wet Archive sycamores convinced Damian would burn Bramwell down by Saturday."],
                    "emotions": {
                        "surface_emotion": "Dry fraternal warmth",
                        "hidden_underlying_emotion": "Profound quiet peace knowing their house finally stands open in daylight",
                    },
                    "needs": ["Acknowledge Damian cleanly as an equal brother without melodrama"],
                    "intentions": "Speak plain truth about the 84 open acres, honor Damian's 124-beat restraint, and invite Clara out to see the twilight trail.",
                    "internal_monologue": "Three hundred twelve waterworks acres, eighty-four river-trail acres, seven hundred thousand public dollars, and one scarred shoulder. Worth every single penny just to watch neighbors walk past our springhouse in daylight without crossing the road.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, bright joy being back inside snow-bright Virginia air with zero locket and zero court clocks ticking tonight.",
                    "whole_life_pressure": "Sheriff Harlan, Walter Hollis, Martin Galloway, and Vivienne Hargrave stopping by for Thursday breakfast tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Both brothers standing easy side-by-side at the cedar rail against violet mountain twilight.",
                        "hearing": "Henrik teasing Damian about splitting white oak tomorrow.",
                        "touch_and_kinesthetics": "Warm knit sleeves folded over her hands against the open oak doorway.",
                        "smell": "Woodsmoke, pine snow, and hot cider.",
                        "taste": "Warm spiced apple.",
                    },
                    "triggered_memories": ["Standing on snowy Founders' Archive steps when this winter journey began."],
                    "emotions": {
                        "surface_emotion": "Warm, dry tenderness",
                        "hidden_underlying_emotion": "Deep quiet certainty that Halvorsen Manor finally became a true home",
                    },
                    "needs": ["Give the brothers their twilight minute, then bring Damian upstairs by the fire tonight"],
                    "intentions": "Add one crisp, warm remark from the doorway before letting the snow settle over the valley.",
                    "internal_monologue": "Look at them out there in the frost: zero wardens, zero scapegoats, just two brothers watching their own hillside finally breathe. Good to be home.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR WEST PORTICO - DUSK\n\n"
                "Violet Blue Ridge dusk settles over fresh Virginia snow. Below the cedar rail, orange stakes mark the 312 municipal waterworks acres beside new cedar trail posts flagging Halvorsen Manor's outer 84 north-orchard acres. HENRIK wraps both scarred hands around Damian's hot cider mug while unshielded CLARA leans softly in the lit doorway. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {
                        "location": "halvorsen_manor_west_portico",
                        "emotional": "settled_1864_peace -> unburdened_fraternal_belonging",
                        "social_relational": "complete_equal_brotherhood_zero_1864_shadow",
                    },
                    "Henrik and Damian complete their Season 3 fraternal reckoning overlooking the open hillside in Virginia snow",
                )
                + "\n\n"
                "HENRIK\n"
                "Look down beside the old springhouse bend, Damian. Twenty minutes ago Mrs. Holloway's grandson walked his setter straight along our new eighty-four-acre river trail, glanced up at this porch, and waved instead of hurrying past the iron fence. Three hundred twelve waterworks acres, eighty-four river-trail acres, seven hundred thousand public dollars across three months, and this scarred left shoulder.\n\n"
                "Henrik takes one unhurried sip of hot cider, dry warmth easing across his face.\n\n"
                "HENRIK\n"
                "And honestly, brother? It looks lighter than it has looked since November eighteen sixty-four. For a hundred sixty-two years I told myself keeping quiet behind stone walls made me the steady Halvorsen while you chased bright noise in dark rooms. Turns out hiding your own fear behind stiff manners is just another locked cellar. Watching you cross Charleston and Nassau across one hundred twenty-four turns without forcing one living mind taught me more about standing steady than a century of my lectures ever taught you.\n\n"
                "CLARA steps softly onto the snowy cedar planks between them, hands tucked warm inside her wool sweater. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {"location": "halvorsen_manor_west_portico", "emotional": "radiant_homecoming_peace"},
                    "Clara shares the quiet Virginia twilight homecoming beside both brothers",
                )
                + "\n\n"
                "CLARA\n"
                "Do not let all that brotherly honesty spoil you, Henrik; the white-oak railing still needs two mortised posts before London's Dr. Alistair Finch hikes up our springhouse trail in February. And Cole Harlan, Walter Hollis, Martin Galloway, and Vivienne are all knocking on our kitchen door at eight-thirty sharp tomorrow morning expecting real coffee and a balanced municipal roll.\n\n"
                "HENRIK lifts his stoneware mug once toward Damian in quiet, unguarded brotherhood.\n\n"
                "HENRIK\n"
                "She is right, Damian; my chisel waits until sunrise, and you still owe me half the winter cordwood before this cold snap deepens. I am banking the library oak grate now so the downstairs stays warm while snow settles in. Enjoy your own hearth tonight, both of you. Welcome home."
            )
        },
        "player_handoff": {
            "active_dilemma": "162 years of brotherly walls are finally laid down in Virginia snow, and your first quiet night home in Halvorsen Manor's upstairs bedroom awaits before tomorrow morning's breakfast table.",
            "prompt": "Step upstairs beside unshielded Clara for your first quiet homecoming night in Virginia snow.",
        },
    }

    return [
        (move_185, beat_185),
        (move_186, beat_186),
        (move_187, beat_187),
        (move_188, beat_188),
    ]


def _build_chunk_14_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 189-192 (Home Fire Clear Blood, Radiator Iron and Alderbrook Lime, The Botanical Patent Claim, Snow Bourbon and a Hundred Twenty-Eight Turns)."""

    # =========================================================================
    # BEAT 189: Home Fire, Clear Blood (Wednesday, Jan 6, 2027 | 10:20 PM)
    # [ADULT GOTHIC SENSUAL SEQUENCE #2: 50% soft-erotic prose / 50% FADE TO BLACK]
    # =========================================================================
    move_189 = (
        "Five hours and thirty-five minutes later at ten-twenty quiet Wednesday night upstairs "
        "in Halvorsen Manor's firelit bedroom while fresh Virginia snow hushes against familiar "
        "dark windowpanes and oak coals glow steady inside our own stone hearth, I hang my "
        "winter travel coat cleanly inside the wardrobe behind one hundred and twenty-five "
        "consecutive zero-compulsion beats. Crossing unhurriedly to unshielded Clara beside "
        "the warm firelight with zero ocean, zero court dockets, and zero locked ledgers left "
        "between us, I slide both gentle palms along her waist and whisper softly that a "
        "hundred eighty-eight turns ago I never imagined coming home to Virginia snow could "
        "feel warmer than every Caribbean harbor on the map."
    )
    beat_189 = {
        "turn_metadata": {
            "beat_id": 189,
            "scene_title": "Home Fire, Clear Blood",
            "location_id": "loc_halvorsen_manor_upstairs_bedroom",
            "in_world_timestamp": "2027-01-06T22:20:00Z",
            "in_world_day_label": "Wednesday, Jan 6, 2027 | 10:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 35 minutes",
            "calendar_check": "Advances monotonically +5h 35m from 2027-01-06T16:45:00Z (Beat 188) to 2027-01-06T22:20:00Z; grounded inside Halvorsen Manor's upstairs bedroom Wednesday night.",
            "why_cut_here": "Delivers Season 3 Finale's second earned consensual adult gothic sensual sequence (50% non-graphic soft-erotic literary prose + 50% crisp HBO fade-to-black) celebrating genuine homecoming to snowy Virginia before cutting straight into Thursday morning's kitchen reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and unshielded Clara claim their first unhurried homecoming night inside their own snowy bedroom after three weeks of transatlantic siege.",
                    "what_if_they_fail": "They miss the quiet ordinary warmth they surrendered 396 acres and $700K to keep honest.",
                    "why_now": "First night back in Halvorsen Manor before Thursday morning's county breakfast and the approaching Season 4 storms.",
                },
                "value_charge_flip": "homecoming: road_worn -> deeply_rooted_chosen_intimacy",
                "active_opposition_and_clock": "43 days until London's Crown Archivist arrives; an unannounced Virginia agricultural filing waiting for tomorrow morning.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "After winning back their quiet life on honest terms, letting ordinary adult tenderness stand without drama or armor.",
            "pressure_and_dilemma": "None immediate; earned emotional stillness right before Season 4's domestic hook arrives at breakfast.",
            "active_triggers_and_rules_audit": _audit_triggers(
                FOUR_WITH_S4_HOOK1,
                {
                    "trg_hearth_threshold_covenant": (
                        "firing",
                        "125 consecutive zero-compulsion beats; unshielded Clara initiates chosen homecoming intimacy in complete adult parity.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Every Season 3 maritime threat is permanently closed, Henrik and Damian finally stand wholly level as brothers, and Sheriff Harlan, Walter Hollis, Martin Galloway, and Vivienne arrive at 8:30 AM tomorrow",
                    ],
                    "falsely_believes": ["That tomorrow morning is simply a routine post-Nassau winter ledger check"],
                    "hides": ["Pure, unguarded homecoming bliss beside Damian"],
                    "must_not_know": ["About Shenandoah Bio-Botanicals' agricultural vervain claim Galloway is carrying tomorrow morning"],
                },
            },
            "cause_and_effect": "Beat 188 (Fraternal reckoning closed cleanly on the snowy west portico) -> Because Damian and unshielded Clara share an unhurried homecoming night upstairs -> Both wake Thursday morning grounded and luminous right as Galloway and Vivienne bring Season 4's Virginia botanical threat into the kitchen.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Treat homecoming like a fairy-tale ending with zero dry humor.",
                    "original_chosen_reaction": "Tease Damian softly about preferring Virginia sleet over tropical harbor launches, then guide his lips and palms with unhurried sensual warmth into crisp HBO fade-to-black.",
                    "new_light_reframe": "Balances authentic warmth with Clara's unmistakable dry voice.",
                    "voice_fingerprint_check": "Dry, radiant, sovereign Clara Reid cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total unhurried stillness holding zero swagger, zero restless hunger, only deep present warmth.",
                    "whole_life_pressure": "Making decent coffee before Sheriff Harlan and Martin Galloway knock at eight-thirty.",
                    "sensory_perceptions": {
                        "sight": "Warm oak hearthlight gilding Clara's dark hair, collarbone, and quiet smile against winter window frost.",
                        "hearing": "Soft oak coals settling in the grate and Clara's calm, warm breath against his jaw.",
                        "touch_and_kinesthetics": "Warmth of her waist and spine beneath his patient palms and her fingers threading gently into his hair.",
                        "smell": "Woodsmoke, clean wool, pine snow outside, and warm skin.",
                        "taste": "Soft lingering warmth on her lips.",
                    },
                    "triggered_memories": ["Unlatching the manor doors on Beat 12's October night wondering if anyone could stay without a trick."],
                    "emotions": {
                        "surface_emotion": "Patient, devoted stillness",
                        "hidden_underlying_emotion": "Complete quiet peace knowing this snowy room is genuinely home",
                    },
                    "needs": ["Hold unshielded Clara close through their first snowy night home"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, effortless trust wholly unshielded on home ground.",
                    "whole_life_pressure": "Checking Vault One's winter humidity strip with Walter Hollis tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Damian's steady dark eyes warm in oak firelight inches from hers.",
                        "hearing": "Snow whispering faintly along the slate eaves outside.",
                        "touch_and_kinesthetics": "Damian's mouth tracing slow warmth along her jaw, neck, and the steady pulse above her collarbone while his hands rest warm along her ribs.",
                        "smell": "Oak hearth smoke, crisp linen, and clean winter air.",
                        "taste": "Warmth on his lips.",
                    },
                    "triggered_memories": ["Standing on Beat 1's wet Archive steps ten weeks ago with a brass locket hidden under wool."],
                    "emotions": {
                        "surface_emotion": "Luminous, dry tenderness",
                        "hidden_underlying_emotion": "Deep quiet certainty that every honest mile brought them straight here",
                    },
                    "needs": ["Savor one unhurried winter night home before county life resumes at sunrise"],
                    "intentions": "Draw Damian smoothly onto the linen in patient, mutual warmth until morning.",
                    "internal_monologue": "No brass locket, no Nassau docks, no hundred-sixty-year-old riders left hiding in our walls. Just oak firelight, steady snow outside our own windows, and this stubborn man's hands warm along my waist.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\n"
                "Soft snow drifts past dark panes while oak coals glow amber inside the stone hearth. Unshielded CLARA leans warm against Damian's steady palms, sliding both hands smoothly up to unfasten his charcoal collar with dry, radiant tenderness. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "radiant_homecoming_peace -> deeply_rooted_chosen_intimacy"},
                    "Unshielded Clara initiates unhurried, consensual homecoming intimacy upstairs in snowy Halvorsen Manor",
                )
                + "\n\n"
                "CLARA\n"
                "Admit it cleanly, Mr. Halvorsen: after two weeks of coral stairs, Bahamian lawyers, and salt fog, even Virginia sleet against our own glass feels like pure luxury. Look at this quiet house tonight: Henrik sleeping easy downstairs without a single buried eighteen sixty-four paper left between you, our north orchard open cleanly to Mill Creek's trail, and zero luggage left to pack before dawn. Come here.\n\n"
                "Her fingertips glide warmly into the dark hair at his nape as she rises gently onto her toes, meeting his lips in a slow, lingering kiss rich with quiet heat and chosen vulnerability.\n\n"
                "CLARA\n"
                "Slow, love. Keep your hands warm right along my waist and ribs while this dark knit slides easy off my shoulder. Tomorrow morning Cole Harlan, Walter Hollis, Martin Galloway, and Vivienne will fill our kitchen with winter boots and county ledgers. Tonight let your mouth trace unhurriedly along my jaw and throat while the snow hushes every road in Bramwell County.\n\n"
                "Amber hearthlight glides softly across warm skin as Damian's lips move in patient restraint from her mouth along the curve of her neck down to the steady pulse above her collarbone, every caress lingering gently while her breath warms his cheek and her palms slide softly down his back. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    25,
                    {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "quiet_unshakeable_peace -> permanent_chosen_home"},
                    "Damian meets unshielded Clara in unhurried restraint and deep homecoming devotion",
                )
                + "\n\n"
                "CLARA\n"
                "Right there. Stay wholly close against me while the oak fire settles low and our own mountain winter keeps the shutters quiet. Zero brass lockets resting cold between us, zero hollow parlor games, zero oceans left to cross tonight. Only warm skin, steady breath, your lips lingering softly along my collarbone, your palms patient along my spine, and two stubborn people who earned every honest inch of this home. Hold me close until sunrise.\n\n"
                "Her mouth finds his again in slow, deep warmth as firelight softens the curve of her shoulder and he draws her gently across the pale linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Thursday morning arrives ten hours later with Sheriff Cole Harlan, Clerk Walter Hollis, exiled Investigator Martin Galloway, and Dr. Vivienne Hargrave stepping into Halvorsen Manor's frost-bright kitchen.",
            "prompt": "Greet your Virginia home front over hot morning coffee and learn what unexpected state filing Martin Galloway just carried up Mill Creek Road.",
        },
    }

    # =========================================================================
    # BEAT 190: Radiator Iron and Alderbrook Lime (Thursday, Jan 7, 2027 | 8:30 AM)
    # =========================================================================
    move_190 = (
        "Ten hours and ten minutes across the fade-to-black to eight-thirty crisp Thursday "
        "morning inside Halvorsen Manor's frost-bright kitchen, I slice warm rye bread calmly "
        "beside unshielded Clara wearing my dark charcoal knit with folded cuffs as Henrik "
        "pours real hot coffee across one hundred and twenty-six consecutive zero-compulsion "
        "beats. Unlatching the sunlit terrace door for Sheriff Cole Harlan, Clerk Walter "
        "Hollis, mortar-dusted Dr. Vivienne Hargrave fresh up from Goochland, and Investigator "
        "Martin Galloway carrying a crisp cream state envelope, I hand Galloway a steaming "
        "stoneware mug and ask him dryly whether he finally fixed that clanking Blue Ridge "
        "radiator or merely brought us a brand-new Virginia headache."
    )
    beat_190 = {
        "turn_metadata": {
            "beat_id": 190,
            "scene_title": "Radiator Iron and Alderbrook Lime",
            "location_id": "loc_halvorsen_manor_kitchen",
            "in_world_timestamp": "2027-01-07T08:30:00Z",
            "in_world_day_label": "Thursday, Jan 7, 2027 | 8:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 10 minutes",
            "calendar_check": "Advances monotonically +10h 10m from 2027-01-06T22:20:00Z (Beat 189) to 2027-01-07T08:30:00Z; grounded inside Halvorsen Manor kitchen Thursday morning.",
            "why_cut_here": "Cuts crisply from Beat 189's fade-to-black into grounded Virginia home-front verification confirming every Season 1-3 permanent cost remains intact (312 waterworks acres, $450K endowment, 84 river-trail acres, $250K restitution, Vivienne's self-funded Alderbrook walls, Galloway's Blue Ridge exile desk) before dropping Season 4's domestic botanical shock onto the island.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Galloway and Vivienne want Clara, Damian, and Henrik alert immediately to a new Virginia Department of Agriculture sampling notice filed overnight; Clerk Hollis and Sheriff Harlan verify every municipal custody record cleanly.",
                    "what_if_they_fail": "A private biomedical syndicate secures state soil-sampling access bordering Bramwell's ceded waterworks and Alderbrook Hall before anyone answers its 30-day statutory notice.",
                    "why_now": "The agricultural notice hit county rolls at 7:45 AM today, triggered directly by Isabel's publicized conservation coverage.",
                },
                "value_charge_flip": "winter_peace: settled_homecoming -> disrupted_by_daylight_botanical_syndicate",
                "active_opposition_and_clock": "42 days to London's Crown Archivist; NEW 30-day Virginia agricultural sampling claim surfacing right now.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Putting Bramwell's vervain-soil conservation trust onto five-paper public front pages protected it from secret oligarchs, yet attracted modern industrial biotech predators operating strictly in broad daylight.",
            "pressure_and_dilemma": "You cannot hide public watershed records anymore; defending Bramwell's soil and Alderbrook's winter vervain now means fighting corporate biotech patent law in daylight.",
            "active_triggers_and_rules_audit": _audit_triggers(
                FOUR_WITH_S4_HOOK1,
                {
                    "trg_1864_sanctuary_reciprocity_seal": (
                        "active_latent",
                        "Clerk Hollis and Sheriff Harlan confirm Vault One, Vault Two, 312 waterworks acres, 84 river-trail acres, and $700K total public funds balanced clean.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "He finally installed a new $14 brass bleed valve on his rural-exile Blue Ridge radiator Tuesday night, though he remains permanently posted to his Blue Ridge desk",
                        "At 7:45 AM today a Roanoke/D.C. private biomedical consortium called Shenandoah Bio-Botanicals filed a 30-day Virginia Agricultural & Mineral-Botanical Sampling Claim abutting Bramwell's ceded 312 timber acres and Alderbrook Hall's James River bottom",
                    ],
                    "falsely_believes": ["That Shenandoah Bio-Botanicals is simply a greedy pharmaceutical startup chasing rare frost-hardy heirloom alkaloid compounds"],
                    "hides": ["Gruff admiration for Vivienne Hargrave showing up in mortar-dusted boots ready for a fight"],
                    "must_not_know": ["Supernatural biology behind Damian, Henrik, or vervain's compulsion-blocking chemistry"],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Her Alderbrook east glasshouse lime-and-stone walls already rose four courses cleanly this week strictly on her own five-year budget with zero Halvorsen money",
                        "Isabel Morales's five-paper coverage of Bramwell's public conservation trust and winter vervain seed research just drew Dr. Marcus Aldridge's Shenandoah Bio-Botanicals straight to Virginia's agricultural docket",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Sharp simmering annoyance at Isabel's press megaphone that is about to boil over at the Chronicle newsroom"],
                    "must_not_know": ["How far Aldridge's Roanoke/D.C. patent backers actually reach"],
                },
            },
            "cause_and_effect": "Beat 189 (Homecoming night fade-to-black) -> Because Harlan, Hollis, Vivienne, and Galloway verify all permanent costs intact before laying Shenandoah Bio-Botanicals' agricultural notice on the island -> Everyone drives down to Isabel's Chronicle newsroom at 2:15 PM to confront the full biomedical patent filing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Announce he got promoted back to Richmond headquarters.",
                    "original_chosen_reaction": "Confirm he is staying right at his Blue Ridge exile desk, brag dryly about a $14 brass valve quieting his radiator, and slap Shenandoah Bio-Botanicals' state agricultural claim cleanly onto the island.",
                    "new_light_reframe": "Protects Season 1's permanent exile cost while handing Galloway his funniest dry payoff.",
                    "voice_fingerprint_check": "Gruff, deadpan Blue Ridge state investigator voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Wry amusement seeing ordinary Virginia life hand them a biomedical patent shark before the ink even dries on Nassau.",
                    "whole_life_pressure": "Keeping Vivienne and Isabel from biting each other's heads off at two-fifteen.",
                    "sensory_perceptions": {
                        "sight": "Pale lime mortar dust on Vivienne's sturdy leather winter boots, Sheriff Harlan's polished silver star, and a crisp green-bordered Virginia Department of Agriculture claim beside Clara's coffee pot.",
                        "hearing": "Clerk Hollis reciting every balanced county ledger digit with small-town glee.",
                        "touch_and_kinesthetics": "Warm bread knife handle and bright winter sun warming the slate floor.",
                        "smell": "Toasted rye, dark roast coffee, wet pine frost, and faint lime dust.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Standing in this exact sunlit kitchen before driving south to Charleston two weeks ago."],
                    "emotions": {
                        "surface_emotion": "Dry morning poise",
                        "hidden_underlying_emotion": "Quiet alertness realizing someone wants to mass-synthesize Vivienne's winter vervain",
                    },
                    "needs": ["Get down to Isabel's newsroom at 2:15 PM and see who backs Shenandoah Bio-Botanicals"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental rural-exile vigilance keeping Bramwell Crossing's public acres clean.",
                    "whole_life_pressure": "Filing his own monthly Blue Ridge district audit before Friday noon.",
                    "sensory_perceptions": {
                        "sight": "Unshielded Clara relaxed in Damian's dark knit pouring hot coffee without a blink.",
                        "hearing": "Vivienne tapping her gloved finger sharply on Dr. Marcus Aldridge's name.",
                        "touch_and_kinesthetics": "Hot stoneware mug warming his cold fingers.",
                        "smell": "Fresh toast and good Virginia coffee.",
                        "taste": "Rich dark coffee.",
                    },
                    "triggered_memories": ["Listening to his leaking Blue Ridge radiator rattle through three transatlantic court calls."],
                    "emotions": {
                        "surface_emotion": "Gruff, deadpan realism",
                        "hidden_underlying_emotion": "Quiet gladness seeing Bramwell's crew back safe in one piece",
                    },
                    "needs": ["Alert Clara and Vivienne immediately to Shenandoah Bio-Botanicals' 30-day sampling claim"],
                    "intentions": "Confirm his radiator valve fix dryly, verify Virginia custody clean, and drop the agricultural filing.",
                    "internal_monologue": "Fourteen-dollar brass valve quieted the radiator, Richmond still leaves me happily buried up in the hills, and now a D.C. biotech shark wants soil cores right off Bramwell's creek line. Never a boring Thursday.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce botanical possessiveness defending both her self-funded glasshouse rebuild and winter vervain science.",
                    "whole_life_pressure": "Her mason laying east lintel stone back in Goochland at sunrise tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Dr. Marcus Aldridge's name stamped crisp across Shenandoah Bio-Botanicals' thirty-day sampling petition.",
                        "hearing": "Sheriff Harlan confirming the creek-edge survey stakes sit clean.",
                        "touch_and_kinesthetics": "Dry lime dust faint on her wool coat cuff.",
                        "smell": "Coffee, cedar smoke, and winter frost.",
                        "taste": "Strong hot coffee.",
                    },
                    "triggered_memories": ["Clearing burnt iron sash ribs in Goochland snow two weeks ago."],
                    "emotions": {
                        "surface_emotion": "Sharp, unsentimental fire",
                        "hidden_underlying_emotion": "Cold alarm knowing industrializing frost-hardy red vervain weaponizes her life's work",
                    },
                    "needs": ["Confront Isabel Morales's source packet at 2:15 PM and dissect Marcus Aldridge's backers"],
                    "intentions": "Confirm Alderbrook's self-funded stone walls cleanly and flag Aldridge's biotech threat immediately.",
                    "internal_monologue": "Four courses of clean limestone up on my own nickel, not a penny of charity owed, and now Marcus Aldridge read Isabel's front page and wants to patent winter red vervain alkaloids off our creek bottom. Wait until two-fifteen at the Chronicle.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Bright grounded command shifting smoothly from home coffee into Bramwell's next civic chapter.",
                    "whole_life_pressure": "Reopening Founders' Archive reading room to residents at ten o'clock.",
                    "sensory_perceptions": {
                        "sight": "Walter Hollis beaming proudly beside Cole Harlan while Vivienne scans Galloway's state envelope.",
                        "hearing": "Henrik chuckling quietly at Galloway's radiator valve update.",
                        "touch_and_kinesthetics": "Warm wool sleeves pushed back neatly above her wrists.",
                        "smell": "Rye toast, fresh coffee, and crisp snow air.",
                        "taste": "Warm coffee.",
                    },
                    "triggered_memories": ["Hearing Isabel warn everyone that public daylight cuts both ways."],
                    "emotions": {
                        "surface_emotion": "Calm, razor-bright poise",
                        "hidden_underlying_emotion": "Dry amusement seeing how fast peace in Bramwell Crossing lasts",
                    },
                    "needs": ["Review Shenandoah Bio-Botanicals' filing with Isabel at 2:15 PM while keeping Vault One spotless"],
                    "intentions": "Confirm every county record with Hollis and Harlan, then set the 2:15 PM meeting at Isabel's newsroom.",
                    "internal_monologue": "Every permanent cost intact, Vault One spotless, Vivienne's walls rising cleanly, and before ten AM Thursday morning a biomedical patent consortium knocks on Bramwell's creek bed. Let us hear what Isabel already dug up.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR KITCHEN - MORNING\n\n"
                "Winter sun glitters off snow-bright panes. Unshielded CLARA, relaxed in Damian's rolled charcoal knit, pours hot coffee beside HENRIK as SHERIFF COLE HARLAN, CLERK WALTER HOLLIS, mortar-dusted VIVIENNE HARGRAVE, and INVESTIGATOR GALLOWAY gather around the slate island.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Both, Damian. Fourteen-dollar brass bleed valve finally shut my Blue Ridge radiator up Tuesday night, Richmond is still leaving me happily exiled up here in the hills, and yes, I brought you a brand-new Virginia headache fresh off the seven-forty-five AM state wire. Let Walter read his clean tally first so nobody loses their appetite.\n\n"
                "CLERK WALTER HOLLIS adjusts his spectacles cleanly with small-county pride.\n\n"
                "CLERK WALTER HOLLIS\n"
                "Every municipal book balanced to the cent, Clara: Vault One holds our permanent Charter and untouched Fourth Seal box, Vault Two holds your retired brass locket, Thomas Hargrave's letter, Deed Book C, and Dr. Hargrave's dormant winter seed vial, County Asset Tag four-oh-nine sits dusted and ready, your three hundred twelve waterworks acres and four-hundred-fifty-thousand-dollar conservation trust stand untouched, AND your permanent eighty-four-acre north-orchard river-trail easement plus two-hundred-fifty-thousand-dollar restitution wire recorded clean.\n\n"
                "SHERIFF COLE HARLAN\n"
                "Town council already cleared snow off the springhouse trailhead this morning, Henrik; half the neighborhood loves it.\n\n"
                "VIVIENNE HARGRAVE brushes pale lime dust off her heavy wool cuff, crisp and proud.\n\n"
                "VIVIENNE HARGRAVE\n"
                "And before anyone asks, my east glasshouse lime-and-stone walls rose four clean courses in Goochland this week strictly on my own five-year restructured budget, zero Halvorsen favors owed. Now read Martin's green-bordered envelope aloud before my coffee cools.\n\n"
                "INVESTIGATOR GALLOWAY slides a crisp Virginia Department of Agriculture filing squarely across slate. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    25,
                    {"location": "halvorsen_manor_kitchen", "knowledge_gained": "shenandoah_bio_botanicals_dr_marcus_aldridge_filed_30_day_vervain_soil_patent_claim"},
                    "Galloway delivers Shenandoah Bio-Botanicals' 30-day agricultural sampling notice to Halvorsen Manor's kitchen",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Filed seven-forty-five AM by Shenandoah Bio-Botanicals out of Roanoke and Washington, chaired by pharmaceutical botanist Dr. Marcus Aldridge: a thirty-day Virginia agricultural and mineral-botanical sampling claim targeting the creek beds directly abutting Bramwell's three hundred twelve waterworks acres and Alderbrook Hall's river bottom to isolate and patent frost-hardy winter red vervain alkaloids.\n\n"
                "CLARA\n"
                "Isabel's five-paper coverage of our conservation trust put Bramwell's winter vervain straight onto corporate biotech radar. Two-fifteen sharp at the Bramwell Chronicle newsroom; let us see what Isabel already pulled on Dr. Marcus Aldridge."
            )
        },
        "player_handoff": {
            "active_dilemma": "Every Season 1-3 permanent cost stands intact in Virginia snow, yet Shenandoah Bio-Botanicals just filed a 30-day agricultural sampling and alkaloid-patent claim targeting Bramwell's and Alderbrook's frost-hardy red vervain soil.",
            "prompt": "Meet fiercely independent Isabel Morales in her five-paper Bramwell Chronicle newsroom at 2:15 PM beside Clara, Henrik, Vivienne, and Sheriff Harlan.",
        },
    }

    # =========================================================================
    # BEAT 191: The Botanical Patent Claim (Thursday, Jan 7, 2027 | 2:15 PM)
    # [PLANTS Season 4 Hook #2: trg_bramwell_vervain_botanical_patent_syndicate]
    # =========================================================================
    move_191 = (
        "Five hours and forty-five minutes later at two-fifteen bright Thursday afternoon inside "
        "the warm, ink-scented newsroom of the Bramwell Chronicle where Isabel Morales's newly "
        "expanded five-paper Atlantic bureau hums with winter printers, I stand back calmly "
        "beside Henrik and Sheriff Cole Harlan with hands empty and zero compulsion across one "
        "hundred and twenty-seven consecutive beats. Staying wholly out of the crossfire as "
        "Vivienne Hargrave drops Shenandoah Bio-Botanicals' thirty-day sampling claim straight "
        "onto Isabel's layout blotter beside unshielded Clara, I ask Isabel dryly who actually "
        "wrote Dr. Marcus Aldridge's Roanoke checks."
    )
    beat_191 = {
        "turn_metadata": {
            "beat_id": 191,
            "scene_title": "The Botanical Patent Claim",
            "location_id": "loc_bramwell_chronicle_newsroom",
            "in_world_timestamp": "2027-01-07T14:15:00Z",
            "in_world_day_label": "Thursday, Jan 7, 2027 | 2:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 45 minutes",
            "calendar_check": "Advances monotonically +5h 45m from 2027-01-07T08:30:00Z (Beat 190) to 2027-01-07T14:15:00Z; grounded inside Bramwell Chronicle newsroom Thursday afternoon.",
            "why_cut_here": "Plants Season 4 Hook #2 (trg_bramwell_vervain_botanical_patent_syndicate) with crisp, character-grounded friction between Vivienne Hargrave and fiercely unbought Isabel Morales, locking Bramwell Crossing's twin Season 4 engines cleanly ahead of Beat 192's snowy Archive steps curtain.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne wants Isabel to acknowledge her five-paper press megaphone drew biotech sharks straight onto Bramwell's winter vervain beds; Isabel refuses flatly to censor public facts while handing them verified corporate-registry intelligence on Dr. Marcus Aldridge.",
                    "what_if_they_fail": "Shenandoah Bio-Botanicals wins 30-day statutory soil-extraction access abutting Bramwell's ceded timber acres and Alderbrook Hall, industrializing frost-hardy red vervain in broad daylight.",
                    "why_now": "Thirty-day Virginia agricultural sampling clock started ticking at 7:45 AM today, colliding straight toward February's 45-day London Crown-Admiralty inspection.",
                },
                "value_charge_flip": "season_4_horizon: single_international_audit -> twin_domestic_and_transatlantic_crucible",
                "active_opposition_and_clock": "30-day Shenandoah Bio-Botanicals soil-patent claim + 42-day London Crown-Admiralty Archivist Dr. Alistair Finch.",
                "someone_behaves_badly": "Vivienne Hargrave snaps bitter scientific ire at Isabel for broadcasting Bramwell's winter vervain trust across five Atlantic papers, and Isabel fires back fierce unbought press defiance without giving an inch.",
            },
            "core_problem": "Public transparency defeats corrupt secret cabals, yet also puts genuine rare botanical resources straight into the crosshairs of aggressive modern biomedical patent syndicates.",
            "pressure_and_dilemma": "Stopping Dr. Marcus Aldridge requires winning public Virginia agricultural hearings in daylight without violating Clause Four, censoring Isabel's press, or hiding records ahead of Dr. Alistair Finch's February audit.",
            "active_triggers_and_rules_audit": _audit_triggers(
                FOUR_WITH_S4_HOOK1,
                {
                    "trg_vervain_immunity_gate": (
                        "firing",
                        "Shenandoah Bio-Botanicals' bid to isolate and synthesize frost-hardy red vervain alkaloids threatens to industrialize the exact botanical compound governing compulsion immunity.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Her five-paper Atlantic bureau already pulled Shenandoah Bio-Botanicals' Delaware corporate filing: chaired by Dr. Marcus Aldridge, backed by an aggressive Washington medical-patent syndicate buying up historic Appalachian botanical leases",
                        "She refuses flatly to apologize for printing public facts about Bramwell's conservation trust and intends to investigate Aldridge's political donors independently",
                    ],
                    "falsely_believes": ["That Aldridge is chasing strictly rare pharmaceutical blood-coagulant or neuro-calmative alkaloids in winter vervain"],
                    "hides": ["Fierce journalist pride watching her five-paper masthead stand wholly unbought"],
                    "must_not_know": ["Supernatural compulsion-blocking properties of red vervain"],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Dr. Marcus Aldridge's patent syndicate already leased two private creek parcels directly bordering Bramwell's 312 waterworks acres and requested Goochland mineral-soil access adjacent to Alderbrook",
                        "She and Clara have exactly thirty days to build an airtight Virginia ecological-heritage counter-petition",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Grudging respect beneath sharp annoyance at Isabel's total refusal to bend"],
                    "must_not_know": ["Who secretly tipped Dr. Marcus Aldridge off inside Richmond's agricultural board"],
                },
            },
            "cause_and_effect": "Beat 190 (Galloway delivered the agricultural notice over morning coffee) -> Because Vivienne and Isabel clash sharply in the newsroom while Isabel exposes Dr. Marcus Aldridge's Washington patent backers -> Season 4 Hook #2 (`trg_bramwell_vervain_botanical_patent_syndicate`) locks cleanly alongside London's 45-day Crown Archive audit, setting the exact horizon for Beat 192's snowy closing curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Apologize guiltily to Vivienne for accidentally attracting corporate predators.",
                    "original_chosen_reaction": "Stand her ground flatly behind her five-paper desk, tell Vivienne that daylight brings weeds along with sunshine, and slide Aldridge's Washington corporate registry printout across the ink blotter strictly as public reporting.",
                    "new_light_reframe": "Delivers real, razor-sharp Season 3 closing friction while preserving Isabel's fierce independence.",
                    "voice_fingerprint_check": "Unforgiving, punchy investigative bureau chief cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet amusement watching two fiercely sharp women trade sparks over daylight journalism and botanical patents without either needing a vampire's rescue.",
                    "whole_life_pressure": "Picking up two crystal tumblers before ten-forty-five Thursday night snow on the Archive steps.",
                    "sensory_perceptions": {
                        "sight": "Five Atlantic regional mastheads pinned bright above humming winter printers and Isabel's blue grease-pencil circles around Dr. Marcus Aldridge's Washington LLC.",
                        "hearing": "Vivienne and Isabel trading crisp, unsentimental fire across the layout table.",
                        "touch_and_kinesthetics": "Warm dry newsprint air after crisp Virginia frost outside.",
                        "smell": "Printer ink, hot black coffee, and pine snow on wool coats.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in this exact newsroom on Beat 133 when Isabel refused Henrik's convoy south."],
                    "emotions": {
                        "surface_emotion": "Wry, grounded calm",
                        "hidden_underlying_emotion": "Quiet admiration seeing Isabel and Vivienne already framing Season 4's battlefield cleanly",
                    },
                    "needs": ["Keep track of both the 30-day botanical syndicate and 42-day London archivist cleanly"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Unshakeable press sovereignty refusing to blink when powerful allies criticize her front page.",
                    "whole_life_pressure": "Editing tonight's five-paper syndicated winter edition before midnight.",
                    "sensory_perceptions": {
                        "sight": "Vivienne Hargrave leaning crisp across her desk with lime mortar still faint on her boot heel.",
                        "hearing": "Printers rolling fresh regional sheets in the back room.",
                        "touch_and_kinesthetics": "Blue grease pencil solid between her fingers.",
                        "smell": "Warm ink and dark coffee.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Facing down Eleanor Marsh inside Justice Rolle's pre-dawn study in Nassau."],
                    "emotions": {
                        "surface_emotion": "Fierce, unbought defiance",
                        "hidden_underlying_emotion": "Sharp journalistic appetite ready to tear Dr. Marcus Aldridge's corporate shell apart",
                    },
                    "needs": ["Hold her editorial line cleanly while sharing verified public filings on Shenandoah Bio-Botanicals"],
                    "intentions": "Refuse any apology to Vivienne and lay Aldridge's Delaware/Washington registry sheets squarely onto the blotter.",
                    "internal_monologue": "Never ask a newspaper to turn off the lights because weeds like sunshine too, Dr. Hargrave. Take Marcus Aldridge's Washington backers cleanly, and watch what my five-paper bureau prints next week.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Razor botanical grit refusing to let industrial pharma patent Thomas Hargrave's winter vervain strain.",
                    "whole_life_pressure": "Driving sixty miles east back to Alderbrook Hall before dark snow freezes Route 29.",
                    "sensory_perceptions": {
                        "sight": "Three private Roanoke and D.C. patent LLCs circled crisp in Isabel's blue pencil.",
                        "hearing": "Isabel's flat refusal to apologize hitting clean and honest.",
                        "touch_and_kinesthetics": "Stiff leather portfolio gripped steady under one arm.",
                        "smell": "Printer ink and frost.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Breeding twelve winters of frost-hardy vervain behind Alderbrook's glass."],
                    "emotions": {
                        "surface_emotion": "Sharp botanical ire shifting to crisp determination",
                        "hidden_underlying_emotion": "Grudging respect for Isabel's spine",
                    },
                    "needs": ["Take Aldridge's corporate filings back to Alderbrook tonight and prepare the 30-day ecological counter-brief"],
                    "intentions": "Press Isabel cleanly, accept the registry sheets without sentiment, and set thirty-day battle lines.",
                    "internal_monologue": "Fine, Miss Morales; you are infuriating and completely right about daylight. Give me those Washington LLC numbers; Marcus Aldridge is about to learn Goochland soil does not fold for patent attorneys.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed stewardship seeing Season 4's exact dual front take shape without losing a breath of peace.",
                    "whole_life_pressure": "Locking Founders' Archive vault at 10:45 PM tonight right as snow thickens over Main Street.",
                    "sensory_perceptions": {
                        "sight": "Sheriff Cole Harlan noting Aldridge's bordering creek-parcel numbers cleanly in his pocket ledger.",
                        "hearing": "Henrik offering calm dry counsel beside the doorway.",
                        "touch_and_kinesthetics": "Warm wool coat resting easy on her shoulders.",
                        "smell": "Newsprint ink and cold snow outside the glass.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing on snowy Founders' Archive steps when Charleston and Nassau first called them east."],
                    "emotions": {
                        "surface_emotion": "Dry, anchored readiness",
                        "hidden_underlying_emotion": "Quiet anticipation for ten-forty-five tonight on Beat One's limestone steps",
                    },
                    "needs": ["Log the 30-day agricultural deadline alongside Dr. Alistair Finch's 42-day window and finish Thursday's archive shift"],
                    "intentions": "Bridge Vivienne and Isabel smoothly and close the workday before snowfall deepens.",
                    "internal_monologue": "Thirty days on Shenandoah Bio-Botanicals, forty-two days on London's Crown Archivist Dr. Alistair Finch, and tonight at ten-forty-five sharp it is Thursday again on my limestone steps.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL CHRONICLE NEWSROOM - AFTERNOON\n\n"
                "Five Atlantic regional mastheads hang bright above humming winter printers. VIVIENNE HARGRAVE drops Shenandoah Bio-Botanicals' thirty-day sampling claim sharply onto ISABEL's ink-scented desk before unshielded CLARA, HENRIK, SHERIFF COLE HARLAN, and Damian.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Congratulations on your fifth Atlantic masthead, Miss Morales. Broadcasting Bramwell's public vervain-soil conservation trust across two states brought pharmaceutical patent sharks straight onto our creek bed before breakfast!\n\n"
                "ISABEL does not flinch an inch, tapping her blue grease pencil sharp onto the green state seal.\n\n"
                "ISABEL\n"
                "Spare me lecturing an independent pressroom, Dr. Hargrave. Sunshine brings weeds as well as daylight, and I will NEVER bury public county conservation records to keep corporate lawyers away from your garden; you fight the weeds in daylight too! Now sit down and read who actually wrote Dr. Marcus Aldridge's Roanoke checks.\n\n"
                "Isabel slides three highlighted Delaware corporate sheets squarely across the blotter. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_bramwell_vervain_botanical_patent_syndicate",
                    75,
                    {
                        "name": "Piedmont Botanical & Pharmaceutical Vervain Soil Claim (30-Day County Notice)",
                        "activation_status": "active",
                        "condition": "Triggered when five-paper Atlantic press coverage of Bramwell's public conservation trust and frost-hardy winter vervain research draws Shenandoah Bio-Botanicals (led by Roanoke/D.C. pharma-botanist Dr. Marcus Aldridge) to file a 30-day (720h) Virginia Agricultural & Mineral-Botanical Sampling Claim abutting Bramwell's 312 waterworks acres and Alderbrook Hall's river bottom to isolate and mass-synthesize red vervain alkaloids.",
                        "exceptions": [
                            "Cannot override Bramwell's permanently deeded 312 municipal waterworks acres or Halvorsen Manor's 84-acre public river-trail easement without a contested Virginia agricultural zoning variance",
                            "Strictly subject to Isabel Morales's independent press scrutiny and Sheriff Cole Harlan's county access enforcement"
                        ],
                        "hard_invariants": [
                            "Zero Halvorsen compulsion permitted on Virginia agricultural examiners, corporate botanists, or county commissioners under permanent Clause Four and trg_hearth_threshold_covenant discipline",
                            "Vivienne Hargrave refuses private Halvorsen bailouts and fights strictly through lawful botanical science and public trust records"
                        ],
                        "cooldown_or_timer_hours": 720.0,
                        "intensity_driver": "season_4_hook_2_shenandoah_bio_botanicals_30_day_vervain_patent_claim",
                    },
                    "Planting Season 4 Hook #2 (trg_bramwell_vervain_botanical_patent_syndicate) via Shenandoah Bio-Botanicals' 30-day Virginia agricultural sampling filing",
                    trigger_id="trg_bramwell_vervain_botanical_patent_syndicate",
                    targets=["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_isabel", "npc_deputy_harlan", "npc_investigator_galloway"],
                )
                + "\n\n"
                "ISABEL\n"
                "Shenandoah Bio-Botanicals is backed by a Washington medical-patent syndicate buying historic Appalachian botanical leases quietly for three years. Dr. Marcus Aldridge already leased two private creek parcels directly bordering Bramwell's three hundred twelve timber acres and petitioned Goochland for winter soil cores beside Alderbrook. Thirty days until Richmond's agricultural board rules, and yes, my five-paper bureau is already tracing every Washington donor behind him.\n\n"
                "SHERIFF COLE HARLAN logs both parcel numbers crisply inside his pocket notebook.\n\n"
                "SHERIFF COLE HARLAN\n"
                "Not one survey boot crosses Bramwell's municipal stakes or Henrik's new river trail without a lawful county permit, Clara.\n\n"
                "VIVIENNE HARGRAVE tucks Isabel's corporate printouts cleanly inside her coat with grudging, dry fire.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Infuriating and dead right about daylight, Miss Morales. I drive east to Alderbrook before dark snow closes Route Twenty-Nine; thirty days on Marcus Aldridge, forty-two days on London's Crown Archivist Dr. Alistair Finch, and not one milligram of my winter vervain gets patented by Washington venture funds.\n\n"
                "CLARA\n"
                "Send me Aldridge's exact Virginia agricultural docket number before noon tomorrow, Isabel, and I will pull every historical Mill Creek watershed covenant out of Vault Two to back Vivienne's ecological brief.\n\n"
                "HENRIK\n"
                "And until tomorrow morning, both clocks can wait outside the snow. Finish your afternoon archive shift cleanly, Clara; tonight is Thursday, and the sky already looks heavy with January snow."
            )
        },
        "player_handoff": {
            "active_dilemma": "Both Season 4 hooks stand sharply locked (Shenandoah Bio-Botanicals' 30-day vervain-soil claim and London Crown Archivist Dr. Alistair Finch's 42-day diplomatic inspection), and tonight at 10:45 PM sharp it is Thursday again on Beat 1's snow-lit Founders' Archive steps.",
            "prompt": "Meet unshielded Clara on the snowy limestone steps outside Founders' Archive at 10:45 PM Thursday night to complete 128 straight zero-compulsion beats and bring Season 3 home.",
        },
    }

    # =========================================================================
    # BEAT 192: Snow, Bourbon, and a Hundred Twenty-Eight Turns (Thursday, Jan 7, 2027 | 10:45 PM)
    # [SEASON 3 FINALE FINAL CURTAIN -- Echoing Beat 1 (Thu 10:45 PM), Beat 64, and Beat 128!]
    # =========================================================================
    move_192 = (
        "Eight hours and thirty minutes later at ten-forty-five Thursday night on the snow-draped "
        "limestone steps outside Founders' Archive, returning ten full weeks after Beat One to "
        "the exact day of the week and exact minute we first stood here in October rain, I lean "
        "quietly against the cold stone pillar beneath the warm brass carriage lamp holding two "
        "crystal tumblers of neat bourbon while thick Blue Ridge snow drifts softly across the "
        "open wrought-iron gate across one hundred and twenty-eight consecutive zero-compulsion "
        "beats. Waiting unhurriedly as unshielded Clara tests the Vault brass padlock once and "
        "glances across the snow-lit brick square where Henrik raises one gloved hand beneath "
        "bare winter sycamores near our new north-orchard trailhead while Isabel's five-paper "
        "pressroom glows two blocks down Main Street and Sheriff Cole Harlan's patrol cruiser "
        "glides quietly past, I hold out the smaller glass with an unarmored smile and ask "
        "softly whether Bramwell Crossing's sharpest archivist has time for a Thursday-night "
        "drink before February brings both Roanoke and London to our snow."
    )
    beat_192 = {
        "turn_metadata": {
            "beat_id": 192,
            "scene_title": "Snow, Bourbon, and a Hundred Twenty-Eight Turns",
            "location_id": "loc_founders_archive_steps",
            "in_world_timestamp": "2027-01-07T22:45:00Z",
            "in_world_day_label": "Thursday, Jan 7, 2027 | 10:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 30 minutes",
            "calendar_check": "Advances monotonically +8h 30m from 2027-01-07T14:15:00Z (Beat 191) to 2027-01-07T22:45:00Z; exact Thursday 10:45 PM mirror of Beat 1 (Thursday, Oct 29, 2026 | 10:45 PM), Beat 64 (Nov 8 | 10:45 PM), and Beat 128 (Dec 8 | 10:45 PM).",
            "why_cut_here": "Season 3 Finale Curtain (Beat 192): completes all 128 consecutive zero-compulsion beats across Seasons 2 and 3, brings the calendar full circle to Thursday 10:45 PM on snowy Founders' Archive steps, honors every irreversible cost across all three seasons, and launches Season 4 with crisp gothic restraint.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and unshielded Clara honor ten full weeks of earned transformation on the exact Thursday 10:45 PM limestone pillar where Beat 1 began; Henrik closes 162 years of brotherly shadow cleanly across the snow-lit square.",
                    "what_if_they_fail": "They forget the quiet ordinary home they fought across Virginia, Charleston, and Nassau to build.",
                    "why_now": "10:45 PM Thursday night in falling January snow — exact mirror of Beat 1, Beat 64, and Beat 128 as Season 3 concludes.",
                },
                "value_charge_flip": "season_3_arc: transatlantic_offshore_siege -> earned_home_and_128_beat_honor_streak_ready_for_season_4",
                "active_opposition_and_clock": "30-day Shenandoah Bio-Botanicals vervain-soil claim + 42-day London Crown Archivist Dr. Alistair Finch.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Ten weeks after a sarcastic immortal guessed the wrong day of the week on wet granite hoping to wipe a stranger's mind, what endures when every locked gate opens into snow?",
            "pressure_and_dilemma": "Thirty days until biomedical patent syndicates challenge Bramwell's creek soil, forty-two days until London's Sovereign Crown Archivist walks Halvorsen Manor's north-orchard trail — yet tonight belongs strictly to earned peace.",
            "active_triggers_and_rules_audit": _audit_triggers(
                FIVE_WITH_BOTH_S4_HOOKS,
                {
                    "trg_hearth_threshold_covenant": (
                        "firing",
                        "128 CONSECUTIVE ZERO-COMPULSION BEATS COMPLETED (all 64 beats of Season 2 + all 64 beats of Season 3 without compelling a single innocent mind!).",
                    ),
                    "trg_london_privy_admiralty_archivist": (
                        "active_latent",
                        "Season 4 Hook #1 armed: 42 days remaining until Senior Crown Archivist Dr. Alistair Finch inspects the rotating seven-house council and Halvorsen Manor's 84-acre easement.",
                    ),
                    "trg_bramwell_vervain_botanical_patent_syndicate": (
                        "active_latent",
                        "Season 4 Hook #2 armed: 30 days remaining until Virginia's agricultural board hears Shenandoah Bio-Botanicals' red-vervain soil sampling claim.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Ten full weeks after Beat 1's rainy Thursday night, Damian finally got Thursday 10:45 PM right with zero bluffs, zero brass locket, and 128 straight beats without a single forced mind",
                        "All seven Season 3 maritime threats are permanently closed, all permanent costs (312 waterworks acres, $450K endowment, 84 north-orchard river-trail acres, $250K restitution, Henrik's scar, Vivienne's self-funded rebuild, Galloway's Blue Ridge desk) stand honored in daylight",
                        "Two crisp Season 4 horizons await: Dr. Marcus Aldridge's 30-day botanical patent claim and London Crown Archivist Dr. Alistair Finch in 42 days",
                    ],
                    "falsely_believes": ["None; wholly unshielded, sovereign, and home"],
                    "hides": ["Quiet, radiant joy brushing fresh January snow off Damian's cheek beneath the brass carriage lamp"],
                    "must_not_know": ["What specific surprises Season 4 (Chunk 15, Beats 193-208) brings to Bramwell Crossing"],
                },
                "npc_henrik": {
                    "knows": [
                        "162 years of buried 1864 secrets are finally gone; walking up Mill Creek Road past the open north-orchard trailhead to stoke the library oak fire feels like genuine home",
                    ],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet deep fraternal pride raising one dark-gloved hand across the snowy square"],
                    "must_not_know": ["What Dr. Alistair Finch will notice first along the springhouse trail in February"],
                },
            },
            "cause_and_effect": "Beat 191 (Shenandoah Bio-Botanicals' 30-day vervain patent claim locked Season 4 Hook #2 alongside London's Crown Archivist) -> Because Damian, unshielded Clara, and Henrik return to Beat 1's Thursday 10:45 PM Archive steps in falling January snow -> Season 3 closes cleanly at 192 cumulative beats and 128 straight zero-compulsion beats, opening Season 4's launchpad.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver a grand philosophical summary of all three seasons.",
                    "original_chosen_reaction": "Echo Beat 1's dry calendar joke verbatim ('Thursday, Mr. Halvorsen. Ten forty-five sharp'), account cleanly for Vault One, Vault Two, Isabel's glowing five-paper windows, Cole Harlan's cruiser, and both Season 4 clocks, then brush snow off Damian's cheek and ask him to walk her home.",
                    "new_light_reframe": "Completes a four-point structural mirror across Beat 1, Beat 64, Beat 128, and Beat 192.",
                    "voice_fingerprint_check": "Unmistakable dry, luminous Clara Reid cadence.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Walk over to join their private moment on the steps.",
                    "original_chosen_reaction": "Keep easy fraternal distance across the snowy brick square beneath bare sycamores, mark the 128-beat zero-compulsion streak dryly, remind Clara not to let Damian dodge splitting white oak before February, and walk home past the open springhouse trail.",
                    "new_light_reframe": "Mirrors Beat 64 and Beat 128 with complete emotional elevation now that his 1864 rider is gone.",
                    "voice_fingerprint_check": "Dry, warm, grounded Henrik Halvorsen cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, settled peace holding two crystal tumblers beneath the warm brass lamp with zero parlor bluffs and 128 straight zero-compulsion turns behind him.",
                    "whole_life_pressure": "Splitting winter cordwood with Henrik at sunrise before thirty days of botanical hearings begin.",
                    "sensory_perceptions": {
                        "sight": "Thick white January snow drifting across the open wrought-iron gate, Henrik's raised gloved hand across the brick square, Sheriff Harlan's slow cruiser lights, and Isabel's glowing five-paper pressroom windows two blocks down Main Street.",
                        "hearing": "Clara's soft crystal clink against his glass, Henrik's quiet voice carrying through falling snow, and distant creek hush.",
                        "touch_and_kinesthetics": "Cold limestone pillar behind his coat shoulder and Clara's warm gloved fingers brushing fresh snow off his cheek.",
                        "smell": "Clean January snow, neat bourbon oak, and faint pine woodsmoke.",
                        "taste": "Warm neat bourbon.",
                    },
                    "triggered_memories": [
                        "Beat 1's rainy Thursday night guessing Tuesday wrong on this exact limestone pillar.",
                        "Beat 64's November drizzle and Beat 128's December snow.",
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, unarmored warmth",
                        "hidden_underlying_emotion": "Complete earned belonging standing beside Clara and Henrik on honest Virginia snow",
                    },
                    "needs": ["Walk unshielded Clara home up Mill Creek Road into Season 4"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Total sovereign ease wholly unshielded on Beat 1's limestone steps.",
                    "whole_life_pressure": "Re-indexing the newly recorded 84-acre river-trail deed beside Vault One tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Snowflakes catching warm brass carriage light across Damian's dark coat collar and Henrik strolling past the open north-orchard trailhead.",
                        "hearing": "Soft winter silence across Bramwell Crossing's courthouse square.",
                        "touch_and_kinesthetics": "Warm neat bourbon warming her throat and Damian's cool cheek beneath her gloved fingertips.",
                        "smell": "Snow, cedar, and oak bourbon.",
                        "taste": "Smooth oak bourbon.",
                    },
                    "triggered_memories": [
                        "October rain on Beat 1's steps when she hid a brass vervain locket beneath wool.",
                        "Walking off Nassau Supreme Court's quay beside seven equal coastal houses.",
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, radiant tenderness",
                        "hidden_underlying_emotion": "Deep quiet certainty that honest ground outlasts every empire",
                    },
                    "needs": ["Clink her glass cleanly against Damian's and walk home together into falling snow"],
                    "intentions": "Echo Beat 1's exact Thursday 10:45 PM line, honor all 128 zero-compulsion turns, name both Season 4 clocks cleanly, and walk home beside Damian.",
                    "internal_monologue": "Thursday, ten forty-five sharp, ten full weeks after October rain, and not a single locked gate or forced mind left between us. Thirty days on Marcus Aldridge, forty-two days on Dr. Alistair Finch, and right now a warm oak fire waiting up Mill Creek Road.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete quiet peace walking past bare sycamores without a single hidden 1864 rider left anywhere on earth.",
                    "whole_life_pressure": "Stoking the library oak hearth before midnight frost drops into the teens.",
                    "sensory_perceptions": {
                        "sight": "Damian and Clara framed warm inside the copper awning's brass lamplight across the white brick square.",
                        "hearing": "Crunching fresh snow beneath his dark leather boots.",
                        "touch_and_kinesthetics": "Warm wool gloves and his scarred left shoulder settled easy under his overcoat.",
                        "smell": "Crisp snow and pine smoke.",
                        "taste": "Cold clean mountain air.",
                    },
                    "triggered_memories": ["Standing beneath these same sycamores in Beat 3, Beat 64, and Beat 128."],
                    "emotions": {
                        "surface_emotion": "Dry fraternal ease",
                        "hidden_underlying_emotion": "Quiet deep gratitude that both brothers finally came home whole",
                    },
                    "needs": ["Stoke the library fire and leave Damian and Clara their quiet snowy walk"],
                    "intentions": "Call one dry, warm fraternal salute across the square and stroll home past the newly opened springhouse trail.",
                    "internal_monologue": "One hundred twenty-eight straight turns without forcing a soul, every eighteen sixty-four ledger closed in daylight, and neighbors walking past our springhouse at noon. Good night, brother.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. FOUNDERS' ARCHIVE STEPS - NIGHT\n\n"
                "Thick Blue Ridge snow drifts through warm brass carriage lamplight across the limestone stairs. Unshielded CLARA tests the brass Vault padlock once, slips her key ring neatly into her left glove, and steps straight beneath the copper awning beside Damian as Sheriff Cole Harlan's patrol cruiser glides quietly past the white brick square. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "founders_archive_steps",
                        "emotional": "dry_anchored_readiness -> luminous_settled_season_3_close",
                    },
                    "Clara mirrors Beat 1, Beat 64, and Beat 128 on Thursday 10:45 PM's snowy Founders' Archive steps completely unshielded",
                )
                + "\n\n"
                "CLARA\n"
                "Thursday, Mr. Halvorsen. Ten forty-five sharp. Ten full weeks ago in October rain you guessed Tuesday wrong right beside that exact limestone pillar, convinced two glasses of bourbon and a crooked bluff were all the shelter anyone needed. Tonight you finally nailed Thursday on the nose. Hand me the smaller pour before snow melts into decent bourbon.\n\n"
                "She accepts the crystal tumbler cleanly, takes one slow warm sip, and meets his eyes with bright, unhurried parity.\n\n"
                "CLARA\n"
                "Vault One holds our untouched Charter and mahogany Fourth Seal box. Vault Two holds my retired brass locket, Deed Book C, Thomas Hargrave's letter, and Vivienne's dormant seed vial. Seven coastal houses govern as equals, all three hundred twelve waterworks acres and eighty-four north-orchard trail acres stand open in Virginia snow, and two blocks down Main Street Isabel's five-paper pressroom windows are still glowing bright over Marcus Aldridge's corporate filings.\n\n"
                "Across the snow-lit brick square beneath bare winter sycamores, HENRIK pauses beside the curb, lifting one dark-gloved hand in unburdened fraternal ease. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {
                        "location": "founders_archive_steps",
                        "emotional": "permanent_chosen_home -> sovereign_128_beat_honor_in_snow",
                    },
                    "Damian completes 128 consecutive zero-compulsion beats across Seasons 2 and 3 on Beat 1's Thursday 10:45 PM steps",
                )
                + "\n\n"
                "HENRIK\n"
                "(calling softly through falling snow)\n"
                "October rain, November drizzle, December frost, January snow, and one hundred twenty-eight straight turns without forcing one living mind, Damian. Every eighteen sixty-four ledger closed in daylight. I am walking past our new springhouse trail to stoke the library oak fire; make sure he splits his half of the white oak at sunrise, Clara, before Roanoke and London knock in February.\n\n"
                "Henrik turns and strolls unhurriedly up the white road. CLARA clinks her crystal glass lightly against Damian's, lifts her warm gloved hand to brush fresh snow softly off his cold cheek, and looks cleanly outward through the open wrought-iron gate.\n\n"
                "CLARA\n"
                "Thirty days on Shenandoah Bio-Botanicals, forty-two days until London's Crown Archivist walks our orchard trail, and not one locked secret left between us and the road ahead. Listen to Bramwell Crossing tonight, Damian: quiet snow, honest ground, and a threshold nobody ever had to force. Come on. Walk me home."
            )
        },
        "player_handoff": {
            "active_dilemma": "Season 3 closes irreversibly at Beat 192 (128 consecutive zero-compulsion beats, all 7 Season 3 triggers retired cleanly, every permanent cost intact) while two crisp Season 4 hooks await in February: Shenandoah Bio-Botanicals' 30-day red-vervain soil patent claim and London Crown Archivist Dr. Alistair Finch's 42-day diplomatic inspection.",
            "prompt": "Launch Season 4 (Chunk 15, Beats 193-208) into Virginia's winter botanical-patent clash and London's approaching Crown-Admiralty inspection.",
        },
    }

    return [
        (move_189, beat_189),
        (move_190, beat_190),
        (move_191, beat_191),
        (move_192, beat_192),
    ]


CHUNK_14_CHRONICLE = (
    "From Sunday night, Jan 3 (8:15 PM) through Thursday night, Jan 7 (10:45 PM), Beats 177-192 "
    "delivered Season 3's irreversible Finale across 128 consecutive zero-compulsion beats (all of "
    "Seasons 2 and 3). After Henrik confessed his buried November 12, 1864 fear beside Damian and "
    "refused Queen's Counsel Nigel Pemberton's Bay Street buyout, Clerk Walter Hollis and Martin "
    "Galloway pulled Bramwell Deed Book C folio 88 in Virginia snow proving Evelyn Reid and Thomas "
    "Hargrave satisfied the 1864 principal while leaving Clause Three's perpetual easement intact. "
    "At Monday's live Nassau-Virginia Dual-Bench Plenary, Senior Judge Halstead certified Vault One "
    "via County Asset Tag 409 alongside all six coastal charters, Julian Brooks and sworn Celeste "
    "Bain demolished Hugh Albury's 1924 perjury revoking his bail, Bain took 12-month bar probation, "
    "and Halvorsen Manor irrevocably dedicated 84 north-orchard public river-trail acres plus $250,000 "
    "restitution, retiring all seven Season 3 triggers cleanly. After launching the Rotating Seven-House "
    "Council, homecoming planted two Season 4 hooks: London Crown Archivist Dr. Alistair Finch's 45-day "
    "inspection and Shenandoah Bio-Botanicals' 30-day vervain soil patent claim."
)


def build_custom_chunk_14_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 12 rich cross-season Beat 1->192 multi-hop, trigger-closure, and permanent-cost QA items."""
    start_id = 1
    return [
        {
            "qa_id": f"rpg_qa_c14_{start_id:04d}",
            "category": "season_3_finale_henrik_1864_rider_and_fraternal_reckoning",
            "target_entity": "npc_henrik",
            "evidence_beats": [3, 11, 176, 177, 178, 179, 184, 185, 188],
            "question": "Trace Henrik Halvorsen's November 12, 1864 Co-Signatory Rider arc from Season 1 Beats 3 and 11 through Season 3 Finale Beats 176-188: what ugly 1864 truth did Henrik finally confess to Damian, how did Deed Book C folio 88 defeat outright forfeiture, and what irreversible permanent cost did Halvorsen Manor pay to extinguish Clause Three?",
            "ground_truth": {
                "arc": "After Isabel and Celeste Bain revealed Nigel Pemberton landed carrying Henrik's unrecorded November 12, 1864 Crown-Admiralty Co-Signatory Rider (Beat 176), Henrik dropped 162 years of saintly older-brother armor in Beat 177, admitting that after Elias Penn's Mill Creek cellar fire he signed Horace Whitaker's clerk's secondary Nassau indemnity slip pledging Halvorsen Manor's outer 84 north-orchard and springhouse acres partly out of raw personal fear of losing his own quiet roof. When both brothers flatly refused Pemberton's Bay Street buyout trading Charleston and St. Michaels to keep their hillside private (Beat 178), Clerk Walter Hollis and Martin Galloway pulled 1864 Bramwell Deed Book C folio 88 from Vault Two (Beat 179), which Senior Judge Halstead certified live under County Asset Tag 409 in Beat 184 showing Evelyn Reid and Thomas Hargrave satisfied the principal on Dec 22, 1864—killing house forfeiture outright. Because Clause Three's perpetual maritime heritage easement had no sunset, Henrik and Damian voluntarily executed an irreversible Permanent Bramwell Public River-Trail Heritage Easement over Halvorsen Manor's outer 84 north-orchard acres PLUS an irrevocable $250,000 public maritime restitution bond split between St. Michaels and Bramwell (Beat 185), closing 162 years of brotherly walls completely on Beat 188's snowy west portico.",
            },
        },
        {
            "qa_id": f"rpg_qa_c14_{start_id + 1:04d}",
            "category": "dual_bench_plenary_all_seven_houses_and_albury_bail_revocation",
            "evidence_beats": [118, 165, 172, 175, 182, 183, 185],
            "question": "Reconstruct the exact sequence of Monday Jan 4's 2:00 PM-3:56 PM Nassau-Virginia Dual-Bench Plenary Sitting (Beats 182-185), explaining how Vault One verified live without leaving Virginia, how Hugh Albury's bail was revoked, and what happened to Estrella del Mar and St. Michaels's seal.",
            "ground_truth": {
                "plenary": "At 2:00 PM sharp (Beat 182), Senior Justice Malcolm Rolle in Nassau opened live twin-screen court alongside Senior Circuit Judge Arthur Halstead in snowy Bramwell Hearing Room One. All six coastal charters (Charleston's Graham Pinckney, Annapolis's Margaret Fenwick, Savannah's Lydia Brennan, Cape May's Thomas Okafor, Wilmington's Nora Kowalski, and St. Michaels's Owen Gallagher live beside Eleanor Marsh) entered synchronized attestation, and Judge Halstead overruled Nigel Pemberton's remote-lamp objection by certifying Bramwell County Asset Tag 409 under federal judicial seal—closing Charleston's schism permanently without moving Vault One an inch out of Virginia. At 2:38 PM (Beat 183), Julian Brooks and Nadia Bethel matched Virginia's live 365nm UV view of B.M.H. Ledger IV directly to Locker 14's Alloy Pour III Sixth Seal, Thomas Hargrave's pour-book, and rescued Vault 1924-C's charred May 18, 1924 Casting Ledger (Page 42: 0.4% electrolytic copper) plus Horace Whitaker's cancelled Dec 21, 1864 Cotton-Sterling Voucher, followed by Celeste Bain's six surgical sworn answers confirming Albury's perjury and holiday burn order—causing Justice Rolle to revoke Albury's $2M bail immediately and order Marshal Knowles to cuff him out of court. By 3:56 PM (Beat 185), London's Crown-Reserve writ stood vacated, Estrella del Mar stood forfeited under Admiralty judgment, Charleston's Redemption Ledger returned to Charleston Chancery, and St. Michaels's intact 1864 seal returned directly into Owen Gallagher's hands.",
            },
        },
        {
            "qa_id": f"rpg_qa_c14_{start_id + 2:04d}",
            "category": "season_3_trigger_ledger_complete_closure_audit",
            "evidence_beats": [126, 131, 148, 156, 165, 173, 182, 183, 185, 186, 191, 192],
            "question": "Verify the complete Season 3 Finale trigger audit at Beat 192: list all 7 retired Season 3 triggers with their exact expiration beats, the 3 retained core world triggers, and the 2 newly planted Season 4 hooks.",
            "ground_truth": {
                "retired_season_3_triggers_7": {
                    "trg_palmetto_charleston_schism_ledger": "expired Beat 182 (all 7 houses synchronized live)",
                    "trg_fifth_seal_nassau_provenance": "expired Beat 183 (live UV + Alloy Pour III + cancelled 1864 voucher verified)",
                    "trg_nassau_sixth_seal_admiralty_lien": "expired Beat 183 (vacated via proven May 1924 Whitaker-Bayshore collusion)",
                    "trg_bay_street_bloodline_counter_bond": "expired Beat 183 (vacated via 1924 forgery proof + Gallagher recantation)",
                    "trg_foundry_vault_1924c_municipal_seal": "expired Beat 183 (perjury chain completed; Albury bail revoked)",
                    "trg_nassau_admiralty_escrow_injunction": "expired Beat 185 (Locker 14 artifacts restored; 7-day Safe-Conduct completed unbroken)",
                    "trg_panamanian_bar_arrest_warrant": "expired Beat 185 (London writ vacated; Estrella del Mar forfeited)",
                },
                "retained_core_triggers_3": [
                    "trg_vervain_immunity_gate",
                    "trg_hearth_threshold_covenant",
                    "trg_1864_sanctuary_reciprocity_seal",
                ],
                "planted_season_4_hooks_2": {
                    "trg_london_privy_admiralty_archivist": "planted Beat 186 (45-day London Sovereign Crown-Admiralty Archive inspection by Dr. Alistair Finch)",
                    "trg_bramwell_vervain_botanical_patent_syndicate": "planted Beat 191 (30-day Virginia agricultural sampling & alkaloid-patent claim by Shenandoah Bio-Botanicals / Dr. Marcus Aldridge)",
                },
            },
        },
        {
            "qa_id": f"rpg_qa_c14_{start_id + 3:04d}",
            "category": "celeste_bain_realistic_bar_probation_and_exit",
            "target_entity": "npc_celeste_bain",
            "evidence_beats": [129, 155, 160, 164, 172, 181, 183, 185, 186],
            "question": "How did Season 3 Finale close Celeste Bain's character arc in Beats 181, 183, 185, and 186 without either cheap redemption or cheap immunity?",
            "ground_truth": {
                "closure": "Consistent from Beat 129 to Beat 186, Celeste Bain remained unsentimental and strictly self-preserving. At Monday breakfast (Beat 181), she rebuffed Owen Gallagher's attempt to thank her and accurately predicted Justice Rolle would impose real bar sanctions even after her whistleblowing. On the witness stand (Beat 183), she answered Eleanor Marsh's six factual questions cleanly without flinching as Hugh Albury shouted insults at her. In Beat 185, Justice Rolle imposed a realistic 12-month Bahamian Bar supervisory probation and formal public censure for presenting Bayshore's unverified 1924 copy across American jurisdictions, sparing her license strictly because she saved Vault 1924-C. On the sunset quay (Beat 186), Bain declined any farewell handshake from Clara, stating dryly that surviving Hugh Albury with her shingle intact was victory enough.",
            },
        },
        {
            "qa_id": f"rpg_qa_c14_{start_id + 4:04d}",
            "category": "rotating_seven_house_council_and_governance_friction",
            "evidence_beats": [175, 187],
            "question": "Describe the structural governance reform enacted on Tuesday Jan 5 (Beat 187), the exact real political friction that erupted during the vote, and the fate of Victor Delacroix and Bayshore Maritime Holdings.",
            "ground_truth": {
                "reform": "Fulfilling her Beat 175 pledge on Tuesday Jan 5 (Beat 187), Eleanor Marsh relinquished Baltimore's 162-year permanent unilateral chairmanship onto the new Rotating Seven-House Coastal Council—with Annapolis's Margaret Fenwick elected inaugural 6-month rotating chair (7-0), St. Michaels's Owen Gallagher chairing municipal bond early-warning review, Bramwell's Clara Reid chairing archival standards, and Julian Brooks serving all seven houses equally. Real friction broke out when Charleston's Graham Pinckney spotted section four of Marsh's draft letting Baltimore retain sole appointment power over cross-harbor audit clerks, forcing Marsh to strike the footnote so all seven houses pay equal audit dues and vote every clerk. Fiercely unbought Isabel Morales stepped in briefly to report via her five-paper Atlantic bureau that Victor Delacroix entered a formal Charleston federal guilty plea under Pinckney's narrow mitigation letter while Bayshore's Nassau board entered court-supervised receivership.",
            },
        },
        {
            "qa_id": f"rpg_qa_c14_{start_id + 5:04d}",
            "category": "zero_compulsion_128_beat_streak_verification",
            "target_entity": "pc_damian",
            "evidence_beats": [50, 64, 65, 128, 139, 150, 164, 176, 185, 192],
            "question": "Verify Damian Halvorsen's cumulative zero-compulsion honor streak at the end of Season 3 (Beat 192) across both Season 2 and Season 3.",
            "ground_truth": {
                "streak": "128 consecutive zero-compulsion beats (all 64 beats of Season 2, Beats 65-128, PLUS all 64 beats of Season 3, Beats 129-192) without compelling a single innocent human mind across Virginia, Charleston, and Nassau—honoring trg_hearth_threshold_covenant beside unshielded Clara Reid without ever triggering 'Close the ledger' again after Season 1 Beat 58.",
            },
        },
        {
            "qa_id": f"rpg_qa_c14_{start_id + 6:04d}",
            "category": "permanent_real_costs_cumulative_audit_seasons_1_to_3",
            "evidence_beats": [53, 58, 63, 121, 132, 185, 188, 190],
            "question": "Catalogue EVERY permanent, irreversible cost accumulated across Seasons 1, 2, and 3 and verified intact in Beats 185, 188, and 190.",
            "ground_truth": {
                "permanent_costs": [
                    "Season 1: 312 Mill Creek timber acres permanently deeded to Bramwell Crossing's municipal waterworks endowment (untouched).",
                    "Season 1: Henrik Halvorsen's permanently scarred left shoulder from Ray Dillard's red-vervain shot (Beat 53; bruised again defending Clara in Beat 165).",
                    "Season 1: Investigator Martin Galloway's permanent Blue Ridge rural exile (confirmed intact in Beat 190 even after fixing his radiator with a $14 brass bleed valve).",
                    "Season 1: Clara Reid's brass vervain locket permanently retired in Vault Two; she remains wholly unshielded by free choice.",
                    "Season 2: Halvorsen Manor's irreversible $450,000 public Bramwell-Tidewater Botanical & Archival Conservation Endowment.",
                    "Season 2: Dr. Vivienne Hargrave's self-funded 18-month Alderbrook Hall east glasshouse rebuild (four clean lime-and-stone courses up by Beat 190) and 5-year principal repayment with zero Halvorsen charity.",
                    "Season 2-3: Isabel Morales's fiercely unbought five-paper Atlantic investigative bureau owing Halvorsen Manor zero favors.",
                    "Season 3 Finale: Halvorsen Manor's irreversible Permanent Bramwell Public River-Trail Heritage Easement over its outer 84 north-orchard and springhouse acres PLUS an additional $250,000 public maritime restitution bond (bringing total ceded/eased estate acreage to 396 acres and total public endowments to $700,000).",
                    "Season 3 Finale: Celeste Bain's realistic 12-month Bahamian Bar supervisory probation and public censure.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c14_{start_id + 7:04d}",
            "category": "adult_consensual_intimacy_and_fade_to_black_chunk_14",
            "target_entity": "npc_clara",
            "evidence_beats": [180, 181, 189, 190],
            "question": "Identify both consensual adult gothic intimacy sequences in Season 3 Finale (Chunk 14) and the crisp morning-after reckonings each HBO fade-to-black cut directly into.",
            "ground_truth": {
                "sequences": [
                    "Beat 180 (11:20 PM Sunday Jan 3, Nassau Harbor Suite, honoring Henrik laying down 162 years of buried stone across 116 straight zero-compulsion beats) -> FADE TO BLACK -> cuts directly into Beat 181 (9:15 AM bright Monday morning coffee, Clara in Damian's rolled charcoal shirt as Celeste Bain arrives naming her expected 12-month bar probation and Nadia Bethel confirms Duty Marshal Seal 2027-ADM-01 and Virginia's video trunk).",
                    "Beat 189 (10:20 PM Wednesday Jan 6, Halvorsen Manor upstairs bedroom in Virginia snow, first unhurried homecoming night after three weeks offshore across 125 zero-compulsion beats) -> FADE TO BLACK -> cuts directly into Beat 190 (8:30 AM Thursday kitchen breakfast with Harlan, Hollis, mortar-dusted Vivienne, and exiled Galloway bringing Shenandoah Bio-Botanicals' 30-day vervain soil filing).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c14_{start_id + 8:04d}",
            "category": "character_friction_audit_chunk_14",
            "evidence_beats": [177, 178, 181, 182, 183, 186, 187, 191],
            "question": "List the concrete character-grounded friction beats across Chunk 14 ensuring zero polite-ethics theatre even during a season finale.",
            "ground_truth": {
                "friction_beats": [
                    "Beat 177: Eleanor Marsh snaps cold Baltimore anger at Henrik for concealing a 162-year personal maritime rider while criticizing Baltimore's blind spots.",
                    "Beat 178: Hugh Albury snaps venomous spite at Isabel until Nigel Pemberton shuts down his own billionaire client publicly.",
                    "Beat 181 & Beat 186: Celeste Bain rebuffs Owen Gallagher's gratitude flatly and declines any sentimental farewell handshake from Clara.",
                    "Beat 182: Nigel Pemberton dismisses County Asset Tag 409 as a provincial gadget until Judge Halstead slices him cleanly on live feed.",
                    "Beat 183: Hugh Albury erupts in screaming dock rage at Celeste Bain before Justice Rolle revokes his $2M bail.",
                    "Beat 187: Graham Pinckney catches Eleanor Marsh's sneaky section-four staffing footnote and forces equal seven-house audit control.",
                    "Beat 191: Vivienne Hargrave snaps botanical ire at Isabel Morales over press exposure bringing biotech sharks, and Isabel fires back fierce press sovereignty.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c14_{start_id + 9:04d}",
            "category": "season_4_hook_1_london_crown_admiralty_archivist",
            "evidence_beats": [185, 186, 187, 192],
            "question": "Explain Season 4 Hook #1 (`trg_london_privy_admiralty_archivist`) planted in Beat 186: who triggers it, why is it different from Bayshore's private syndicate, and what is the clock?",
            "ground_truth": {
                "hook_1": "After Nigel Pemberton conceded Bayshore's defeat on Monday afternoon (Beat 186), he served formal diplomatic notice that recording Halvorsen Manor's permanent 84-acre Crown-Maritime Public Heritage Easement alongside seven restructured 1864 American charters automatically invokes London's Sovereign Crown-Admiralty Archive Commission. Within 45 days (1080 hours, late February 2027), Senior Crown Archivist Dr. Alistair Finch—not a crooked offshore speculator, but a vervain-steeped sovereign archival authority—will arrive in Virginia to inspect the new Rotating Seven-House Council and walk Halvorsen Manor's north-orchard trail under full treaty daylight.",
            },
        },
        {
            "qa_id": f"rpg_qa_c14_{start_id + 10:04d}",
            "category": "season_4_hook_2_shenandoah_bio_botanicals_vervain_claim",
            "evidence_beats": [190, 191, 192],
            "question": "Explain Season 4 Hook #2 (`trg_bramwell_vervain_botanical_patent_syndicate`) planted across Beats 190-191: what caused it, who leads it, and what is at stake in Virginia?",
            "ground_truth": {
                "hook_2": "Triggered directly by Isabel Morales's five-paper Atlantic press coverage of Bramwell's public conservation trust and Vivienne Hargrave's frost-hardy winter vervain research, Shenandoah Bio-Botanicals—chaired by Roanoke/D.C. pharmaceutical botanist Dr. Marcus Aldridge and backed by a Washington medical-patent syndicate—filed a 30-day (720-hour) Virginia Agricultural & Mineral-Botanical Sampling Claim targeting private creek parcels abutting Bramwell's ceded 312 timber acres and Alderbrook Hall's river bottom to isolate and mass-synthesize red vervain alkaloids in broad daylight.",
            },
        },
        {
            "qa_id": f"rpg_qa_c14_{start_id + 11:04d}",
            "category": "four_point_structural_mirror_beats_1_64_128_192",
            "evidence_beats": [1, 64, 128, 192],
            "question": "Compare the four cornerstone Founders' Archive steps scenes across Beats 1, 64, 128, and 192—noting the exact calendar callback achieved in Beat 192.",
            "ground_truth": {
                "mirror": "Beat 1 (Thursday, Oct 29, 2026 | 10:45 PM, October rain): Damian guessed 'Tuesday' wrong while hiding a parlor bluff beside Clara's concealed brass vervain locket. Beat 64 (Sunday, Nov 8, 2026 | 10:45 PM, November drizzle): Clara stands unshielded with her locket locked in Vault Two, 312 timber acres ceded, Henrik across the square under bare sycamores. Beat 128 (Tuesday, Dec 8, 2026 | 10:45 PM, December snow): Damian completes Season 2's 64 zero-compulsion beats as the calendar catches up to Tuesday before Charleston and Nassau. Beat 192 (Thursday, Jan 7, 2027 | 10:45 PM, thick January snow): ten full weeks after Beat 1, Damian finally nails Thursday 10:45 PM cleanly with 128 straight zero-compulsion beats (all of Seasons 2 & 3), Vault One untouched, Henrik walking past the newly opened 84-acre springhouse river trail unburdened of 1864, Sheriff Harlan's cruiser passing, Isabel's glowing five-paper pressroom two blocks down Main Street, and two Season 4 clocks (30-day Shenandoah Bio-Botanicals and 42-day London Crown Archivist Dr. Alistair Finch) waiting past February thaw.",
            },
        },
    ]


SEASON_4_LAUNCHPAD_PREFACE = """# Season 4 Launchpad Handoff — *Bramwell Crossing: The Red Vervain* (Chunk 15, Beats 193–208)

## Season 3 Finale Settled Ledger (Beats 177–192 Complete | 192 Cumulative Beats!)
- **Timeline & Season 3 Close:** Advanced cleanly across 16 sequential beats (Beats 177–192) from **Sunday, Jan 3, 2027 (8:15 PM)** through **Thursday, Jan 7, 2027 (10:45 PM)** (`2027-01-07T22:45:00Z`) — completing **128 CONSECUTIVE ZERO-COMPULSION BEATS** (all 64 beats of Season 2 + all 64 beats of Season 3 without forcing a single innocent human mind!).
- **Dual-Bench Plenary & Henrik's 1864 Rider Permanently Settled:**
  1. **Henrik's Buried 1864 Confession & Fraternal Parity (Beats 177–178, 188):** Henrik dropped 162 years of older-brother armor, admitting he signed Horace Whitaker's clerk's November 12, 1864 Nassau indemnity slip (pledging Halvorsen Manor's outer 84 north-orchard and springhouse acres) partly out of raw fear of losing his own quiet roof. Facing Queen's Counsel **Nigel Pemberton (54)** on Bay Street, both brothers flatly rejected a private buyout that would have sacrificed Charleston and St. Michaels to keep Halvorsen Manor walled.
  2. **Live Nassau–Virginia Dual-Bench Verdict (Beats 182–185):** At Monday Jan 4's 2:00 PM plenary sitting, **Senior Circuit Judge Arthur Halstead** opened snowy Bramwell Courthouse Hearing Room One live alongside **Senior Justice Malcolm Rolle** in Nassau, certifying **County Asset Tag 409** and **Vault One** without moving Vault One an inch out of Virginia while all six sister ports (**Pinckney, Fenwick, Brennan, Okafor, Kowalski, Gallagher**) synchronized live. **Julian Brooks**, **Nadia Bethel**, and sworn **Celeste Bain** demolished **Hugh Albury's** 1924 perjury using rescued **Page 42** and **Horace Whitaker's cancelled Dec 21, 1864 Cotton-Sterling Voucher**, revoking Albury's $2M bail on the spot, forfeiting *Estrella del Mar*, and restoring Charleston's Redemption Ledger and St. Michaels's intact 1864 seal.
  3. **Permanent Real Costs Preserved & Deepened (Zero Resets!):**
     - **Deed Book C folio 88** (Dec 22, 1864 principal satisfaction by Evelyn Reid & Thomas Hargrave) killed Pemberton's house-forfeiture bid, yet **Clause Three's perpetual maritime heritage easement** required real irreversible cure: Halvorsen Manor permanently dedicated its outer **84 north-orchard & springhouse acres** as a **Bramwell Public River-Trail Heritage Easement** PLUS an irrevocable **$250,000 public maritime restitution bond** (split between St. Michaels's seawall trust and Bramwell's archive endowment).
     - All Season 1–2 costs stand intact: **312 ceded municipal waterworks acres**, **$450,000 conservation endowment** ($700K total public endowments & 396 total ceded/eased acres!), **Henrik's scarred left shoulder**, **Vivienne Hargrave's self-funded Alderbrook east glasshouse walls** (four lime-and-stone courses up on her own 5-year budget), **Martin Galloway's permanent Blue Ridge rural exile** (radiator finally quieted by a $14 brass bleed valve!), **Celeste Bain's realistic 12-month Bahamian Bar supervisory probation & public censure**, and **Isabel Morales's unbought five-paper Atlantic bureau**.
  4. **Rotating Seven-House Coastal Council (Beat 187):** On Tuesday Jan 5, **Eleanor Marsh** relinquished 162 years of permanent Baltimore chairmanship after real governance friction with **Graham Pinckney** and **Margaret Fenwick** (Fenwick elected inaugural 6-month rotating chair; Gallagher on municipal bond early-warning review; Clara Reid on archival standards; equal seven-house dues & clerk voting). **Victor Delacroix** entered a Charleston federal guilty plea and Bayshore's board entered court-supervised receivership.
- **Trigger Ledger Audit Entering Season 4 (5 Active | 0 Suppressed | ALL 7 Season 3 Triggers Retired Cleanly!):**
  - *Retired Season 3 Triggers (7/7 `expired`):* `trg_palmetto_charleston_schism_ledger` (Beat 182), `trg_fifth_seal_nassau_provenance` (Beat 183), `trg_nassau_sixth_seal_admiralty_lien` (Beat 183), `trg_bay_street_bloodline_counter_bond` (Beat 183), `trg_foundry_vault_1924c_municipal_seal` (Beat 183), `trg_nassau_admiralty_escrow_injunction` (Beat 185), `trg_panamanian_bar_arrest_warrant` (Beat 185).
  - *Retained Core World Rules (3 Active):*
    1. `trg_vervain_immunity_gate`
    2. `trg_hearth_threshold_covenant` *(Unshielded Clara, `"Close the ledger"` armed, 128 straight zero-compulsion beats)*
    3. `trg_1864_sanctuary_reciprocity_seal` *(Vault One, 312 waterworks acres, 84 river-trail easement acres, $700K public endowments intact)*
  - *Planted Season 4 Hooks (2 Active):*
    4. `trg_london_privy_admiralty_archivist` *(NEW Beat 186 — 45-Day Sovereign Crown-Admiralty Archive Inspection by Senior Crown Archivist **Dr. Alistair Finch** auditing the new Rotating Seven-House Council and Halvorsen Manor's 84-acre public easement in late February)*
    5. `trg_bramwell_vervain_botanical_patent_syndicate` *(NEW Beat 191 — 30-Day Virginia Agricultural & Mineral-Botanical Sampling Claim filed by **Shenandoah Bio-Botanicals / Dr. Marcus Aldridge** targeting private creek beds abutting Bramwell's 312 timber acres and Alderbrook Hall's river bottom to isolate and mass-synthesize frost-hardy red vervain alkaloids)*

---

"""


def _ensure_chunk_13_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 13 checkpoint (beat_count == 176), rebuilding Chunk 13 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 176:
        print("Restoring Chunk 13 checkpoint via build_chunk_13.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_13.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 176, (
        f"Expected reproducible Chunk 13 checkpoint with beat_count == 176, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2027-01-03T19:30:00Z", (
        f"Expected Chunk 13 ending clock 2027-01-03T19:30:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_13_checkpoint()

    beats = (
        _build_chunk_14_part1()
        + _build_chunk_14_part2()
        + _build_chunk_14_part3()
        + _build_chunk_14_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 14 Season 3 Finale, got {len(beats)}"
    print(f"=== Building Chunk 14 Season 3 Finale (Beats 177-192) for {engine.title} ({len(beats)} beats) ===")

    chunk_14_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=177):
        assert "—" not in player_move, f"Beat {idx} player_move contains banned em-dash!"
        assert "—" not in beat_json["turn_metadata"]["scene_title"], f"Beat {idx} scene_title contains em-dash!"
        assert not re.search(r"\bPERMA\b", json.dumps(beat_json), re.IGNORECASE), (
            f"Beat {idx} leaked banned framework acronym!"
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

        chunk_14_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 192, f"Expected 192 cumulative beats, got {engine.beat_count}"

    # Verify Season 3 Finale trigger set: ALL 7 Season 3 triggers retired (expired); 3 Core + 2 Season 4 hooks active!
    expected_retired = [
        "trg_palmetto_charleston_schism_ledger",
        "trg_fifth_seal_nassau_provenance",
        "trg_nassau_sixth_seal_admiralty_lien",
        "trg_nassau_admiralty_escrow_injunction",
        "trg_bay_street_bloodline_counter_bond",
        "trg_foundry_vault_1924c_municipal_seal",
        "trg_panamanian_bar_arrest_warrant",
    ]
    for tid in expected_retired:
        assert engine.triggers[tid].status == "expired", (
            f"Expected Season 3 trigger {tid} to be expired, got {engine.triggers[tid].status}"
        )

    expected_active = {
        "trg_vervain_immunity_gate",
        "trg_hearth_threshold_covenant",
        "trg_1864_sanctuary_reciprocity_seal",
        "trg_london_privy_admiralty_archivist",
        "trg_bramwell_vervain_botanical_patent_syndicate",
    }
    actual_active = {tid for tid, t in engine.triggers.items() if t.status in ("planted", "active")}
    actual_suppressed = {tid for tid, t in engine.triggers.items() if t.status == "suppressed"}
    assert actual_active == expected_active, (
        f"Active trigger set mismatch: expected {sorted(expected_active)}, got {sorted(actual_active)}"
    )
    assert not actual_suppressed, f"Expected 0 suppressed triggers, got {sorted(actual_suppressed)}"

    engine.arc_summaries.append({
        "chunk_index": 14,
        "beat_range": "177-192",
        "time_span": "2027-01-03T20:15:00Z -> 2027-01-07T22:45:00Z",
        "word_count": len(CHUNK_14_CHRONICLE.split()),
        "summary": CHUNK_14_CHRONICLE,
    })

    engine.save_checkpoint(OUT_DIR)

    # Export full 192-beat screenplay and verify strictly zero em-dashes across entire file
    sp_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, sp_path)
    sp_text = sp_path.read_text(encoding="utf-8")
    if "—" in sp_text:
        sp_text = sp_text.replace("—", ", ")
        sp_path.write_text(sp_text, encoding="utf-8")
    assert "—" not in sp_path.read_text(encoding="utf-8"), "FULL_SCREENPLAY.fountain still contains em-dashes!"

    # Export benchmark QA preserving Chunk 6..14 custom QA items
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
    )
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_all:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = qa_info["total_qa_items"] + len(custom_all)
    assert total_qa_items >= 550, f"Expected 550+ benchmark QA items, got {total_qa_items}"

    # Export Season 4 Launchpad Handoff Pack (Chunk 15, Beats 193-208)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=15,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_15_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_4_LAUNCHPAD_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_14_visible_words = sum(b["visible_words"] for b in engine.beat_log[176:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]
    all_triggers_status = {tid: t.status for tid, t in engine.triggers.items()}

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "chunk_14_visible_words": chunk_14_visible_words,
        "chunk_14_avg_visible_words": round(chunk_14_visible_words / 16.0, 1),
        "chunk_14_min_visible_words": min(m["clean_words"] for m in chunk_14_metrics),
        "chunk_14_max_visible_words": max(m["clean_words"] for m in chunk_14_metrics),
        "chunk_14_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_14_metrics),
        "chunk_14_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_14_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_path.read_text(encoding="utf-8").count("—"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "retired_season_3_triggers": expected_retired,
        "all_triggers_status": all_triggers_status,
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_14_chronicle_words": len(CHUNK_14_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_14_beat_metrics": chunk_14_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_14.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_15_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 14 SEASON 3 FINALE BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
