"""Build Chunk 9 -- Season 2 Act III: The Seaboard Quorum & The Blue Ridge Convoy (Beats 97-112)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 8 Season 2 Act II checkpoint
(`beat_count == 96` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 8 if needed), advances 16 sequential beats
(Beats 97-112) from Tuesday, Dec 1, 2026 (11:15 PM) through Sunday, Dec 6, 2026 (11:10 PM),
validates every beat with zero errors, zero warnings, 350-500 visible screenplay words,
and >=0.80 dialogue ratio, folds world/mind/narrative state deterministically, appends
a ~145-word Chunk 9 chronicle summary to `engine.arc_summaries`, and exports:
  - world_state.json (112 cumulative beats)
  - beats.jsonl (112 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 112 beats, zero em-dashes)
  - benchmark_qa.jsonl (cumulative auto + Chunk 6/7/8/9 distant-callback & trigger-collision QA items)
  - chunk_10_handoff.md (Season 2 Finale handoff brief for Beats 113-128 on Dec 7)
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


def _build_chunk_9_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 97-100 (Forty-Five Minutes to Midnight, Dashcam & Microfiche, Cold Ink, Handwriting Lab)."""

    # =========================================================================
    # BEAT 97: Forty-Five Minutes to Midnight (Tuesday, Dec 1, 2026 | 11:15 PM)
    # =========================================================================
    move_97 = (
        "Thirty-five minutes later at eleven-fifteen Tuesday night inside Halvorsen Manor's "
        "firelit library with forty-five minutes left before Eleanor Marsh's Baltimore "
        "credentials lock at midnight, I pour dark coffee calmly beside Henrik while Clara "
        "flattens Isabel's crisp eighteen sixty-five Richmond Treasury microfiche printouts "
        "right beside Dean Carver's sworn federal arson affidavit. Keeping Marsh live on "
        "speakerphone as rain drives across the tall panes, I ask her evenly which of the "
        "six arriving Eastern Seaboard custodians will walk into Bramwell Crossing ready "
        "to cut a deal with Grant Whitaker at the Blue Ridge Inn on Friday night."
    )
    beat_97 = {
        "turn_metadata": {
            "beat_id": 97,
            "scene_title": "Forty-Five Minutes to Midnight",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-12-01T23:15:00Z",
            "in_world_day_label": "Tuesday, Dec 1, 2026 | 11:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "35 minutes",
            "calendar_check": "Advances monotonically +35m from Tuesday 2026-12-01T22:40:00Z (Beat 96) to 2026-12-01T23:15:00Z; grounded inside Halvorsen Manor's library.",
            "why_cut_here": "Pays off Beat 96's triple cliffhanger immediately by naming the divided Seaboard Quorum factions (Charleston's Victor Delacroix and Annapolis's Margaret Fenwick vs. Cape May and Savannah), locking Horace Whitaker's 1864 brokerage ledger to Clara's Season 1 Beat 44 fidei commissum precedent, and testing Vivienne's fierce honesty over Edmund's 2019 debt.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Damian want Eleanor Marsh's unvarnished intelligence on the six arriving Seaboard custodians before her Baltimore login freezes at midnight; Vivienne wants full candor on Edmund's 2019 debt before any outsider uses it to blindside them.",
                    "what_if_they_fail": "If they misread Charleston and Annapolis on Friday, four coastal custodians sever Bramwell Crossing to protect their own trusts from federal receivers.",
                    "why_now": "11:15 PM Tuesday: 45 minutes until Marsh's Baltimore board suspension locks her Registry terminal, and Wednesday morning's emergency court docket sits ten hours away.",
                },
                "value_charge_flip": "quorum_summons: lifeline -> double_edged_tribunal",
                "active_opposition_and_clock": "45 minutes to Marsh's midnight Baltimore lockout; 5-day Alderbrook foreclosure clock; 6 calendar days to Dec 7 midnight sunset.",
                "someone_behaves_badly": "Vivienne cuts across Henrik's polite suggestion to keep Edmund's 2019 defaulted mortgage strictly within Virginia court pleadings, snapping that hiding ugly paper from six coastal custodians is the exact cowardice that got her glasshouse burned.",
            },
            "core_problem": "Eleanor Marsh bought Bramwell Crossing a six-custodian continental tribunal right before midnight, yet half the arriving custodians see Bramwell not as an ally but as a leaking ship they can cut loose to save themselves.",
            "pressure_and_dilemma": "Disclosing Edmund Hargrave's defaulted 2019 collateral note openly to hostile custodians hands Charleston ammunition; hiding it lets Grant Whitaker detonate it over sherry at the Blue Ridge Inn on Friday.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara remains unshielded by free choice; Marsh confirms all six arriving Seaboard custodians carry hereditary vervain shields.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised; total documentary transparency reinforced by Vivienne's blunt refusal to hide 2019 facts.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Season 1 Beat 44 fidei commissum commercial self-dealing clause is formally mobilized against Horace Whitaker's concealed 1864 brokerage note.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Dean Carver's sworn M-19 arson affidavit rests beside Vivienne's thriving winter vervain cutting on Damian's mantel.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Marsh's Article Nine summons locks into irrevocable continental docket forty-five minutes before her Baltimore administrative suspension begins.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "The mahogany Fourth Seal box remains locked in Richmond U.S. Marshal escrow pending Monday Dec 7.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Reid and Hargrave unity stands uncoerced with 5 days and 45 minutes left to Dec 7 midnight.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "Dominion's preliminary federal stay holds trg_alderbrook_winter_bloom_leverage suppressed while Clara prepares tomorrow's 9:40 AM conflict filing.",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Her Article Nine Emergency Seaboard Charter Quorum summons cannot be rescinded by Baltimore's Board once logged before midnight",
                        "Charleston custodian Victor Delacroix and Annapolis custodian Margaret Fenwick are pragmatic coastal hawks who will seriously consider trading Bramwell Crossing to Grant Whitaker to keep federal receivers off their harbors",
                    ],
                    "falsely_believes": [
                        "Horace Whitaker's 1864 brokerage conflict stops strictly at Thomas Hargrave's James River foundry"
                    ],
                    "hides": [
                        "Quiet fatigue packing her Baltimore case files into her trunk before midnight locks her keycard"
                    ],
                    "must_not_know": [
                        "That Horace Whitaker's 1864 syndicate also held concealed side-notes against Charleston and Annapolis wharves"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Horace Whitaker held a concealed 1864 commercial brokerage lien against her grandfather Thomas Hargrave's foundry",
                        "Victor Delacroix and Margaret Fenwick are arriving Friday with knives sharpened for any weakness in Bramwell's ledger",
                    ],
                    "falsely_believes": [
                        "Edmund Hargrave's 2019 $4.2M Dominion default leaves her zero lawful defense against Sunday's foreclosure unless Fletcher lifts preemption tomorrow"
                    ],
                    "hides": [
                        "Fierce quiet pride refusing to let anyone in this room shield her from ugly facts again"
                    ],
                    "must_not_know": [
                        "That Damian and Henrik will later risk $1.8M of Halvorsen capital to post a clean-hands chancery bond for Alderbrook"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Her 1865 Richmond Treasury microfiche printouts match Horace Whitaker's signature cleanly to Dominion Clearinghouse's 1864 founding charter",
                        "Tomorrow morning Martin Galloway enters Dean Carver's sworn arson affidavit and the microfiche before Magistrate Fletcher",
                    ],
                    "falsely_believes": [
                        "Hannah Greer will stick to civil arguments tomorrow rather than serving a federal press subpoena directly on the Chronicle"
                    ],
                    "hides": [
                        "Sharp reporter's instinct noticing two faint maritime ledger column numbers on Horace's microfiche that do not belong to Goochland County"
                    ],
                    "must_not_know": [
                        "Supernatural history behind the six arriving coastal custodians"
                    ],
                },
            },
            "cause_and_effect": "Beat 96 (Isabel delivered Carver's affidavit and Horace Whitaker's 1864 microfiche while Marsh triggered Article Nine) -> Because Marsh briefs Bramwell on Charleston's Victor Delacroix and Annapolis's Margaret Fenwick before midnight locks her Baltimore access -> The table pivots immediately to Wednesday morning's emergency filing before Magistrate Fletcher.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Promise that the arriving Seaboard custodians will rally heroically behind Bramwell.",
                    "original_chosen_reaction": "Name Victor Delacroix and Margaret Fenwick bluntly as vervain-shielded coastal realists who would sacrifice Bramwell Crossing by Friday dessert if Grant Whitaker hands them a clean federal harbor carve-out.",
                    "new_light_reframe": "Makes Friday's Quorum feel like an authentic Succession-grade boardroom war rather than a friendly cavalry rescue.",
                    "voice_fingerprint_check": "Clipped, unsentimental Baltimore appellate authority.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Agree gratefully to let Henrik keep her father's 2019 mortgage quiet.",
                    "original_chosen_reaction": "Cut Henrik off mid-sentence and insist on putting Edmund's defaulted 2019 paper straight into the light herself before Whitaker turns it into parlor gossip.",
                    "new_light_reframe": "Keeps Vivienne's fierce Cambridge pride razor-sharp and autonomous.",
                    "voice_fingerprint_check": "Crisp, unsentimental Tidewater steel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Calm strategic focus sharpened by hearing six coastal trusts converging on his quiet mountain town.",
                    "whole_life_pressure": "Forty-five minutes to midnight and five days before Alderbrook's foreclosure clock strikes zero.",
                    "sensory_perceptions": {
                        "sight": "Clara's steady hand smoothing the crisp 1865 Treasury microfiche beneath brass lamplight while Vivienne's crimson vervain glows against limestone.",
                        "hearing": "Rain tapping library panes and Eleanor Marsh's cool voice crackling crisp over speakerphone.",
                        "touch_and_kinesthetics": "Warm stoneware coffee pot balanced easily in his right hand.",
                        "smell": "Dark coffee, wet wool, cedar logs, and faint crushed red vervain.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": [
                        "Sitting beside Magistrate Fletcher's rail in Season 1 Beat 44 watching Evelyn Reid's fidei commissum clause strip Catherine Caldwell's standing."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, unhurried composure",
                        "hidden_underlying_emotion": "Quiet respect watching Vivienne refuse Henrik's protective shield without flinching",
                    },
                    "needs": ["Map out the exact hostile votes inside Friday's Seaboard Quorum and sharpen tomorrow's 9:40 AM courtroom strike"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical archivist instinct cross-referencing 1864 Virginia chancery citations without losing sight of human motives.",
                    "whole_life_pressure": "Needs Clerk Walter Hollis to stamp certified Vault One docket copies by 8:30 AM before Fletcher opens Hearing Room One.",
                    "sensory_perceptions": {
                        "sight": "Horace Whitaker's slanted 1864 penmanship beside Dean Carver's fresh federal notary stamp.",
                        "hearing": "Marsh's crisp Baltimore cadence ticking through six coastal towns.",
                        "touch_and_kinesthetics": "Cool smooth photostat paper under her index finger.",
                        "smell": "Rain-damp newsprint, oak smoke, and coffee.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": [
                        "Reading Evelyn Reid's fidei commissum margin line under kitchen light in Beat 39."
                    ],
                    "emotions": {
                        "surface_emotion": "Clear, analytical poise",
                        "hidden_underlying_emotion": "Fierce steady resolve matching Vivienne's candor",
                    },
                    "needs": ["Verify which coastal custodians are genuinely persuadable by documentary proof on Friday"],
                    "intentions": "Pair Horace Whitaker's 1864 brokerage lien directly with Season 1's fidei commissum precedent for tomorrow morning's motion.",
                    "internal_monologue": "Charleston and Annapolis will walk in looking for an excuse to cut Bramwell loose. Good. That means tomorrow's court filing cannot just defend our doorstep; it has to prove Grant Whitaker is coming for their harbors too.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Stubborn refusal to ever again let another man conceal a family ledger 'for her own good.'",
                    "whole_life_pressure": "Five calendar days left before Dominion's foreclosure notice hits Alderbrook's gates.",
                    "sensory_perceptions": {
                        "sight": "Horace Whitaker's 1864 claim stamped directly above her grandfather Thomas Hargrave's foundry name.",
                        "hearing": "Henrik starting a careful sentence about keeping the 2019 mortgage private.",
                        "touch_and_kinesthetics": "Warm china mug gripped steady against her palm.",
                        "smell": "Woodsmoke and fresh winter vervain.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": [
                        "Opening Carver's pouch last night and seeing her late father Edmund's slanted 2019 signature."
                    ],
                    "emotions": {
                        "surface_emotion": "Sharp, unyielding candor",
                        "hidden_underlying_emotion": "Cold anger directed squarely at two generations of Whitakers",
                    },
                    "needs": ["Own Edmund's 2019 mistake openly before Delacroix or Greer can weaponize it"],
                    "intentions": "Stop Henrik from burying the 2019 note and lock in tomorrow's 9:40 AM conflict filing.",
                    "internal_monologue": "No more sealed pockets and no more polite omissions. If Charleston's Victor Delacroix wants to judge Alderbrook's mortgage, he can hear it from my mouth first, right beside Horace Whitaker's eighteen sixty-four lien.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old nineteenth-century instinct to shield a guest from public embarrassment clashing with his newer habit of straight truth.",
                    "whole_life_pressure": "December rain makes the healed silver-vervain ridge across his left shoulder throb dull and steady.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's steady dark eyes stopping him cold across the oak table.",
                        "hearing": "Marsh mentioning Charleston and Annapolis by name.",
                        "touch_and_kinesthetics": "Stiff wool sweater pressing lightly against his scarred clavicle.",
                        "smell": "Coffee, damp parchment, and cedar smoke.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Remembering Victor Delacroix's great-grandfather negotiating maritime neutrality in Charleston during winter 1864."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, conceding gravity",
                        "hidden_underlying_emotion": "Sober unease knowing Charleston's custodians never forgive chaos",
                    },
                    "needs": ["Accept Vivienne's correction cleanly and warn the table how Charleston thinks"],
                    "intentions": "Acknowledge Vivienne's point without pride and confirm Delacroix's ruthless pragmatism.",
                    "internal_monologue": "She is right to check me. Hiding Edmund's debt only hands Grant Whitaker a club on Friday. And I know Charleston's school of stewardship well enough to know Victor Delacroix never buys sentiment; he only buys hard math.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Investigative hunger catching two strange margin numbers at the bottom of Horace Whitaker's 1865 Treasury ledger.",
                    "whole_life_pressure": "Three hours of sleep in forty-eight hours and her Chronicle printer demanding Wednesday copy by noon.",
                    "sensory_perceptions": {
                        "sight": "Tiny faded ledger column references 'CHS-14' and 'ANN-09' tucked along the smudged bottom edge of the microfiche copy.",
                        "hearing": "Marsh reciting six coastal ports over Clara's phone.",
                        "touch_and_kinesthetics": "Cold damp coat sleeves still hanging over the back of her wooden chair.",
                        "smell": "Wet wool, laser-printer toner, and dark coffee.",
                        "taste": "Stale diner mint.",
                    },
                    "triggered_memories": [
                        "Scanning Richmond municipal bonds at three in the morning before Beat 44."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, caffeinated alertness",
                        "hidden_underlying_emotion": "Growing thrill sensing a much bigger 1864 ledger trail right under her thumb",
                    },
                    "needs": ["Pull Julian Brooks into her newsroom tomorrow afternoon to verify the strange coastal index codes on Horace's microfiche"],
                    "intentions": "Flag the suspicious margin codes cleanly without overclaiming before verification.",
                    "internal_monologue": "Wait a second. Why does Horace Whitaker's eighteen sixty-four Richmond clearing sheet carry two footnote codes ending in CHS and ANN right beside Thomas Hargrave's foundry? Do not print a word until Brooks verifies them tomorrow.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined institutional composure working calmly against a forty-five-minute administrative lock.",
                    "whole_life_pressure": "Packing twenty years of Baltimore Registry binder copies into her car trunk before midnight revokes her office badge.",
                    "sensory_perceptions": {
                        "sight": "Fluorescent Baltimore Registry corridor emptying behind glass.",
                        "hearing": "Damian's even question coming clear over her encrypted headset.",
                        "touch_and_kinesthetics": "Heavy linen docket box braced against her hip.",
                        "smell": "Old bindings and cold corridor bleach.",
                        "taste": "Cold tea.",
                    },
                    "triggered_memories": ["Swearing her Chesapeake Registry oath twenty-two years ago."],
                    "emotions": {
                        "surface_emotion": "Razor-clear tactical precision",
                        "hidden_underlying_emotion": "Quiet defiance refusing to hand Grant Whitaker seven states without a fight",
                    },
                    "needs": ["Deliver an unvarnished dossier on Charleston, Annapolis, Cape May, and Savannah before midnight hits"],
                    "intentions": "Brief Bramwell frankly on the hostile custodians and drive south at dawn.",
                    "internal_monologue": "Forty-five minutes left on my Baltimore login, and Article Nine is already stamped beyond the Board's reach. Now make sure Damian and Clara walk into Friday knowing Victor Delacroix brings a scalpel, not a bouquet.",
                    "offscreen_activity": "Logs the irrevocable Article Nine Seaboard Quorum docket stamp onto the interstate archive server, loads her non-restricted historical index copies into her sedan, and prepares to drive south to Bramwell Crossing.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Rain drums across tall dark glass. CLARA flattens the crisp eighteen sixty-five Richmond Treasury microfiche beside Dean Carver's sworn arson affidavit as Damian pours black coffee near HENRIK, VIVIENNE HARGRAVE, and ISABEL. Clara's phone sits open on speaker.\n\n"
                "ELEANOR MARSH (V.O.)\n"
                "Forty-five minutes before Baltimore locks my office keycard, Damian, so take the unvarnished ledger on Friday's six custodians. All six arrive vervain-steeped by hereditary rule. Cape May's Thomas Okafor and Savannah's Lydia Brennan are hardheaded archivists; show them clean receipts and they listen. Your real storm wears a tailored coat from Charleston: Victor Delacroix, maritime trust counsel, joined closely by former Maryland senator Margaret Fenwick out of Annapolis. If Grant Whitaker offers them a signed federal safe-harbor carve-out over sherry at the Blue Ridge Inn, Delacroix will move to sever Bramwell Crossing before Saturday breakfast. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_eleanor_marsh",
                    50,
                    {
                        "role": "suspended_chief_registrar_quorum_convener",
                        "knowledge_gained": "article_nine_quorum_irrevocably_logged_before_midnight",
                    },
                    "Eleanor Marsh confirms Article Nine's Quorum summons is irrevocable and warns Bramwell about Charleston's Victor Delacroix and Annapolis's Margaret Fenwick",
                )
                + "\n\n"
                "HENRIK shifts slightly, his left hand resting against the oak edge beside his stiff scarred shoulder.\n\n"
                "HENRIK\n"
                "I knew Victor's great-grandfather in Charleston during winter sixty-four. That family does not trade in sentiment, only harbor survival. Dr. Hargrave, perhaps until Fletcher hears our conflict motion tomorrow morning, we keep your father's twenty-nineteen mortgage inside Virginia pleadings rather than handing Delacroix fresh powder.\n\n"
                "VIVIENNE HARGRAVE sets her china mug down sharp enough to ring against the saucer. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_vivienne_hargrave",
                    25,
                    {
                        "emotional": "steeled_unillusioned_resolve -> fierce_transparent_defiance",
                    },
                    "Vivienne refuses to conceal Edmund Hargrave's 2019 mortgage debt from the arriving Seaboard custodians",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Stop right there, Henrik. My father hid two ledger pages for five years to spare my feelings, and it burned half of Alderbrook Hall to ash. Nobody in this house buries ugly paper on my behalf again. Delacroix can hear about the four-point-two-million default straight from my mouth, right after he reads how Grant's grandfather Horace Whitaker ran a concealed eighteen sixty-four brokerage lien against Thomas Hargrave.\n\n"
                "CLARA taps Horace Whitaker's crisp signature on the microfiche, glancing straight across at Isabel.\n\n"
                "CLARA\n"
                "Agreed. At nine-forty tomorrow morning Martin Galloway enters Carver's arson affidavit, Acting Sheriff Harlan's Channel One bridge dashcam, and Horace Whitaker's brokerage lien under my exact Season One fidei commissum conflict precedent. If Dominion Clearinghouse held an undisclosed eighteen sixty-four commercial claim against a signatory house, their entire federal preemption standing is poisoned.\n\n"
                "ISABEL squints closely at two faded footnote stamps along the smudged bottom border of her microfiche sheet.\n\n"
                "ISABEL\n"
                "Hold on. Before I print anything wild, look at those two tiny margin codes under Horace Whitaker's signature: C-H-S fourteen and A-N-N zero-nine. That is not Goochland County shorthand, Clara. Tomorrow afternoon I am dragging Julian Brooks into my newsroom with a real magnifier, because if Grant's grandfather had his fingers in Charleston and Annapolis too, Friday night at the Blue Ridge Inn just got very interesting."
            )
        },
        "player_handoff": {
            "active_dilemma": "Marsh's Baltimore credentials lock at midnight, Charleston's Victor Delacroix and Annapolis's Margaret Fenwick arrive Friday poised to sever Bramwell Crossing for federal safe harbor, and Isabel just spotted mysterious `CHS-14` and `ANN-09` codes beneath Horace Whitaker's 1864 signature.",
            "prompt": "Fast-forward ten hours and twenty-five minutes to 9:40 AM Wednesday inside Bramwell Courthouse Hearing Room One as Martin Galloway and Acting Sheriff Harlan present Dean Carver's arson affidavit, Harlan's Channel One dashcam, and Horace Whitaker's 1864 brokerage ledger before Magistrate Fletcher against Hannah Greer.",
        },
    }

    # =========================================================================
    # BEAT 98: The Dashcam and the Microfiche (Wednesday, Dec 2, 2026 | 9:40 AM)
    # =========================================================================
    move_98 = (
        "Ten hours and twenty-five minutes later at nine-forty Wednesday morning inside "
        "Bramwell Courthouse Hearing Room One, I sit completely still beside Henrik in the "
        "front oak gallery row with both hands resting plainly on my knees and zero compulsion "
        "anywhere in the room. Watching Martin Galloway and Acting Sheriff Cole Harlan enter "
        "Dean Carver's sworn arson affidavit, Harlan's Channel One bridge dashcam, and Horace "
        "Whitaker's eighteen sixty-four brokerage ledger before Magistrate Fletcher, I keep "
        "my eyes steady on Chief Counsel Hannah Greer as she rises smoothly with a thick "
        "federal suppression folder aimed straight at Isabel's press bench."
    )
    beat_98 = {
        "turn_metadata": {
            "beat_id": 98,
            "scene_title": "The Dashcam and the Microfiche",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2026-12-02T09:40:00Z",
            "in_world_day_label": "Wednesday, Dec 2, 2026 | 9:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 25 minutes",
            "calendar_check": "Advances monotonically +10h 25m from Tuesday 2026-12-01T23:15:00Z to Wednesday 2026-12-02T09:40:00Z; grounded inside Bramwell Courthouse Hearing Room One.",
            "why_cut_here": "Collides `trg_dominion_federal_preemption_stay` live against `trg_1864_sanctuary_reciprocity_seal` (Season 1 Beat 44 fidei commissum precedent) and `trg_hearth_threshold_covenant` (Harlan's spotless zero-compulsion Channel One bridge dashcam), delivers a concrete Season 1 Beat 38 callback as Isabel invokes Virginia Shield Law against Greer's federal press subpoena, and enforces a realistic costly midpoint hold (Fletcher keeps Fourth Seal escrow intact and Alderbrook's foreclosure clock ticking).",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Galloway and Clara want Magistrate Fletcher to vacate Dominion's preliminary federal receivership immediately using Carver's arson affidavit and Horace Whitaker's 1864 conflict ledger; Hannah Greer wants to freeze the handwriting certification for 48 hours and subpoena Isabel's microfiche sources.",
                    "what_if_they_fail": "If federal escrow stays locked and the handwriting lab stalls, Alderbrook Hall's 5-day foreclosure hits zero on Sunday before criminal indictments clear.",
                    "why_now": "9:40 AM Wednesday: four days remain on Alderbrook Hall's foreclosure notice and two days until Friday's Blue Ridge Convoy and Seaboard Quorum.",
                },
                "value_charge_flip": "courtroom_momentum: counterstrike -> stalled_by_federal_venue_rules",
                "active_opposition_and_clock": "Richmond federal venue transfer delaying 'G.W.' handwriting certification + Sunday Dec 6 Alderbrook foreclosure deadline.",
                "someone_behaves_badly": "Hannah Greer casually hands a stamped federal civil subpoena across the press rail to Isabel mid-hearing, smirking that Richmond federal judges care far less about small-town Virginia Shield Law than county magistrates do.",
            },
            "core_problem": "Bramwell Crossing has devastating moral and factual proof—zero-compulsion bridge dashcam, Carver's arson affidavit, and Horace Whitaker's 1864 conflict ledger—yet federal appellate procedure moves slower than a five-day foreclosure clock.",
            "pressure_and_dilemma": "Pushing too fast without Richmond's handwriting certification risks procedural reversal; waiting until Monday lets Hannah Greer foreclose on Alderbrook Hall Sunday afternoon.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara sits unshielded at counsel table while Vivienne stands permanently vervain-steeped beside her.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "COLLISION: Acting Sheriff Harlan's Channel One dashcam from Beat 92 defeats Greer's coercion smear cleanly, proving Damian kept eyes dropped and zero compulsion occurred.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "COLLISION: Clara formally invokes Season 1 Beat 44's fidei commissum commercial self-dealing precedent using Horace Whitaker's 1864 brokerage ledger.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Dean Carver's sworn M-19 kerosene arson affidavit enters sworn Virginia court record cleanly.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Eleanor Marsh sits silently in the rear bench as a suspended private citizen while her Article Nine Quorum stays legally docketed for Friday.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Fletcher notes he lacks county power to break Richmond U.S. Marshal escrow on the mahogany Fourth Seal box before Monday Dec 7.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Clara and Vivienne enter joint uncoerced notice of intent to sign their Restitution Accord on December 7.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "COLLISION: Greer shields Dominion's stay via a 48-hour Richmond federal venue transfer on the 'G.W.' initials, keeping trg_alderbrook_winter_bloom_leverage suppressed and Alderbrook's 5-day foreclosure live.",
                },
            ],
            "who_knows_what": {
                "npc_hannah_greer": {
                    "knows": [
                        "Harlan's Channel One dashcam completely blocks her attempt to suppress Dean Carver's pouch as coerced",
                        "Isabel somehow pulled Horace Whitaker's 1864 Richmond Treasury brokerage ledger overnight, threatening Dominion's entire clean-hands preemption posture",
                    ],
                    "falsely_believes": [
                        "Serving a federal civil subpoena on Isabel's microfiche sources will intimidate the Chronicle before Friday's Seaboard Quorum arrives"
                    ],
                    "hides": [
                        "Sharp cold alarm seeing Horace Whitaker's 1864 brokerage signature entered into public court record"
                    ],
                    "must_not_know": [
                        "That Isabel already noticed CHS-14 and ANN-09 coastal margin codes at the bottom of Horace's ledger"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Hannah Greer just served her a federal civil subpoena demanding her Richmond Treasury archival contacts",
                        "Fletcher upheld Virginia's Shield Law on state docket, buying her clean room to investigate CHS-14 and ANN-09 with Julian Brooks this afternoon",
                    ],
                    "falsely_believes": [
                        "Greer's subpoena is purely about protecting Grant Whitaker from front-page embarrassment"
                    ],
                    "hides": [
                        "Quiet fierce relish repeating her Season 1 Beat 38 Shield Law refusal straight into Hannah Greer's polished smile"
                    ],
                    "must_not_know": [
                        "Damian's immortal biology"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Carver's affidavit and Harlan's Channel One dashcam are now locked permanently into sworn court record",
                        "Greer's 48-hour federal venue stall means Richmond's handwriting examiner will not report until Thursday afternoon at earliest",
                    ],
                    "falsely_believes": [
                        "Once Richmond's lab certifies 'G.W.' on Thursday afternoon, the U.S. Attorney will immediately authorize Grant Whitaker's arrest"
                    ],
                    "hides": [
                        "Grim worry watching Vivienne's Sunday foreclosure clock stay completely unpaused"
                    ],
                    "must_not_know": [
                        "That the Richmond U.S. Attorney's Chief Deputy will stall the warrant until Monday morning"
                    ],
                },
            },
            "cause_and_effect": "Beat 97 (Clara and Galloway armed Horace Whitaker's 1864 microfiche and Carver's affidavit) -> Because Harlan's dashcam defeats Greer's coercion challenge while Greer stalls federal handwriting review by 48 hours and subpoenas Isabel -> Fletcher docks the 1864 conflict challenge for chancery review yet leaves Fourth Seal escrow and Alderbrook's Sunday foreclosure clock brutally intact.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah_greer",
                    "obvious_cliche_reaction": "Panic and shout objections when Horace Whitaker's 1864 ledger appears.",
                    "original_chosen_reaction": "Pivot seamlessly in three seconds: concede zero bridge coercion on dashcam, invoke federal venue preemption to freeze handwriting admissibility for 48 hours, and slide a federal source subpoena straight across Isabel's press rail.",
                    "new_light_reframe": "Proves why Hannah Greer is a genuinely formidable Tier-1 appellate litigator, not a cardboard villain.",
                    "voice_fingerprint_check": "Silky, razor-edged Richmond appellate precision.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Give a grand speech about the First Amendment.",
                    "original_chosen_reaction": "Fold Greer's federal subpoena neatly into a crisp triangle right on the press rail and tell her dryly she already survived a county magistrate's contempt threat last month.",
                    "new_light_reframe": "Clean, grounded Season 1 Beat 38 callback that radiates real journalist spine.",
                    "voice_fingerprint_check": "Dry, pugnacious small-town investigative bite.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor calm measuring Hannah Greer's microscopic pause when Horace Whitaker's 1864 signature hits the bench.",
                    "whole_life_pressure": "Watching the clock tick past 9:40 AM with Alderbrook's foreclosure still completely live.",
                    "sensory_perceptions": {
                        "sight": "Greer's manicured thumb freezing half a second on the 1864 microfiche header before she recovers; Harlan's steady posture beside the witness rail.",
                        "hearing": "The crisp rustle of Greer's federal subpoena landing on Isabel's press pad.",
                        "touch_and_kinesthetics": "Cool polished oak pew beneath his palms, completely still.",
                        "smell": "Floor wax, damp winter wool, and legal stationery.",
                        "taste": "Dry courthouse air.",
                    },
                    "triggered_memories": [
                        "Sitting behind this exact oak rail in Season 1 Beat 38 when Isabel risked jail over Virginia's Shield Law."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, watchful poise",
                        "hidden_underlying_emotion": "Sharp satisfaction seeing Greer rattled by Horace Whitaker's 1864 name even as the foreclosure clock keeps ticking",
                    },
                    "needs": ["Watch Fletcher's exact jurisdictional boundary so they know where to hit Greer before Sunday"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah_greer",
                    "entity_type": "human",
                    "unconscious_effects": "Appellate reflexes masking genuine shock that a mountain newspaper dug up Horace Whitaker's 1864 brokerage ledger in twenty hours.",
                    "whole_life_pressure": "Grant Whitaker expects clean harbor negotiations Friday night with zero criminal headlines in Richmond.",
                    "sensory_perceptions": {
                        "sight": "Horace Whitaker's 1864 Richmond Treasury stamp gleaming clear on Fletcher's bench monitor.",
                        "hearing": "Harlan's deadpan voice reading the Channel One dashcam timecode.",
                        "touch_and_kinesthetics": "Crisp embossed subpoena paper sliding smoothly across oak.",
                        "smell": "Muted cedar polish and damp wool coats.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": [
                        "Reading Grant Whitaker's private family trust vault index five years ago and praying nobody ever digitized Richmond's 1865 Treasury reels."
                    ],
                    "emotions": {
                        "surface_emotion": "Unruffled appellate polish",
                        "hidden_underlying_emotion": "Cold tactical urgency to choke off Isabel's archival digging before Friday",
                    },
                    "needs": ["Keep federal escrow locked, keep Alderbrook's 5-day foreclosure clock running, and rattle Isabel's microfiche trail"],
                    "intentions": "Invoke federal venue delay on the handwriting initials and serve Isabel cleanly on the record.",
                    "internal_monologue": "How on earth did a twenty-seven-year-old county reporter find Horace Whitaker's eighteen sixty-four clearing reel overnight? Do not blink. Lock the federal venue stall, keep the foreclosure clock ticking toward Sunday, and put a federal subpoena across her desk.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned state investigator patience refusing to lose his temper when federal venue rules slow justice down.",
                    "whole_life_pressure": "His rural Blue Ridge radiator leaked onto two file boxes overnight and his state travel voucher still sits unapproved.",
                    "sensory_perceptions": {
                        "sight": "Acting Sheriff Harlan standing ramrod straight beside the evidence monitor playing Monday dusk's Mill Creek Bridge footage.",
                        "hearing": "Fletcher's pen scratching firmly across the docket sheet.",
                        "touch_and_kinesthetics": "Heavy laminated evidence sleeve steady in his left hand.",
                        "smell": "Old courtroom varnish and wet rubber boots.",
                        "taste": "Thermos coffee.",
                    },
                    "triggered_memories": [
                        "Standing in this same room during Season 1 Beat 44 handing Fletcher the Blue Ridge Inn alley photo."
                    ],
                    "emotions": {
                        "surface_emotion": "Granite, measured professionalism",
                        "hidden_underlying_emotion": "Low, stubborn anger watching federal lawyers play clock games over an arsonist",
                    },
                    "needs": ["Get Carver's affidavit and Harlan's dashcam permanently sealed onto record so Greer can never bury them"],
                    "intentions": "Lay the clean Channel One footage and sworn affidavit directly into the record and accept Fletcher's jurisdictional limits without flinching.",
                    "internal_monologue": "Harlan's dashcam killed her coercion bluff stone dead. Greer bought herself forty-eight hours on the handwriting lab, which means we race Sunday's foreclosure clock on chancery clean-hands ground instead.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Instinctive bristle whenever a wealthy Richmond lawyer tries to use court paper as a muzzle.",
                    "whole_life_pressure": "Needs to be back at the Chronicle by 4:00 PM to check those CHS-14 and ANN-09 ledger codes with Brooks.",
                    "sensory_perceptions": {
                        "sight": "Greer's crisp cream federal subpoena sliding straight onto her spiral steno pad.",
                        "hearing": "Clara calmly citing Evelyn Reid's fidei commissum ruling from November fourth.",
                        "touch_and_kinesthetics": "Stiff legal bond paper creasing neatly under her thumbnail.",
                        "smell": "Ballpoint ink and damp courtroom wool.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": [
                        "Refusing Magistrate Fletcher's source order on this exact bench in Season 1 Beat 38."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, fearless amusement",
                        "hidden_underlying_emotion": "Electric certainty that Greer's sudden panic proves Horace Whitaker's ledger hides even more",
                    },
                    "needs": ["Refuse Greer's source demand cleanly on the record and get back to her newsroom magnifier"],
                    "intentions": "Invoke Virginia Shield Law aloud without drama and fold Greer's paper neatly.",
                    "internal_monologue": "A federal source subpoena over a hundred-sixty-year-old public Treasury reel? Hannah Greer just told the whole courtroom that Horace Whitaker's margin codes are pure dynamite.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet scientific absorption pulling digitized 1864 maritime port directories from Baltimore's public index.",
                    "whole_life_pressure": "Waiting on Goochland's fire marshal to countersign his M-19 lab custody log before Greer challenges his field credentials.",
                    "sensory_perceptions": {
                        "sight": "Scanned 1864 Chesapeake wharf clearing tables glowing across his laptop inside the Courthouse annex.",
                        "hearing": "Rain ticking against the basement window well.",
                        "touch_and_kinesthetics": "Cool brass loupe turning between his thumb and forefinger.",
                        "smell": "Solvent wipes and dusty paper.",
                        "taste": "Green tea.",
                    },
                    "triggered_memories": ["Discovering the uncatalogued 1865 stitch on Baltimore's master jacket on Thanksgiving morning."],
                    "emotions": {
                        "surface_emotion": "Quiet scholarly focus",
                        "hidden_underlying_emotion": "Rising shock realizing CHS-14 and ANN-09 match two active Chesapeake Registry wharf parcels",
                    },
                    "needs": ["Cross-check both coastal codes cleanly before meeting Isabel at the Chronicle at five"],
                    "intentions": "Authenticate the exact 1864 Charleston and Annapolis wharf parcel numbers on Horace Whitaker's microfiche.",
                    "internal_monologue": "CHS-14 is Charleston Harbor Wharf Fourteen, and ANN-09 is Annapolis Dock Nine. Both sit inside sister eighteen sixty-four sanctuary charters. Isabel needs to see this tonight.",
                    "offscreen_activity": "Cross-references Isabel's photographed `CHS-14` and `ANN-09` margin codes against historic Chesapeake port plats in the Courthouse annex and confirms they match active Charleston and Annapolis sanctuary parcels.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - MORNING\n\n"
                "Cold daylight fills Hearing Room One. ACTING SHERIFF HARLAN plays Monday dusk's Mill Creek Bridge dashcam on the bench monitor beside INVESTIGATOR GALLOWAY, CLARA, and VIVIENNE HARGRAVE while HANNAH GREER rises calmly opposite MAGISTRATE FLETCHER. Damian and HENRIK sit motionless behind the oak rail.\n\n"
                "ACTING SHERIFF HARLAN\n"
                "Channel One dashcam logged four-twenty-five Monday, Your Honor: suspect Dean Carver surrendered Tidewater Reserve's locked courier pouch voluntarily with zero force, zero private contact, and zero coercion under Goochland Felony Arson Warrant nine-eight-four. His signed federal arson affidavit naming Grant Whitaker's clearing desk is attached as State Exhibit A.\n\n"
                "CLARA\n"
                "And Exhibit B, Your Honor, is certified eighteen sixty-five Richmond Treasury microfiche proving Grant Whitaker's grandfather, Horace Whitaker, held a concealed eighteen sixty-four commercial brokerage lien against Thomas Hargrave's foundry. Under this very court's November fourth fidei commissum ruling, commercial self-dealing by a hostile claimant voids standing. Dominion Clearinghouse entered federal court with unclean hands from day one.\n\n"
                "HANNAH GREER pauses a half-beat over Exhibit B, then smiles with razor appellate calm and slides a stamped cream subpoena straight across the press rail onto ISABEL's notepad. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_hannah_greer",
                    50,
                    {
                        "location": "courthouse_hearing_room",
                        "emotional": "polished_appellate_calculation -> sharp_defensive_counterstrike",
                        "knowledge_gained": "isabel_unearthed_horace_whitaker_1864_treasury_brokerage_lien",
                    },
                    "Hannah Greer absorbs the shock of Horace Whitaker's 1864 brokerage ledger, stalls handwriting review via federal venue transfer, and subpoenas Isabel's archival sources",
                )
                + "\n\n"
                "HANNAH GREER\n"
                "Charming nineteenth-century theatre, Miss Reid, and cleanly filmed, Sheriff, so Dominion withdraws its bridge suppression objection. Unfortunately for Investigator Galloway, Richmond Federal District Court just docketed a forty-eight-hour venue transfer holding federal handwriting review on those alleged initials until Thursday afternoon. Meanwhile, Dominion is serving a civil federal discovery subpoena on Miss Isabel Morales demanding every non-public archival source behind that unverified microfiche.\n\n"
                "ISABEL folds Greer's cream federal subpoena cleanly into a sharp triangle without blinking, setting it straight on the oak rail. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    25,
                    {
                        "location": "courthouse_hearing_room",
                        "emotional": "unbought_frontpage_steel -> fearless_shield_law_resolve",
                    },
                    "Isabel invokes Virginia Shield Law cleanly against Hannah Greer's federal discovery subpoena",
                )
                + "\n\n"
                "ISABEL\n"
                "Save your stamp ink, Counselor. I already looked Magistrate Fletcher in the eye over Virginia's Shield Law last month and kept my notebook shut. That microfiche came straight out of Richmond's public Treasury reels, my sources stay mine, and your sudden panic over Horace Whitaker's handwriting just earned Sunday's front page.\n\n"
                "MAGISTRATE FLETCHER\n"
                "Enough sparring. Miss Morales's Virginia Shield Law objection stands on my county docket, and Exhibit B is logged for chancery clean-hands review. Hear me plainly, though, Miss Reid and Dr. Hargrave: I cannot break Richmond U.S. Marshal escrow on the Fourth Seal box, and I cannot pause Dominion's Sunday foreclosure clock today without formal chancery security. Bring me certified statutory cause before Saturday afternoon, because Sunday arrives fast. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_dominion_federal_preemption_stay",
                    50,
                    {
                        "activation_status": "active",
                        "intensity_level": "48h_federal_venue_stall_active_sunday_foreclosure_unpaused",
                    },
                    "Greer's 48-hour federal venue stall keeps Dominion's preemption stay and Sunday Alderbrook foreclosure clock ticking despite Carver's affidavit and Horace Whitaker's 1864 ledger",
                    trigger_id="trg_dominion_federal_preemption_stay",
                )
            )
        },
        "player_handoff": {
            "active_dilemma": "Harlan's dashcam and Isabel's Shield Law held spotless, yet Hannah Greer's 48-hour federal venue stall froze handwriting review until Thursday and left both U.S. Marshal escrow and Vivienne's Sunday Alderbrook foreclosure clock ticking.",
            "prompt": "Fast-forward seven hours and thirty-five minutes to 5:15 PM Wednesday dusk inside the Bramwell Chronicle newsroom as Isabel and Julian Brooks magnify Horace Whitaker's `CHS-14` and `ANN-09` margin codes and Clerk Walter Hollis walks in out of the sleet with urgent word on Vault One.",
        },
    }

    # =========================================================================
    # BEAT 99: Cold Ink at the Pressroom (Wednesday, Dec 2, 2026 | 5:15 PM)
    # =========================================================================
    move_99 = (
        "Seven hours and thirty-five minutes later at five-fifteen Wednesday dusk inside the "
        "warm ink-scented pressroom of the Bramwell Chronicle, I stand back quietly beside "
        "Clara near the humming layout desk while Isabel spreads Horace Whitaker's magnified "
        "eighteen sixty-five Treasury ledger right beside Julian Brooks's Chesapeake harbor "
        "plats. Glancing calmly toward the frosted glass street door as Clerk Walter Hollis "
        "pushes inside shaking December sleet off his wool overcoat with a thick county "
        "requisition slip clutched in his gloved hand, I listen carefully to what Hannah "
        "Greer's Richmond paralegals just demanded out of Vault One."
    )
    beat_99 = {
        "turn_metadata": {
            "beat_id": 99,
            "scene_title": "Cold Ink at the Pressroom",
            "location_id": "loc_bramwell_chronicle_newsroom",
            "in_world_timestamp": "2026-12-02T17:15:00Z",
            "in_world_day_label": "Wednesday, Dec 2, 2026 | 5:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 35 minutes",
            "calendar_check": "Advances monotonically +7h 35m from Wednesday 2026-12-02T09:40:00Z to 2026-12-02T17:15:00Z; grounded inside the Bramwell Chronicle pressroom.",
            "why_cut_here": "Pays off Isabel's Beat 97 margin-code discovery with a game-changing revelation (Horace Whitaker's 1864 clearing syndicate held concealed side-notes on Charleston Wharf 14 AND Annapolis Dock 9!), brings back Season 1's Clerk Walter Hollis voluntarily guarding Vault One's accession log against Greer's paralegals, and equips Clara with the exact documentary wedge she needs for Friday's divided Seaboard Quorum.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel and Julian Brooks want Clara to verify whether Horace Whitaker's 1864 CHS-14 and ANN-09 codes match sister Eastern Seaboard sanctuary charters; Clerk Hollis wants Clara back at Vault One immediately before Greer's paralegals manufacture a technical accession defect.",
                    "what_if_they_fail": "If Greer twists a single missing 1864 accession stamp in Vault One, Charleston's Victor Delacroix gets his pretext to sever Bramwell Crossing on Friday.",
                    "why_now": "5:15 PM Wednesday: less than forty-eight hours before all six coastal custodians and Grant Whitaker's convoy converge on Bramwell Crossing.",
                },
                "value_charge_flip": "quorum_vulnerability: isolated_mountain_town -> shared_seven_charter_predation_proof",
                "active_opposition_and_clock": "Greer's paralegals probing Vault One's 1864 accession register + 4 days to Sunday's Alderbrook foreclosure.",
                "someone_behaves_badly": "Isabel sharply pulls her magnified ledger sheet back from Clerk Hollis's wet wool sleeve, snapping bluntly that one drop of December sleet on her only high-contrast Charleston print costs him his lifetime Chronicle subscription.",
            },
            "core_problem": "Charleston and Annapolis think Grant Whitaker is offering them permanent coastal safety in exchange for cutting Bramwell loose, when in fact Whitaker's own grandfather marked both of their harbors for liquidation back in 1864.",
            "pressure_and_dilemma": "Publishing the Charleston and Annapolis side-notes immediately tonight risks giving Grant Whitaker forty-eight hours to fabricate counter-releases; holding them until Friday night risks letting Delacroix lock in a 4-of-6 severance vote over sherry first.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded in the pressroom beside uncompelled Isabel, Brooks, and Hollis.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Season 1 Beat 32/42 callback: Clerk Walter Hollis—completely free since his Beat 42 compulsion expired—shows up strictly out of genuine civic spine to guard Vault One.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Horace Whitaker's concealed 1864 Charleston Wharf 14 and Annapolis Dock 9 side-notes expand Evelyn Reid's fidei commissum conflict bar across the entire Eastern Seaboard.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Julian Brooks confirms he also forwarded his M-19 gas-chromatography chain to Goochland's fire marshal for formal state countersignature.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Greer's Richmond paralegals probe Vault One's county accession log looking for an administrative defect to hand Friday's Quorum.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Vault One keys stay cleanly in Clara's lawful county custody with Clerk Hollis backing her paper trail.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Countdown drops inside 4 days 7 hours to Monday Dec 7 midnight.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "Dominion's 1871 preemption claim now collides squarely with Horace Whitaker's newly mapped 1864 multi-port wharf liens.",
                },
            ],
            "who_knows_what": {
                "npc_julian_brooks": {
                    "knows": [
                        "Margin codes CHS-14 and ANN-09 on Horace Whitaker's 1864 Richmond Treasury sheet match Charleston Harbor Wharf Fourteen and Annapolis Dock Nine, both core parcels inside sister 1864 Chesapeake sanctuary covenants",
                        "Grant Whitaker's grandfather targeted multiple coastal charters in 1864, making Grant's 'safe harbor' promise to Charleston and Annapolis a historic trap",
                    ],
                    "falsely_believes": [
                        "Paul Hendricks's Baltimore defense team has given up attacking Brooks's Thanksgiving forensic credentials"
                    ],
                    "hides": [
                        "Quiet nervous thrill realizing a wax chemist just helped crack a six-state banking fraud"
                    ],
                    "must_not_know": [
                        "That Greer and Hendricks's counsel will attack his M-19 lab certification Saturday morning"
                    ],
                },
                "npc_clerk_hollis": {
                    "knows": [
                        "Two Richmond paralegals from Hannah Greer's firm walked into his counter at 4:40 PM demanding certified copies of Vault One's 1864 accession register under federal discovery",
                        "He logged their request strictly by county statute and kept Vault One double-bolted until Clara inspects every page personally",
                    ],
                    "falsely_believes": [
                        "This is strictly a high-stakes historic watershed and municipal bond war between Richmond bankers and Bramwell County"
                    ],
                    "hides": [
                        "Genuine old-school county pride proving his spine does not need any tricks to stand firm"
                    ],
                    "must_not_know": [
                        "Anything supernatural about Damian Halvorsen or the arriving Seaboard custodians"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Horace Whitaker's 1864 ledger holds concealed brokerage side-notes on Charleston Wharf 14 and Annapolis Dock 9",
                        "Hannah Greer's paralegals are hunting Vault One's accession register for a technical flaw ahead of Friday's Quorum",
                    ],
                    "falsely_believes": [
                        "Showing Margaret Fenwick the Annapolis Dock 9 code will need only one extra primary signature to seal her vote"
                    ],
                    "hides": [
                        "Sharp quiet gratitude watching Walter Hollis trudge through December sleet entirely on his own integrity"
                    ],
                    "must_not_know": [
                        "That Thomas Hargrave's salvaged December 1865 letter in Alderbrook's safe names Horace Whitaker's Charleston wharf bank directly"
                    ],
                },
            },
            "cause_and_effect": "Beat 98 (Greer served a federal press subpoena over Horace Whitaker's microfiche) -> Because Isabel and Julian Brooks trace CHS-14 and ANN-09 to Charleston Wharf 14 and Annapolis Dock 9 while Clerk Hollis alerts Clara to Greer's Vault One accession probe -> Clara gains a devastating coastal wedge for Annapolis and Charleston while locking down Vault One's paper chain before Friday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clerk_hollis",
                    "obvious_cliche_reaction": "Act terrified of Hannah Greer's Richmond lawyers.",
                    "original_chosen_reaction": "Tap his stamped county fee receipt dryly on Isabel's counter and explain that he charged Greer's fancy Richmond paralegals fifty cents a page, refused them unescorted vault access, and walked straight through sleet so Clara checks the register first.",
                    "new_light_reframe": "Rewards Season 1's permanent civic arc with warmth, humor, and dignified small-town backbone.",
                    "voice_fingerprint_check": "Fussy, pension-proud Virginia county clerk precision.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "obvious_cliche_reaction": "Speak like a melodramatic thriller hacker.",
                    "original_chosen_reaction": "Lay two translucent 1864 Chesapeake port overlays cleanly over Isabel's microfiche like an archivist demonstrating ink provenance, letting the two circled wharf parcels speak for themselves.",
                    "new_light_reframe": "Keeps the conspiracy discovery deeply grounded in physical historical documents.",
                    "voice_fingerprint_check": "Crisp, modest forensic-scholar clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Dry amusement watching Walter Hollis outmaneuver Richmond federal paralegals with a fifty-cent county copy rule.",
                    "whole_life_pressure": "Forty-six hours until Friday's Quorum and Grant Whitaker's convoy land on Main Street.",
                    "sensory_perceptions": {
                        "sight": "Brooks's translucent 1864 port map aligning CHS-14 and ANN-09 squarely over Charleston and Annapolis harbor plats; sleet beads glistening on Walter Hollis's wool collar.",
                        "hearing": "The Chronicle's old Heidelberg proofing press humming softly in the back room.",
                        "touch_and_kinesthetics": "Warm newsroom air against his coat sleeves beside Clara's shoulder.",
                        "smell": "Soy printer ink, wet wool, ozone, and old paper.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "Standing at Clerk Hollis's brass counter during Season 1 Beat 32 before he ever believed ordinary town clerks would stand firm without compulsion."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet wry appreciation",
                        "hidden_underlying_emotion": "Deep respect watching ordinary free will build stronger walls than any compulsion he ever wove",
                    },
                    "needs": ["Keep Hollis's Vault One chain bulletproof and align Isabel's publication timing with Friday's Quorum"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Scholarly rigor double-checking every digit before speaking aloud in front of a journalist.",
                    "whole_life_pressure": "His Baltimore apartment lease renewal sits unread in his inbox while he lives out of a duffel bag in Virginia.",
                    "sensory_perceptions": {
                        "sight": "Red grease-pencil circles lining up dead center over Charleston Wharf Fourteen and Annapolis Dock Nine.",
                        "hearing": "Isabel's quick tap against the lightbox frame.",
                        "touch_and_kinesthetics": "Warm acrylic lightbox under his clean fingertips.",
                        "smell": "Printer ink and damp cedar coats.",
                        "taste": "Peppermint tea.",
                    },
                    "triggered_memories": ["Cataloguing Baltimore's 1864 maritime harbor plats during his first year under Eleanor Marsh."],
                    "emotions": {
                        "surface_emotion": "Composed scientific precision",
                        "hidden_underlying_emotion": "Quiet pride handing Clara real proof that protects seven historic covenants",
                    },
                    "needs": ["Present the CHS-14 and ANN-09 matches accurately while flagging that one corroborating 1864 bank name would make the Charleston tie unbreakable"],
                    "intentions": "Explain both wharf liens clearly and urge Isabel to hold publication until the corroborating corporate proof locks.",
                    "internal_monologue": "Annapolis Dock Nine is rock solid from Baltimore's plat index, and Charleston Wharf Fourteen matches Horace Whitaker's clearing column cleanly. If we hold the front-page blast until Friday or Saturday once one more corroborating bank ledger lands, Margaret Fenwick will never touch Grant Whitaker's sherry glass.",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Lifelong pride in Bramwell County's ledger integrity flaring immediately when Richmond lawyers talk down to him.",
                    "whole_life_pressure": "His wife expects him home for pot roast at six sharp and his left knee aches in freezing sleet.",
                    "sensory_perceptions": {
                        "sight": "Isabel snatching her precious print back from his wet wool sleeve.",
                        "hearing": "Clara greeting him with genuine warmth.",
                        "touch_and_kinesthetics": "Damp leather glove gripping the folded yellow county requisition slip.",
                        "smell": "Fresh newspaper ink and wet wool.",
                        "taste": "Cold winter sleet.",
                    },
                    "triggered_memories": ["Standing firm in Hearing Room One on November fourth when Clara reclaimed her Vault One keys."],
                    "emotions": {
                        "surface_emotion": "Fussy, dignified county pride",
                        "hidden_underlying_emotion": "Steadfast quiet loyalty to Clara Reid and Bramwell Crossing",
                    },
                    "needs": ["Deliver Greer's requisition copy straight to Clara and verify Vault One's 1864 accession stamps together before eight tomorrow"],
                    "intentions": "Report Greer's paralegal probe crisply and remind Isabel his wool coat is clean.",
                    "internal_monologue": "Fifty cents a page, cash or county check, and nobody touches Vault One without Miss Reid standing beside the latch. Richmond lawyers think mountain clerks fold the minute they flash a federal letterhead.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Protective newsroom territoriality over her one clean Charleston/Annapolis microfiche blow-up.",
                    "whole_life_pressure": "Greer's federal subpoena sits clipped above her monitor as a badge of honor while her managing editor asks about libel insurance.",
                    "sensory_perceptions": {
                        "sight": "Horace Whitaker's clean ink lines glowing through Brooks's red-circled Chesapeake port overlays.",
                        "hearing": "Hollis chuckling dryly at her subscription threat.",
                        "touch_and_kinesthetics": "Smooth glossy print resting safely out of sleet range.",
                        "smell": "Hot toner, printer ink, and wet wool.",
                        "taste": "Cold espresso.",
                    },
                    "triggered_memories": ["Holding her Season 1 forty-million-dollar bond exposé until Thursday morning so Caldwell could not bury it ahead of the hearing."],
                    "emotions": {
                        "surface_emotion": "Sharp, electric newsroom focus",
                        "hidden_underlying_emotion": "Deep strategic satisfaction preparing a Weekend Special Edition that will blow the roof off the Blue Ridge Inn",
                    },
                    "needs": ["Decide with Clara and Brooks whether to hand Fenwick a private proof Friday evening before printing the full Sunday Extra"],
                    "intentions": "Confirm Brooks's harbor matches and keep full editorial sovereignty over her press lock.",
                    "internal_monologue": "Charleston Wharf Fourteen and Annapolis Dock Nine, both hiding under Horace Whitaker's eighteen sixty-four clearing ink. Let Hannah Greer wave subpoenas all week; once we nail one corroborating Charleston bank record, my Sunday Extra burns Grant Whitaker's safe-harbor pitch to cinders.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Persistent state-prosecutor watchfulness waiting on Richmond's federal document examiner.",
                    "whole_life_pressure": "Patching a dripping pipe union beneath his cramped Blue Ridge office radiator with a wrench while waiting for Thursday's lab call.",
                    "sensory_perceptions": {
                        "sight": "Red indicator light steady on his state secure landline.",
                        "hearing": "Sleet tapping corrugated aluminum awning outside.",
                        "touch_and_kinesthetics": "Cold cast-iron wrench handle.",
                        "smell": "Rusty radiator steam and damp paper.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Waiting forty-eight hours in Richmond years ago for a grand jury sign-off that got buried upstairs."],
                    "emotions": {
                        "surface_emotion": "Grim patient focus",
                        "hidden_underlying_emotion": "Growing suspicion that Richmond's U.S. Attorney's office is dragging its feet politically",
                    },
                    "needs": ["Lock down Thursday's handwriting certification call and verify whether Richmond federal prosecutors will actually sign Whitaker's warrant"],
                    "intentions": "Prepare a backup Virginia state felony arson warrant in case federal prosecutors stall.",
                    "internal_monologue": "Forty-eight hours runs out tomorrow afternoon. If Richmond's Chief Deputy tries to slow-walk a ninety-eight-percent handwriting match to protect a Dominion board member, I am going to need every county asset Harlan and I can muster.",
                    "offscreen_activity": "Drafts a contingency Virginia state arson warrant packet at his rural Blue Ridge office while tracking Richmond's federal handwriting lab queue.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL CHRONICLE NEWSROOM - DUSK\n\n"
                "An acrylic lightbox glows over ISABEL's layout table. JULIAN BROOKS lays two translucent eighteen sixty-four Chesapeake port plats neatly across Horace Whitaker's magnified Treasury ledger beside CLARA and Damian. The street bell jingles as CLERK HOLLIS steps in shaking sleet from his wool coat.\n\n"
                "ISABEL snatches her crisp Charleston print two inches back from Hollis's damp sleeve.\n\n"
                "ISABEL\n"
                "Watch the sleet, Walter! One drop of December snow on my only high-contrast blow-up costs you your lifetime Chronicle subscription. Look at what Julian just matched under that magnifier, Clara. Those two smudged margin codes under Horace Whitaker's eighteen sixty-four signature, C-H-S fourteen and A-N-N zero-nine, are not Goochland farm plots.\n\n"
                "JULIAN BROOKS taps two neat red grease-pencil circles glowing bright through the harbor overlays. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_julian_brooks",
                    75,
                    {
                        "location": "bramwell_chronicle_newsroom",
                        "knowledge_gained": "horace_whitaker_1864_ledger_held_side_notes_on_charleston_wharf_14_and_annapolis_dock_9",
                    },
                    "Julian Brooks matches Horace Whitaker's 1864 margin codes CHS-14 and ANN-09 directly to Charleston Wharf 14 and Annapolis Dock 9 inside sister sanctuary covenants",
                )
                + "\n\n"
                "JULIAN BROOKS\n"
                "C-H-S fourteen is Charleston Harbor Wharf Fourteen, and A-N-N zero-nine is Annapolis Dock Nine. Both parcels anchor sister eighteen sixty-four sanctuary charters under Baltimore's Registry. Horace Whitaker did not stop at Thomas Hargrave's foundry; his clearing syndicate quietly bought contingent brokerage side-notes against Charleston and Annapolis the exact same winter. If Grant Whitaker offers Victor Delacroix and Margaret Fenwick a federal safe-harbor deal Friday night, he is offering them a leash his grandfather forged a hundred and sixty-two years ago.\n\n"
                "CLARA\n"
                "That explains why Hannah Greer practically lunged across the press rail with a subpoena this morning. Annapolis Dock Nine alone will stop Margaret Fenwick cold, Julian, provided we get one corroborating primary document tying Horace's side-note to Charleston's wharf bank before Isabel runs her weekend extra. Walter, what brought you out in freezing sleet?\n\n"
                "CLERK HOLLIS sets a crisp yellow county requisition receipt flat beside the lightbox with proud small-town dignity. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clerk_hollis",
                    50,
                    {
                        "location": "bramwell_chronicle_newsroom",
                        "emotional": "voluntary_civic_solidarity -> stalwart_vault_guardian",
                        "knowledge_gained": "greer_paralegals_probed_vault_one_1864_accession_register",
                    },
                    "Clerk Walter Hollis voluntarily warns Clara that Greer's Richmond paralegals probed Vault One's 1864 accession register",
                )
                + "\n\n"
                "CLERK HOLLIS\n"
                "Two sharp-suited paralegals from Hannah Greer's firm walked up to my counter at four-forty waving federal discovery paper and demanding unescorted access to Vault One's eighteen sixty-four accession register. I charged them fifty cents a page for the public index, kept the steel door double-bolted, and walked straight through this sleet so you check every county stamp first thing tomorrow, Miss Reid. Nobody from Richmond manufactures a clerical defect on my watch."
            )
        },
        "player_handoff": {
            "active_dilemma": "Julian Brooks matched Horace Whitaker's 1864 margin codes directly to Charleston Wharf 14 and Annapolis Dock 9 (proving Whitaker's Friday safe-harbor pitch is a generational trap!), while Clerk Hollis blocked Greer's paralegals from tampering with Vault One's register.",
            "prompt": "Fast-forward twenty-one hours and fifteen minutes to 2:30 PM Thursday afternoon inside Martin Galloway's cramped rural Blue Ridge field office as Richmond's federal forensic document lab finally calls in its verdict on Grant Whitaker's 'G.W.' initials from Dean Carver's courier pouch.",
        },
    }

    # =========================================================================
    # BEAT 100: The Handwriting Lab Calls (Thursday, Dec 3, 2026 | 2:30 PM)
    # =========================================================================
    move_100 = (
        "Twenty-one hours and fifteen minutes later at two-thirty Thursday afternoon inside "
        "Martin Galloway's cramped rural Blue Ridge field office, the old cast-iron radiator "
        "hisses steady beside rusted filing cabinets as I stand quietly near Clara and "
        "Vivienne while Julian Brooks checks his Goochland fire-marshal custody slip. "
        "Watching Galloway punch speakerphone the instant Richmond's federal forensic "
        "document lab rings through on his secure state landline, I listen without moving "
        "a muscle to learn whether Grant Whitaker's fifteen-thousand-dollar wire approval "
        "puts him in federal handcuffs before Friday's convoy reaches Bramwell Crossing."
    )
    beat_100 = {
        "turn_metadata": {
            "beat_id": 100,
            "scene_title": "The Handwriting Lab Calls",
            "location_id": "loc_galloway_blue_ridge_office",
            "in_world_timestamp": "2026-12-03T14:30:00Z",
            "in_world_day_label": "Thursday, Dec 3, 2026 | 2:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "21 hours 15 minutes",
            "calendar_check": "Advances monotonically +21h 15m from Wednesday 2026-12-02T17:15:00Z to Thursday 2026-12-03T14:30:00Z; grounded inside Galloway's rural Blue Ridge field office.",
            "why_cut_here": "Delivers a quintessential HBO 'yes, but worse' institutional reversal: Richmond's lab confirms a 98.4% stroke match linking 'G.W.' directly to Grant Whitaker's 2019 Dominion charter signatures, YET the U.S. Attorney's Richmond Chief Deputy (an institutional peer of Whitaker's bank board) freezes arrest authorization until Monday morning—guaranteeing Friday's Blue Ridge Convoy, the divided Seaboard Quorum, and Sunday's Alderbrook foreclosure ALL hit Bramwell Crossing live!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Galloway and Vivienne want an immediate federal arrest warrant off the 98.4% handwriting match to shatter Whitaker's Friday convoy before it leaves Richmond; Richmond's Deputy U.S. Attorney insists on holding all indictments until Monday's federal receivership sitting.",
                    "what_if_they_fail": "With federal prosecutors sitting on their hands through the weekend, Bramwell must survive Friday's hostile Quorum and Sunday's $4.2M foreclosure entirely on its own footing.",
                    "why_now": "2:30 PM Thursday: twenty-five hours before Grant Whitaker's convoy checks into the Blue Ridge Inn and six sister custodians land in Bramwell County.",
                },
                "value_charge_flip": "criminal_rescue: imminent_warrant -> politically_frozen_until_monday",
                "active_opposition_and_clock": "Richmond U.S. Attorney's Monday morning hold + 25 hours until Friday's Blue Ridge Convoy & Seaboard Quorum + 72 hours to Sunday's Alderbrook foreclosure.",
                "someone_behaves_badly": "Martin Galloway slams his heavy state receiver onto its plastic cradle hard enough to rattle his coffee mug and snaps at Brooks to stop apologizing for Richmond bureaucrats who play golf with clearinghouse chairmen.",
            },
            "core_problem": "Scientific truth (a 98.4% stroke match on a $15,000 bribery wire plus a sworn arson affidavit) is still not enough to put a billionaire clearinghouse chair in handcuffs over a Virginia weekend when federal supervisors protect their own club.",
            "pressure_and_dilemma": "Leaking the preliminary federal lab result illegally would blow Galloway's own state badge and trigger criminal contempt; obeying federal seal leaves Grant Whitaker walking freely down Bramwell's Main Street tomorrow afternoon.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stays unshielded while Vivienne stands vervain-steeped beside Galloway's desk.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised; Galloway refuses any illegal shortcut even when Richmond politics infuriates him.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clerk Hollis and Clara verified Vault One's 1864 accession stamps spotless this morning, closing Greer's clerical trap.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Forensic chain tightens to 98.4% match on 'G.W.' initials alongside Carver's M-19 kerosene affidavit, yet federal prosecutors hold arrest authority until Monday.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Eleanor Marsh arrived quietly in Bramwell Crossing this morning ahead of tomorrow's six-custodian Quorum.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Federal prosecutors explicitly cite Monday's unsealing of the Fourth Seal box in open court as their precondition before arresting Whitaker.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Three days and nine hours left until Monday Dec 7 midnight.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "COLLISION: Even with a 98.4% handwriting match linking Grant Whitaker to Hendricks's $15,000 wire, the Richmond U.S. Attorney's weekend hold stops the RICO-collapse exception from firing before Monday!",
                },
            ],
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Richmond's federal lab matched the 'G.W.' initials on Dean Carver's $15,000 Hendricks wire memo at 98.4% probability to Grant Whitaker's 2019 Dominion signatures",
                        "Richmond's Deputy U.S. Attorney froze federal arrest authorization until Monday 9:00 AM pending open-court review of the impounded Fourth Seal box",
                    ],
                    "falsely_believes": [
                        "Only a state chancery miracle can now stop Alderbrook Hall's Sunday afternoon foreclosure"
                    ],
                    "hides": [
                        "Bitter, familiar sting recalling why his Season 1 IG complaint landed him beside this clanking rural radiator in the first place"
                    ],
                    "must_not_know": [
                        "That Damian and Henrik are already quietly checking Halvorsen Manor's liquid cash reserves for Saturday's chancery hearing"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Federal prosecutors just handed Grant Whitaker an unobstructed weekend to occupy the Blue Ridge Inn, lobby Charleston and Annapolis, and push Alderbrook toward Sunday foreclosure",
                        "Waiting on Richmond to save her family glasshouse is finished; she has to fight Saturday's chancery hearing herself",
                    ],
                    "falsely_believes": [
                        "Alderbrook Hall's salvaged safe only contains old family letters of sentimental value rather than a key to Horace Whitaker's Charleston bank"
                    ],
                    "hides": [
                        "Cold iron composure refusing to let anybody see how close seven generations of Alderbrook sit to the edge"
                    ],
                    "must_not_know": [
                        "That Damian will risk $1.8M of Halvorsen money with zero lien back on Alderbrook on Saturday"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Vault One's 1864 accession stamps are 100% spotless after her dawn audit with Clerk Hollis",
                        "No federal cavalry arrives before Monday morning; winning Friday's Seaboard Quorum and surviving Saturday's chancery hearing falls squarely on their table",
                    ],
                    "falsely_believes": [
                        "Grant Whitaker will stay polite at the Blue Ridge Inn until Friday's Quorum opens"
                    ],
                    "hides": [
                        "Quiet fierce gratitude noticing Damian's complete calm in the middle of a bureaucratic betrayal"
                    ],
                    "must_not_know": [
                        "That Charleston's Delacroix already accepted Whitaker's Friday 6:00 PM private sherry invitation"
                    ],
                },
            },
            "cause_and_effect": "Beat 99 (Brooks exposed Horace Whitaker's Charleston and Annapolis wharf liens while Hollis secured Vault One) -> Because Richmond's federal lab confirms a 98.4% match on Whitaker's initials YET federal supervisors freeze arrest authorization until Monday 9:00 AM -> No federal cavalry blocks Friday's Blue Ridge Convoy or Sunday's foreclosure, forcing Bramwell into direct institutional combat across the weekend.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Give a cynical monologue about the system being rigged and quit.",
                    "original_chosen_reaction": "Slam the plastic phone handset down once in real human fury, let the radiator hiss fill two taut seconds, then immediately open his Virginia State Police felony arson file to build a clean county-and-chancery flank around Richmond's weekend stall.",
                    "new_light_reframe": "Pure *The Wire* institutional realism—furious at the bosses, relentless on the paper.",
                    "voice_fingerprint_check": "Clipped, bruised, incorruptible Virginia investigator rhythm.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Spiral into despair over losing Alderbrook Hall.",
                    "original_chosen_reaction": "Button her wool coat crisply to the collar and tell Clara straight that if federal prosecutors want a polite weekend, they will spend Saturday afternoon in chancery court watching Horace Whitaker's 1864 clean-hands ledger dragged into sunlight.",
                    "new_light_reframe": "Shows Vivienne fully forged into a formidable co-strategist rather than a victim.",
                    "voice_fingerprint_check": "Sharp, unsentimental Tidewater steel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant calm chess calculation the second Richmond's Deputy U.S. Attorney hides behind Monday's calendar.",
                    "whole_life_pressure": "Mentally auditing Halvorsen Manor's remaining liquid reserves after Season 1's 312-acre timber cession.",
                    "sensory_perceptions": {
                        "sight": "Galloway's broad palm slamming the black office phone back into its cradle while radiator steam blurs the frosted glass.",
                        "hearing": "The tinny bureaucrat voice signing off before the sharp plastic clatter.",
                        "touch_and_kinesthetics": "Cool doorframe solid against his shoulder blade.",
                        "smell": "Old damp folders, heated iron paint, and wool coats.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Remembering how Richmond courts stalled Evelyn Reid for six months in 1865 until she wrote her own sunset lock."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, unsurprised stillness",
                        "hidden_underlying_emotion": "Quiet determination refusing to let Vivienne lose Alderbrook Hall on Sunday afternoon",
                    },
                    "needs": ["Keep everyone steady and prepare for tomorrow afternoon's Blue Ridge Convoy and Seaboard Quorum"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Old IG-exile scar tissue flaring hot when a Richmond supervisor uses 'supervisory prudence' to shield a rich banker.",
                    "whole_life_pressure": "Three days behind on county arson filing paperwork and his radiator still leaking rusty water into a coffee tin.",
                    "sensory_perceptions": {
                        "sight": "The printed 98.4% stroke-match fax sitting right next to his scarred metal desk lamp.",
                        "hearing": "Brooks clearing his throat awkwardly to offer a polite bureaucratic caveat.",
                        "touch_and_kinesthetics": "Stiff knuckles brushing the chipped desk edge.",
                        "smell": "Rusty steam and stale coffee.",
                        "taste": "Bitter black roast.",
                    },
                    "triggered_memories": ["Signing his Season 1 Inspector General report knowing it meant a radiator office in the Blue Ridge."],
                    "emotions": {
                        "surface_emotion": "Clipped, incandescent frustration",
                        "hidden_underlying_emotion": "Unshakeable stubbornness refusing to let Grant Whitaker win a single inch cleanly",
                    },
                    "needs": ["Lock Goochland's state fire-marshal seal onto Brooks's M-19 lab report and prepare Saturday's chancery affidavit"],
                    "intentions": "Deliver the blunt verdict without sugarcoating and immediately pivot to state-level pressure.",
                    "internal_monologue": "Ninety-eight point four percent stroke match on a fifteen-thousand-dollar felony bribery wire, and Richmond's Chief Deputy wants to wait until Monday morning so his clearinghouse buddy enjoys a smooth weekend at the Blue Ridge Inn. Fine. Then we beat him in chancery Saturday and on county ground tomorrow.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Instinctive caution trying to explain forensic chain protocols before getting cut off by Galloway's slam.",
                    "whole_life_pressure": "Goochland's state fire marshal promised to sign his M-19 custody counter-affidavit by Saturday morning.",
                    "sensory_perceptions": {
                        "sight": "Galloway's coffee mug rattling once on the scarred steel desk.",
                        "hearing": "The sudden quiet after the receiver drops.",
                        "touch_and_kinesthetics": "Crisp chromatography charts tucked inside his leather portfolio.",
                        "smell": "Warm iron radiator paint and paper dust.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Watching Paul Hendricks hide behind bureaucratic delays in Baltimore."],
                    "emotions": {
                        "surface_emotion": "Startled, sober attentiveness",
                        "hidden_underlying_emotion": "Growing grit realizing polite science has to stand up in ugly rooms",
                    },
                    "needs": ["Confirm his Goochland state fire-marshal countersignature is scheduled so Greer cannot touch the M-19 evidence"],
                    "intentions": "Take Galloway's sharp snap in stride and report his state-marshal custody safeguard clearly.",
                    "internal_monologue": "He is right; nobody owes Richmond's Chief Deputy polite excuses. My job is making sure Goochland's state fire marshal seals my M-nineteen lab chain before Hannah Greer tries to shred it Saturday.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Tidewater pragmatism hardening cleanly the instant federal rescue vanishes.",
                    "whole_life_pressure": "Seventy-four hours left on Alderbrook Hall's lawful foreclosure clock.",
                    "sensory_perceptions": {
                        "sight": "Grey winter light across the frosted blue ridge beyond Galloway's small window.",
                        "hearing": "Clara quietly tallying tomorrow's Quorum arrival times.",
                        "touch_and_kinesthetics": "Heavy wool coat buttons clicking cleanly beneath her fingers.",
                        "smell": "Rusty heat and crisp winter wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in her scorched glasshouse Thanksgiving night swearing nobody would break her grandfather's work."],
                    "emotions": {
                        "surface_emotion": "Cool, armored precision",
                        "hidden_underlying_emotion": "Tight, fierce focus facing seventy-four hours with zero illusions left",
                    },
                    "needs": ["Prepare for Friday's Quorum and Saturday's chancery clean-hands hearing without waiting on federal prosecutors"],
                    "intentions": "Accept the blow cleanly and refocus the room onto Friday's Seaboard Quorum and Saturday's chancery court.",
                    "internal_monologue": "Good. Better to know Thursday afternoon that federal prosecutors will not lift a finger until Monday than waste Friday praying for sirens. Tomorrow we face six coastal custodians, and Saturday we face Fletcher on clean hands.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_grant_whitaker",
                    "entity_type": "human",
                    "unconscious_effects": "Patrician confidence checking off three quiet Richmond phone calls before his Friday convoy departs.",
                    "whole_life_pressure": "Finalizing Dominion's $680M watershed securitization syndicate sheet ahead of Monday's closing bell.",
                    "sensory_perceptions": {
                        "sight": "Four polished black SUVs idling cleanly outside Dominion Clearinghouse's Richmond portico.",
                        "hearing": "Hannah Greer confirming Charleston's Victor Delacroix accepted 6:00 PM Friday sherry at the Blue Ridge Inn.",
                        "touch_and_kinesthetics": "Brushed silver vervain thermos tucked neatly into his leather valise.",
                        "smell": "Fine leather, vervain tisane, and cold Richmond exhaust.",
                        "taste": "Mild herbal vervain.",
                    },
                    "triggered_memories": ["Hearing his grandfather Horace Whitaker describe the 1864 coastal wharf notes as 'patience paid in stone.'"],
                    "emotions": {
                        "surface_emotion": "Measured, urbane certainty",
                        "hidden_underlying_emotion": "Cold irritation that a county reporter found his grandfather's 1864 Treasury sheet",
                    },
                    "needs": ["Lock Charleston and Annapolis into his Six-Coast Safe-Harbor Stipulation Friday evening before Isabel prints anything further"],
                    "intentions": "Roll his private convoy into Bramwell Crossing tomorrow afternoon and sever Halvorsen Manor cleanly.",
                    "internal_monologue": "Richmond's Chief Deputy bought us an uninterrupted weekend, Hannah has Alderbrook's Sunday sale docketed, and Victor Delacroix is coming for sherry at six tomorrow. By Saturday breakfast, Bramwell Crossing stands completely alone.",
                    "offscreen_activity": "Confirms Friday's 6:00 PM private Blue Ridge Inn sherry meeting with Charleston's Victor Delacroix and Annapolis's Margaret Fenwick while assembling his four-SUV convoy in Richmond.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. GALLOWAY'S BLUE RIDGE FIELD OFFICE - AFTERNOON\n\n"
                "Steam hisses softly from the cast-iron radiator. INVESTIGATOR GALLOWAY stands over his scarred metal desk beside JULIAN BROOKS, CLARA, VIVIENNE HARGRAVE, and Damian as a tinny federal voice finishes speaking over the landline speaker.\n\n"
                "FEDERAL EXAMINER (V.O.)\n"
                "Preliminary stroke analysis confirms a ninety-eight-point-four-percent match between the G-W initials on Tidewater Reserve's fifteen-thousand-dollar clearing memo and Grant Whitaker's twenty-nineteen Dominion charter signatures. However, Richmond's Chief Deputy U.S. Attorney has placed a formal supervisory seal on any arrest warrant until Monday nine AM, pending open-court federal review of the impounded Fourth Seal chain. Under federal seal, Investigator, nothing leaves your office early.\n\n"
                "Galloway slams the black handset down hard onto its cradle, rattling his stoneware coffee mug. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    50,
                    {
                        "location": "galloway_blue_ridge_office",
                        "emotional": "scarred_incorruptible_resolve -> incandescent_institutional_grit",
                        "knowledge_gained": "98_4_percent_gw_handwriting_match_sealed_until_monday_by_us_attorney",
                    },
                    "Galloway learns Richmond's lab confirmed a 98.4% stroke match on Grant Whitaker's initials yet federal supervisors froze arrest authorization until Monday morning",
                )
                + "\n\n"
                "JULIAN BROOKS\n"
                "In strict federal procedure, Martin, a supervisory seal before unsealing disputed escrow evidence is technically standard when a clearinghouse chair sits on federal advisory panels.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Do not read me polite textbook caveats for men who play weekend golf with clearinghouse chairmen, Julian! Ninety-eight-point-four percent on a felony bribery wire, a sworn arson confession from Dean Carver, and Richmond's Chief Deputy just gifted Grant Whitaker a golden pass to occupy Main Street all weekend while Dr. Hargrave's foreclosure clock runs out Sunday afternoon! "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_dominion_federal_preemption_stay",
                    50,
                    {
                        "activation_status": "active",
                        "intensity_level": "federal_arrest_frozen_until_monday_weekend_crucible_locked",
                    },
                    "Richmond U.S. Attorney weekend seal prevents trg_dominion_federal_preemption_stay's criminal RICO collapse before Monday morning",
                    trigger_id="trg_dominion_federal_preemption_stay",
                )
                + "\n\n"
                "JULIAN BROOKS\n"
                "Fair enough, Martin. I am not defending Richmond. What I can lock down right now is Goochland's state fire marshal countersigning my M-nineteen gas-chromatography chain under official Virginia State Police seal before Saturday morning, so Hannah Greer cannot attack my field work in chancery.\n\n"
                "VIVIENNE HARGRAVE buttons her dark wool coat crisply to her throat, wholly composed.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Better to learn Thursday afternoon that federal cavalry is staying home than waste Friday praying for blue lights. We still hold Horace Whitaker's eighteen sixty-four brokerage lien, and Saturday afternoon Magistrate Fletcher hears our clean-hands motion.\n\n"
                "CLARA\n"
                "And Clerk Hollis certified every page of Vault One's eighteen sixty-four accession register spotless at eight this morning, closing Greer's paperwork trap cleanly. Twenty-five hours from now, six coastal custodians and Grant Whitaker's entire Richmond convoy hit Bramwell Crossing at the exact same hour. We meet both of them standing up."
            )
        },
        "player_handoff": {
            "active_dilemma": "Richmond's lab confirmed a 98.4% match pinning the $15,000 Hendricks bribery wire to Grant Whitaker, YET the Deputy U.S. Attorney sealed arrest authorization until Monday 9:00 AM—meaning Bramwell must survive Friday's Blue Ridge Convoy, the hostile Seaboard Quorum, and Sunday's Alderbrook foreclosure with zero federal rescue.",
            "prompt": "Fast-forward twenty-four hours and fifty minutes to 3:20 PM Friday afternoon on frosted Main Street opposite the Blue Ridge Inn as four black Richmond SUVs pull into the Inn's lot under Acting Sheriff Cole Harlan's steady eye and Grant Whitaker steps out onto the stone porch holding his silver vervain thermos.",
        },
    }

    return [
        (move_97, beat_97),
        (move_98, beat_98),
        (move_99, beat_99),
        (move_100, beat_100),
    ]


def _build_chunk_9_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 101-104 (Black Sedans on Main Street, Six Seals at the Long Table, Sherry and Safe Harbor, The Scar and the Hinge)."""

    # =========================================================================
    # BEAT 101: Black Sedans on Main Street (Friday, Dec 4, 2026 | 3:20 PM)
    # =========================================================================
    move_101 = (
        "Twenty-four hours and fifty minutes later at three-twenty Friday afternoon on "
        "frosted Main Street opposite the Blue Ridge Inn, I walk unhurriedly beside "
        "unshielded Clara and Vivienne past Acting Sheriff Cole Harlan's parked county "
        "cruisers while four black Richmond SUVs crowd the Inn's stone drive. Stopping "
        "cleanly on the public brick sidewalk with both hands tucked into my wool coat "
        "pockets as Mayor Odom stands firm beside Harlan refusing private street barricades, "
        "I meet Grant Whitaker's patrician gaze across the iron fence while Hannah Greer "
        "steps down the Inn's front stairs carrying leather federal binders."
    )
    beat_101 = {
        "turn_metadata": {
            "beat_id": 101,
            "scene_title": "Black Sedans on Main Street",
            "location_id": "loc_blue_ridge_inn_exterior",
            "in_world_timestamp": "2026-12-04T15:20:00Z",
            "in_world_day_label": "Friday, Dec 4, 2026 | 3:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "24 hours 50 minutes",
            "calendar_check": "Advances monotonically +24h 50m from Thursday 2026-12-03T14:30:00Z to Friday 2026-12-04T15:20:00Z; grounded on Main Street outside the Blue Ridge Inn.",
            "why_cut_here": "Brings Grant Whitaker's private Blue Ridge Convoy physically into Bramwell Crossing on Friday afternoon, reunites Season 1's Mayor Odom and Acting Sheriff Harlan holding county law with zero intimidation, and drops Whitaker's velvet bombshell (Charleston's Victor Delacroix and Annapolis's Margaret Fenwick already accepted 6:00 PM private sherry inside the Inn) right before the 4:45 PM Seaboard Quorum opens.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Grant Whitaker wants to project total institutional inevitability on Main Street and rattle Clara and Vivienne ahead of the 4:45 PM Quorum; Mayor Odom and Acting Sheriff Harlan want Whitaker's private Richmond security confined strictly inside the Inn's private lot.",
                    "what_if_they_fail": "If Whitaker intimidates local officials or provokes Damian into an impulsive display on Main Street, Dominion gains immediate federal cause to invoke Clause Six.",
                    "why_now": "3:20 PM Friday: 85 minutes before Article Nine's six-custodian Seaboard Quorum convenes inside Founders' Archive.",
                },
                "value_charge_flip": "town_ground: home_turf -> occupied_chessboard",
                "active_opposition_and_clock": "Grant Whitaker's four-SUV private security convoy + 85 minutes to Quorum opening + 48 hours to Sunday's Alderbrook foreclosure.",
                "someone_behaves_badly": "Grant Whitaker raises his brushed silver vervain thermos in a mock polite toast across the iron fence to Damian and casually asks Vivienne whether she packed boxes for Alderbrook's east wing before Sunday afternoon.",
            },
            "core_problem": "Bramwell Crossing belongs lawfully to its citizens—Mayor Odom and Acting Sheriff Harlan refuse to bend an inch—yet Grant Whitaker legally bought every bed in the Blue Ridge Inn and already invited two key coastal custodians into his private parlor.",
            "pressure_and_dilemma": "Confronting Whitaker's convoy aggressively plays straight into Greer's hands; letting him wine and dine Charleston and Annapolis unchallenged risks losing the Quorum vote by midnight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Grant Whitaker visibly carries his silver vervain thermos in daylight while Clara stands completely unshielded on the public brick sidewalk.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised on Main Street despite Whitaker's barbed provocation.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Mayor Odom explicitly cites the 312-acre municipal waterworks endowment while refusing private street closures for Dominion's convoy.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Whitaker knows federal prosecutors froze arrest action over the weekend, letting him stand openly on Main Street.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "All six sister Eastern Seaboard sanctuary custodians have landed in Bramwell County ahead of the 4:45 PM Article Nine sitting.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "The Fourth Seal box stays locked in Richmond federal escrow until Monday Dec 7.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Two days and eight hours left until Monday Dec 7 midnight.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "Hannah Greer carries Dominion's Six-Coast Safe-Harbor Stipulation binders straight into the Blue Ridge Inn for tonight's private lobbying.",
                },
            ],
            "who_knows_what": {
                "npc_grant_whitaker": {
                    "knows": [
                        "His four-SUV convoy holds every room at the Blue Ridge Inn cleanly under private contract",
                        "Victor Delacroix (Charleston) and Margaret Fenwick (Annapolis) accepted his 6:00 PM private sherry invitation immediately after the 4:45 PM Quorum opening",
                    ],
                    "falsely_believes": [
                        "Isabel Morales's Treasury microfiche discovery only touches Thomas Hargrave's Goochland foundry and will not alarm Annapolis or Charleston"
                    ],
                    "hides": [
                        "Quiet vigilance scanning Damian's face across the iron fence for any sign of old nineteenth-century volatility"
                    ],
                    "must_not_know": [
                        "That Julian Brooks already matched CHS-14 and ANN-09 on Horace Whitaker's ledger to Charleston Wharf 14 and Annapolis Dock 9"
                    ],
                },
                "npc_mayor_odom": {
                    "knows": [
                        "Grant Whitaker's Richmond security team demanded Main Street traffic barricades and reserved municipal curb lanes around the Blue Ridge Inn",
                        "Acting Sheriff Harlan and her town council refused completely, keeping Bramwell Crossing's streets open to every resident",
                    ],
                    "falsely_believes": [
                        "Whitaker is simply another wealthy Richmond bond predator trying the same playbook Catherine Caldwell tried in Season 1"
                    ],
                    "hides": [
                        "Fierce local pride standing shoulder-to-shoulder with Clara Reid and Acting Sheriff Harlan"
                    ],
                    "must_not_know": [
                        "Supernatural history behind the Halvorsens or the arriving Seaboard custodians"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "Whitaker's eight private security contractors carry licensed Virginia concealed permits and zero county authority beyond the Inn's curb",
                        "Two unmarked county cruisers stay parked visibly across Main Street logging every arrival on Channel One",
                    ],
                    "falsely_believes": [
                        "Martin Galloway's state arson warrant will catch up to Whitaker by Monday morning at latest"
                    ],
                    "hides": [
                        "Dry small-county satisfaction watching Richmond bodyguards realize nobody here jumps when they snap their fingers"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian Halvorsen"
                    ],
                },
            },
            "cause_and_effect": "Beat 100 (Richmond's Deputy U.S. Attorney froze arrest authorization until Monday) -> Because Grant Whitaker arrives unopposed with four black SUVs to occupy the Blue Ridge Inn while Harlan and Mayor Odom hold Main Street lawfully -> Whitaker reveals his 6:00 PM private sherry session with Charleston and Annapolis right before the 4:45 PM Seaboard Quorum opens.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_mayor_odom",
                    "obvious_cliche_reaction": "Cower before a billionaire's convoy or make a cheesy inspirational speech.",
                    "original_chosen_reaction": "Cite Bramwell's municipal parking ordinance with crisp Southern frost and inform Whitaker's head of security that blocking one fire hydrant on Main Street gets a ninety-thousand-dollar Richmond SUV towed to Mill Creek.",
                    "new_light_reframe": "Grounds the town's Season 1 civic backbone in hilarious, razor-sharp municipal reality.",
                    "voice_fingerprint_check": "Crisp, practical small-town mayor cadence.",
                },
                {
                    "character_id": "npc_grant_whitaker",
                    "obvious_cliche_reaction": "Threaten violence openly in the street.",
                    "original_chosen_reaction": "Compliment Mayor Odom's municipal vigor smoothly, raise his silver vervain thermos in an urbane nod to Damian, and casually mention that Victor Delacroix and Margaret Fenwick prefer dry oloroso sherry at six.",
                    "new_light_reframe": "Makes Whitaker chilling precisely because he fights with hotel keys, leather binders, and sherry glasses.",
                    "voice_fingerprint_check": "Silky, patrician old-Richmond irony.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant recognition of the bitter herbal scent drifting faintly off Whitaker's silver thermos across twelve feet of crisp winter air.",
                    "whole_life_pressure": "Eighty-five minutes before six skeptical coastal custodians take their seats at Founders' Archive.",
                    "sensory_perceptions": {
                        "sight": "Four mirror-black SUVs crowding the Inn's gravel lot, Mayor Odom's red wool scarf crisp beside Harlan's silver star, and Whitaker's tailored cashmere coat on the stone steps.",
                        "hearing": "Heavy SUV tailgates thumping shut and Whitaker's cultured drawl carrying cleanly across the iron fence.",
                        "touch_and_kinesthetics": "Cold December breeze bracing against his cheeks while his hands stay warm inside his coat pockets.",
                        "smell": "Diesel exhaust, frost, pine smoke, and faint vervain tisane.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": [
                        "Watching Catherine Caldwell's black sedan pull onto this exact Main Street block a month ago."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, amused poise",
                        "hidden_underlying_emotion": "Sharp alert focus noting Whitaker just told them the exact 6:00 PM room and guest list",
                    },
                    "needs": ["Keep Main Street spotless and walk calmly into Founders' Archive at 4:45 PM"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_grant_whitaker",
                    "entity_type": "human",
                    "unconscious_effects": "Lifelong boardroom dominance savoring the visual theater of occupying every suite in his rival's hometown.",
                    "whole_life_pressure": "Hannah Greer's text warning him Isabel Morales has not printed anything since Wednesday—meaning the Chronicle is sitting on something for Sunday.",
                    "sensory_perceptions": {
                        "sight": "Damian Halvorsen wholly unruffled beside unshielded Clara Reid and steely Vivienne Hargrave across the iron fence.",
                        "hearing": "Mayor Odom laying down Main Street towing ordinances without blinking.",
                        "touch_and_kinesthetics": "Warm brushed silver thermos steady against his leather-gloved palm.",
                        "smell": "Cold mountain pine and mild herbal tisane.",
                        "taste": "Vervain tea.",
                    },
                    "triggered_memories": ["Standing on Charleston's Battery with Victor Delacroix's father thirty years ago discussing coastal trust law."],
                    "emotions": {
                        "surface_emotion": "Urbane, patrician amusement",
                        "hidden_underlying_emotion": "Cold respect noting Damian did not take the bait for a single second",
                    },
                    "needs": ["Unsettle Vivienne over Sunday's foreclosure and signal to Bramwell that Charleston and Annapolis are already on his calendar tonight"],
                    "intentions": "Drop the 6:00 PM sherry meeting effortlessly and step inside the Inn like a landlord.",
                    "internal_monologue": "An unbothered mountain mayor, a county sheriff who logs every bumper, and a vampire who refuses to lose his temper in public. Refreshing. Let us see how calm they look once Victor Delacroix tables severance at four-forty-five.",
                },
                {
                    "character_id": "npc_mayor_odom",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce town-hall pride refusing to let a second Richmond billionaire treat Bramwell Crossing like a private annex.",
                    "whole_life_pressure": "Town council budget vote on waterworks winterizing sits on her desk at 5:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Four oversized black SUVs hogging every parking bay in front of the historic inn.",
                        "hearing": "Harlan's radio murmuring quiet patrol updates from the courthouse corner.",
                        "touch_and_kinesthetics": "Warm wool gloves clasped firmly in front of her coat.",
                        "smell": "Cold exhaust and woodsmoke from Main Street chimneys.",
                        "taste": "Mint lozenge.",
                    },
                    "triggered_memories": ["Standing at Town Hall in Season 1 Beat 58 watching Bramwell's teachers make payroll after the 312-acre deed signed."],
                    "emotions": {
                        "surface_emotion": "Crisp, hospitable steel",
                        "hidden_underlying_emotion": "Unbending anger at wealthy outsiders thinking money buys municipal streets",
                    },
                    "needs": ["Make clear to Whitaker and Greer that Bramwell Crossing's streets stay under lawful county control all weekend"],
                    "intentions": "Draw the municipal boundary cleanly with Harlan beside her.",
                    "internal_monologue": "Buy every mattress at the Blue Ridge Inn if you please, Mr. Whitaker. You still do not own one inch of brick sidewalk in this town.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold fury held impeccably behind aristocratic Tidewater posture as Whitaker needles her about Alderbrook.",
                    "whole_life_pressure": "Forty-eight hours left until Sunday's foreclosure sale unless tomorrow's chancery motion holds.",
                    "sensory_perceptions": {
                        "sight": "Hannah Greer carrying embossed Dominion binders up the Inn's porch steps behind Grant Whitaker.",
                        "hearing": "Whitaker's dry remark about packing boxes for Alderbrook's east wing.",
                        "touch_and_kinesthetics": "Fingers steady inside her dark leather gloves.",
                        "smell": "Cold winter frost and faint diesel.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Seeing her father's portrait staring down from Alderbrook's charred east hallway."],
                    "emotions": {
                        "surface_emotion": "Glacial Tidewater poise",
                        "hidden_underlying_emotion": "Surgical readiness to face Whitaker across chancery court tomorrow",
                    },
                    "needs": ["Answer Whitaker's jab with razor calm without giving away Isabel's Charleston/Annapolis proof"],
                    "intentions": "Remind Whitaker sharply that Monday morning's federal lab seal lifts soon enough.",
                    "internal_monologue": "Enjoy your dry oloroso sherry tonight, Grant. Wait until Margaret Fenwick reads your grandfather's Annapolis dock number.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp institutional vigilance arranging six brass nameplates along Founders' Archive's long oak table.",
                    "whole_life_pressure": "Zero official Baltimore title until Monday's board review—holding the room purely by Article Nine procedure and personal stature.",
                    "sensory_perceptions": {
                        "sight": "Six coastal seal folders aligned cleanly beside Clara's Vault One steel door.",
                        "hearing": "First arriving custodians stepping up the Archive's marble stairs.",
                        "touch_and_kinesthetics": "Cool oak table edge steady beneath her fingertips.",
                        "smell": "Beeswax, old rag paper, and winter wool.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Chairing her first six-state Chesapeake Registry convocation fifteen years ago."],
                    "emotions": {
                        "surface_emotion": "Immaculate formal command",
                        "hidden_underlying_emotion": "Sharp anticipation bracing for Victor Delacroix's opening move",
                    },
                    "needs": ["Seat all six arriving custodians cleanly under Article Nine verification before 4:45 PM"],
                    "intentions": "Open the Emergency Seaboard Charter Quorum on the dot without letting Delacroix hijack the gavel.",
                    "internal_monologue": "Victor Delacroix arrived twenty minutes early with a prepared severance draft in his briefcase. Good. Let him put his terms on the public table where Annapolis, Cape May, and Savannah can weigh them.",
                    "offscreen_activity": "Verifies hereditary vervain-steeped standing and official 1864 seal credentials for all six arriving Eastern Seaboard custodians inside Founders' Archive Reading Room.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. BLUE RIDGE INN - AFTERNOON\n\n"
                "Four mirror-black Richmond SUVs crowd the Inn's gravel lot. ACTING SHERIFF HARLAN and MAYOR ODOM stand firm on the public brick sidewalk beside Damian, CLARA, and VIVIENNE HARGRAVE while GRANT WHITAKER pauses on the stone steps holding his brushed silver vervain thermos ahead of HANNAH GREER.\n\n"
                "MAYOR ODOM\n"
                "Welcome to Bramwell Crossing, Mr. Whitaker. Feel free to rent every brass bed inside the Blue Ridge Inn, since private innkeepers love winter business. Just instruct your Richmond security drivers cleanly: Main Street belongs to the town, our waterworks endowment stays untouchable, and any black SUV blocking a municipal hydrant gets towed straight to Mill Creek at your expense. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_mayor_odom",
                    25,
                    {
                        "location": "blue_ridge_inn_exterior",
                        "emotional": "fierce_civic_vindication -> stalwart_municipal_backbone",
                    },
                    "Mayor Odom refuses Grant Whitaker's request for private street barricades and upholds Main Street law alongside Acting Sheriff Harlan",
                )
                + "\n\n"
                "ACTING SHERIFF HARLAN\n"
                "Two county cruisers stay parked right across the curb on Channel One all weekend, Chairman. Your private security permits stop cleanly at that iron fence.\n\n"
                "GRANT WHITAKER lifts his brushed silver thermos in an urbane, unhurried nod across the wrought iron. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_grant_whitaker",
                    50,
                    {
                        "location": "blue_ridge_inn_exterior",
                        "emotional": "cultured_patrician_certainty -> urbane_occupying_command",
                    },
                    "Grant Whitaker arrives in Bramwell Crossing with his four-SUV convoy occupying the Blue Ridge Inn",
                )
                + "\n\n"
                "GRANT WHITAKER\n"
                "Admirable civic spirit, Mayor, Sheriff; my drivers will respect every inch of your paint. Good afternoon, Mr. Halvorsen, Miss Reid. And Vivienne, I do hope you managed to pack your late father's botanical journals out of Alderbrook's west wing ahead of Sunday's four PM sheriff sale. Hannah filed the final Goochland posting before lunch.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Save your estate tips for Monday morning, Grant, when Richmond's federal seal finally lifts off your clearing memo. We will see you in Magistrate Fletcher's chancery courtroom tomorrow afternoon.\n\n"
                "GRANT WHITAKER\n"
                "By all means, Vivienne; Hannah enjoys Saturday hearings. Do excuse us now. After your four-forty-five archive assembly adjourns, Charleston's Victor Delacroix and Annapolis's Margaret Fenwick are joining me inside the parlor at six sharp for dry oloroso sherry and a civilized conversation about keeping federal receivers off six other historic harbors. Good luck holding that table together, Damian.\n\n"
                "CLARA watches Whitaker and Greer vanish smoothly through the Inn's oak doors, glancing calmly toward Damian.\n\n"
                "CLARA\n"
                "Forty-five minutes to Founders' Archive, and Grant Whitaker just handed us his exact guest list for six o'clock. Let us go meet six coastal custodians before he pours their sherry."
            )
        },
        "player_handoff": {
            "active_dilemma": "Grant Whitaker's four-SUV convoy now occupies the Blue Ridge Inn, Greer pushed Alderbrook's sheriff sale onto Goochland's Sunday 4:00 PM docket, and Whitaker casually confirmed Charleston's Victor Delacroix and Annapolis's Margaret Fenwick are meeting him for private sherry at 6:00 PM.",
            "prompt": "Fast-forward one hour and twenty-five minutes to 4:45 PM Friday inside Founders' Archive Reading Room as suspended Chief Registrar Eleanor Marsh convenes all six arriving Eastern Seaboard sanctuary custodians—and Charleston's Victor Delacroix immediately tables a formal Article Nine Severance Motion against Bramwell Crossing.",
        },
    }

    # =========================================================================
    # BEAT 102: Six Seals at the Long Table (Friday, Dec 4, 2026 | 4:45 PM)
    # =========================================================================
    move_102 = (
        "One hour and twenty-five minutes later at four-forty-five Friday afternoon inside "
        "Founders' Archive Reading Room with Vault One's steel door locked cleanly behind "
        "Clerk Hollis's counter, I stand quietly beside Henrik along the oak gallery bench "
        "with open hands and zero compulsion as Eleanor Marsh calls all six arriving Eastern "
        "Seaboard sanctuary custodians to order. Watching Charleston's Victor Delacroix "
        "unclasp a thick leather portfolio beside Annapolis's Margaret Fenwick, Cape May's "
        "Thomas Okafor, and Savannah's Lydia Brennan, every single one carrying the sharp "
        "herbal edge of hereditary vervain, I listen steadily as Delacroix moves to put "
        "Bramwell Crossing on a forty-eight-hour severance ballot."
    )
    beat_102 = {
        "turn_metadata": {
            "beat_id": 102,
            "scene_title": "Six Seals at the Long Table",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2026-12-04T16:45:00Z",
            "in_world_day_label": "Friday, Dec 4, 2026 | 4:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 25 minutes",
            "calendar_check": "Advances monotonically +1h 25m from Friday 2026-12-04T15:20:00Z to 2026-12-04T16:45:00Z; grounded inside Founders' Archive Reading Room.",
            "why_cut_here": "Formally plants NEW TRIGGER 1 (`trg_seaboard_quorum_censure_accord`) with explicit activation conditions (4-of-6 severance vote by Sunday 6:00 PM), scope exceptions (312-acre municipal endowment untouchable; unsealed federal criminal indictment suspends ballot; abstentions count against severance), and hard invariants (all six coastal custodians vervain-shielded; zero Halvorsen compulsion permitted; Clara and Vivienne hold equal uncoerced witness standing).",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Charleston's Victor Delacroix and Annapolis's Margaret Fenwick want a formal 4-of-6 Quorum Severance Rule docketed immediately so the six coastal trusts can isolate Bramwell Crossing and negotiate safe harbor with Dominion; Cape May's Thomas Okafor and Savannah's Lydia Brennan want genuine documentary verification before casting any ballot.",
                    "what_if_they_fail": "If 4 of the 6 custodians vote to sever Bramwell Crossing on Sunday afternoon, Bramwell loses interstate Registry protection permanently and Eleanor Marsh's Baltimore removal becomes final.",
                    "why_now": "4:45 PM Friday: Article Nine's Emergency Quorum sits officially in session with Sunday's 2:15 PM roll call locked onto the calendar.",
                },
                "value_charge_flip": "seaboard_quorum: neutral_assembly -> formal_severance_tribunal",
                "active_opposition_and_clock": "Sunday 2:15 PM Seaboard Quorum roll-call ballot (`trg_seaboard_quorum_censure_accord`, 45.5h remaining) + Whitaker's 6:00 PM Blue Ridge Inn sherry lobbying.",
                "someone_behaves_badly": "Victor Delacroix interrupts Eleanor Marsh cleanly, reminding the room with silk Lowcountry bluntness that a suspended Baltimore registrar holds no gavel here and that Charleston did not fly north in December sleet to drown for one Halvorsen house.",
            },
            "core_problem": "The six sister Eastern Seaboard sanctuaries are not sentimental allies; they are centuries-old survival institutions terrified that Bramwell Crossing's December 7 sunset clause will bring Grant Whitaker's federal receivers down onto their own historic ports.",
            "pressure_and_dilemma": "Fighting Delacroix with rhetoric fails instantly against seasoned coastal attorneys; Bramwell must survive 48 hours of ruthless scrutiny by proving Dominion threatens ALL seven charters AND passing a live unshielded restraint audit.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "firing",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "All six coastal custodians confirm hereditary vervain-steeped blood at the door while Clara Reid stands openly unshielded by free choice—a stark contrast that alarms Fenwick and fascinates Okafor.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero Halvorsen compulsion exercised; Okafor and Brennan explicitly request an unannounced Friday night threshold audit of Halvorsen Manor.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Bramwell's 312-acre municipal endowment remains explicitly untouchable even under Delacroix's Severance Motion.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Vivienne discloses both Alderbrook's arson and Edmund's 2019 $4.2M Dominion default openly on the Quorum table, stealing Whitaker's ambush.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "COLLISION: Marsh's Article Nine summons now collides directly with Delacroix's Severance Motion—if Bramwell is severed, Marsh's Baltimore suspension becomes permanent removal.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Delacroix cites the U.S. Marshal impound of the Fourth Seal box as prime evidence that Bramwell has already lost control of its covenant.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Fenwick cites Evelyn Reid's unique Dec 7 midnight sunset clause as the exact legal fissure exposing the entire seven-charter Registry.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "COLLISION: Dominion's 1871 preemption threat is the exact lever driving Charleston and Annapolis to consider trading Bramwell for safe harbor.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "NEW TRIGGER 1 PLANTED: Formal Article Nine Severance & Censure Rule docketed for Sunday afternoon roll call—4-of-6 vote severs Bramwell permanently unless Bramwell proves seven-charter fidei commissum conflict and passes unshielded restraint audit.",
                },
            ],
            "who_knows_what": {
                "npc_victor_delacroix": {
                    "knows": [
                        "U.S. Marshals hold Bramwell's Fourth Seal box in federal escrow and Dominion holds a 5-day foreclosure notice on Alderbrook Hall",
                        "Grant Whitaker promised Charleston and Annapolis a written Six-Coast Safe-Harbor Stipulation at 6:00 PM tonight if Bramwell is formally severed",
                    ],
                    "falsely_believes": [
                        "Dominion Clearinghouse has zero historical claim against Charleston Harbor Wharf 14"
                    ],
                    "hides": [
                        "Cold relief hoping to close a clean 4-of-6 vote by Sunday afternoon and fly home before federal lawyers ever read Charleston's 1864 trust books"
                    ],
                    "must_not_know": [
                        "That Isabel and Julian Brooks already matched CHS-14 on Horace Whitaker's 1864 Treasury ledger to Charleston Wharf 14"
                    ],
                },
                "npc_margaret_fenwick": {
                    "knows": [
                        "Evelyn Reid's Dec 7 midnight sunset clause makes Bramwell Crossing uniquely exposed compared to Annapolis",
                        "Clara Reid stands completely unshielded by free choice—an astonishing breach of coastal custodian protocol",
                    ],
                    "falsely_believes": [
                        "Annapolis Dock Nine is completely outside Dominion Clearinghouse's 1864 paper trail"
                    ],
                    "hides": [
                        "Genuine reluctant respect for Eleanor Marsh mixed with fierce senator's duty to protect Maryland's harbor trust first"
                    ],
                    "must_not_know": [
                        "That Clara is carrying a laminated photostat of Horace Whitaker's ANN-09 Annapolis Dock Nine brokerage side-note"
                    ],
                },
                "npc_thomas_okafor": {
                    "knows": [
                        "Vivienne Hargrave just disclosed Edmund's 2019 $4.2M Dominion default openly before anyone could spring it on her",
                        "Delacroix's haste to cut a side deal with a Richmond clearinghouse chair smells rushed",
                    ],
                    "falsely_believes": [
                        "Inspecting Halvorsen Manor personally tonight will reveal whether Damian and Henrik are genuinely reformed or playing a long game"
                    ],
                    "hides": [
                        "Quiet curiosity about why a twenty-five-year-old archivist chose to lock her own vervain locket away in Vault Two"
                    ],
                    "must_not_know": [
                        "Details of Damian and Clara's personal history from Season 1 beyond the public court filings"
                    ],
                },
                "npc_lydia_brennan": {
                    "knows": [
                        "Delacroix's Severance Motion requires 4 of 6 signed public roll-call ballots with abstentions counting against severance",
                        "She and Okafor hold the swing lever to inspect Halvorsen Manor's threshold tonight before taking a stance",
                    ],
                    "falsely_believes": [
                        "Even if Bramwell proves honest intent, Sunday's $4.2M foreclosure will crush Alderbrook Hall anyway"
                    ],
                    "hides": [
                        "Sharp architectural respect noticing how cleanly Clara maintains Vault One's archive"
                    ],
                    "must_not_know": [
                        "That Halvorsen Manor plans to post a $1.8M liquid escrow surety bond tomorrow"
                    ],
                },
            },
            "cause_and_effect": "Beat 101 (Whitaker occupied the Blue Ridge Inn and revealed his 6:00 PM sherry invitation) -> Because Victor Delacroix convenes the Article Nine Quorum by tabling a formal 4-of-6 Severance Motion backed cautiously by Margaret Fenwick -> `trg_seaboard_quorum_censure_accord` enters live force with a 45.5-hour clock to Sunday's roll call while Cape May and Savannah demand a direct Friday-night inspection of Halvorsen Manor.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_victor_delacroix",
                    "obvious_cliche_reaction": "Act like a cartoon villain shouting insults at vampires.",
                    "original_chosen_reaction": "Speak like a razor-sharp Charleston maritime partner cutting a distressed subsidiary off a balance sheet: polite, lethal, grounded in real harbor survival.",
                    "new_light_reframe": "Makes the Quorum's division feel painfully plausible and adult.",
                    "voice_fingerprint_check": "Polished Lowcountry corporate-trust precision.",
                },
                {
                    "character_id": "npc_thomas_okafor",
                    "obvious_cliche_reaction": "Immediately take Damian's side out of kindness.",
                    "original_chosen_reaction": "Refuse both Delacroix's rush and Bramwell's charm equally, demanding an unannounced threshold visit to Halvorsen Manor tonight alongside Lydia Brennan so they can judge the house with their own eyes.",
                    "new_light_reframe": "Turns Okafor and Brennan into formidable, earned swing arbiters.",
                    "voice_fingerprint_check": "Calm, grounded Delaware Bay maritime historian weight.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Six distinct streams of hereditary vervain humming across the oak reading table, met with completely steady posture.",
                    "whole_life_pressure": "Forty-five hours until Sunday's Quorum roll call and seventy minutes until Whitaker's 6:00 PM sherry pours.",
                    "sensory_perceptions": {
                        "sight": "Six coastal brass seals aligned along the polished reading table, Delacroix's crisp charcoal wool suit, Fenwick's silver-rimmed glasses, and Okafor's watchful dark eyes.",
                        "hearing": "Delacroix sliding his formal Article Nine Severance Motion cleanly across oak.",
                        "touch_and_kinesthetics": "Hands open and relaxed on the bench rail beside Henrik's scarred left shoulder.",
                        "smell": "Six sharp traces of steeped coastal vervain, old rag paper, and winter wool.",
                        "taste": "Dry library air.",
                    },
                    "triggered_memories": [
                        "Sitting across from Eleanor Marsh in Beat 68 realizing the Registry had guarded seven quiet houses for a century and a half."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, unbothered assessment",
                        "hidden_underlying_emotion": "Sharp strategic respect recognizing Fenwick and Okafor can be moved by real proof, not theatrics",
                    },
                    "needs": ["Let Clara and Vivienne establish clean witness footing and prepare to puncture Whitaker's sherry meeting at 6:50 PM"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_victor_delacroix",
                    "entity_type": "human",
                    "unconscious_effects": "Generational Charleston caution prioritizing six coastal ports over one exposed mountain county.",
                    "whole_life_pressure": "Charleston's port authority meets Tuesday morning; he cannot return south with federal receivers sniffing around Wharf Fourteen.",
                    "sensory_perceptions": {
                        "sight": "Eleanor Marsh sitting without her Baltimore gavel beside an unshielded twenty-five-year-old archivist and two century-old Halvorsens.",
                        "hearing": "Vivienne Hargrave calmly disclosing her father's defaulted 2019 $4.2M Dominion mortgage before he can even ask.",
                        "touch_and_kinesthetics": "Heavy fountain pen poised calmly above his Article Nine motion sheet.",
                        "smell": "Old vellum, lemon polish, and faint winter vervain.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["His father warning him in 1998 never to tie Charleston's charter to a house that draws federal courtrooms."],
                    "emotions": {
                        "surface_emotion": "Urbane, clinical firmness",
                        "hidden_underlying_emotion": "Mild surprise at Vivienne's blunt candor, quickly folded into tighter legal urgency",
                    },
                    "needs": ["Lock the formal 4-of-6 Severance Rule onto the Quorum calendar before heading to Whitaker's 6:00 PM sherry meeting"],
                    "intentions": "Establish the exact terms of `trg_seaboard_quorum_censure_accord` cleanly on the record.",
                    "internal_monologue": "Candid of Dr. Hargrave to admit the twenty-nineteen default herself, yet candor does not pay four point two million dollars by Sunday. Lock the four-of-six severance rule onto the calendar now, hear Whitaker's safe-harbor stipulation at six, and cut Bramwell cleanly.",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Former state senator's instinct weighing institutional risk coldly without personal malice.",
                    "whole_life_pressure": "Three Maryland preservation trustees texted her twice since lunch asking whether Dominion's preemption suit touches Annapolis.",
                    "sensory_perceptions": {
                        "sight": "Clara Reid's steady bare throat with zero locket and Vault One's steel door bolted behind Clerk Hollis.",
                        "hearing": "Delacroix's clipped legal cadence reading Article Nine Section Four.",
                        "touch_and_kinesthetics": "Cool tortoise-shell reading glasses resting against her fingertips.",
                        "smell": "Cedar archive shelves and damp wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Negotiating Maryland harbor zoning bills in Annapolis against corporate bankers who never gave anything away free."],
                    "emotions": {
                        "surface_emotion": "Measured, skeptical gravity",
                        "hidden_underlying_emotion": "Real unease at trusting Grant Whitaker even while leaning toward Delacroix's containment math",
                    },
                    "needs": ["Second Delacroix's procedural docket without locking her final vote until she sees both Whitaker's paper and Bramwell's proof"],
                    "intentions": "Support putting the Severance Rule on Sunday's ballot while making clear her vote stays conditional on hard proof.",
                    "internal_monologue": "An unshielded human custodian, a Monday midnight sunset clause, and U.S. Marshals holding the Fourth Seal. I respect Eleanor Marsh deeply, yet Annapolis cannot gamble a century and a half of harbor peace on optimism alone.",
                },
                {
                    "character_id": "npc_thomas_okafor",
                    "entity_type": "human",
                    "unconscious_effects": "Maritime historian's eye spotting when a rich banker's sudden generosity smells like bait.",
                    "whole_life_pressure": "Delaware Bay winter ferry repairs require his trust signature back in Cape May Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Damian and Henrik standing motionless with open hands while Vivienne Hargrave lays down ugly family debt without flinching.",
                        "hearing": "Lydia Brennan murmuring sharp agreement beside his left elbow.",
                        "touch_and_kinesthetics": "Worn leather notebook steady under his palm.",
                        "smell": "Old bindings, rain, and winter wool.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Reading Evelyn Reid's 1864 reciprocity clauses in Cape May's sister registry twenty years ago."],
                    "emotions": {
                        "surface_emotion": "Calm, piercing scrutiny",
                        "hidden_underlying_emotion": "Growing skepticism toward Victor Delacroix's eagerness to dine with a Richmond clearinghouse chair",
                    },
                    "needs": ["Inspect Halvorsen Manor's threshold tonight with Lydia Brennan and enforce strict rules on Sunday's roll call"],
                    "intentions": "Insist on public signed ballots, preserve Bramwell's 312-acre civic deed, and request a Friday-night manor audit.",
                    "internal_monologue": "Delacroix wants a quiet amputation before anybody asks why Grant Whitaker hired four black SUVs for a mountain county. Lydia and I will walk into Halvorsen Manor tonight and see what kind of house Damian and Henrik actually keep.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Journalist's patience holding fire until the exact hour her Sunday Extra hits maximum voltage.",
                    "whole_life_pressure": "Handing Clara two crisp laminated photostats of Horace Whitaker's `ANN-09` and `CHS-14` ledger sheet right before the 4:45 PM doors closed.",
                    "sensory_perceptions": {
                        "sight": "Blue Ridge Inn lobby windows glowing warm across Main Street from her Chronicle second-floor desk.",
                        "hearing": "Her scanner tracking Harlan's quiet Main Street patrol.",
                        "touch_and_kinesthetics": "Warm ceramic mug next to her laptop keyboard.",
                        "smell": "Fresh coffee and printer ink.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Staking out the Blue Ridge Inn alley with Martin Galloway before Season 1 Beat 44."],
                    "emotions": {
                        "surface_emotion": "Sharp, coiled focus",
                        "hidden_underlying_emotion": "Delight knowing Clara carries Annapolis Dock Nine straight into Whitaker's 6:00 PM sherry hour",
                    },
                    "needs": ["Watch who walks into Whitaker's private Inn parlor at 6:00 PM and log every license plate"],
                    "intentions": "Photograph Delacroix and Fenwick entering the Blue Ridge Inn cleanly from public Main Street.",
                    "internal_monologue": "Let Grant Whitaker lock every room at the Blue Ridge Inn. The sidewalk is public, my telephoto lens is clean, and Clara already has Annapolis Dock Nine tucked inside her coat.",
                    "offscreen_activity": "Monitors the Blue Ridge Inn entrance from the Chronicle's public second-floor window, logging Whitaker's convoy personnel and preparing her Sunday Special Edition layout.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "Six coastal brass seals line the long oak table beside Vault One's steel door. Suspended registrar ELEANOR MARSH sits straight without a gavel while Charleston's VICTOR DELACROIX, Annapolis's MARGARET FENWICK, Cape May's THOMAS OKAFOR, and Savannah's LYDIA BRENNAN face CLARA, VIVIENNE HARGRAVE, HENRIK, and Damian.\n\n"
                "VICTOR DELACROIX slides a crisp Article Nine motion cleanly onto the oak table, cutting across Marsh's roll call with silky Charleston precision. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_victor_delacroix",
                    75,
                    {
                        "location": "founders_archive_reading_room",
                        "age": 58,
                        "role": "charleston_sanctuary_custodian_maritime_counsel",
                        "vervain_protected": True,
                        "emotional": "polished_coastal_ruthlessness",
                    },
                    "Charleston custodian Victor Delacroix convenes the Seaboard Quorum aggressively and tables a formal 4-of-6 Severance Motion against Bramwell Crossing",
                )
                + "\n\n"
                "VICTOR DELACROIX\n"
                "With respect, Eleanor, a suspended registrar does not hold the gavel today. Charleston, St. Michaels, and Annapolis did not cross three states in December sleet to watch federal receivers swallow six coastal harbors because Bramwell Crossing lost its Fourth Seal to U.S. Marshals, carries a unique Monday midnight sunset clause, and sits forty-eight hours from Alderbrook foreclosure. Under Article Nine Section Four, I formally docket a Severance and Censure Rule: unless Bramwell proves before Sunday's two-fifteen roll call that Dominion Clearinghouse holds a disqualifying eighteen sixty-four conflict against all seven charters AND the Halvorsens pass a live unshielded restraint audit, a four-of-six signed public ballot severs Bramwell Crossing permanently and finalizes Eleanor Marsh's removal. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_seaboard_quorum_censure_accord",
                    100,
                    {
                        "name": "Article Nine Seaboard Quorum Severance & Censure Rule",
                        "activation_status": "active",
                        "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                        "condition": "If a 4-of-6 supermajority of the six Eastern Seaboard sanctuary custodians votes by signed public roll-call ballot on Sunday afternoon (before 6:00 PM Dec 6) to sever Bramwell Crossing, Halvorsen Manor loses interstate Registry standing permanently and Eleanor Marsh's Baltimore removal becomes final—UNLESS Bramwell produces authenticated proof that Dominion Clearinghouse holds a disqualifying 1864 fidei commissum conflict reaching sister coastal charters AND Damian and Henrik pass the Quorum's live restraint audit with zero compulsion.",
                        "exceptions": [
                            "Cannot alter or revoke Bramwell Crossing's permanently deeded 312-acre Municipal Waterworks & School Endowment Trust under any severance outcome",
                            "Automatically suspends the severance ballot if a federal court unseals an active criminal indictment against Dominion Clearinghouse's chairman for arson or interstate fraud",
                            "Abstentions count strictly as votes against severance; every voting custodian must carry verified hereditary vervain and cast a signed public ballot",
                        ],
                        "hard_invariants": [
                            "Zero Halvorsen compulsion permitted on any visiting custodian or aide (all six carry hereditary vervain; any attempted eye-contact compulsion triggers instant unanimous severance and Clause Six forfeiture)",
                            "Clara Reid and Dr. Vivienne Hargrave retain equal uncoerced non-voting witness standing before the Quorum",
                        ],
                        "intensity_driver": "45_hour_four_of_six_severance_clock_active",
                        "cooldown_or_timer_hours": 45.5,
                    },
                    "Charleston custodian Victor Delacroix formally dockets Article Nine's 4-of-6 Severance & Censure Rule for Sunday afternoon's Quorum roll call",
                    trigger_id="trg_seaboard_quorum_censure_accord",
                )
                + "\n\n"
                "MARGARET FENWICK sets her tortoise-shell glasses cleanly beside Annapolis's brass seal. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_margaret_fenwick",
                    50,
                    {
                        "location": "founders_archive_reading_room",
                        "age": 64,
                        "role": "annapolis_sanctuary_custodian_former_state_senator",
                        "vervain_protected": True,
                        "emotional": "skeptical_realist_caution",
                    },
                    "Annapolis custodian Margaret Fenwick seconds placing the Severance Rule on Sunday's ballot while withholding her final vote pending proof",
                )
                + "\n\n"
                "MARGARET FENWICK\n"
                "Annapolis seconds placing the rule on Sunday's calendar, Victor, though do not count my final ink before I inspect both sides. I respect Eleanor Marsh, and I hear Dr. Hargrave owning her late father's twenty-nineteen debt straight to our faces without flinching. Still, Miss Reid stands here completely unshielded by choice while a Richmond clearinghouse threatens Maryland's harbor. Show us hard proof, not sentiment.\n\n"
                "THOMAS OKAFOR leans forward calmly beside LYDIA BRENNAN, tapping his worn leather notebook. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_thomas_okafor",
                    50,
                    {
                        "location": "founders_archive_reading_room",
                        "age": 53,
                        "role": "cape_may_sanctuary_custodian_maritime_historian",
                        "vervain_protected": True,
                        "emotional": "observant_unbought_scrutiny",
                    },
                    "Cape May custodian Thomas Okafor and Savannah custodian Lydia Brennan demand a direct Friday-night threshold audit of Halvorsen Manor",
                )
                + "\n\n"
                "THOMAS OKAFOR\n"
                "Cape May and Savannah note two mandatory safeguards on the docket, Victor: Bramwell's three-hundred-and-twelve-acre municipal waterworks deed stays untouched under any ballot, and abstentions count against severance. Tonight at nine sharp, Lydia Brennan and I will knock on Halvorsen Manor's front door ourselves to judge whether these two brothers actually live under Clause Four restraint or simply recite it well in public.\n\n"
                "ELEANOR MARSH\n"
                "So entered on the Article Nine record, Mr. Okafor, along with full public roll-call verification of hereditary vervain at Sunday's two-fifteen sitting. Both Dr. Hargrave and Miss Reid retain equal uncoerced witness standing before this table. Adjourned until Sunday afternoon, custodians; judge the evidence, not Richmond hospitality."
            )
        },
        "player_handoff": {
            "active_dilemma": "NEW TRIGGER 1 (`trg_seaboard_quorum_censure_accord`) is now live! Charleston's Victor Delacroix docketed a 4-of-6 Severance Rule for Sunday 2:15 PM, Annapolis's Margaret Fenwick seconded it cautiously while heading to Grant Whitaker's 6:00 PM sherry session, and Cape May's Thomas Okafor plus Savannah's Lydia Brennan scheduled a live 9:00 PM restraint audit at Halvorsen Manor.",
            "prompt": "Fast-forward two hours and five minutes to 6:50 PM Friday evening inside the Blue Ridge Inn's public oak dining alcove as Victor Delacroix and Margaret Fenwick emerge from Grant Whitaker's private parlor carrying embossed Six-Coast Safe-Harbor Stipulations—and Clara slides Horace Whitaker's 1864 Annapolis Dock Nine photostat straight beside Fenwick's glass.",
        },
    }

    # =========================================================================
    # BEAT 103: Sherry and Safe Harbor (Friday, Dec 4, 2026 | 6:50 PM)
    # =========================================================================
    move_103 = (
        "Two hours and five minutes later at six-fifty Friday evening inside the lamplit "
        "public dining alcove of the Blue Ridge Inn, I sit calmly beside unshielded Clara "
        "and Vivienne with two untouched glasses of club soda on the linen tablecloth while "
        "Whitaker's Richmond bodyguards hover stiffly along the corridor doorway without "
        "authority to bar local patrons. Rising smoothly with hands clear and zero compulsion "
        "the instant Victor Delacroix and Margaret Fenwick emerge from Grant Whitaker's "
        "private oak parlor clutching embossed Dominion safe-harbor binders, I greet Senator "
        "Fenwick quietly and let Clara set a single laminated eighteen sixty-four Treasury "
        "photostat directly beside her gloves."
    )
    beat_103 = {
        "turn_metadata": {
            "beat_id": 103,
            "scene_title": "Sherry and Safe Harbor",
            "location_id": "loc_blue_ridge_inn_parlor",
            "in_world_timestamp": "2026-12-04T18:50:00Z",
            "in_world_day_label": "Friday, Dec 4, 2026 | 6:50 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 5 minutes",
            "calendar_check": "Advances monotonically +2h 5m from Friday 2026-12-04T16:45:00Z to 2026-12-04T18:50:00Z; grounded inside the Blue Ridge Inn public dining alcove outside Whitaker's private parlor.",
            "why_cut_here": "Collides `trg_seaboard_quorum_censure_accord` directly with `trg_dominion_federal_preemption_stay` and Horace Whitaker's newly mapped 1864 `ANN-09` (Annapolis Dock Nine) and `CHS-14` (Charleston Wharf Fourteen) side-notes: delivers Margaret Fenwick's bitingly realistic anti-romance speech AND fractures the Charleston-Annapolis alliance on the spot without cheap persuasion!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants Margaret Fenwick to inspect Horace Whitaker's 1864 Annapolis Dock Nine brokerage side-note with her own eyes before signing Dominion's safe-harbor stipulation; Victor Delacroix wants Fenwick out of the alcove before Bramwell breaks his 4-of-6 severance coalition.",
                    "what_if_they_fail": "If Fenwick dismisses the photostat as unverified, Charleston, St. Michaels, and Annapolis lock 3-of-4 votes toward Sunday severance tonight.",
                    "why_now": "6:50 PM Friday: minutes after Grant Whitaker handed Delacroix and Fenwick embossed Six-Coast Safe-Harbor drafts over sherry.",
                },
                "value_charge_flip": "annapolis_alignment: leaning_severance -> deeply_alarmed_and_demanding_verification",
                "active_opposition_and_clock": "Grant Whitaker stepping to the parlor doorway + Sunday 2:15 PM Quorum ballot + 45 hours to Alderbrook foreclosure.",
                "someone_behaves_badly": "Margaret Fenwick tells Damian straight to his face that she does not hate Bramwell Crossing—she simply refuses to let one hundred-sixty-year-old vampire's sudden mountain romance sink six historic coastal towns.",
            },
            "core_problem": "Margaret Fenwick believes signing Grant Whitaker's written federal safe harbor is cold, responsible Maryland statecraft—until she sees the exact parcel number of Annapolis Dock Nine stamped under Grant's grandfather's 1864 clearing column.",
            "pressure_and_dilemma": "Fenwick will not flip solely off a single photostat without verifying Charleston's corroborating 1864 bank trail, yet she now refuses to let Delacroix rush her pen before Sunday.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Fenwick, Delacroix, and Whitaker all carry active vervain shields; Clara sits cleanly unshielded, making her calm documentary strike entirely human and uncoerced.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised inside the Blue Ridge Inn.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "COLLISION: Season 1 Beat 44 fidei commissum self-dealing proof now strikes straight at Annapolis Dock Nine (`ANN-09`) and Charleston Wharf Fourteen (`CHS-14`).",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Vivienne calmly reminds Fenwick that Grant Whitaker torched an 1859 glasshouse with marine M-19 kerosene two weeks before offering 'civilized safe harbor.'",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Public dining alcove keeps the encounter fully lawful under County jurisdiction.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Delacroix still cites the impounded Fourth Seal box to minimize Clara's photostat.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Fenwick cites Dec 7 midnight squarely before seeing `ANN-09`.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "COLLISION: Whitaker's Six-Coast Safe-Harbor Stipulation depends on convincing coastal custodians that Dominion only wants Bramwell Crossing—which `ANN-09` directly explodes.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "COLLISION: Fenwick freezes mid-step over `ANN-09`, cracking Delacroix's 4-of-6 coalition and setting a concrete evidentiary bar for Sunday's ballot.",
                },
            ],
            "who_knows_what": {
                "npc_margaret_fenwick": {
                    "knows": [
                        "Grant Whitaker just offered Charleston and Annapolis a written federal safe-harbor stipulation in exchange for voting 4-of-6 to sever Bramwell Crossing Sunday",
                        "Horace Whitaker's 1864 Richmond Treasury clearing ledger carries explicit margin code ANN-09 directly tied to Annapolis Dock Nine—meaning Dominion's founding family marked Annapolis's own harbor 162 years ago",
                    ],
                    "falsely_believes": [
                        "Victor Delacroix is merely skeptical of CHS-14 rather than quietly hoping to cut a separate Charleston deal anyway"
                    ],
                    "hides": [
                        "Ice-cold political fury realizing Grant Whitaker poured her dry sherry while hiding an 1864 brokerage note against her own city's dock"
                    ],
                    "must_not_know": [
                        "That Thomas Hargrave's salvaged December 1865 letter will supply the corroborating Charleston bank name tomorrow"
                    ],
                },
                "npc_victor_delacroix": {
                    "knows": [
                        "Clara Reid just dropped an 1865 Richmond Treasury photostat showing CHS-14 and ANN-09 right in front of Margaret Fenwick",
                        "Fenwick's expression froze hard the instant she read ANN-09, jeopardizing his 4-of-6 severance margin",
                    ],
                    "falsely_believes": [
                        "Without a corroborating 1864 Charleston bank record naming Horace Whitaker's syndicate, he can dismiss CHS-14 as an archaic brokerage footnote"
                    ],
                    "hides": [
                        "Sharp irritation realizing he has to lobby St. Michaels's Owen Gallagher overnight to keep severance mathematically alive"
                    ],
                    "must_not_know": [
                        "That Isabel Morales already has the Sunday Extra half-typeset waiting on one corroborating Charleston bank name"
                    ],
                },
                "npc_grant_whitaker": {
                    "knows": [
                        "Clara just showed Margaret Fenwick a laminated copy of his grandfather Horace Whitaker's 1864 Treasury sheet containing ANN-09 and CHS-14",
                        "Annapolis just went dangerously cold on his Six-Coast Safe-Harbor Stipulation",
                    ],
                    "falsely_believes": [
                        "He can recover his 4-of-6 margin overnight by sweetening St. Michaels's harbor terms and crushing Vivienne in Saturday chancery court"
                    ],
                    "hides": [
                        "Rare, razor-cold fury masked smoothly behind a polite parlor smile"
                    ],
                    "must_not_know": [
                        "That Damian and Henrik will post a $1.8M liquid chancery bond tomorrow afternoon"
                    ],
                },
            },
            "cause_and_effect": "Beat 102 (Delacroix docketed the 4-of-6 Severance Rule and took Fenwick to Whitaker's 6:00 PM sherry meeting) -> Because Clara intercepts them legally in the Inn's public alcove and lays Horace Whitaker's `ANN-09` Annapolis Dock Nine side-note right beside Fenwick's gloves -> Fenwick puts her pen down cleanly and demands corroborating primary proof before Sunday, fracturing Delacroix's coalition right in front of Grant Whitaker.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_margaret_fenwick",
                    "obvious_cliche_reaction": "Rip up Whitaker's binder dramatically and swear loyalty to Clara.",
                    "original_chosen_reaction": "Deliver a blunt, devastating reality check to Damian about coastal survival first—then stop dead when she reads `ANN-09`, slip Clara's laminated photostat neatly inside her own leather coat pocket, and tell both Delacroix and Whitaker flatly that Annapolis signs nothing before verifying every nineteenth-century dock lien in Maryland.",
                    "new_light_reframe": "Makes Fenwick feel like a real 64-year-old former Maryland senator—unsentimental, furious at being played, and impossible to rush.",
                    "voice_fingerprint_check": "Dry, commanding Maryland Senate cadence.",
                },
                {
                    "character_id": "npc_victor_delacroix",
                    "obvious_cliche_reaction": "Lose his temper and shout at Clara.",
                    "original_chosen_reaction": "Dismiss the margin code with smooth courtroom skepticism, point straight to the missing corroborating bank record, and remind Fenwick gently that Bramwell still cannot stop Sunday's $4.2M Alderbrook foreclosure.",
                    "new_light_reframe": "Keeps Delacroix formidable and sharpens the exact two hurdles Bramwell still must clear tomorrow.",
                    "voice_fingerprint_check": "Velvet Lowcountry appellate polish.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Taking Fenwick's biting remark about 'a vampire's mountain romance' with dry, unarmored stillness rather than old sarcastic deflection.",
                    "whole_life_pressure": "Two hours and ten minutes before Thomas Okafor and Lydia Brennan knock on Halvorsen Manor's door for their unannounced restraint audit.",
                    "sensory_perceptions": {
                        "sight": "Margaret Fenwick's silver-rimmed glasses dropping toward the crisp laminated sheet, then freezing squarely on `ANN-09` as Grant Whitaker steps quietly into the parlor doorway behind her.",
                        "hearing": "Delacroix's silky Charleston dismissal and ice clinking softly in Clara's untouched glass.",
                        "touch_and_kinesthetics": "Warm brass chair back beneath his resting fingertips.",
                        "smell": "Oloroso sherry drifting from the open parlor door, roasted lamb, woodsmoke, and coastal vervain.",
                        "taste": "Clean sparkling water.",
                    },
                    "triggered_memories": [
                        "Sitting in this exact inn dining room last Saturday turning down Whitaker's $12M Geneva buyout."
                    ],
                    "emotions": {
                        "surface_emotion": "Calm, unruffled poise",
                        "hidden_underlying_emotion": "Quiet satisfaction watching Clara crack Annapolis cleanly with zero supernatural shortcuts",
                    },
                    "needs": ["Leave Fenwick holding the Annapolis proof without overplaying it and get home cleanly ahead of Okafor and Brennan at nine"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Forty years of Maryland legislative distrust detonating cleanly the second she spots `ANN-09` under Horace Whitaker's pen.",
                    "whole_life_pressure": "Needs to phone Annapolis's historical land-records clerk first thing Saturday morning to check Dock Nine's 1864 encumbrance ledger.",
                    "sensory_perceptions": {
                        "sight": "Red grease-pencil circle framing `ANN-09` right beside Horace Whitaker's crisp 1864 Richmond Treasury signature.",
                        "hearing": "Grant Whitaker clearing his throat softly from the open parlor doorway.",
                        "touch_and_kinesthetics": "Smooth laminated edge sliding straight into her wool coat pocket.",
                        "smell": "Dry oloroso sherry and faint beeswax.",
                        "taste": "Lingering dry sherry.",
                    },
                    "triggered_memories": ["Catching a Baltimore developer hiding a harbor easement rider inside a 2004 Maryland Senate bill."],
                    "emotions": {
                        "surface_emotion": "Crisp, formidable stillness",
                        "hidden_underlying_emotion": "Ice-cold wrath realizing Grant Whitaker just tried to sell her safe harbor over a dock his own grandfather marked in 1864",
                    },
                    "needs": ["Verify `ANN-09` independently and demand primary Charleston bank corroboration before Sunday's ballot"],
                    "intentions": "Take Clara's laminated proof cleanly, put Delacroix on notice, and refuse to let anyone rush Annapolis's vote.",
                    "internal_monologue": "Annapolis Dock Nine, stamped under Horace Whitaker's own hand in eighteen sixty-four, while his grandson just smiled across an oak table promising Maryland safe harbor. Check Annapolis's registry by nine tomorrow morning, Margaret, and keep your pen capped.",
                },
                {
                    "character_id": "npc_victor_delacroix",
                    "entity_type": "human",
                    "unconscious_effects": "Cool litigator damage control jumping straight into the evidentiary gap before Fenwick walks away completely.",
                    "whole_life_pressure": "Must secure St. Michaels's Owen Gallagher tonight if Annapolis wavers.",
                    "sensory_perceptions": {
                        "sight": "Fenwick pocketing Clara's laminated photostat without asking his opinion.",
                        "hearing": "Clara calmly noting that Julian Brooks authenticated the Chesapeake port overlays.",
                        "touch_and_kinesthetics": "Embossed Dominion safe-harbor binder gripped firm beneath his left arm.",
                        "smell": "Sherry, linen starch, and winter chill from the lobby door.",
                        "taste": "Dry sherry.",
                    },
                    "triggered_memories": ["Closing tough maritime restructurings by attacking the weakest link in opposing counsel's chain of title."],
                    "emotions": {
                        "surface_emotion": "Silky, unbothered skepticism",
                        "hidden_underlying_emotion": "Sharp annoyance seeing Annapolis wobble right on Grant Whitaker's threshold",
                    },
                    "needs": ["Point out the missing corroborating 1864 Charleston bank ledger and hammer Vivienne's Sunday foreclosure clock"],
                    "intentions": "Keep the burden of proof brutally high for Sunday's 2:15 PM roll call.",
                    "internal_monologue": "Clever ambush by the little archivist, yet one smudged Treasury column is not a signed Charleston wharf lien. Hold the bar high: corroborate Charleston's bank record AND survive Saturday's four-point-two-million foreclosure, or Bramwell still falls.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Cool archivist precision letting the primary document speak louder than any argument.",
                    "whole_life_pressure": "Needs to be back at Halvorsen Manor before 9:00 PM when Cape May's Okafor and Savannah's Brennan arrive.",
                    "sensory_perceptions": {
                        "sight": "Margaret Fenwick tucking the laminated `ANN-09` sheet cleanly into her coat pocket while Grant Whitaker watches unsmiling from the parlor door.",
                        "hearing": "Delacroix challenging her to produce a corroborating 1864 Charleston wharf bank record.",
                        "touch_and_kinesthetics": "Warm oak table edge steady under her fingertips.",
                        "smell": "Woodsmoke, roasted herbs, and faint dry sherry.",
                        "taste": "Sparkling water.",
                    },
                    "triggered_memories": ["Watching Magistrate Fletcher study Evelyn Reid's margin codicil in Beat 44."],
                    "emotions": {
                        "surface_emotion": "Calm, poised candor",
                        "hidden_underlying_emotion": "Electric triumph seeing Annapolis's steel snap straight toward Grant Whitaker",
                    },
                    "needs": ["Hold eye contact cleanly with Fenwick without over-selling, and absorb Delacroix's exact evidentiary challenge"],
                    "intentions": "Accept Fenwick's verification standard cleanly and leave Whitaker staring at a cracked coalition.",
                    "internal_monologue": "She pocketed it. Senator Fenwick will verify Annapolis Dock Nine herself by breakfast, and Delacroix just told us the exact missing brick: one corroborating eighteen sixty-four Charleston bank record, plus surviving Saturday's foreclosure hearing.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet deliberate hospitality setting the library fire cleanly for Cape May and Savannah's 9:00 PM inspection.",
                    "whole_life_pressure": "Reviewing Halvorsen Manor's liquid custodial brokerage statements on his study desk ahead of tomorrow's chancery hearing.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's winter red vervain blooming dark red on the limestone mantel beside fresh cedar logs.",
                        "hearing": "December wind brushing the rebuilt white-oak west portico.",
                        "touch_and_kinesthetics": "Heavy bank ledger paper turning smoothly under his right thumb.",
                        "smell": "White oak fire, faint red vervain, and old leather.",
                        "taste": "Cedar tea.",
                    },
                    "triggered_memories": ["Signing away the 312 timber acres in Season 1 Beat 58 and feeling lighter afterward, not poorer."],
                    "emotions": {
                        "surface_emotion": "Steady, unsentimental calm",
                        "hidden_underlying_emotion": "Quiet readiness to back Damian tomorrow if Fletcher demands a liquid chancery bond for Alderbrook",
                    },
                    "needs": ["Confirm Halvorsen Manor's exact liquid cash ceiling before Damian and Clara return"],
                    "intentions": "Verify that $1.8M in liquid escrow can clear within four hours if Magistrate Fletcher requires security tomorrow.",
                    "internal_monologue": "After deeding three hundred twelve acres to the town, one point eight million is nearly every liquid reserve left in our Virginia accounts. If that keeps Thomas Hargrave's glasshouse standing past Sunday without asking Vivienne for a single mortgage lien, Damian will not hesitate either.",
                    "offscreen_activity": "Audits Halvorsen Manor's remaining Virginia liquid accounts at the library desk, confirming $1.8M can be wired into irrevocable chancery escrow on four hours' notice.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. BLUE RIDGE INN DINING ALCOVE - EVENING\n\n"
                "Lamplight glows across white linen. VICTOR DELACROIX and MARGARET FENWICK step out of GRANT WHITAKER's private oak parlor carrying embossed Dominion safe-harbor binders, stopping crisp beside Damian, CLARA, and VIVIENNE HARGRAVE while Whitaker pauses quietly in the open doorway behind them.\n\n"
                "MARGARET FENWICK\n"
                "Let us drop polite mountain hospitality for thirty seconds, Mr. Halvorsen. I do not hate Bramwell Crossing, and I do not particularly enjoy drinking Grant Whitaker's sherry. What I refuse to do is let one hundred-sixty-year-old vampire's sudden mountain romance drag six coastal sanctuaries into federal receivership. Chairman Whitaker just laid an executed Six-Coast Safe-Harbor Stipulation on that table.\n\n"
                "CLARA slides a single crisp laminated photostat across the linen right beside Fenwick's leather gloves, keeping her voice calm and flat.\n\n"
                "CLARA\n"
                "Read the bottom margin before you sign Chairman Whitaker's hospitality, Senator. Certified eighteen sixty-five Richmond Treasury microfiche authenticated alongside Chesapeake port plats by Baltimore examiner Julian Brooks. Look at the two red-circled clearing codes stamped directly beneath Grant's grandfather Horace Whitaker's signature: C-H-S fourteen for Charleston Wharf Fourteen, and A-N-N zero-nine for Annapolis Dock Nine.\n\n"
                "MARGARET FENWICK drops her gaze to the laminated sheet, going completely still for three taut seconds before slipping it neatly into her wool coat pocket. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_margaret_fenwick",
                    75,
                    {
                        "location": "blue_ridge_inn_parlor",
                        "emotional": "skeptical_realist_caution -> ice_cold_betrayed_scrutiny",
                        "knowledge_gained": "horace_whitaker_1864_ledger_marked_annapolis_dock_9_and_charleston_wharf_14",
                    },
                    "Margaret Fenwick spots Annapolis Dock Nine (ANN-09) on Horace Whitaker's 1864 ledger, halting her alignment with Dominion's safe-harbor stipulation",
                )
                + "\n\n"
                "MARGARET FENWICK\n"
                "Annapolis Dock Nine, under Horace Whitaker's own clearing ink. Tell me honestly, Grant, were you planning to mention your grandfather's eighteen sixty-four brokerage claim on Maryland's harbor before or after I signed your stipulation?\n\n"
                "VICTOR DELACROIX steps smoothly beside Fenwick, his charcoal coat immaculate and his tone velvet-sharp.\n\n"
                "VICTOR DELACROIX\n"
                "Careful, Margaret. One smudged nineteenth-century index column is not a signed Charleston wharf lien, and it certainly does not cure Dr. Hargrave's four-point-two-million-dollar Sunday foreclosure. Bring the Quorum a corroborating primary bank record naming Horace's Charleston syndicate AND survive tomorrow afternoon's chancery courtroom, Miss Reid, or my severance motion still passes Sunday.\n\n"
                "GRANT WHITAKER offers a thin, chilly patrician smile from the parlor doorway. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_seaboard_quorum_censure_accord",
                    50,
                    {
                        "activation_status": "active",
                        "intensity_level": "annapolis_coalition_cracked_pending_charleston_corroboration_and_saturday_chancery",
                    },
                    "Clara's ANN-09 disclosure fractures Delacroix's 4-of-6 coalition while raising the exact two Sunday bars: Charleston bank corroboration and surviving Saturday's Alderbrook foreclosure hearing",
                    trigger_id="trg_seaboard_quorum_censure_accord",
                )
                + "\n\n"
                "GRANT WHITAKER\n"
                "Charming evening interruption, Clara. Do enjoy your nine o'clock inspection with Cape May and Savannah; I hear Lydia Brennan asks remarkably pointed questions about four-point-two-million-dollar defaults."
            )
        },
        "player_handoff": {
            "active_dilemma": "Clara's `ANN-09` strike cracked Annapolis wide open right in front of Grant Whitaker, yet Delacroix locked down two ruthless bars before Sunday's Quorum vote: (1) corroborating primary proof tying Horace Whitaker to Charleston's wharf bank, and (2) surviving Saturday afternoon's $4.2M Alderbrook foreclosure hearing!",
            "prompt": "Fast-forward two hours and twenty minutes to 9:10 PM Friday night inside Halvorsen Manor's firelit library as Cape May's Thomas Okafor and Savannah's Lydia Brennan arrive for their unannounced threshold restraint audit.",
        },
    }

    # =========================================================================
    # BEAT 104: The Scar and the Hinge (Friday, Dec 4, 2026 | 9:10 PM)
    # =========================================================================
    move_104 = (
        "Two hours and twenty minutes later at nine-ten Friday night inside Halvorsen Manor's "
        "firelit library, I leave the heavy oak front door unlocked and unguarded as Cape May's "
        "Thomas Okafor and Savannah's Lydia Brennan step quietly across our threshold to conduct "
        "their own unannounced restraint audit. Setting plain stoneware teacups beside Clara's "
        "certified three-hundred-and-twelve-acre municipal endowment deed without offering a "
        "single defensive speech, I stand calmly near Henrik and Vivienne's thriving crimson "
        "vervain stem on the mantel while Okafor and Brennan inspect the house we actually keep."
    )
    beat_104 = {
        "turn_metadata": {
            "beat_id": 104,
            "scene_title": "The Scar and the Hinge",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-12-04T21:10:00Z",
            "in_world_day_label": "Friday, Dec 4, 2026 | 9:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 20 minutes",
            "calendar_check": "Advances monotonically +2h 20m from Friday 2026-12-04T18:50:00Z to 2026-12-04T21:10:00Z; grounded inside Halvorsen Manor's library.",
            "why_cut_here": "Weaves concrete Season 1 distant callbacks directly into Season 2's live Quorum test (Henrik's permanent silver-vervain shoulder scar from Beat 53, Bramwell's ceded 312-acre municipal waterworks deed from Beat 58, and Clara's Vault Two `E.R. / T.H. XI.18.65` brass locket hinge from Beats 1/15/84), earns Okafor and Brennan's genuine skeptical respect on restraint, AND sharpens Saturday's $4.2M chancery crisis (Brennan refuses to commit her vote until she sees whether Damian & Henrik actually put skin in the game for Alderbrook tomorrow!).",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Thomas Okafor and Lydia Brennan want unvarnished physical proof that Damian and Henrik practice genuine Clause Four stewardship rather than parlor performance; Clara and Vivienne want Cape May and Savannah holding firm against Delacroix's Sunday severance ballot.",
                    "what_if_they_fail": "If Brennan and Okafor conclude Bramwell is noble talk with zero answer for Sunday's foreclosure, severance becomes a foregone conclusion.",
                    "why_now": "9:10 PM Friday: 16 hours before Saturday afternoon's emergency chancery hearing on Alderbrook Hall and 41 hours before Sunday's Quorum roll call.",
                },
                "value_charge_flip": "swing_custodians: skeptical_auditors -> impressed_on_restraint_yet_demanding_saturday_proof",
                "active_opposition_and_clock": "Saturday 1:10 PM chancery hearing + Sunday 2:15 PM Quorum roll call + Sunday 4:00 PM Alderbrook foreclosure.",
                "someone_behaves_badly": "Lydia Brennan brusquely waves away Henrik's hospitality tea, walks straight up to the limestone mantel to touch Vivienne's live crimson vervain stem herself, and asks Vivienne coldly whether two rich vampires plan to watch seven generations of Hargrave glass get auctioned off Sunday while keeping their own bank accounts warm.",
            },
            "core_problem": "Earning Cape May and Savannah's respect on past restraint (312 ceded timber acres, Henrik's permanent scar, Clara's unshielded equality) is only half the exam; Lydia Brennan wants to see whether stewardship survives when it costs real skin right now.",
            "pressure_and_dilemma": "Promising empty reassurance loses Brennan instantly; Henrik quietly confirms to the room that Halvorsen Manor's remaining liquid reserves are already being prepared for tomorrow's chancery bench—raising the personal cost to irreversible stakes.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Vervain-steeped Okafor, Brennan, and Vivienne observe unshielded Clara moving freely across the library with zero deference or fear.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "LIVE AUDIT PASS: Okafor explicitly verifies Halvorsen Manor's open threshold, Vivienne's living mantel vervain, and zero-compulsion county record.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clara lays out the recorded 312-acre Municipal Waterworks deed proving reciprocity paid in permanent real land.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Lydia Brennan inspects Vivienne's thriving frost-hardy winter crimson stem sitting openly on Damian's mantel.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero compulsion verified throughout the audit.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Both custodians agree U.S. Marshal escrow is federal overreach if Bramwell proves seven-charter conflict.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Vivienne shows Okafor and Brennan the macro photo of Thomas Hargrave's `E.R. / T.H. XI.18.65` brass hinge inscription.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "Brennan warns starkly that if Fletcher denies a stay tomorrow, Sunday's foreclosure breaks Hargrave standing anyway.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "COLLISION: Okafor declares the restraint prong satisfied in his notebook while Brennan ties Savannah's final Sunday vote squarely to tomorrow's chancery test.",
                },
            ],
            "who_knows_what": {
                "npc_lydia_brennan": {
                    "knows": [
                        "Living frost-hardy red vervain sits openly on Damian Halvorsen's own hearth mantel, Henrik carries a permanent silver-vervain shoulder scar earned defending Clara, and 312 prime acres were permanently deeded to Bramwell's waterworks",
                        "Henrik just quietly confirmed Halvorsen Manor audited its remaining liquid Virginia reserves ahead of tomorrow's 1:10 PM chancery hearing",
                    ],
                    "falsely_believes": [
                        "Halvorsen Manor will ask Vivienne for a quiet private mortgage lien in return if they post chancery money tomorrow"
                    ],
                    "hides": [
                        "Genuine startled respect seeing an immortal house actually willing to bleed real equity rather than hide behind centuries of privilege"
                    ],
                    "must_not_know": [
                        "That Damian and Henrik will post $1.8M with zero lien back on Alderbrook Hall tomorrow"
                    ],
                },
                "npc_thomas_okafor": {
                    "knows": [
                        "Thomas Hargrave personally chiseled `E.R. / T.H. XI.18.65` inside Clara's Vault Two brass locket hinge—proving Evelyn Reid's sunset clause was built on genuine human partnership, not panic",
                        "Halvorsen Manor passes the Quorum's live restraint audit cleanly",
                    ],
                    "falsely_believes": [
                        "Annapolis's Margaret Fenwick is still likely to abstain rather than swing fully against Charleston"
                    ],
                    "hides": [
                        "Quiet conviction that Cape May will vote against severance on Sunday"
                    ],
                    "must_not_know": [
                        "That Thomas Hargrave's December 1865 letter sits inside Alderbrook's salvaged safe"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Henrik just let slip that the Halvorsens audited their remaining Virginia liquid accounts for tomorrow's chancery bench",
                        "Lydia Brennan just tested her directly on whether she expects the Halvorsens to bail her out",
                    ],
                    "falsely_believes": [
                        "Magistrate Fletcher will only ask for a modest procedural bond rather than $1.8M cash"
                    ],
                    "hides": [
                        "Sharp pride bristling at the very idea of owing Halvorsen Manor a dime, even while respecting Brennan's bluntness"
                    ],
                    "must_not_know": [
                        "That tomorrow's chancery bond will demand $1.8M irrevocable Halvorsen liquid capital with zero security claim back"
                    ],
                },
            },
            "cause_and_effect": "Beat 103 (Clara cracked Annapolis at the Blue Ridge Inn while Delacroix demanded Charleston corroboration and Saturday chancery survival) -> Because Okafor and Brennan inspect Halvorsen Manor's open threshold, permanent 312-acre deed, Henrik's scar, and Thomas Hargrave's 1865 hinge photo -> Cape May logs a clean pass on the Quorum's restraint audit while Savannah ties her decisive Sunday ballot directly to tomorrow's chancery crucible.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lydia_brennan",
                    "obvious_cliche_reaction": "Soften instantly upon seeing the fireplace and promise Savannah's vote.",
                    "original_chosen_reaction": "Skip the tea, touch Vivienne's live red vervain on the mantel with an architect's clinical thumb, respect the 312-acre deed without gushing, and put a cold financial scalpel straight against Halvorsen Manor's bank balance for Saturday afternoon.",
                    "new_light_reframe": "Sets up Beat 107's $1.8M zero-lien bond with genuine dramatic gravity.",
                    "voice_fingerprint_check": "Spare, unsentimental Savannah preservation-architect cadence.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Boast about taking a silver-vervain blast for Clara.",
                    "original_chosen_reaction": "Keep his collar buttoned and answer Okafor's quiet question about his stiff left shoulder in one plain factual sentence before mentioning he finished auditing Halvorsen Manor's liquid Virginia accounts an hour ago.",
                    "new_light_reframe": "Quiet, devastating restraint that earns both custodians' instant attention.",
                    "voice_fingerprint_check": "Grave, unhurried nineteenth-century economy.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Grounded ease letting concrete artifacts—a ceded municipal deed, a living vervain stem, a healed shoulder—answer two seasoned strangers without a single parlor flourish.",
                    "whole_life_pressure": "Knowing tomorrow afternoon's chancery hearing will cost almost every liquid dollar Halvorsen Manor has left.",
                    "sensory_perceptions": {
                        "sight": "Lydia Brennan's calm fingers brushing a crimson vervain petal on his limestone mantel; Okafor checking a neat ink box inside his leather notebook.",
                        "hearing": "Oak logs popping gently while Henrik speaks without ornament.",
                        "touch_and_kinesthetics": "Warm firelight across his left wrist beside Clara's quiet sleeve.",
                        "smell": "Woodsmoke, crushed winter vervain, cedar tea, and December cold.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "Henrik stepping in front of Ray Dillard's silver-vervain blast at the front gate during Season 1 Beat 53."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady, unhurried candor",
                        "hidden_underlying_emotion": "Quiet pride seeing Henrik speak plainly about real costs without seeking praise",
                    },
                    "needs": ["See Okafor and Brennan safely to the door cleanly once the audit ends and prepare for tomorrow's chancery bench"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_lydia_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Preservation architect's instinct testing structural load rather than surface plaster.",
                    "whole_life_pressure": "Savannah's historic waterfront masonry review awaits her Monday flight.",
                    "sensory_perceptions": {
                        "sight": "Living crimson vervain thriving in clear stoneware right on Damian Halvorsen's own hearth beside the notarized 312-acre municipal waterworks deed.",
                        "hearing": "Henrik stating calmly that Halvorsen Manor audited its remaining liquid Virginia reserves for tomorrow's chancery bench.",
                        "touch_and_kinesthetics": "Cool smooth crimson leaf between her thumb and index finger.",
                        "smell": "Sharp winter vervain and white oak hearth smoke.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Watching wealthy Georgia developers donate pocket change while letting historic tenant houses collapse."],
                    "emotions": {
                        "surface_emotion": "Clinical, exacting rigor",
                        "hidden_underlying_emotion": "Startled, grudging respect for a house that actually deeded away three hundred twelve prime acres",
                    },
                    "needs": ["Test whether Halvorsen stewardship survives a real Saturday financial hit before committing Savannah's vote"],
                    "intentions": "Challenge Vivienne and the Halvorsens sharply on Sunday's $4.2M foreclosure and withhold her final nod until Saturday afternoon.",
                    "internal_monologue": "Live red vervain on his own mantel, three hundred twelve acres deeded irreversibly to a town waterworks, and an elder brother who does not brag about a silver scar. Impressive foundation. Now let us see if they actually put real equity on Magistrate Fletcher's bench tomorrow.",
                },
                {
                    "character_id": "npc_thomas_okafor",
                    "entity_type": "human",
                    "unconscious_effects": "Historian's deep appreciation clicking into place upon seeing Thomas Hargrave's micro-engraved 1865 hinge mark.",
                    "whole_life_pressure": "Needs to compare notes privately with Wilmington's Nora Kowalski before Saturday morning.",
                    "sensory_perceptions": {
                        "sight": "Macro photograph of `E.R. / T.H. XI.18.65` beside the permanent municipal deed.",
                        "hearing": "Clara describing Vault Two's untouched brass locket without drama.",
                        "touch_and_kinesthetics": "Worn fountain pen scratching a crisp check mark into his Cape May ledger.",
                        "smell": "Old oak, cedar tea, and faint winter vervain.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Reading Evelyn Reid's 1864 coastal reciprocity letters in Cape May's vault."],
                    "emotions": {
                        "surface_emotion": "Warm, measured gravity",
                        "hidden_underlying_emotion": "Quiet relief realizing Eleanor Marsh was right about Bramwell Crossing",
                    },
                    "needs": ["Record the restraint-audit pass clearly and back Brennan's demand for real Saturday courtroom proof"],
                    "intentions": "Certify Halvorsen Manor's restraint audit aloud and prepare to brief Wilmington.",
                    "internal_monologue": "Thomas Hargrave chiseled his initials beside Evelyn Reid's inside a brass locket Henrik forged. Victor Delacroix calls this a mountain liability; I call it the only covenant on the coast still honoring what eighteen sixty-four meant.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet fraternal certainty matching Damian's calm without needing a single glance across the room.",
                    "whole_life_pressure": "His left shoulder aches faintly in the damp December chill.",
                    "sensory_perceptions": {
                        "sight": "Lydia Brennan turning from the mantel to gauge whether his answer about tomorrow's liquid reserves is bluff or iron.",
                        "hearing": "Vivienne drawing a sharp breath of proud surprise at his bank remark.",
                        "touch_and_kinesthetics": "Warm wool cuff resting calmly over his wrist.",
                        "smell": "White oak smoke and red vervain.",
                        "taste": "Cedar tea.",
                    },
                    "triggered_memories": ["Sitting beside Damian on the west portico after Season 1 knowing stewardship always costs real stone."],
                    "emotions": {
                        "surface_emotion": "Grave, unhurried stillness",
                        "hidden_underlying_emotion": "Deep quiet peace knowing both brothers stand completely aligned on tomorrow's price",
                    },
                    "needs": ["Answer Brennan's financial challenge plainly without embarrassing Vivienne"],
                    "intentions": "Confirm Halvorsen Manor's liquid accounts are ready for Magistrate Fletcher's chancery bench with zero strings attached.",
                    "internal_monologue": "Let Savannah's architect sit in the front row at one-ten tomorrow and watch with her own eyes.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned strategist tracking every custodian's movements cleanly from her quiet guesthouse room.",
                    "whole_life_pressure": "Three days left on her Baltimore administrative suspension review.",
                    "sensory_perceptions": {
                        "sight": "Her annotated seven-charter linen map spread under a brass desk lamp.",
                        "hearing": "A brief encrypted message chime from Wilmington's Nora Kowalski asking for Clara's 1864 Treasury brief.",
                        "touch_and_kinesthetics": "Crisp fountain pen tallying votes: Charleston and St. Michaels leaning Sever; Cape May and Wilmington leaning Stand; Annapolis and Savannah decisive.",
                        "smell": "Old linen map starch and black tea.",
                        "taste": "Earl Grey.",
                    },
                    "triggered_memories": ["Watching six states sign the 1922 Registry renewal in Baltimore."],
                    "emotions": {
                        "surface_emotion": "Focused, glacial calm",
                        "hidden_underlying_emotion": "Cautious hope seeing Wilmington ask for Clara's documentary packet",
                    },
                    "needs": ["Get Wilmington's Nora Kowalski the full `ANN-09` and `CHS-14` packet before sunrise"],
                    "intentions": "Transmit Julian Brooks's authenticated port overlays directly to Wilmington's custodian tonight.",
                    "internal_monologue": "Charleston and St. Michaels are Grant Whitaker's tonight. Cape May and Wilmington are listening. Annapolis and Savannah decide everything on Saturday.",
                    "offscreen_activity": "Forwards Brooks's authenticated Chesapeake port overlays to Wilmington custodian Nora Kowalski and tracks the 2-2-2 Quorum split ahead of Saturday.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Firelight warms the oak shelves. LYDIA BRENNAN bypasses the tea tray completely, walking straight to the limestone mantel to touch a dark leaf of VIVIENNE HARGRAVE's thriving crimson vervain stem while THOMAS OKAFOR studies Clara's recorded three-hundred-and-twelve-acre municipal deed beside Damian and HENRIK.\n\n"
                "THOMAS OKAFOR scratches a crisp check mark into his worn leather notebook, looking steadily from Clara's unshielded throat to Henrik's stiff left shoulder. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_thomas_okafor",
                    50,
                    {
                        "location": "halvorsen_manor_library",
                        "emotional": "observant_unbought_scrutiny -> earned_restraint_respect",
                        "knowledge_gained": "halvorsen_manor_passed_live_restraint_audit_312_acres_and_1865_hinge_verified",
                    },
                    "Thomas Okafor certifies Halvorsen Manor's live Clause Four restraint audit after inspecting the 312-acre municipal deed, mantel vervain, and 1865 locket hinge photo",
                )
                + "\n\n"
                "THOMAS OKAFOR\n"
                "An unlocked oak front door, three hundred and twelve prime timber acres deeded irrevocably to Bramwell's waterworks, an elder brother carrying a silver-vervain scar from November without boasting once, and Thomas Hargrave's own eighteen sixty-five chisel mark inside a brass locket Miss Reid locked voluntarily inside Vault Two. Cape May logs Halvorsen Manor's restraint audit passed in full, Mr. Halvorsen. Victor Delacroix can argue law Sunday, not character.\n\n"
                "LYDIA BRENNAN turns cleanly from the mantel, her architect's gaze sharp and entirely unsentimental. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_lydia_brennan",
                    50,
                    {
                        "location": "halvorsen_manor_library",
                        "age": 49,
                        "role": "savannah_sanctuary_custodian_preservation_architect",
                        "vervain_protected": True,
                        "emotional": "clinical_exacting_challenge",
                    },
                    "Savannah custodian Lydia Brennan respects Halvorsen restraint yet demands real Saturday financial proof on Alderbrook's $4.2M foreclosure",
                )
                + "\n\n"
                "LYDIA BRENNAN\n"
                "Do not fold your ledger yet, Thomas. Past restraint is noble masonry, yet foundations crack under live load. Ask Dr. Hargrave straight: come four PM Sunday, Dominion Clearinghouse auctions seven generations of Alderbrook glass off her father's genuine four-point-two-million-dollar default. Tell me plainly, Henrik and Damian, do two centuries-old landlords intend to sit warm behind your hearth reciting poetry while a Hargrave loses her roof?\n\n"
                "VIVIENNE HARGRAVE straightens crisply, pride flaring before Henrik lifts one calm hand.\n\n"
                "VIVIENNE HARGRAVE\n"
                "I have not asked Halvorsen Manor for a single dollar, Miss Brennan, and I never will. I am not a ward waiting for charity at someone else's fireplace.\n\n"
                "HENRIK\n"
                "Which is precisely why you do not have to ask, Dr. Hargrave. Miss Brennan, an hour ago I finished auditing our remaining Virginia liquid reserves after the timber endowment. Sit in Magistrate Fletcher's front gallery tomorrow afternoon at one-ten and judge our load-bearing math with your own eyes. Savannah gets no promises tonight; only tomorrow's court transcript.\n\n"
                "CLARA\n"
                "And notice one more thing before you step back into the mist, Miss Brennan and Mr. Okafor: nobody in this house asked you to lower your vervain shields, nobody tried to talk you out of visiting Grant Whitaker's parlor, and nobody hid a single debt. You wanted to see what this house actually keeps standing. Come watch Hearing Room One at one-ten tomorrow, and keep your notebooks open."
            )
        },
        "player_handoff": {
            "active_dilemma": "Cape May's Thomas Okafor formally certified Halvorsen Manor's live Clause Four restraint audit passed, while Savannah's Lydia Brennan tied her decisive Sunday vote straight to tomorrow's 1:10 PM chancery hearing on Alderbrook's $4.2M foreclosure—and Henrik quietly signaled their remaining liquid reserves are ready.",
            "prompt": "Fast-forward two hours and ten minutes to 11:20 PM Friday night upstairs in Halvorsen Manor's quiet firelit bedroom after Okafor and Brennan depart into December mist and Henrik takes downstairs watch: meet unshielded Clara beside the warm fire before Saturday's chancery storm breaks.",
        },
    }

    return [
        (move_101, beat_101),
        (move_102, beat_102),
        (move_103, beat_103),
        (move_104, beat_104),
    ]


def _build_chunk_9_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 105-108 (Glass Fog and Cedar Heat, Frost on the Veranda, The Clean-Hands Bond, No Debt Between Houses)."""

    # =========================================================================
    # BEAT 105: Glass Fog and Cedar Heat (Friday, Dec 4, 2026 | 11:20 PM)
    # =========================================================================
    move_105 = (
        "Two hours and ten minutes later at eleven-twenty Friday night upstairs in Halvorsen "
        "Manor's firelit bedroom, winter fog softens the tall glass panes while Henrik keeps "
        "quiet downstairs watch beside the mantel and Vivienne sleeps behind her closed east "
        "wing door. Setting my coat over the carved oak chair and crossing slowly to unshielded "
        "Clara beside the hearth, I slide my palm gently along her warm cheek and tell her "
        "quietly that Senator Fenwick can call us a mountain romance all week long if she "
        "likes, because tomorrow we lay nearly every liquid dollar left in this house on "
        "Fletcher's bench without losing a single beat of sleep."
    )
    beat_105 = {
        "turn_metadata": {
            "beat_id": 105,
            "scene_title": "Glass Fog and Cedar Heat",
            "location_id": "loc_halvorsen_manor_upstairs_bedroom",
            "in_world_timestamp": "2026-12-04T23:20:00Z",
            "in_world_day_label": "Friday, Dec 4, 2026 | 11:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 10 minutes",
            "calendar_check": "Advances monotonically +2h 10m from Friday 2026-12-04T21:10:00Z to 2026-12-04T23:20:00Z; grounded upstairs in Halvorsen Manor's firelit bedroom.",
            "why_cut_here": "Delivers Chunk 09's earned consensual adult gothic sensual sequence (50% non-graphic soft-erotic literary prose featuring kissing, caressing, skin warmth, neck, collarbone, lips, steady breath, and unhurried restraint + 50% crisp HBO `FADE TO BLACK.`), cutting directly into Beat 106's sunlit morning-after reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants to meet Damian cleanly without armor after hearing Fenwick reduce their chosen partnership to 'a mountain romance' and learning Damian is willing to risk almost all remaining Halvorsen liquid capital for Vivienne tomorrow; Damian wants unhurried, unshielded closeness before Saturday's chancery crucible.",
                    "what_if_they_fail": "If they let six coastal skeptics and a billionaire's convoy turn their house into nothing but legal stress, they lose the exact living sanctuary they are fighting to protect.",
                    "why_now": "11:20 PM Friday: fourteen hours until Magistrate Fletcher's Saturday 1:10 PM chancery hearing and two days before Monday Dec 7 midnight.",
                },
                "value_charge_flip": "evening_strain: quorum_pressure -> luminous_chosen_warmth",
                "active_opposition_and_clock": "Saturday 1:10 PM chancery hearing + Sunday 2:15 PM Quorum roll call + Monday Dec 7 midnight sunset.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Margaret Fenwick dismissed what Damian and Clara built as a passing romantic distraction, while tomorrow afternoon demands risking $1.8M of Halvorsen Manor's remaining reserve with zero guarantee of return.",
            "pressure_and_dilemma": "Even when the entire Eastern Seaboard and a federal clearinghouse press against the gate, sanctuary only means something if the two people inside choose each other cleanly without haste or fear.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's brass locket stays locked inside Vault Two; she chooses intimacy wholly unshielded with clear blood.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "FIRING IN FULL RECIPROCITY: Unhurried restraint, mutual free will, and complete emotional transparency beside the winter fire.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Sanctuary held clean and lawful through Friday night.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Vivienne's living crimson vervain cutting rests peacefully downstairs on the hearth mantel.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero Halvorsen compulsion exercised anywhere across Friday's Quorum and Inn encounters.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Fourth Seal box rests locked in Richmond U.S. Marshal escrow until Monday.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Two days and forty minutes remain until Monday Dec 7 midnight.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "Dominion's foreclosure clock ticks silently toward Sunday 4:00 PM.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "Okafor certified the restraint audit tonight; Savannah and Annapolis await Saturday's courtroom proof.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian and Henrik are prepared to wire nearly all remaining Halvorsen liquid capital into chancery escrow tomorrow to stop Alderbrook Hall's foreclosure without taking a mortgage lien on Vivienne",
                        "Tonight is their last quiet breath before Saturday's chancery courtroom and Sunday's Quorum roll call",
                    ],
                    "falsely_believes": [
                        "None; she meets Damian wholly clear-eyed and unshielded"
                    ],
                    "hides": [
                        "Deep, luminous awe seeing how thoroughly Damian outgrew every cynical parlor trick from a month ago"
                    ],
                    "must_not_know": [
                        "That Grant Whitaker is already lobbying St. Michaels's Owen Gallagher overnight at the Blue Ridge Inn"
                    ],
                },
            },
            "cause_and_effect": "Beat 104 (Okafor certified Halvorsen Manor's live restraint audit while Brennan challenged their Saturday load-bearing math) -> Because Damian and Clara meet upstairs in slow, unshielded, consensual firelit warmth fading cleanly to black -> Both step into Saturday morning's double crisis completely anchored in chosen belonging.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver overwrought melodrama about dying for love.",
                    "original_chosen_reaction": "Tease Margaret Fenwick's 'mountain romance' quip with low, warm archivist wit while drawing Damian close by the shirt collar, savoring slow kisses along her lips, throat, and collarbone in unhurried restraint fading smoothly to black.",
                    "new_light_reframe": "Honors the 50% soft-erotic literary prose / 50% HBO fade-to-black pacing while keeping Clara's unmistakable adult voice vivid.",
                    "voice_fingerprint_check": "Wry, sovereign, unhurried Clara Reid warmth.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep physical stillness replacing old restless hunger as Clara leans warmly into his palm without a shred of armor.",
                    "whole_life_pressure": "Fourteen hours before wiring nearly every remaining dollar of liquid family capital onto Magistrate Fletcher's bench.",
                    "sensory_perceptions": {
                        "sight": "Soft cedar firelight warming Clara's dark hair, curved collarbone, and steady luminous eyes while mist gathers outside the tall panes.",
                        "hearing": "Low cedar embers settling in the grate and Clara's soft, unhurried murmur against his lips.",
                        "touch_and_kinesthetics": "Warmth of her skin under his slow fingers along her waist, nape, and throat, held in patient restraint.",
                        "smell": "Cedar woodsmoke, faint lavender soap, winter wool, and warm skin.",
                        "taste": "Warm lips and lingering spice from evening tea.",
                    },
                    "triggered_memories": [
                        "Standing outside the Blue Ridge Inn hours ago realizing Grant Whitaker owns four black SUVs and not one honest room."
                    ],
                    "emotions": {
                        "surface_emotion": "Tender, unhurried presence",
                        "hidden_underlying_emotion": "Quiet wonder realizing risking everything left in his vault feels lighter than hoarding it alone ever did",
                    },
                    "needs": ["Hold Clara in slow, attentive warmth and let Saturday morning wait behind the winter fog"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unshielded trust—every muscle relaxed, leaning smoothly into Damian's warmth by deliberate choice.",
                    "whole_life_pressure": "Saturday afternoon's chancery docket and Sunday's Quorum roll call sit right beyond dawn, so she claims tonight wholly.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight across Damian's cheekbones and dark eyes stripped completely of century-old distance.",
                        "hearing": "Soft winter fog settling against the eaves and his quiet breath grazing the side of her throat.",
                        "touch_and_kinesthetics": "His warm palms curving slow along her ribs and waist as the wool knit eases softly off her shoulder.",
                        "smell": "Cedar smoke, cool winter air, and clean skin.",
                        "taste": "Warm lingering kisses.",
                    },
                    "triggered_memories": [
                        "Watching Thomas Okafor check off his Cape May audit box tonight without Damian raising his voice once."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, wry, luminous closeness",
                        "hidden_underlying_emotion": "Deep steady devotion choosing this exact home and this exact man with both eyes wide open",
                    },
                    "needs": ["Draw Damian close, feel his mouth linger along her lips, jaw, and collarbone, and leave tomorrow's ledgers outside the oak door"],
                    "intentions": "Answer Damian's quiet vow with warm wit and draw him into slow, unhurried firelit intimacy.",
                    "internal_monologue": "A hundred sixty years of armor laid down for a town waterworks, a scarred brother, and a rival botanist's glasshouse. Let Senator Fenwick keep her opinion. Tonight belongs to slow hands, warm skin, and steady breath beside the cedar fire.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_grant_whitaker",
                    "entity_type": "human",
                    "unconscious_effects": "Cold executive focus refusing to lose a Quorum vote after Annapolis wobbled.",
                    "whole_life_pressure": "Drinking a late glass of vervain-infused tea with St. Michaels custodian Owen Gallagher and Victor Delacroix inside the Blue Ridge Inn.",
                    "sensory_perceptions": {
                        "sight": "Hannah Greer's text confirming Paul Hendricks's Baltimore counsel just filed an emergency motion challenging Julian Brooks's M-19 lab credentials.",
                        "hearing": "Owen Gallagher nervously asking whether Dominion's federal safe harbor covers St. Michaels's waterfront warehouse.",
                        "touch_and_kinesthetics": "Heavy crystal tumbler steady between his fingers.",
                        "smell": "Woodsmoke, bourbon, and faint herbal vervain.",
                        "taste": "Bitter vervain tisane.",
                    },
                    "triggered_memories": ["Closing hostile bank acquisitions at midnight while rivals slept."],
                    "emotions": {
                        "surface_emotion": "Smooth patrician reassurance",
                        "hidden_underlying_emotion": "Sharp calculation double-locking Saturday's courtroom ambush against Brooks and Vivienne",
                    },
                    "needs": ["Keep St. Michaels locked beside Charleston and crush Vivienne's chancery stay tomorrow afternoon"],
                    "intentions": "Have Hannah Greer attack Julian Brooks's M-19 field work and push Sunday's 4:00 PM Alderbrook auction cleanly forward.",
                    "internal_monologue": "Let Annapolis brood until morning. If Hannah disqualifies Brooks's field chromatography at one-ten tomorrow and forces Alderbrook's sheriff sale forward, even Lydia Brennan will see Bramwell cannot hold.",
                    "offscreen_activity": "Meets late inside the Blue Ridge Inn with Delacroix and St. Michaels custodian Owen Gallagher while approving Hannah Greer's Saturday morning motion attacking Julian Brooks's M-19 lab credentials.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\n"
                "Winter mist softens the dark panes while cedar logs glow low in the grate. CLARA turns smoothly into Damian's warm palm, unshielded and relaxed, resting both hands lightly against his dark shirt collar. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "halvorsen_manor_upstairs_bedroom",
                        "emotional": "luminous_unhurried_devotion -> anchored_firelit_intimacy",
                    },
                    "Clara meets Damian upstairs in slow, unshielded consensual warmth after passing Cape May's live restraint audit",
                )
                + "\n\n"
                "CLARA\n"
                "A mountain romance, Senator Fenwick called us. Honestly, Damian, for a woman who spent twenty years in the Maryland Senate, she reads a room almost as poorly as Grant Whitaker does. Although I admit watching Thomas Okafor inspect our unlocked front door and check off his little leather ledger made my week. Tell me plainly, though: risking nearly every liquid dollar left in your Virginia vaults tomorrow so Vivienne Hargrave keeps Alderbrook without owing you a dime, are you completely sure?\n\n"
                "She leans closer, her fingers sliding gently behind his nape as her lips meet his in a slow, lingering kiss full of quiet heat and chosen ease. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {
                        "location": "halvorsen_manor_upstairs_bedroom",
                        "emotional": "unarmored_devoted_warmth -> deeply_grounded_restraint_and_desire",
                    },
                    "Damian meets Clara's unshielded closeness with unhurried sensual restraint and complete presence ahead of Saturday's chancery bond",
                )
                + "\n\n"
                "CLARA\n"
                "Good. Because I never once wanted a man who hoarded centuries behind locked gates or measured safety by how much gold sat untouched in a vault. You looked across that library tonight with live crimson vervain blooming on your own limestone mantel and never flinched once. Keep your hands right there along my waist, Damian, slow and warm. Let the Blue Ridge Inn and all six coastal seals wait behind the mist until sunrise.\n\n"
                "Amber firelight glides softly across dark knit easing down her shoulder as Damian's mouth traces slowly from her lips along the warm curve of her jaw down to the hollow of her throat and collarbone. Every caress stays unhurried, patient, and held in steady restraint while her breath warms his neck and her palms curve gently along his ribs.\n\n"
                "CLARA\n"
                "Closer. Stay right here with me, skin warm against yours, zero locks, zero borrowed charm, nothing between us except steady breath and cedar heat. Let your lips linger right along my neck while the oak coals settle low. Tomorrow afternoon we walk into Magistrate Fletcher's courtroom and show Savannah what real stewardship costs; tonight belongs completely to us.\n\n"
                "Her lips find his again in slow, deep warmth, firelight softening the line of her collarbone and throat as his hand cups her cheek gently and draws her close across the linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Across Friday night's fade-to-black, Damian and Clara share unhurried, unshielded firelit warmth while Grant Whitaker lobbies St. Michaels inside the Blue Ridge Inn and Hannah Greer prepares a dawn motion attacking Julian Brooks's M-19 lab credentials.",
            "prompt": "Cut eight hours and fifteen minutes across the fade-to-black to 7:35 AM sunlit Saturday morning in Halvorsen Manor's frost-bright sunroom as Eleanor Marsh and Acting Sheriff Harlan climb the gravel drive with urgent word on Greer's morning strike and Whitaker's overnight Inn maneuvering.",
        },
    }

    # =========================================================================
    # BEAT 106: Frost on the Veranda (Saturday, Dec 5, 2026 | 7:35 AM)
    # =========================================================================
    move_106 = (
        "Eight hours and fifteen minutes across the fade-to-black to seven-thirty-five "
        "Saturday morning inside Halvorsen Manor's frost-bright sunroom, I pour fresh black "
        "coffee calmly beside unshielded Clara in soft morning quiet while Henrik checks "
        "wire-transfer routing numbers on a yellow pad and Vivienne waters her crimson "
        "vervain cutting at the sunny sill. Setting the glass carafe down cleanly as tires "
        "crunch up our frosty gravel drive carrying Eleanor Marsh and Acting Sheriff Cole "
        "Harlan, I pull the side veranda door open and invite them straight into the heat."
    )
    beat_106 = {
        "turn_metadata": {
            "beat_id": 106,
            "scene_title": "Frost on the Veranda",
            "location_id": "loc_halvorsen_manor_sunroom",
            "in_world_timestamp": "2026-12-05T07:35:00Z",
            "in_world_day_label": "Saturday, Dec 5, 2026 | 7:35 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 15 minutes",
            "calendar_check": "Advances monotonically +8h 15m across the fade-to-black from Friday 2026-12-04T23:20:00Z to Saturday 2026-12-05T07:35:00Z; grounded inside Halvorsen Manor's sunlit sunroom.",
            "why_cut_here": "Executes the crisp HBO morning-after cut straight out of Beat 105's fade-to-black into grounded domestic warmth, immediately hit by a realistic two-front Saturday ambush: Whitaker locked St. Michaels's Owen Gallagher overnight beside Charleston AND Paul Hendricks's Baltimore counsel filed an emergency motion trying to disqualify Julian Brooks's M-19 arson chromatography ahead of today's 1:10 PM chancery hearing!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh and Acting Sheriff Harlan want Bramwell braced before 1:10 PM because Greer just attacked Brooks's M-19 evidence AND Whitaker is hosting St. Michaels and two swing custodians for breakfast; Vivienne wants to know if Goochland's fire marshal can countersign Brooks's lab chain before noon.",
                    "what_if_they_fail": "If Greer strips Brooks's M-19 arson proof before 1:10 PM, Fletcher refuses to stay Sunday's Alderbrook auction regardless of Horace Whitaker's 1864 ledger.",
                    "why_now": "7:35 AM Saturday: 5 hours and 35 minutes until Magistrate Fletcher's emergency chancery sitting, and 32 hours until Sunday's Alderbrook foreclosure sale.",
                },
                "value_charge_flip": "morning_ease: warm_stillness -> five_hour_double_ambush",
                "active_opposition_and_clock": "1:10 PM Saturday chancery hearing (5h 35m away) + Greer's motion to strike Brooks's M-19 lab proof + Whitaker's Blue Ridge Inn breakfast lobbying.",
                "someone_behaves_badly": "Eleanor Marsh refuses Clara's offer of toast with crisp impatience, snapping that Grant Whitaker spent midnight buying St. Michaels's Owen Gallagher while Paul Hendricks's lawyers filed a smear aimed squarely at Julian Brooks's credentials.",
            },
            "core_problem": "Morning sunlight feels calm, yet Hannah Greer is methodically severing every factual leg beneath today's chancery stay—attacking Brooks's field chromatography at dawn while Whitaker locks down Charleston and St. Michaels across Main Street.",
            "pressure_and_dilemma": "Even if Goochland's fire marshal countersigns Brooks's lab chain by evening, today's 1:10 PM chancery judge will still demand steep hard liquid security to freeze Sunday's genuine $4.2M mortgage foreclosure.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded in sunlit wool beside Damian; Vivienne tends her winter red vervain cutting calmly.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised; every response grounded strictly in law and transparent capital.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Horace Whitaker's 1864 brokerage lien remains the clean-hands legal cornerstone for 1:10 PM.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "UNDER ATTACK: Paul Hendricks's Baltimore counsel files an emergency challenge seeking to exclude Brooks's M-19 chromatography as 'unlicensed rural field work' before Goochland's fire marshal countersigns.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Marsh remains formally suspended pending Monday, working purely as strategist and Quorum convener.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Fourth Seal box stays locked in federal escrow until Monday 9:00 AM.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "40 hours and 25 minutes left until Monday Dec 7 midnight.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "Greer's Sunday 4:00 PM Goochland auction docket sits 32 hours away.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "COLLISION: Marsh reports the Quorum tally sits razor-sharp: Charleston + St. Michaels (2 Sever) vs. Cape May + Wilmington (2 Stand), with Annapolis verifying `ANN-09` and Savannah watching today's 1:10 PM bench!",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Overnight inside the Blue Ridge Inn, Grant Whitaker secured St. Michaels custodian Owen Gallagher's alignment beside Charleston's Victor Delacroix (2 Sever)",
                        "Wilmington's Nora Kowalski joined Cape May's Thomas Okafor after reading Brooks's port overlays (2 Stand), leaving Annapolis's Margaret Fenwick and Savannah's Lydia Brennan as the two decisive votes",
                        "Paul Hendricks's Baltimore defense lawyers filed a dawn motion trying to strike Julian Brooks's M-19 chromatography as unlicensed field work",
                    ],
                    "falsely_believes": [
                        "Fletcher will demand at least $1.5M-$2M liquid chancery bond today, which she fears Halvorsen Manor cannot cover after Season 1's 312-acre timber cession"
                    ],
                    "hides": [
                        "Tight fierce worry watching Vivienne's foreclosure clock drop to thirty-two hours"
                    ],
                    "must_not_know": [
                        "That Henrik already staged $1.8M in liquid Halvorsen bank wires on the yellow pad right beside her elbow"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "His morning Main Street cruiser logged Victor Delacroix and Owen Gallagher entering Whitaker's breakfast suite at 6:45 AM",
                        "Martin Galloway and Julian Brooks just drove east toward Goochland at 6:00 AM to get the state fire marshal's official seal onto the M-19 chain before tonight",
                    ],
                    "falsely_believes": [
                        "Getting the fire marshal's signature before tonight completely saves today's 1:10 PM hearing"
                    ],
                    "hides": [
                        "Quiet steady admiration noticing how calmly Damian and Clara hold the room together under fire"
                    ],
                    "must_not_know": [
                        "Supernatural nature of the Halvorsens"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "The Quorum sits deadlocked 2-2 with Annapolis verifying `ANN-09` and Savannah sitting in Hearing Room One at 1:10 PM",
                        "Henrik's yellow pad holds Halvorsen Manor's exact $1.8M liquid escrow staging codes",
                    ],
                    "falsely_believes": [
                        "Margaret Fenwick only needs Annapolis's registry call rather than a second Charleston bank document"
                    ],
                    "hides": [
                        "Warm lingering morning stillness from last night focusing sharply into courtroom steel"
                    ],
                    "must_not_know": [
                        "That Vivienne still has Thomas Hargrave's December 1865 letter tucked in Alderbrook's salvaged safe box upstairs"
                    ],
                },
            },
            "cause_and_effect": "Beat 105 (Damian and Clara anchored themselves in quiet Friday-night intimacy while Whitaker lobbied St. Michaels and Greer prepared a dawn strike on Brooks) -> Because Marsh and Harlan deliver the 2-2-2 Quorum tally and Greer's morning motion attacking Brooks's M-19 lab credentials -> Henrik reveals Halvorsen Manor's $1.8M liquid staging pad, locking everyone straight onto 1:10 PM's chancery crucible.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Enjoy a cozy leisurely breakfast before calmly mentioning bad news.",
                    "original_chosen_reaction": "Wave off Clara's warm toast with clipped Baltimore impatience, snap the Quorum math onto the glass table in three sharp sentences, and lay Hendricks's dawn disqualification filing flat beside Henrik's yellow pad.",
                    "new_light_reframe": "Creates an electric HBO tonal snap straight out of Beat 105's fade-to-black.",
                    "voice_fingerprint_check": "Incisive, impatient Baltimore appellate clarity.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "obvious_cliche_reaction": "Act awed or passive around coastal dignitaries.",
                    "original_chosen_reaction": "Take a slow swallow of black coffee, read his cruiser log straight off a pocket notebook like any honest Virginia county sheriff, and note dryly that Margaret Fenwick declined Whitaker's breakfast invite to make a long-distance call to Annapolis.",
                    "new_light_reframe": "Gives a grounded, hopeful real-world detail without erasing the brutal 1:10 PM threat.",
                    "voice_fingerprint_check": "Laconic, observant Blue Ridge lawman steadiness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Clear, unhurried morning calm carrying smoothly out of last night's closeness straight into tactical readiness.",
                    "whole_life_pressure": "Five hours and thirty-five minutes until Magistrate Fletcher tests Halvorsen Manor's bank wire in open court.",
                    "sensory_perceptions": {
                        "sight": "Bright December frost glittering beyond sunroom glass, Clara calm in soft dark wool beside his elbow, Marsh's crisp navy coat, and Henrik's neat yellow wire-routing pad.",
                        "hearing": "Harlan flipping his pocket logbook and Marsh ticking off six coastal cities.",
                        "touch_and_kinesthetics": "Warm ceramic coffee mug steady against his fingers.",
                        "smell": "Fresh dark roast, winter frost off Marsh's wool lapels, and Vivienne's watered vervain cutting.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": [
                        "Last Sunday morning in this exact sunroom when Marsh first walked in with Hannah Greer's federal preemption summons."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, anchored calm",
                        "hidden_underlying_emotion": "Quiet satisfaction hearing Margaret Fenwick skipped Whitaker's breakfast to phone Annapolis",
                    },
                    "needs": ["Keep everyone aligned cleanly for 1:10 PM chancery court and ensure Brooks gets his fire-marshal seal cleanly"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Razor institutional urgency refusing wasted minutes when thirty-two hours remain before Alderbrook sells.",
                    "whole_life_pressure": "Two days until Baltimore's Board rules on whether her twenty-two-year career ends permanently.",
                    "sensory_perceptions": {
                        "sight": "Henrik's yellow pad showing a clean $1.8M Virginia bank-wire staging code right beside the coffee pot.",
                        "hearing": "Harlan confirming Margaret Fenwick skipped breakfast at the Blue Ridge Inn.",
                        "touch_and_kinesthetics": "Chilled fingers pressing flat against Hendricks's fresh Baltimore filing.",
                        "smell": "Coffee, sourdough toast, and cold mountain pine.",
                        "taste": "Dry morning air.",
                    },
                    "triggered_memories": ["Watching Paul Hendricks smirk during a Baltimore internal review five years ago."],
                    "emotions": {
                        "surface_emotion": "Clipped, formidable urgency",
                        "hidden_underlying_emotion": "Startled, deep respect spotting the $1.8M figure on Henrik's pad",
                    },
                    "needs": ["Lay out the 2-2-2 Quorum tally and Greer's assault on Brooks clearly ahead of 1:10 PM"],
                    "intentions": "Deliver both overnight hits straight and warn Vivienne what Fletcher will demand today.",
                    "internal_monologue": "Wait. One point eight million staged on Henrik's yellow pad? After giving away three hundred twelve acres of timber, these two brothers are really putting their last liquid capital on the block for Thomas Hargrave's granddaughter.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical lawman habit keeping eyes on every door and license plate across Main Street.",
                    "whole_life_pressure": "Running double shifts all weekend so his junior deputies do not get baited by Richmond security contractors.",
                    "sensory_perceptions": {
                        "sight": "Frost melting slowly off his cruiser hood along the gravel drive.",
                        "hearing": "Vivienne calmly setting her brass watering can beside the crimson cutting.",
                        "touch_and_kinesthetics": "Warm stoneware coffee mug warming his cold hands.",
                        "smell": "Black coffee and winter cedar.",
                        "taste": "Hot coffee.",
                    },
                    "triggered_memories": ["Pulling night shift during Season 1's Courthouse ambush."],
                    "emotions": {
                        "surface_emotion": "Steady, laconic poise",
                        "hidden_underlying_emotion": "Quiet approval seeing Martin Galloway and Julian Brooks driving hard for Goochland's fire-marshal stamp",
                    },
                    "needs": ["Report the Inn breakfast headcount and Galloway's Goochland trip cleanly"],
                    "intentions": "Deliver his field log concisely and confirm courthouse security for 1:10 PM.",
                    "internal_monologue": "Charleston and St. Michaels took Whitaker's free eggs; Annapolis walked straight down to the payphone corner calling Maryland. Good sign, provided we survive Magistrate Fletcher at one-ten.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp realization glancing at Henrik's yellow bank-wire pad right as Marsh mentions chancery security.",
                    "whole_life_pressure": "Thirty-two hours left on Alderbrook Hall's Goochland auction clock.",
                    "sensory_perceptions": {
                        "sight": "The crisp '$1,800,000 LIQUID ESCROW' header written in Henrik's neat upright hand.",
                        "hearing": "Marsh reading Hendricks's motion attacking Julian Brooks.",
                        "touch_and_kinesthetics": "Cool copper handle of the watering can still in her fingers.",
                        "smell": "Wet soil, red vervain, and dark coffee.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Lydia Brennan asking sharply last night whether two centuries-old landlords would watch Hargrave glass auction off."],
                    "emotions": {
                        "surface_emotion": "Still, unblinking scrutiny",
                        "hidden_underlying_emotion": "Stung pride colliding violently with awe that Halvorsen Manor would put $1.8M down without telling her first",
                    },
                    "needs": ["Confront the bank-wire figure cleanly before 1:10 PM and verify Galloway gets Goochland's state fire-marshal seal"],
                    "intentions": "Refuse any private mortgage lien from Halvorsen Manor while accepting that today's hearing decides everything.",
                    "internal_monologue": "One point eight million dollars on a yellow pad. If Damian thinks that buys him a quiet lien on Alderbrook Hall, he will learn otherwise before one-ten. Still, nobody risks nearly two million in cash as a parlor game.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Relentless prosecutor hustle driving east down I-64 with Julian Brooks at dawn.",
                    "whole_life_pressure": "Racing Goochland's fire marshal's Saturday morning office hours to get official Virginia State Police seal on Brooks's M-19 gas-chromatography chain.",
                    "sensory_perceptions": {
                        "sight": "Winter sun glaring bright over icy Goochland highway shoulders.",
                        "hearing": "Julian Brooks rehearsing every reagent lot number beside him in the passenger seat.",
                        "touch_and_kinesthetics": "Cold steering wheel steady in his gloved hands.",
                        "smell": "Heater dust and gas-station coffee.",
                        "taste": "Stale black coffee.",
                    },
                    "triggered_memories": ["Driving the same sixty miles east after Alderbrook burned on Thanksgiving night."],
                    "emotions": {
                        "surface_emotion": "Grim, focused momentum",
                        "hidden_underlying_emotion": "Quiet satisfaction staying two hours ahead of Hannah Greer's latest procedural dirty trick",
                    },
                    "needs": ["Secure Goochland fire-marshal countersignature on the M-19 report and get back to Bramwell by evening"],
                    "intentions": "Kill Greer's 'unlicensed field work' smear permanently with Virginia State Police ink.",
                    "internal_monologue": "Let Paul Hendricks's lawyers file all the motions they like in Baltimore. By tonight Julian's M-nineteen chromatogram carries Virginia State Police seal and Goochland's fire marshal's wet signature.",
                    "offscreen_activity": "Drives east to Goochland with Julian Brooks to obtain the state fire marshal's official countersignature authenticating the M-19 kerosene chromatography chain.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR SUNROOM - MORNING\n\n"
                "Cold winter sun pours across frosted glass. Damian pours black coffee calmly beside unshielded CLARA and HENRIK's yellow wire-routing pad while VIVIENNE HARGRAVE pauses near her crimson vervain cutting. ELEANOR MARSH steps briskly off the veranda ahead of ACTING SHERIFF HARLAN, waving off Clara's plate of warm toast.\n\n"
                "ELEANOR MARSH\n"
                "Save the sourdough for later, Miss Reid; we have five hours and thirty-five minutes until Magistrate Fletcher opens chancery court. Two overnight hits landed before dawn. First, Grant Whitaker locked St. Michaels custodian Owen Gallagher inside the Blue Ridge Inn past midnight alongside Victor Delacroix, giving severance two solid votes. Cape May and Wilmington stand with Bramwell after reading Julian's port overlays, leaving Annapolis and Savannah holding the whole coast. Second, Paul Hendricks's Baltimore defense lawyers just filed an emergency motion trying to disqualify Julian Brooks's M-nineteen kerosene chromatography as unlicensed rural field work.\n\n"
                "ACTING SHERIFF HARLAN flips his small county notebook open with calm Blue Ridge steadiness. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_deputy_harlan",
                    25,
                    {
                        "location": "halvorsen_manor_sunroom",
                        "knowledge_gained": "fenwick_skipped_whitaker_breakfast_to_call_annapolis_galloway_drove_to_goochland",
                    },
                    "Acting Sheriff Harlan reports Margaret Fenwick skipped Whitaker's breakfast to call Annapolis while Galloway and Brooks drove east to secure Goochland's state fire-marshal seal",
                )
                + "\n\n"
                "ACTING SHERIFF HARLAN\n"
                "Two silver linings off my morning log, folks. Martin Galloway and Julian Brooks already left at six sharp driving east to get Goochland's state fire marshal to countersign the M-nineteen lab chain under official Virginia State Police seal before tonight. And Senator Margaret Fenwick walked straight past Grant Whitaker's private breakfast room at six-forty-five so she could phone Annapolis's historical land-records office from the sunlit sidewalk.\n\n"
                "VIVIENNE HARGRAVE glances down at Henrik's yellow pad resting beside the coffee carafe, going crisp and razor-still.\n\n"
                "VIVIENNE HARGRAVE\n"
                "One point eight million dollars in staged liquid escrow? Henrik, Damian, before anybody walks into Hearing Room One at one-ten, understand me plainly: if Magistrate Fletcher requires a chancery surety bond to stay Sunday's foreclosure, I am not trading a Dominion Clearinghouse mortgage for a Halvorsen Manor lien.\n\n"
                "CLARA lifts her steady unshielded gaze to Vivienne with quiet warmth.\n\n"
                "CLARA\n"
                "Look at the bottom line Henrik wrote in black ink, Vivienne: zero lien, zero equity claim, zero rights over Alderbrook Hall. If Fletcher grants a forty-eight-hour clean-hands stay on Horace Whitaker's eighteen sixty-four conflict, Halvorsen Manor puts up the liquid surety with zero strings attached, right in front of Lydia Brennan's front-row seat. Now finish your coffee, everyone; we have a courtroom to hold at one-ten."
            )
        },
        "player_handoff": {
            "active_dilemma": "The Quorum sits deadlocked 2-2 (Charleston + St. Michaels vs. Cape May + Wilmington) with Annapolis verifying `ANN-09` and Savannah watching today's 1:10 PM chancery hearing; Greer attacked Brooks's M-19 lab credentials while Galloway races to Goochland for State Police seal, and Vivienne just discovered Halvorsen Manor staged $1.8M liquid escrow with zero lien back on Alderbrook.",
            "prompt": "Fast-forward five hours and thirty-five minutes to 1:10 PM Saturday afternoon inside Bramwell Courthouse Hearing Room One as Savannah's Lydia Brennan and Annapolis's Margaret Fenwick watch from the gallery while Clara and Vivienne collide Horace Whitaker's 1864 brokerage lien head-on against Hannah Greer's Sunday foreclosure clock.",
        },
    }

    # =========================================================================
    # BEAT 107: The Clean-Hands Bond (Saturday, Dec 5, 2026 | 1:10 PM)
    # =========================================================================
    move_107 = (
        "Five hours and thirty-five minutes later at one-ten Saturday afternoon inside "
        "Bramwell Courthouse Hearing Room One, I sit calmly beside Henrik behind the oak "
        "gallery rail with zero compulsion anywhere in the courtroom while Savannah's Lydia "
        "Brennan and Annapolis's Margaret Fenwick watch closely from the far wooden bench. "
        "As Magistrate Fletcher links Richmond's emergency chancery clerk onto the bench "
        "screen and Hannah Greer presses hard to send Alderbrook Hall to auction at four "
        "o'clock tomorrow, I rise smoothly when Fletcher names his brutal one-point-eight-"
        "million-dollar liquid surety price and sign Halvorsen Manor's irrevocable zero-lien "
        "escrow wire straight into county court custody without blinking once."
    )
    beat_107 = {
        "turn_metadata": {
            "beat_id": 107,
            "scene_title": "The Clean-Hands Bond",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2026-12-05T13:10:00Z",
            "in_world_day_label": "Saturday, Dec 5, 2026 | 1:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 35 minutes",
            "calendar_check": "Advances monotonically +5h 35m from Saturday 2026-12-05T07:35:00Z to 2026-12-05T13:10:00Z; grounded inside Bramwell Courthouse Hearing Room One.",
            "why_cut_here": "Formally plants NEW TRIGGER 2 (`trg_alderbrook_equitable_redemption_bond`) at a genuinely painful, irreversible HBO cost—staying Alderbrook Hall's Sunday 4:00 PM foreclosure for 48 hours strictly because Halvorsen Manor puts $1.8M of its remaining liquid capital into irrevocable chancery escrow with ZERO mortgage lien back on Alderbrook, forfeitable directly to Dominion Clearinghouse if Monday's federal court rejects Horace Whitaker's 1864 conflict bar or if any Halvorsen uses compulsion! Explicitly collides `trg_dominion_federal_preemption_stay`, suppressed `trg_alderbrook_winter_bloom_leverage`, and `trg_seaboard_quorum_censure_accord` live before Lydia Brennan and Margaret Fenwick.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Vivienne want a 48-hour chancery clean-hands stay stopping Sunday's 4:00 PM Alderbrook auction until Monday's federal court hears Horace Whitaker's 1864 conflict bar; Hannah Greer wants the auction confirmed immediately using Edmund's genuine 2019 default and the Beat 95 suspension of `trg_alderbrook_winter_bloom_leverage`.",
                    "what_if_they_fail": "If Damian balks at risking $1.8M liquid equity with zero security back, Alderbrook Hall sells Sunday at 4:00 PM and Savannah's Lydia Brennan votes to sever Bramwell two hours earlier.",
                    "why_now": "1:10 PM Saturday: 26 hours and 50 minutes until Goochland's Sunday sheriff auction and 25 hours until Sunday's Quorum roll call.",
                },
                "value_charge_flip": "alderbrook_foreclosure: imminent_sunday_eviction -> stayed_48h_at_1_8m_halvorsen_stake",
                "active_opposition_and_clock": "Hannah Greer's 5-day foreclosure clock + Monday 9:00 AM federal chancery ruling risking $1.8M Halvorsen forfeiture + Sunday 2:15 PM Quorum ballot.",
                "someone_behaves_badly": "Hannah Greer laughs once—a cool, razor-edged Richmond sound—telling Magistrate Fletcher aloud that no century-old landlord in Virginia wires one point eight million dollars in cash with zero mortgage lien back for a woman whose uncle they drowned in 1864.",
            },
            "core_problem": "Edmund Hargrave's 2019 $4.2M default is legally real and `trg_alderbrook_winter_bloom_leverage` remains lawfully suspended under federal preemption—meaning equitable chancery relief requires real skin on the table, not speeches.",
            "pressure_and_dilemma": "Posting $1.8M irrevocable liquid escrow with zero lien back on Alderbrook puts nearly all of Halvorsen Manor's remaining non-endowed wealth at risk of total forfeiture to Grant Whitaker on Monday if federal court breaks against them.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded at counsel table; Vivienne, Brennan, and Fenwick all observe vervain-steeped and clear-minded.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero Halvorsen compulsion anywhere in Virginia is explicitly written into Fletcher's chancery bond forfeiture clause.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "COLLISION: Season 1 Beat 44 fidei commissum commercial self-dealing precedent paired with Horace Whitaker's 1864 brokerage ledger supplies the exact legal ground for Fletcher's 48-hour equitable stay.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Greer flags Hendricks's morning challenge to Brooks's M-19 report; Fletcher reserves evidentiary admissibility until State Police seal arrives tonight.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero compulsion upheld cleanly inside Hearing Room One.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Fletcher confirms the Fourth Seal remains in U.S. Marshal federal escrow until Monday 9:00 AM.",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "suppressed_by_context",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "COLLISION: Explicitly remains SUPPRESSED under Beat 95's federal heritage preemption order—which is why Greer correctly argues Bramwell cannot invoke their Beat 75 pact to block foreclosure, forcing the $1.8M chancery bond!",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Staying Sunday's foreclosure keeps Vivienne Hargrave's estate standing unbroken through Monday Dec 7 midnight.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "COLLISION: Dominion's 2019 foreclosure sale is frozen 48 hours ONLY because Halvorsen Manor pledges $1.8M forfeitable directly to Dominion if preemption holds Monday morning.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "COLLISION: Savannah's Lydia Brennan watches Damian wire $1.8M with zero lien back on Alderbrook—answering her Beat 104 load-bearing challenge in stark silence!",
                },
                {
                    "trigger_id": "trg_alderbrook_equitable_redemption_bond",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_vivienne_hargrave", "npc_clara", "npc_grant_whitaker", "npc_hannah_greer"],
                    "interaction_or_collision": "NEW TRIGGER 2 PLANTED: 48-hour clean-hands chancery foreclosure stay secured by Halvorsen Manor's irrevocable $1.8M liquid escrow bond with zero lien back on Alderbrook Hall, forfeitable straight to Dominion on failed Monday conflict proof or any Halvorsen compulsion.",
                },
            ],
            "who_knows_what": {
                "npc_hannah_greer": {
                    "knows": [
                        "Magistrate Fletcher and Richmond's chancery clerk just stayed Sunday's 4:00 PM Alderbrook auction for 48 hours strictly on Halvorsen Manor's irrevocable $1.8M liquid zero-lien surety bond",
                        "Damian Halvorsen signed the $1.8M transfer without flinching in front of Savannah's Lydia Brennan and Annapolis's Margaret Fenwick",
                    ],
                    "falsely_believes": [
                        "Winning Monday morning's federal hearing will now hand Dominion both Alderbrook Hall AND $1.8M of Halvorsen cash"
                    ],
                    "hides": [
                        "Sharp genuine shock seeing Damian Halvorsen risk $1.8M with zero mortgage claim back on Vivienne's land"
                    ],
                    "must_not_know": [
                        "That Vivienne Hargrave is about to hand Clara Thomas Hargrave's December 1865 Charleston bank letter this evening"
                    ],
                },
                "npc_lydia_brennan": {
                    "knows": [
                        "Halvorsen Manor just wired $1.8M of its remaining liquid reserve into irrevocable chancery escrow with zero lien or claim on Alderbrook Hall to keep Thomas Hargrave's granddaughter standing through Monday",
                        "She just witnessed real load-bearing stewardship with zero theater",
                    ],
                    "falsely_believes": [
                        "Margaret Fenwick still needs one more piece of proof to swing Annapolis cleanly against Charleston"
                    ],
                    "hides": [
                        "Deep quiet conviction locking Savannah's Sunday ballot straight into Bramwell's column"
                    ],
                    "must_not_know": [
                        "That Isabel will publish the corroborated Charleston wharf bank record in tomorrow's Sunday Extra"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Alderbrook Hall's Sunday 4:00 PM sheriff auction is officially stayed 48 hours through Monday Dec 7",
                        "Damian and Henrik just risked $1.8M of their own money with zero legal claim on Alderbrook—forfeitable straight to Grant Whitaker if Monday breaks wrong",
                    ],
                    "falsely_believes": [
                        "She has nothing of equal weight left to bring to the table except her December 7 signature—until she remembers her grandfather Thomas Hargrave's sealed 1865 Charleston correspondence inside Alderbrook's salvaged safe box"
                    ],
                    "hides": [
                        "Fierce, shaken stillness refusing to cry in front of Hannah Greer while her mind races straight back to her salvaged tin box"
                    ],
                    "must_not_know": [
                        "That Julian Brooks also snapped an ultraviolet scan of the Fourth Seal box's underside before U.S. Marshals impounded it"
                    ],
                },
            },
            "cause_and_effect": "Beat 106 (Marsh warned of the 2-2-2 Quorum deadlock and Greer's morning challenge to Brooks while Henrik staged $1.8M liquid escrow) -> Because Damian signs Halvorsen Manor's irrevocable $1.8M zero-lien chancery bond cleanly before Magistrate Fletcher and Richmond's chancery clerk -> `trg_alderbrook_equitable_redemption_bond` freezes Sunday's Alderbrook foreclosure for 48 hours at brutal personal cost and wins Savannah's silent respect in the gallery.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah_greer",
                    "obvious_cliche_reaction": "Stomp out furious in defeat.",
                    "original_chosen_reaction": "Recover in two icy breaths, compliment Damian's 'expensively sentimental banking,' and insist Fletcher record the exact forfeiture trigger into the bench order so Monday morning's federal ruling hands Dominion $1.8M of Halvorsen cash alongside Alderbrook.",
                    "new_light_reframe": "Turns Damian's sacrifice into a terrifyingly real, double-edged Season 2 Finale sword.",
                    "voice_fingerprint_check": "Razor-smooth Richmond appellate venom.",
                },
                {
                    "character_id": "npc_lydia_brennan",
                    "obvious_cliche_reaction": "Applaud loudly from the gallery.",
                    "original_chosen_reaction": "Close her slim black Savannah notebook with a single quiet snap, meet Margaret Fenwick's eye across the wooden bench, and murmur four crisp words about load-bearing masonry.",
                    "new_light_reframe": "Understated HBO mastery—less is infinitely more powerful.",
                    "voice_fingerprint_check": "Dry, spare Savannah architect precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Calm, almost amused clarity laying $1.8M on an oak clerk's desk without feeling a single flicker of the old hoarding panic.",
                    "whole_life_pressure": "If Monday morning's federal hearing fails or anyone slips into compulsion, Halvorsen Manor loses nearly every liquid dollar it holds.",
                    "sensory_perceptions": {
                        "sight": "Fletcher's bench screen glowing with Richmond's chancery stamp, Greer's brief flicker of stunned surprise, Vivienne's razor-still profile, and Lydia Brennan snapping her black notebook shut.",
                        "hearing": "The clean click of Clerk Hollis stamping the irrevocable $1.8M escrow bond receipt.",
                        "touch_and_kinesthetics": "Cool brass pen steady between his fingers as he signs beside Henrik's countersignature.",
                        "smell": "Courtroom oak wax, damp winter wool, and crisp legal bond paper.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Handing away 312 prime timber acres in Season 1 Beat 58 and realizing a home is measured by what you keep standing, not what you lock away."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, unruffled poise",
                        "hidden_underlying_emotion": "Deep quiet peace honoring Nathaniel Hargrave's 1864 debt with real skin instead of apologies",
                    },
                    "needs": ["Watch Fletcher lock the 48-hour stay cleanly onto Goochland's docket and meet Vivienne on the portico afterward"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah_greer",
                    "entity_type": "human",
                    "unconscious_effects": "Instant appellate pivot locking the forfeiture teeth tight after Damian actually calls her bluff with $1.8M cash.",
                    "whole_life_pressure": "Needs to inform Grant Whitaker inside the Blue Ridge Inn that Sunday's auction just paused 48 hours—sweetened by a $1.8M Halvorsen forfeit target.",
                    "sensory_perceptions": {
                        "sight": "Damian Halvorsen's steady unhurried signature drying in black ink beneath '$1,800,000 IRREVOCABLE ZERO-LIEN SURETY'.",
                        "hearing": "Richmond's chancery clerk confirming receipt of the bank wire routing code.",
                        "touch_and_kinesthetics": "Polished leather briefcase clasp cold against her palm.",
                        "smell": "Lemon wood polish and crisp winter air.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Watching clients bluff on chancery bonds for twenty years and almost never seeing someone wire cash with zero lien back."],
                    "emotions": {
                        "surface_emotion": "Silky, razor-edged composure",
                        "hidden_underlying_emotion": "Cold professional alarm noticing Lydia Brennan and Margaret Fenwick exchanging a sharp look in the gallery",
                    },
                    "needs": ["Make sure Fletcher puts explicit forfeiture teeth onto the $1.8M escrow bond before adjourning"],
                    "intentions": "Lock the exact forfeiture trigger into the court order and warn that Brooks's M-19 report still faces Baltimore's challenge.",
                    "internal_monologue": "He actually wired one point eight million with zero lien on Alderbrook. Fine. Make sure the forfeiture clause runs straight to Dominion's receivership pool on Monday, because Grant is going to make sure they lose both the house and the cash.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "A lifetime of guarded self-reliance shaken cleanly to its foundation by a deed that asks nothing in return.",
                    "whole_life_pressure": "Alderbrook Hall survives past Sunday—and suddenly she remembers the waxed parcel of 1865 Charleston letters inside her salvaged tin safe.",
                    "sensory_perceptions": {
                        "sight": "Clerk Hollis handing her the stamped 48-hour Goochland foreclosure stay order.",
                        "hearing": "Hannah Greer's cold voice reading the $1.8M forfeiture clause aloud.",
                        "touch_and_kinesthetics": "Warm crisp court seal trembling nowhere inside her steady fingers.",
                        "smell": "Courtroom varnish and winter wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Her grandfather Thomas Hargrave's December 1865 wax-sealed packet tucked beneath Alderbrook's salvage papers."],
                    "emotions": {
                        "surface_emotion": "Glacial, dignified stillness",
                        "hidden_underlying_emotion": "Fierce, unvarnished respect burning clean through a century of Hargrave bitterness",
                    },
                    "needs": ["Get back to Halvorsen Manor immediately, face Damian and Henrik plainly, and open her salvaged 1865 safe tin for Clara"],
                    "intentions": "Accept the stamped stay order cleanly in court without giving Greer an ounce of emotion.",
                    "internal_monologue": "Zero lien. Forfeitable straight to Grant Whitaker if Monday breaks against us. You do not owe anybody tears, Vivienne; you owe them equal truth. And I know exactly what is sitting inside my salvaged tin box from Alderbrook.",
                },
                {
                    "character_id": "npc_lydia_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Architectural clarity satisfied in full by watching live structural load hold without a single hairline crack.",
                    "whole_life_pressure": "Sunday 2:15 PM roll call is twenty-five hours away.",
                    "sensory_perceptions": {
                        "sight": "Damian returning calmly to Clara's side behind the oak rail after signing away $1.8M in liquid escrow with zero claim on Alderbrook.",
                        "hearing": "Margaret Fenwick letting out one quiet, decisive breath beside her on the bench.",
                        "touch_and_kinesthetics": "Smooth black notebook cover snapping cleanly shut.",
                        "smell": "Old courtroom oak and winter rain.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Challenging Henrik and Damian last night beside the crimson vervain on their hearth."],
                    "emotions": {
                        "surface_emotion": "Spare, exacting composure",
                        "hidden_underlying_emotion": "Quiet admiration rarely earned in forty-nine years",
                    },
                    "needs": ["Check quietly with Margaret Fenwick on what Annapolis's land office told her this morning"],
                    "intentions": "Deliver one dry, unmistakable remark to Fenwick locking Savannah's mind.",
                    "internal_monologue": "Load-bearing masonry confirmed. One point eight million with zero mortgage back on a rival's estate. Victor Delacroix can keep his Charleston sherry; Savannah knows how it votes tomorrow.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Relentless front-page timing holding her Sunday Special Edition plates open until Galloway returns from Goochland.",
                    "whole_life_pressure": "Press operator demanding final copy lock by 10:00 PM tonight to hit every Bramwell porch and the Blue Ridge Inn lobby by sunrise.",
                    "sensory_perceptions": {
                        "sight": "Half-filled Sunday front-page layout waiting on the Charleston bank corroboration box.",
                        "hearing": "Her phone buzzing with Clara's quick text from Hearing Room One: 'STAY GRANTED. $1.8M HALVORSEN ZERO-LIEN BOND.'",
                        "touch_and_kinesthetics": "Warm keyboard keys under quick fingers.",
                        "smell": "Fresh printer ink and diner coffee.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Typing her Season 1 Thursday headline as fast as her fingers could move."],
                    "emotions": {
                        "surface_emotion": "Wired journalistic focus",
                        "hidden_underlying_emotion": "Unbought determination to print the $1.8M Halvorsen bond transparently right beside Horace Whitaker's coastal liens",
                    },
                    "needs": ["Get Galloway's State Police M-19 seal AND whatever corroborating Charleston bank name turns up before 10:00 PM press lock"],
                    "intentions": "Add a crisp sidebar reporting Halvorsen Manor's public $1.8M chancery escrow bond with zero spin.",
                    "internal_monologue": "One point eight million wired cleanly into public chancery escrow with zero lien on Alderbrook. That goes straight on page one too, right beside Horace Whitaker's coastal liens. No favors, full daylight.",
                    "offscreen_activity": "Updates her Sunday Special Edition layout at the Chronicle to report the public $1.8M chancery bond transparently while holding one top-column slot for Goochland's fire-marshal seal and Charleston bank corroboration.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - AFTERNOON\n\n"
                "Richmond's chancery clerk glows on MAGISTRATE FLETCHER's bench monitor. HANNAH GREER stands polished opposite CLARA and VIVIENNE HARGRAVE while LYDIA BRENNAN and MARGARET FENWICK watch closely from the wooden gallery beside Damian and HENRIK.\n\n"
                "HANNAH GREER\n"
                "Your Honor, Dr. Hargrave's Alderbrook glasshouse pact remains lawfully suspended under Richmond's federal preemption order, Paul Hendricks's counsel challenged Julian Brooks's rural lab work this morning, and Edmund Hargrave's four-point-two-million-dollar default is an undisputed modern commercial debt. Unless someone places hard liquid equity on your bench right now, Goochland's four PM Sunday auction proceeds on schedule. And frankly, Your Honor, no century-old landlord in Virginia wires cash with zero lien back for a family whose uncle drowned in eighteen sixty-four.\n\n"
                "MAGISTRATE FLETCHER\n"
                "Cut the speech, Counselor. Miss Reid entered certified eighteen sixty-five Treasury proof raising a genuine fidei commissum clean-hands conflict for Monday nine AM federal court. I will stay Sunday's Alderbrook eviction strictly forty-eight hours on two iron conditions: Halvorsen Manor wires an irrevocable one-point-eight-million-dollar liquid escrow bond before five PM with zero mortgage claim back on Alderbrook Hall, forfeitable straight to Dominion Clearinghouse if Monday's court rejects the conflict bar or if any Halvorsen breaks zero-compulsion law anywhere in Virginia.\n\n"
                "Damian rises smoothly, steps to Clerk Hollis's bench table, and signs the irrevocable wire authorization beside Henrik's neat signature without hesitation. Clerk Hollis stamps the green receipt sharp. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_alderbrook_equitable_redemption_bond",
                    100,
                    {
                        "name": "Alderbrook 1864 Clean-Hands Foreclosure Stay & Escrowed Redemption Bond",
                        "activation_status": "active",
                        "targets": ["pc_damian", "npc_henrik", "npc_vivienne_hargrave", "npc_clara", "npc_grant_whitaker", "npc_hannah_greer"],
                        "condition": "Stays Dominion Clearinghouse's Sunday 4:00 PM foreclosure eviction on Alderbrook Hall for 48 hours through Monday Dec 7 ONLY while Halvorsen Manor maintains its irrevocable $1.8M liquid chancery escrow bond with zero lien on Alderbrook pending Richmond federal court's 9:00 AM Monday ruling on Horace Whitaker's 1864 fidei commissum self-dealing bar.",
                        "exceptions": [
                            "If Richmond federal court rejects the 1864 conflict bar, fails to uphold Carver's handwriting chain, OR if any Halvorsen exercises compulsion anywhere in Virginia before Dec 7 midnight, the stay collapses instantaneously and Halvorsen Manor forfeits the entire $1.8M escrow bond directly to Dominion Clearinghouse",
                            "Cannot encumber Bramwell Crossing's permanently deeded 312-acre Municipal Waterworks & School Endowment Trust under any forfeiture outcome",
                            "Automatically returns the $1.8M bond to Halvorsen Manor and voids Dominion's 2019 collateral forfeiture clause if federal court upholds the 1864 fidei commissum conflict bar on Monday Dec 7",
                        ],
                        "hard_invariants": [
                            "Vivienne Hargrave remains wholly voluntary and vervain-steeped; Halvorsen Manor gains zero ownership, mortgage lien, or legal leverage over Alderbrook Hall",
                            "Zero Halvorsen compulsion permitted anywhere in Virginia across all banks, clerks, marshals, and Quorum custodians",
                        ],
                        "intensity_driver": "1_8m_irrevocable_halvorsen_bond_active_48h_stay_granted",
                        "cooldown_or_timer_hours": 48.0,
                    },
                    "Damian and Henrik wire $1.8M liquid Halvorsen capital into irrevocable zero-lien chancery escrow to freeze Sunday's Alderbrook foreclosure for 48 hours",
                    trigger_id="trg_alderbrook_equitable_redemption_bond",
                )
                + "\n\n"
                "HANNAH GREER blinks once, recovering in icy appellate smoothness.\n\n"
                "HANNAH GREER\n"
                "Expensively sentimental banking, Mr. Halvorsen. Record that forfeiture trigger word for word, Clerk Hollis: come Monday morning, Dominion collects both Alderbrook Hall and one point eight million dollars of Halvorsen cash.\n\n"
                "VIVIENNE HARGRAVE accepts the stamped forty-eight-hour Goochland stay order from Clerk Hollis without giving Greer a flicker of emotion.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Enjoy counting hypothetical checks, Counselor. Until Monday nine AM, Goochland's sheriff auction stays frozen under county and chancery seal, your grandfather's eighteen sixty-four brokerage conflict enters federal docket, and Alderbrook Hall stays right where Thomas Hargrave built it. See you Monday morning.\n\n"
                "In the far gallery, LYDIA BRENNAN snaps her slim black notebook shut with one crisp sound, glancing sideways at MARGARET FENWICK. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_lydia_brennan",
                    50,
                    {
                        "location": "courthouse_hearing_room",
                        "emotional": "clinical_exacting_challenge -> earned_decisive_respect",
                    },
                    "Lydia Brennan witnesses Halvorsen Manor wire $1.8M with zero lien back on Alderbrook Hall, settling Savannah's view of Bramwell's stewardship",
                )
                + "\n\n"
                "LYDIA BRENNAN\n"
                "Load-bearing masonry confirmed, Margaret. Tell me your Annapolis land-records clerk found what I think she found this morning, because Savannah already knows how its ink falls tomorrow afternoon."
            )
        },
        "player_handoff": {
            "active_dilemma": "NEW TRIGGER 2 (`trg_alderbrook_equitable_redemption_bond`) is locked live! Sunday's Alderbrook Hall auction is stayed 48 hours—at the brutal cost of $1.8M irrevocable Halvorsen liquid capital forfeitable straight to Dominion if Monday fails or any compulsion occurs—and Savannah's Lydia Brennan just nodded cleanly in the gallery!",
            "prompt": "Fast-forward four hours and thirty-five minutes to 5:45 PM Saturday dusk on Halvorsen Manor's rebuilt white-oak west portico overlooking the ceded 312 timber acres as Vivienne Hargrave confronts Damian and Henrik plainly over the $1.8M zero-lien bond—carrying a salvaged cedar-waxed tin box from Alderbrook's safe.",
        },
    }

    # =========================================================================
    # BEAT 108: No Debt Between Houses (Saturday, Dec 5, 2026 | 5:45 PM)
    # =========================================================================
    move_108 = (
        "Four hours and thirty-five minutes later at five-forty-five Saturday dusk on "
        "Halvorsen Manor's rebuilt white-oak west portico overlooking the frost-silvered "
        "three hundred and twelve timber acres deeded permanently to Bramwell's waterworks, "
        "I lean quietly against the dark rail beside Henrik and unshielded Clara as twilight "
        "settles over Mill Creek. Watching Dr. Vivienne Hargrave walk straight out through "
        "the glass porch doors with her shoulders squared, no tears anywhere near her eyes, "
        "and a soot-smudged brass safe tin tucked firmly beneath her arm, I meet her gaze "
        "levelly and wait without a single polished excuse."
    )
    beat_108 = {
        "turn_metadata": {
            "beat_id": 108,
            "scene_title": "No Debt Between Houses",
            "location_id": "loc_halvorsen_manor_west_portico",
            "in_world_timestamp": "2026-12-05T17:45:00Z",
            "in_world_day_label": "Saturday, Dec 5, 2026 | 5:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 35 minutes",
            "calendar_check": "Advances monotonically +4h 35m from Saturday 2026-12-05T13:10:00Z to 2026-12-05T17:45:00Z; grounded on Halvorsen Manor's rebuilt west portico.",
            "why_cut_here": "Pays off Vivienne Hargrave's fierce Tidewater pride after Beat 107's $1.8M zero-lien bond with raw, unsentimental adult dignity (zero weeping, zero cheap forgiveness—she treats the bond as partial balance on Nathaniel's 1864 account!) AND unlocks the exact corroborating primary brick Victor Delacroix demanded in Beat 103: **Thomas Hargrave's December 1865 private letter to Evelyn Reid** naming **Palmetto Exchange Bank of Charleston** as Horace Whitaker's concealed 1864 wharf syndicate!",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne wants to settle her proud reckoning with Damian and Henrik cleanly without owing Halvorsen Manor emotional servitude, and hand Clara the final primary proof from Alderbrook's salvaged safe; Clara wants the exact Charleston wharf bank name Delacroix demanded before Isabel's 10:00 PM press lock.",
                    "what_if_they_fail": "Without corroborating primary proof tying Horace Whitaker to Charleston's 1864 wharf syndicate, Delacroix can still argue `CHS-14` is an unverified footnote at tomorrow's Quorum roll call.",
                    "why_now": "5:45 PM Saturday: four hours and fifteen minutes before Isabel's 10:00 PM Sunday Special Edition press lock.",
                },
                "value_charge_flip": "reid_hargrave_halvorsen_bond: armed_truce -> unsentimental_equal_reckoning",
                "active_opposition_and_clock": "10:00 PM Chronicle press lock + 20.5 hours to Sunday 2:15 PM Quorum roll call + 30 hours to Dec 7 midnight.",
                "someone_behaves_badly": "Vivienne tells Damian sharply to his face not to expect gratitude or damp eyes for his $1.8M bond—calling it simply the first honest payment on a hundred-sixty-two-year-old ferry bill that should never have existed.",
            },
            "core_problem": "Putting $1.8M on the line for a proud adversary could easily create humiliating indebtedness—unless both houses treat it squarely as earned restitution between equals.",
            "pressure_and_dilemma": "Handing over Thomas Hargrave's private December 1865 letter to Evelyn Reid lays bare the last guarded secret inside Alderbrook's safe, yet it supplies the exact smoking gun to shatter Grant Whitaker's Charleston alliance tomorrow.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Vivienne stands permanently vervain-steeped on the portico while Clara stands cleanly unshielded beside Damian.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion; mutual free will forged through concrete sacrifice rather than words.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Thomas Hargrave's December 1865 letter names Palmetto Exchange Bank of Charleston as Horace Whitaker's concealed 1864 syndicate—corroborating `CHS-14` directly!",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Galloway and Brooks are driving back from Goochland right now with the fire-marshal seal.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero compulsion exercised anywhere.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Thomas Hargrave's letter also drops a chilling passing hint: Horace Whitaker once demanded to inspect the underside of the mahogany Fourth Seal box in winter 1864!",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Thomas Hargrave's December 1865 letter confirms he and Evelyn Reid wrote the sunset compact not to destroy Bramwell, but to ensure no Whitaker syndicate could ever divide Reid and Hargrave again.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "Naming Palmetto Exchange Bank of Charleston arms Monday's federal clean-hands motion and Sunday's Chronicle Special Edition.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "COLLISION: Delacroix's exact Beat 103 evidentiary bar ('corroborating primary bank record naming Horace's Charleston syndicate') is now met in 1865 iron-gall ink!",
                },
                {
                    "trigger_id": "trg_alderbrook_equitable_redemption_bond",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_vivienne_hargrave", "npc_clara", "npc_grant_whitaker", "npc_hannah_greer"],
                    "interaction_or_collision": "Halvorsen Manor's $1.8M liquid escrow bond holds Alderbrook Hall safe through Monday morning while Vivienne treats it cleanly as equal restitution.",
                },
            ],
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Halvorsen Manor risked $1.8M with zero lien back on Alderbrook Hall right beside the 312 ceded timber acres",
                        "Her salvaged Alderbrook safe tin holds Thomas Hargrave's December 9, 1865 unsent draft letter to Evelyn Reid naming Palmetto Exchange Bank of Charleston as Horace Whitaker's concealed 1864 coastal wharf syndicate",
                    ],
                    "falsely_believes": [
                        "Thomas Hargrave's brief postscript about Horace inspecting the Fourth Seal box's underside is merely old paranoia"
                    ],
                    "hides": [
                        "Deep, quiet relief feeling an ugly hundred-sixty-year feud finally transform into honest mutual standing"
                    ],
                    "must_not_know": [
                        "That Julian Brooks actually snapped an ultraviolet scan of the Fourth Seal box's underside right before U.S. Marshals impounded it"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Thomas Hargrave's December 9, 1865 letter explicitly names Palmetto Exchange Bank of Charleston as Horace Whitaker's 1864 brokerage vehicle targeting Charleston Wharf 14 and Annapolis Dock 9",
                        "They now have the exact corroborating primary bank record Victor Delacroix demanded—with four hours left before Isabel's 10:00 PM Sunday Extra press lock",
                    ],
                    "falsely_believes": [
                        "This letter guarantees a clean 4-2 Quorum win tomorrow without Charleston trying any further federal courtroom ambush on Monday"
                    ],
                    "hides": [
                        "Quiet awe watching Vivienne and Damian meet on completely unarmored, unsentimental equal ground"
                    ],
                    "must_not_know": [
                        "That Grant Whitaker is already arranging a surprise Baltimore Federal Appellate Emergency Panel for Monday morning"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Vivienne Hargrave refuses cheap tears yet just placed her grandfather's final guarded 1865 letter cleanly onto their shared table",
                        "Palmetto Exchange Bank of Charleston was the exact maritime brokerage house Victor Delacroix's great-grandfather used in 1864",
                    ],
                    "falsely_believes": [
                        "Seeing Palmetto Exchange Bank in print tomorrow will force Victor Delacroix to back down completely"
                    ],
                    "hides": [
                        "Quiet steady warmth feeling a 162-year weight shift cleanly on his scarred left shoulder"
                    ],
                    "must_not_know": [
                        "That Delacroix will vote Sever anyway out of pride and join Whitaker's Monday subpoena list"
                    ],
                },
            },
            "cause_and_effect": "Beat 107 (Damian and Henrik wired $1.8M into irrevocable zero-lien chancery escrow to stay Sunday's Alderbrook auction) -> Because Vivienne meets them unsentimentally on the west portico as equals and opens Thomas Hargrave's December 1865 safe tin naming Palmetto Exchange Bank of Charleston -> Clara gains the exact corroborating primary Charleston bank proof needed for Isabel's 10:00 PM Sunday Extra and tomorrow's Quorum roll call.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Tearfully hug Damian and tell him 1864 is completely forgiven.",
                    "original_chosen_reaction": "Stand straight beside the frost-silvered timber ridge, tell Damian flatly she will not weep or owe him gratitude for paying an honest installment on Nathaniel Hargrave's ledger, and set Thomas Hargrave's soot-smudged 1865 safe tin cleanly onto the rail so both houses fight tomorrow on equal footing.",
                    "new_light_reframe": "Deepens Vivienne into an unforgettable prestige-TV equal—never softened into a grateful dependent.",
                    "voice_fingerprint_check": "Crisp, unsentimental Cambridge-Tidewater dignity.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Give a sentimental speech about redemption.",
                    "original_chosen_reaction": "Read the name 'Palmetto Exchange Bank of Charleston' off Thomas Hargrave's faded ink and note in one grave sentence that Victor Delacroix's own great-grandfather banked there in 1864.",
                    "new_light_reframe": "Connects personal restitution straight into lethal institutional plotting.",
                    "voice_fingerprint_check": "Spare, resonant nineteenth-century weight.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, earned ease accepting Vivienne's blunt refusal of gratitude without a trace of wounded ego.",
                    "whole_life_pressure": "Four hours until Isabel locks her Sunday Extra presses and twenty hours until the Quorum roll call.",
                    "sensory_perceptions": {
                        "sight": "Silver frost spreading across the 312 ceded timber acres below the rebuilt white-oak rail; Vivienne lifting a crisp folded 1865 rag sheet from her soot-smudged tin.",
                        "hearing": "Dusk wind moving through bare Mill Creek hemlocks and Clara drawing a sharp delighted breath over the bank name.",
                        "touch_and_kinesthetics": "Cold sanded white-oak railing solid beneath his palms.",
                        "smell": "Frost, cedar resin, faint kerosene soot off the salvaged safe tin, and pine.",
                        "taste": "Cold evening air.",
                    },
                    "triggered_memories": [
                        "Standing beside Mill Creek with Vivienne and Henrik in Beat 85 holding Nathaniel's brass compass."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, steady respect",
                        "hidden_underlying_emotion": "Genuine quiet relief knowing Vivienne stands beside them cleanly as an equal, not a debtor",
                    },
                    "needs": ["Get Thomas Hargrave's December 1865 letter straight down to Isabel's Chronicle pressroom before ten tonight"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce aristocratic honesty balancing the scales immediately so neither house looks down on the other.",
                    "whole_life_pressure": "Forty-eight hours left until Monday's federal court decides Alderbrook's fate and Halvorsen Manor's $1.8M escrow bond.",
                    "sensory_perceptions": {
                        "sight": "Three hundred twelve ceded timber acres darkening under winter dusk beyond Henrik's rebuilt portico.",
                        "hearing": "Henrik recognizing 'Palmetto Exchange Bank of Charleston' instantly.",
                        "touch_and_kinesthetics": "Cool soot-marked brass tin edge resting flat on white oak.",
                        "smell": "Cold twilight pine and old rag paper.",
                        "taste": "Crisp dusk air.",
                    },
                    "triggered_memories": ["Pulling this exact tin box out of Alderbrook's study floor safe as smoke poured across her conservatory glass."],
                    "emotions": {
                        "surface_emotion": "Crisp, level pride",
                        "hidden_underlying_emotion": "Quiet, hard-won trust in two brothers who bled real equity without asking a cent back",
                    },
                    "needs": ["Deliver Thomas Hargrave's December 1865 letter directly to Clara for Isabel's Sunday Extra and keep Monday's focus razor-sharp"],
                    "intentions": "State her unsentimental terms plainly and place the Charleston smoking gun into Clara's hands.",
                    "internal_monologue": "No debt between houses. You put one point eight million on Fletcher's bench with zero strings; I lay Thomas Hargrave's last guarded eighteen sixty-five letter straight onto your rail. Now let us bury Grant Whitaker's Charleston alliance tonight.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Archival electricity clicking every piece from Beat 44 through Beat 103 into one unbroken line.",
                    "whole_life_pressure": "Must reach Isabel's Chronicle newsroom well before the 10:00 PM Sunday Extra press lock.",
                    "sensory_perceptions": {
                        "sight": "Thomas Hargrave's upright 1865 iron-gall hand spelling out 'Palmetto Exchange Bank of Charleston' directly beside Evelyn Reid's name.",
                        "hearing": "Vivienne's crisp, unsentimental cadence echoing across the frost-cold porch.",
                        "touch_and_kinesthetics": "Dry fragile 1865 rag stock protected gently inside her wool coat sleeve.",
                        "smell": "Old cedar, winter pine, and faint ink.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Reading Victor Delacroix's arrogant challenge in the Blue Ridge Inn dining alcove last night."],
                    "emotions": {
                        "surface_emotion": "Bright, razor-sharp focus",
                        "hidden_underlying_emotion": "Deep quiet joy watching Vivienne and Damian finally stand without a shred of armor between them",
                    },
                    "needs": ["Get this 1865 letter photographed and authenticated beside Brooks's port plats for Isabel's Sunday Extra before ten"],
                    "intentions": "Confirm the letter satisfies Delacroix's exact bar and note Thomas Hargrave's strange postscript about the Fourth Seal box.",
                    "internal_monologue": "Palmetto Exchange Bank of Charleston, written in Thomas Hargrave's own hand in December eighteen sixty-five. Victor Delacroix asked for one corroborating primary bank record. Isabel is going to put it on every doorstep in Bramwell Crossing by sunrise.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Long nineteenth-century memory instantly linking Palmetto Exchange Bank to Charleston's founding custody trust.",
                    "whole_life_pressure": "Cold dusk breeze tightening his scarred left shoulder beneath his dark wool coat.",
                    "sensory_perceptions": {
                        "sight": "The clean blue-gray dusk settling over the municipal timber ridge below his rebuilt oak rail.",
                        "hearing": "Clara reading Thomas Hargrave's brief postscript about Horace Whitaker examining the mahogany Fourth Seal box's underside.",
                        "touch_and_kinesthetics": "Warm oak rail steady beneath his right hand.",
                        "smell": "Pine frost and faint soot.",
                        "taste": "Winter air.",
                    },
                    "triggered_memories": ["Hearing Charleston merchants whisper about Palmetto Exchange Bank's quiet maritime foreclosure notes in 1864."],
                    "emotions": {
                        "surface_emotion": "Solemn, attentive calm",
                        "hidden_underlying_emotion": "Sudden uneasy curiosity over Thomas Hargrave's postscript about the underside of the mahogany box",
                    },
                    "needs": ["Confirm the Charleston bank tie immediately and flag Thomas's postscript for Julian Brooks tonight"],
                    "intentions": "Connect Palmetto Exchange Bank to Charleston's 1864 trust and urge Clara to drive straight to Isabel's newsroom.",
                    "internal_monologue": "Palmetto Exchange Bank of Charleston breaks Delacroix's argument in half tomorrow. Wait—why did Thomas Hargrave write that Horace Whitaker insisted on turning the mahogany Fourth Seal box upside down in eighteen sixty-four? Ask Julian Brooks if his Thanksgiving scans caught the base.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Exhausted triumph cradling the Goochland fire marshal's wet-ink Virginia State Police countersignature.",
                    "whole_life_pressure": "Returning west up the Blue Ridge highway with Martin Galloway toward Isabel's newsroom before 9:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Headlights cutting across dark mountain pines as Galloway drives steady.",
                        "hearing": "Galloway grunting quiet approval at the heavy state seal sitting between them on the truck seat.",
                        "touch_and_kinesthetics": "Warm vinyl evidence binder safe across his knees.",
                        "smell": "Truck heater air and damp wool.",
                        "taste": "Diner peppermint.",
                    },
                    "triggered_memories": ["Snapping quick 360-degree ultraviolet documentation frames of the sealed mahogany Fourth Seal box right before U.S. Marshals lifted it in Beat 95."],
                    "emotions": {
                        "surface_emotion": "Tired, crisp satisfaction",
                        "hidden_underlying_emotion": "Quiet relief knowing Paul Hendricks's Baltimore motion just died on arrival",
                    },
                    "needs": ["Deliver the State Police M-19 seal directly to Isabel and Clara at the Chronicle by nine-thirty"],
                    "intentions": "Neutralize Greer's lab challenge cleanly before Sunday's press run.",
                    "internal_monologue": "Goochland's state fire marshal countersigned every single chromatogram page under Virginia State Police seal. Let Hannah Greer wave Paul Hendricks's motion at Magistrate Fletcher now.",
                    "offscreen_activity": "Rides back west with Martin Galloway carrying the Goochland state fire marshal's wet-ink Virginia State Police countersignature authenticating the M-19 kerosene lab chain.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR WEST PORTICO - DUSK\n\n"
                "Winter twilight silvers the three hundred and twelve ceded timber acres below Henrik's rebuilt white-oak rail. VIVIENNE HARGRAVE steps straight out beside Damian, HENRIK, and CLARA carrying a soot-smudged brass safe tin, setting it crisp on the dark wood with dry eyes and iron posture.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Do not expect damp eyes or grateful bows on your porch, Damian Halvorsen. Putting one point eight million dollars onto Magistrate Fletcher's bench with zero lien back on Alderbrook Hall does not make me your debtor; it simply enters the first honest credit onto a hundred-sixty-two-year-old river ledger that never should have been opened. No debt runs between our houses tonight, and neither of us walks into Monday hiding behind favors. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_vivienne_hargrave",
                    75,
                    {
                        "location": "halvorsen_manor_west_portico",
                        "emotional": "fierce_transparent_defiance -> unsentimental_equal_solidarity",
                    },
                    "Vivienne Hargrave refuses humiliating gratitude, honors Halvorsen Manor's $1.8M zero-lien bond as honest restitution between equals, and opens Alderbrook's salvaged safe tin",
                )
                + "\n\n"
                "She snaps open the scorched brass latch and slides a folded December eighteen sixty-five rag-paper letter cleanly into Clara's waiting hand. "
                + sc(
                    "W",
                    "object",
                    "obj_1865_thomas_hargrave_charleston_letter",
                    100,
                    {
                        "ownership_possession": "npc_clara",
                        "spatial_location": "halvorsen_manor_west_portico",
                        "physical_condition": "authenticated_dec_9_1865_thomas_hargrave_letter_naming_palmetto_exchange_bank_charleston",
                    },
                    "Vivienne hands Clara Thomas Hargrave's salvaged December 9, 1865 letter naming Palmetto Exchange Bank of Charleston as Horace Whitaker's concealed 1864 coastal syndicate",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Pulled out of my study floor safe while the east wing burned. Thomas Hargrave's December ninth, eighteen sixty-five draft letter to Evelyn Reid. Read paragraph two aloud, Miss Reid, because Victor Delacroix asked last night for one corroborating primary bank record tying Horace Whitaker to Charleston's harbor.\n\n"
                "CLARA unfolds the crisp brown iron-gall page carefully under the warm brass porch lamp.\n\n"
                "CLARA\n"
                "Listen to this: 'Evelyn, Horace Whitaker's Richmond brokerage operates along the coast behind Palmetto Exchange Bank of Charleston, holding silent wharf notes against both Charleston Wharf Fourteen and Annapolis Dock Nine, waiting strictly for one house to fall.' That is Delacroix's exact missing brick, Vivienne! And wait, read Thomas's brief postscript at the bottom: 'Horace even demanded to inspect the exterior brass underside of our mahogany Fourth Seal box before sailing east.'\n\n"
                "HENRIK straightens sharply beside his scarred left shoulder, looking straight down the dark Mill Creek drive.\n\n"
                "HENRIK\n"
                "Palmetto Exchange Bank of Charleston was the exact maritime vault Victor Delacroix's great-grandfather banked through in sixty-four. Drive straight to Isabel's newsroom before her ten o'clock press lock, Clara, and ask Julian Brooks when he arrives from Goochland whether his forensic cameras ever caught the underside of that mahogany box before U.S. Marshals took it."
            )
        },
        "player_handoff": {
            "active_dilemma": "Vivienne honored the $1.8M zero-lien bond cleanly as equal restitution and delivered Thomas Hargrave's December 1865 letter naming **Palmetto Exchange Bank of Charleston** (corroborating `CHS-14` and `ANN-09` for Isabel's 10:00 PM Sunday Extra!) while dropping an ominous 1864 clue about Horace Whitaker inspecting the underside of the impounded Fourth Seal box.",
            "prompt": "Fast-forward three hours and forty-five minutes to 9:30 PM Saturday night inside the humming Bramwell Chronicle newsroom as Isabel locks her explosive Sunday Special Edition right as Martin Galloway and Julian Brooks walk in carrying Goochland's wet-ink Virginia State Police M-19 seal.",
        },
    }

    return [
        (move_105, beat_105),
        (move_106, beat_106),
        (move_107, beat_107),
        (move_108, beat_108),
    ]


def _build_chunk_9_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 109-112 (Sunday Extra, The Roll Call of Six, The Last Man at the Inn, Twenty-Four Hours and Fifty Minutes)."""

    # =========================================================================
    # BEAT 109: Sunday Extra (Saturday, Dec 5, 2026 | 9:30 PM)
    # =========================================================================
    move_109 = (
        "Three hours and forty-five minutes later at nine-thirty Saturday night inside the "
        "warm, roaring pressroom of the Bramwell Chronicle thirty minutes before Sunday's "
        "Special Edition locks onto the rollers, I stand back quietly beside unshielded "
        "Clara and Vivienne while Isabel places Thomas Hargrave's December eighteen sixty-five "
        "Palmetto Exchange Bank letter cleanly under her copy camera. Stepping calmly aside "
        "as the frost-rimed street door bangs open and Martin Galloway strides in ahead of "
        "Julian Brooks waving a heavy Virginia State Police forensic seal folder straight "
        "over Isabel's layout counter, I listen closely as Clara asks Brooks whether his "
        "Thanksgiving cameras ever caught the brass underside of the mahogany Fourth Seal box."
    )
    beat_109 = {
        "turn_metadata": {
            "beat_id": 109,
            "scene_title": "Sunday Extra",
            "location_id": "loc_bramwell_chronicle_newsroom",
            "in_world_timestamp": "2026-12-05T21:30:00Z",
            "in_world_day_label": "Saturday, Dec 5, 2026 | 9:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h 45m from Saturday 2026-12-05T17:45:00Z to 2026-12-05T21:30:00Z; grounded inside the Bramwell Chronicle newsroom.",
            "why_cut_here": "Pays off three convergent counter-weapons cleanly before Sunday's Quorum roll call: (1) Isabel locks her fiercely independent Sunday Special Edition printing BOTH Horace Whitaker's Palmetto Exchange Bank of Charleston / Annapolis Dock Nine proof AND Halvorsen Manor's public $1.8M chancery bond with zero favors; (2) Galloway and Brooks deliver Goochland's wet-ink Virginia State Police fire-marshal seal crushing Paul Hendricks's Baltimore motion dead; and (3) Brooks reveals he DID capture a 360-degree ultraviolet sweep of the mahogany Fourth Seal box's underside before U.S. Marshals took escrow, setting up Beat 112's Finale-eve bombshell!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel wants final verification on both Thomas Hargrave's Palmetto Exchange Bank letter and Galloway's State Police M-19 seal before her 10:00 PM press lock; Clara wants Julian Brooks to check his Thanksgiving ultraviolet raw files for whatever Horace Whitaker inspected under the Fourth Seal box.",
                    "what_if_they_fail": "If the Sunday Extra misses 10:00 PM press lock or carries one unverified digit, Charleston's Victor Delacroix shreds it on the Quorum floor at 2:15 PM tomorrow.",
                    "why_now": "9:30 PM Saturday: 30 minutes until Chronicle press lock and 16 hours 45 minutes until Sunday's Seaboard Quorum roll call.",
                },
                "value_charge_flip": "evidentiary_posture: defensive_rebuttal -> corroborated_public_detonation",
                "active_opposition_and_clock": "10:00 PM Sunday Extra press lock + 16.75 hours to Sunday Quorum roll call + Monday Dec 7 midnight sunset.",
                "someone_behaves_badly": "Isabel cuts off Clara's brief hesitation over publishing Halvorsen Manor's exact $1.8M escrow wire figure on page one, snapping fiercely that nobody gets soft-focus editing in her newsroom and the Chronicle prints every public court figure straight.",
            },
            "core_problem": "Isabel's independent pressroom gives Bramwell zero preferential treatment, yet absolute documentary transparency is the one weapon Grant Whitaker's private Blue Ridge Inn rooms cannot survive.",
            "pressure_and_dilemma": "Publishing the full Palmetto Exchange Bank and Annapolis Dock Nine exposé at sunrise guarantees Grant Whitaker knows his safe-harbor pitch is dead before 2:15 PM, pushing a cornered billionaire toward his most dangerous Monday endgame.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded while Vivienne stands vervain-steeped beside the roaring printing press.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion; Isabel's fierce independence explicitly honored under the covenant's press exception.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Palmetto Exchange Bank of Charleston and Annapolis Dock Nine lock onto Sunday's front page, proving seven-charter fidei commissum conflict in broad daylight.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Goochland's State Fire Marshal countersigns Julian Brooks's M-19 gas-chromatography chain under official Virginia State Police seal, defeating Paul Hendricks's Baltimore disqualification motion.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Zero compulsion verified throughout every evidence step.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "FORESHADOW PAYOFF: Brooks realizes he captured raw ultraviolet scans of the mahogany Fourth Seal box's brass underside right before Beat 95's Marshal impound and heads straight to the annex lab to enhance them.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "26 hours and 30 minutes remain until Monday Dec 7 midnight.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "State Police M-19 seal plus Palmetto Exchange Bank proof prepare maximum pressure ahead of Monday's federal sitting.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "Sunday Special Edition drops straight into the Blue Ridge Inn lobby and Founders' Archive before the 2:15 PM Quorum roll call.",
                },
                {
                    "trigger_id": "trg_alderbrook_equitable_redemption_bond",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_vivienne_hargrave", "npc_clara", "npc_grant_whitaker", "npc_hannah_greer"],
                    "interaction_or_collision": "Isabel publishes Halvorsen Manor's public $1.8M zero-lien chancery bond straight on page one with complete editorial impartiality.",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Thomas Hargrave's December 9, 1865 letter corroborates Palmetto Exchange Bank of Charleston as Horace Whitaker's concealed 1864 coastal syndicate behind CHS-14 and ANN-09",
                        "Goochland's state fire marshal just countersigned Julian Brooks's M-19 arson chromatograms under official Virginia State Police seal",
                        "Her Sunday Special Edition hits every Bramwell porch and the Blue Ridge Inn lobby desk at 6:00 AM sharp",
                    ],
                    "falsely_believes": [
                        "Printing the full Palmetto Exchange Bank proof will force Grant Whitaker to pack his convoy and concede by Sunday night"
                    ],
                    "hides": [
                        "Pure electric reporter's exhilaration hearing the Heidelberg press plates lock into place"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind the Halvorsens or the six coastal custodians"
                    ],
                },
                "npc_julian_brooks": {
                    "knows": [
                        "His M-19 arson lab chain now carries official Virginia State Police and Goochland Fire Marshal seal, neutering Paul Hendricks's Baltimore motion completely",
                        "He captured raw 360-degree ultraviolet frames of the mahogany Fourth Seal box's exterior brass underside on Tuesday morning right before U.S. Marshals impounded it",
                    ],
                    "falsely_believes": [
                        "The underside brass plate will probably just hold an old 1864 foundry serial stamp rather than Horace Whitaker's concealed signature"
                    ],
                    "hides": [
                        "Exhausted forensic curiosity pulling him straight back to the Courthouse Annex computer before sleeping"
                    ],
                    "must_not_know": [
                        "That his ultraviolet enhancement will uncover Horace Whitaker's concealed fifth iron-gall seal mark beneath oxidized lacquer"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Goochland's State Fire Marshal signed every M-19 chromatogram cleanly under Virginia State Police seal",
                        "Isabel's Sunday Extra will drop like a grenade on Grant Whitaker's Blue Ridge Inn breakfast table tomorrow morning",
                    ],
                    "falsely_believes": [
                        "Winning tomorrow's Quorum vote leaves Whitaker zero institutional moves left before Monday's unsealing"
                    ],
                    "hides": [
                        "Bone-deep driving fatigue warmed by genuine pride watching honest Virginia lawmen and reporters beat Richmond lobbyists cleanly"
                    ],
                    "must_not_know": [
                        "That Whitaker already mobilized a three-judge Baltimore Federal Appellate Emergency Panel heading south in snow tomorrow night"
                    ],
                },
            },
            "cause_and_effect": "Beat 108 (Vivienne delivered Thomas Hargrave's December 1865 Palmetto Exchange Bank letter and flagged Horace's curiosity about the Fourth Seal box's underside) -> Because Isabel locks her Sunday Special Edition with zero favors while Galloway delivers Goochland's State Police M-19 seal and Brooks remembers his raw ultraviolet underside scans -> Bramwell walks into Sunday's 2:15 PM Quorum roll call holding corroborated coastal proof while Brooks begins the overnight scan that sets up Act III's final bombshell.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Soften coverage of Damian's $1.8M chancery wire out of friendship with Clara.",
                    "original_chosen_reaction": "Cut Clara off sharply the instant she mentions privacy around the $1.8M escrow bond and point straight to her front-page galley: every public dollar, every Virginia seal, and every 1864 bank name prints clean with zero favors.",
                    "new_light_reframe": "Keeps Isabel 100% authentic, unbought, and true to Season 1 Beat 60.",
                    "voice_fingerprint_check": "Fast, sharp small-town investigative fire.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "obvious_cliche_reaction": "Dramatically announce he already solved the hidden secret of the mahogany box.",
                    "original_chosen_reaction": "Stop mid-sip of bitter newsroom coffee with quiet scientific precision, check his pocket shot log from Tuesday morning, and realize he photographed the exterior brass underside under UV strictly out of museum habit—heading straight to the Annex to enhance the raw TIFF files.",
                    "new_light_reframe": "Makes Beat 112's cliffhanger reveal feel 100% earned by authentic conservation forensics.",
                    "voice_fingerprint_check": "Modest, exacting forensic-scholar cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Dry amusement watching Isabel shut down any hint of favorable editing while locking the exact front page that breaks Whitaker's weekend.",
                    "whole_life_pressure": "Less than seventeen hours until six coastal custodians cast their signed public roll-call ballots.",
                    "sensory_perceptions": {
                        "sight": "Glossy wet-ink Virginia State Police ribbon gleaming on Galloway's binder, Isabel's bold Sunday headline glowing on her proofing screen, and Brooks flipping his pocket shot log.",
                        "hearing": "The Heidelberg press warming up with a deep rhythmic thrum behind the glass partition.",
                        "touch_and_kinesthetics": "Warm newsroom heat contrasting with cold winter wind whenever the street door swings.",
                        "smell": "Soy printer ink, wet snow off Galloway's boots, and burnt newsroom coffee.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Isabel refusing to yield her notebook in Hearing Room One during Season 1 Beat 38."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, steady satisfaction",
                        "hidden_underlying_emotion": "Sharp alert curiosity watching Brooks head back into the snow to enhance the Fourth Seal box's underside scan",
                    },
                    "needs": ["Let Isabel lock her Sunday Extra cleanly and give Brooks space to process his UV TIFFs at the Annex"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Iron editorial pride refusing to soften a single public court line for friends or enemies alike.",
                    "whole_life_pressure": "Pressman counting down twenty-eight minutes to plate lock for 3,500 Sunday Special Edition copies.",
                    "sensory_perceptions": {
                        "sight": "Thomas Hargrave's crisp 1865 cursive beside Galloway's embossed State Police fire-marshal seal.",
                        "hearing": "The proofing press kicking into steady run rhythm in the rear bay.",
                        "touch_and_kinesthetics": "Warm plastic mouse clicking 'SEND TO PLATE' with crisp finality.",
                        "smell": "Fresh ink, ozone, and hot toner.",
                        "taste": "Stale black espresso.",
                    },
                    "triggered_memories": ["Running her Season 1 Thursday morning bond exposé while Caldwell's lawyers threatened libel."],
                    "emotions": {
                        "surface_emotion": "Crisp, fierce newsroom command",
                        "hidden_underlying_emotion": "Unadulterated journalistic joy putting Grant Whitaker's 1864 coastal syndicate on every doorstep by six AM",
                    },
                    "needs": ["Lock the Sunday Special Edition plates cleanly on the dot at ten and drop a fresh bundle personally onto the Blue Ridge Inn desk at sunrise"],
                    "intentions": "Confirm every verification point aloud and defend her page-one coverage of the $1.8M Halvorsen bond without apology.",
                    "internal_monologue": "Palmetto Exchange Bank of Charleston, Annapolis Dock Nine, State Police seal on M-nineteen kerosene, and Halvorsen Manor's public one-point-eight-million zero-lien bond all verified on page one. Let Hannah Greer frame this copy beside her subpoena.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Road-weary tenacity relieved to watch a clean Virginia fire marshal shut down a slick Baltimore lawyer's procedural trick.",
                    "whole_life_pressure": "Two hundred forty miles of icy highway in one day and his stiff left knee aching hard in the cold.",
                    "sensory_perceptions": {
                        "sight": "Isabel's Sunday front-page headline stretching bold black ink across her proofing monitor.",
                        "hearing": "Julian Brooks suddenly catching his breath over his Tuesday camera log.",
                        "touch_and_kinesthetics": "Heavy laminated Virginia State Police seal resting solid beneath his palm.",
                        "smell": "Wet highway grit, printer ink, and warm coffee.",
                        "taste": "Bitter diner coffee.",
                    },
                    "triggered_memories": ["Watching Catherine Caldwell's shell defense unravel in open Town Hall during Season 1 Beat 56."],
                    "emotions": {
                        "surface_emotion": "Gruff, dry satisfaction",
                        "hidden_underlying_emotion": "Quiet watchful unease remembering how dangerous wealthy men get right after losing face in print",
                    },
                    "needs": ["Put the State Police M-19 seal cleanly onto Fletcher's Monday morning docket and watch the Blue Ridge Inn tomorrow"],
                    "intentions": "Confirm Hendricks's Baltimore disqualification motion is dead and back Brooks heading to the Annex lab.",
                    "internal_monologue": "Virginia State Police wet ink kills Hannah Greer's attack on Julian's lab work stone dead. Now keep your head on a swivel tomorrow, Martin, because Grant Whitaker does not fold politely over Sunday coffee.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Museum conservator's obsessive completeness suddenly turning into a massive forensic lead.",
                    "whole_life_pressure": "Exhausted after six hours in Galloway's truck, yet unable to sleep until he runs UV contrast curves on raw frame 47.",
                    "sensory_perceptions": {
                        "sight": "Thomas Hargrave's postscript mentioning 'the exterior brass underside of our mahogany Fourth Seal box' glowing under Isabel's copy lamp.",
                        "hearing": "Clara reading that exact sentence aloud while the press hums low.",
                        "touch_and_kinesthetics": "Worn pocket field log flipping open to Tuesday morning's camera frame list.",
                        "smell": "Printer ink, snow damp, and old vellum.",
                        "taste": "Cold newsroom coffee.",
                    },
                    "triggered_memories": ["Rotating the locked mahogany Fourth Seal box on the Annex lab cradle at 1:40 PM Tuesday before U.S. Marshals walked into Hearing Room One."],
                    "emotions": {
                        "surface_emotion": "Startled scholarly intensity",
                        "hidden_underlying_emotion": "Electric excitement realizing museum habit may have captured something hidden inside federal escrow right now",
                    },
                    "needs": ["Get straight to the Courthouse Annex computer and run multi-spectral UV enhancement on Tuesday's underside brass plate frames"],
                    "intentions": "Confirm his Tuesday 360-degree UV capture and head immediately to the Annex lab.",
                    "internal_monologue": "Frame forty-seven through fifty-two: full 360-degree UV capture of the mahogany box's underside brass plate ninety minutes before U.S. Marshals took custody. There was heavy dark lacquer oxidation along the base seam. If Horace Whitaker marked that plate in eighteen sixty-four, my raw TIFFs have it.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Cold legislative finality settling into place after her Annapolis land-records clerk emailed a certified 1864 dock encumbrance scan.",
                    "whole_life_pressure": "Quietly reading the certified 1864 Annapolis Dock Nine encumbrance note in her guesthouse room ahead of tomorrow's 2:15 PM roll call.",
                    "sensory_perceptions": {
                        "sight": "Her tablet glowing with 'Palmetto Exchange / Whitaker Clearing Lien, Dock Nine, 1864' stamped in Maryland state archive blue.",
                        "hearing": "Winter sleet brushing the guesthouse shutter.",
                        "touch_and_kinesthetics": "Warm wool shawl settled firmly around her shoulders.",
                        "smell": "Chamomile tea and cedar wainscoting.",
                        "taste": "Warm herbal tea.",
                    },
                    "triggered_memories": ["Grant Whitaker pouring her dry oloroso sherry yesterday evening while looking straight into her eyes."],
                    "emotions": {
                        "surface_emotion": "Glacial Maryland steel",
                        "hidden_underlying_emotion": "Fierce cold resolve ready to bury Victor Delacroix's severance motion publicly tomorrow afternoon",
                    },
                    "needs": ["See whether Isabel's morning paper corroborates Charleston's side of the Palmetto Exchange lien before 2:15 PM"],
                    "intentions": "Keep her vote locked quiet until the public roll call so Grant Whitaker gets zero warning.",
                    "internal_monologue": "My own Annapolis clerk verified Horace Whitaker's eighteen sixty-four lien on Dock Nine this morning, and I just watched Damian Halvorsen wire one point eight million cash with zero strings on Alderbrook. Sleep well at the Blue Ridge Inn tonight, Grant.",
                    "offscreen_activity": "Receives certified verification from Annapolis's historical land-records clerk confirming Horace Whitaker's 1864 brokerage lien on Annapolis Dock Nine, locking Maryland's vote against severance.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL CHRONICLE NEWSROOM - NIGHT\n\n"
                "The Heidelberg press thrums behind glass. ISABEL locks Thomas Hargrave's December eighteen sixty-five letter under her copy lamp beside CLARA, VIVIENNE HARGRAVE, and Damian as INVESTIGATOR GALLOWAY and JULIAN BROOKS stride in from the snow carrying a crimson-ribboned Virginia State Police binder.\n\n"
                "INVESTIGATOR GALLOWAY slaps the embossed state forensic folder crisp onto Isabel's proofing table. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    50,
                    {
                        "location": "bramwell_chronicle_newsroom",
                        "knowledge_gained": "goochland_fire_marshal_countersigned_brooks_m19_chromatograms_under_state_police_seal",
                    },
                    "Martin Galloway and Julian Brooks deliver Goochland's wet-ink Virginia State Police countersignature authenticating the M-19 arson chromatograms",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Wet ink from Goochland's State Fire Marshal under official Virginia State Police seal, Isabel. Paul Hendricks's Baltimore motion attacking Julian's M-nineteen kerosene lab work just died stone cold before Sunday sunrise.\n\n"
                "ISABEL scans the state seal in three crisp seconds, then clicks her final Sunday front-page plate live with fierce, unbought fire. "
                + sc(
                    "W",
                    "object",
                    "obj_sunday_chronicle_palmetto_extra",
                    100,
                    {
                        "ownership_possession": "npc_isabel",
                        "spatial_location": "bramwell_chronicle_newsroom",
                        "physical_condition": "locked_sunday_special_edition_naming_palmetto_exchange_bank_annapolis_dock_9_state_police_seal_and_halvorsen_bond",
                    },
                    "Isabel locks the Bramwell Chronicle Sunday Special Edition exposing Horace Whitaker's 1864 Palmetto Exchange Bank coastal syndicate alongside the State Police M-19 seal and Halvorsen Manor's public $1.8M bond",
                )
                + "\n\n"
                "ISABEL\n"
                "Do not even start suggesting softer wording on page one, Clara. Nobody gets soft-focus editing in my pressroom. Sunday's Special Edition prints all four verified court facts side by side: Palmetto Exchange Bank of Charleston from Thomas Hargrave's eighteen sixty-five letter, Annapolis Dock Nine, Virginia State Police seal on the M-nineteen arson trail, AND Halvorsen Manor's public one-point-eight-million-dollar zero-lien chancery bond. Three thousand five hundred copies hit Bramwell porches and the Blue Ridge Inn front desk at six AM sharp.\n\n"
                "CLARA lifts her eyes from the glowing proof straight to JULIAN BROOKS.\n\n"
                "CLARA\n"
                "Print every honest word, Isabel. Julian, before you collapse into bed, read Thomas Hargrave's brief postscript at the bottom of that eighteen sixty-five page. He wrote that Horace Whitaker insisted on inspecting the exterior brass underside of the mahogany Fourth Seal box in winter sixty-four. Did your cameras catch the bottom plate before U.S. Marshals took it Tuesday?\n\n"
                "JULIAN BROOKS stops mid-step, flipping his worn pocket camera log open to Tuesday morning with sudden sharp stillness.\n\n"
                "JULIAN BROOKS\n"
                "Frames forty-seven through fifty-two. Pure museum habit, Clara: ninety minutes before U.S. Marshals walked into Hearing Room One, I ran a full three-hundred-and-sixty-degree ultraviolet documentation sweep of that mahogany box, including the heavy oxidized lacquer across its exterior brass underside. Give me the Courthouse Annex key tonight; if Horace Whitaker left anything beneath that lacquer in eighteen sixty-four, my raw spectral files will pull it clean by tomorrow night."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel's Sunday Special Edition just locked for 6:00 AM drop exposing Palmetto Exchange Bank of Charleston, Annapolis Dock Nine, the Virginia State Police M-19 seal, and Halvorsen Manor's public $1.8M bond—while Julian Brooks heads to the Annex lab to run UV spectral enhancement on his Tuesday frames of the impounded Fourth Seal box's underside!",
            "prompt": "Fast-forward sixteen hours and forty-five minutes to 2:15 PM Sunday afternoon inside Founders' Archive Reading Room as stacked copies of Isabel's Sunday Extra rest beside six coastal brass seals and the Article Nine Emergency Seaboard Charter Quorum calls the decisive signed public roll-call ballot on Victor Delacroix's Severance Motion.",
        },
    }

    # =========================================================================
    # BEAT 110: The Roll Call of Six (Sunday, Dec 6, 2026 | 2:15 PM)
    # =========================================================================
    move_110 = (
        "Sixteen hours and forty-five minutes later at two-fifteen Sunday afternoon inside "
        "Founders' Archive Reading Room with fresh stacks of Isabel's Sunday Special Edition "
        "resting beside six coastal brass seals and Acting Sheriff Harlan holding the outer "
        "marble steps against Richmond lawyers, I stand completely still beside Henrik, "
        "unshielded Clara, and Vivienne with open hands and zero compulsion. Watching "
        "suspended Chief Registrar Eleanor Marsh tally the signed public roll-call ballot "
        "under Article Nine while Charleston's Victor Delacroix stares hard across the oak "
        "table at Annapolis's Margaret Fenwick and Savannah's Lydia Brennan, I hold my "
        "ground quietly as six centuries-old coastal houses decide Bramwell Crossing's fate."
    )
    beat_110 = {
        "turn_metadata": {
            "beat_id": 110,
            "scene_title": "The Roll Call of Six",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2026-12-06T14:15:00Z",
            "in_world_day_label": "Sunday, Dec 6, 2026 | 2:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "16 hours 45 minutes",
            "calendar_check": "Advances monotonically +16h 45m from Saturday 2026-12-05T21:30:00Z to Sunday 2026-12-06T14:15:00Z; grounded inside Founders' Archive Reading Room.",
            "why_cut_here": "Pays off NEW TRIGGER 1 (`trg_seaboard_quorum_censure_accord`) in a riveting, tightly earned institutional roll call: Charleston (Delacroix) and St. Michaels (Gallagher) vote SEVER (2), while Cape May (Okafor), Savannah (Brennan, citing the $1.8M zero-lien bond and 312-acre deed), Wilmington (Kowalski), and Annapolis (Fenwick, reading her own Maryland clerk's certified 1864 Dock Nine verification aloud!) vote STAND WITH BRAMWELL (4)! Defeats Severance 4-to-2, locks a Four-Charter Seaboard Amicus Standing Order demanding Marsh's reinstatement and Monday open-court unsealing—yet keeps real friction alive as bitter Delacroix walks out promising to testify for Grant Whitaker's federal appellate docket Monday morning!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Victor Delacroix wants 4 signed coastal ballots severing Bramwell Crossing so Charleston can still salvage a bilateral federal settlement; Margaret Fenwick, Lydia Brennan, Thomas Okafor, and Nora Kowalski want to defeat severance cleanly and bind four Eastern Seaboard charters into a unified federal amicus shield for Monday 9:00 AM.",
                    "what_if_they_fail": "If Fenwick or Brennan waver, Bramwell loses continental standing permanently ten hours before Monday December 7 begins.",
                    "why_now": "2:15 PM Sunday: the exact roll-call hour set in Beat 102, 9 hours 45 minutes before Monday Dec 7 begins and 33 hours 45 minutes before midnight Dec 7.",
                },
                "value_charge_flip": "seaboard_quorum: hostile_severance_threat -> four_charter_amicus_shield_with_charleston_schism",
                "active_opposition_and_clock": "Charleston's Victor Delacroix defecting straight to Whitaker's Monday subpoena list + 33h 45m to Dec 7 midnight sunset.",
                "someone_behaves_badly": "Victor Delacroix refuses to shake Margaret Fenwick's hand after losing 2-4, snapping his leather briefcase shut with cold Lowcountry venom and declaring that Charleston will still appear under federal subpoena tomorrow morning to testify that Evelyn Reid's midnight sunset kills Halvorsen Manor regardless of four coastal signatures.",
            },
            "core_problem": "Bramwell Crossing just won an astonishing 4-to-2 continental mandate through pure uncoerced proof and real sacrifice—yet Charleston's angry defection proves Grant Whitaker still has an inside Quorum witness ready for Monday morning's federal courtroom.",
            "pressure_and_dilemma": "Celebrating a 4-2 Quorum victory too early blinds everyone to the ruthless procedural trap Whitaker is setting down the street at the Blue Ridge Inn right now.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "All six voting custodians cast signed ballots vervain-steeped and completely clear-minded while unshielded Clara sits transparently at the table.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised across the entire weekend—explicitly cited by Okafor and Brennan in their roll-call statements.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Season 1 Beat 44 fidei commissum conflict precedent plus 312-acre municipal endowment formally adopted into the Four-Charter Seaboard Amicus Standing Order.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "State Police M-19 arson seal reported on page one of the stacked Sunday Extras eliminates Greer's lab smear before the Quorum.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "COLLISION: The 4-of-6 majority enters an immediate Article Nine directive backing Eleanor Marsh's full Baltimore reinstatement ahead of Monday's board review.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "The Four-Charter Seaboard Amicus Order formally demands U.S. Marshals produce the impounded mahogany Fourth Seal box in open federal court at 9:00 AM Monday.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Delacroix explicitly warns he will testify tomorrow that midnight Dec 7 still kills Halvorsen Manor even if Dominion loses on arson.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "COLLISION: Four coastal charters formally file joint interstate standing opposing Dominion's 1871 federal preemption receivership.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "PAYOFF COLLISION: Signed public roll call finishes 2 Sever (Charleston, St. Michaels) to 4 Stand (Cape May, Savannah, Wilmington, Annapolis); Severance DEFEATED and converted into Four-Charter Seaboard Amicus Standing Order!",
                },
                {
                    "trigger_id": "trg_alderbrook_equitable_redemption_bond",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_vivienne_hargrave", "npc_clara", "npc_grant_whitaker", "npc_hannah_greer"],
                    "interaction_or_collision": "Savannah's Lydia Brennan cites Halvorsen Manor's $1.8M zero-lien escrow bond directly as decisive proof of genuine stewardship.",
                },
            ],
            "who_knows_what": {
                "npc_margaret_fenwick": {
                    "knows": [
                        "Annapolis's own land-records office verified Horace Whitaker's 1864 brokerage lien on Dock Nine through Palmetto Exchange Bank",
                        "Her fourth vote just defeated Charleston's Severance Motion 4-2 and locked a Four-Charter Seaboard Amicus Standing Order for Monday 9:00 AM",
                    ],
                    "falsely_believes": [
                        "Victor Delacroix's parting threat to testify for Whitaker tomorrow is mostly wounded Charleston ego"
                    ],
                    "hides": [
                        "Rare, razor-sharp satisfaction seeing Eleanor Marsh's poise hold firm through a six-state storm"
                    ],
                    "must_not_know": [
                        "That Grant Whitaker already summoned a three-judge Baltimore Federal Appellate Emergency Panel heading south tonight"
                    ],
                },
                "npc_victor_delacroix": {
                    "knows": [
                        "Severance just failed 2-4 with only St. Michaels's Owen Gallagher standing beside Charleston",
                        "Grant Whitaker already offered Charleston a separate unilateral harbor carve-out if Delacroix testifies under federal subpoena tomorrow morning attacking Clara's unshielded standing and Evelyn's midnight sunset clock",
                    ],
                    "falsely_believes": [
                        "Cutting a bilateral deal with Whitaker still shields Charleston Wharf 14 even after Isabel printed Palmetto Exchange Bank"
                    ],
                    "hides": [
                        "Stinging humiliation walking past stacked Chronicle front pages naming his own great-grandfather's bank"
                    ],
                    "must_not_know": [
                        "That Julian Brooks is hours away from pulling Horace Whitaker's concealed 1864 fifth seal mark off the underside of the mahogany Fourth Seal box"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "Four Eastern Seaboard charters just defeated severance 4-2 and signed a formal Amicus Standing Order backing her Baltimore reinstatement and demanding open-court production of the Fourth Seal box at 9:00 AM Monday",
                        "Charleston's bitter walkout means Whitaker will deploy Delacroix directly inside Hearing Room One tomorrow",
                    ],
                    "falsely_believes": [
                        "Tomorrow's 9:00 AM sitting will still be heard solely by Magistrate Fletcher and one Richmond district judge"
                    ],
                    "hides": [
                        "Quiet, fiercely held gratitude seeing four sister states refuse to abandon Bramwell Crossing"
                    ],
                    "must_not_know": [
                        "That a surprise Baltimore three-judge federal appellate panel is already rolling south in winter snow"
                    ],
                },
            },
            "cause_and_effect": "Beat 109 (Isabel printed Palmetto Exchange Bank, Annapolis Dock Nine, State Police M-19 seal, and Halvorsen Manor's $1.8M zero-lien bond) -> Because Annapolis's Margaret Fenwick verifies Dock Nine independently and joins Cape May, Savannah, and Wilmington to defeat Charleston's Severance Motion 4-to-2 -> Bramwell secures a Four-Charter Seaboard Amicus Shield backing Eleanor Marsh, while embittered Victor Delacroix storms out straight toward Grant Whitaker's Monday courtroom trap.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_margaret_fenwick",
                    "obvious_cliche_reaction": "Apologize profusely to Damian and Clara for doubting them Friday night.",
                    "original_chosen_reaction": "Keep her chin crisp and unsentimental: read Maryland's certified 1864 Dock Nine lien aloud in dead silence, tell Clara dryly she still thinks going unshielded is reckless, and sign Annapolis's blue ink straight under 'STAND WITH BRAMWELL' anyway.",
                    "new_light_reframe": "Pure prestige television—authentic, prickly, utterly earned respect.",
                    "voice_fingerprint_check": "Dry, commanding Maryland Senate voice.",
                },
                {
                    "character_id": "npc_victor_delacroix",
                    "obvious_cliche_reaction": "Slump defeated and concede the war is over.",
                    "original_chosen_reaction": "Refuse Fenwick's hand cleanly, click his brass briefcase latches shut with icy courtesy, and warn Eleanor Marsh straight that federal subpoenas do not bow to four coastal signatures when midnight December 7 strikes.",
                    "new_light_reframe": "Preserves genuine tension and seamlessly launches Whitaker's Beat 111 endgame.",
                    "voice_fingerprint_check": "Icy Lowcountry trial-counsel poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, grounded calm watching four centuries-old coastal houses vote for Bramwell purely on open paper and earned restraint.",
                    "whole_life_pressure": "Delacroix's parting line about Monday's federal subpoena signals Whitaker is not leaving town quietly tonight.",
                    "sensory_perceptions": {
                        "sight": "Margaret Fenwick's fountain pen signing bold blue ink beneath 'STAND', Delacroix's stiff gray shoulders exiting past Clerk Hollis, and stacked Sunday Extras across the oak table.",
                        "hearing": "Eleanor Marsh announcing the final 4-to-2 roll-call tally in clipped, ringing clarity.",
                        "touch_and_kinesthetics": "Clara's warm hand brushing briefly and lightly against his wrist beside the gallery rail.",
                        "smell": "Fresh newsprint ink, coastal vervain, old vellum, and damp winter wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "Standing inside this same reading room two weeks ago when Marsh first served the Fourth-Seal Estoppel Order."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady, watchful poise",
                        "hidden_underlying_emotion": "Sharp tactical alert catching Delacroix's hint about tomorrow's federal subpoena",
                    },
                    "needs": ["Watch what Grant Whitaker does next down at the Blue Ridge Inn before night falls"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Former senator's sharp pride refusing to apologize while delivering decisive institutional justice.",
                    "whole_life_pressure": "Her Maryland trustees expect a formal amicus brief filed in Richmond federal court before 9:00 AM tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Certified Maryland archive paper reading 'Palmetto Exchange / Whitaker Clearing Lien, Dock Nine, 1864' resting squarely beside Isabel's Sunday Extra.",
                        "hearing": "Delacroix clicking his brass briefcase locks shut in bitter silence.",
                        "touch_and_kinesthetics": "Heavy silver fountain pen gliding steady across official Article Nine vellum.",
                        "smell": "Beeswax seal and fresh newspaper ink.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Standing on the Maryland Senate floor killing a corrupt port bill by one vote."],
                    "emotions": {
                        "surface_emotion": "Crisp, formidable finality",
                        "hidden_underlying_emotion": "Cold satisfaction paying Grant Whitaker back in full for Friday evening's sherry",
                    },
                    "needs": ["Cast Annapolis's fourth decisive vote against severance and sign the Four-Charter Amicus Standing Order cleanly"],
                    "intentions": "Record Maryland's Dock Nine verification aloud and put Delacroix firmly in his place.",
                    "internal_monologue": "Two to four, Victor. Next time a Richmond banker pours you dry sherry, ask to see his grandfather's dock ledger first.",
                },
                {
                    "character_id": "npc_lydia_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Architect's satisfaction watching honest structural steel outlast political fear.",
                    "whole_life_pressure": "Needs to sign the joint Four-Charter Amicus Order before her evening call with Savannah's board.",
                    "sensory_perceptions": {
                        "sight": "Vivienne Hargrave and Clara Reid standing level-eyed beside Henrik's scarred shoulder.",
                        "hearing": "Thomas Okafor and Nora Kowalski adding their crisp voices to the four-charter tally.",
                        "touch_and_kinesthetics": "Clean parchment edge smooth beneath her palm.",
                        "smell": "Old cedar bindings and winter chill.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Watching Damian sign the $1.8M zero-lien bond yesterday without blinking."],
                    "emotions": {
                        "surface_emotion": "Spare, dignified certainty",
                        "hidden_underlying_emotion": "Genuine admiration for a house that proved its worth under real financial load",
                    },
                    "needs": ["Put Savannah's vote squarely on the public roll call citing the $1.8M zero-lien bond and 312-acre deed"],
                    "intentions": "Speak briefly, sign firmly, and back Eleanor Marsh's Monday reinstatement.",
                    "internal_monologue": "Three hundred twelve ceded acres and one point eight million with zero lien on Alderbrook. That is how a sanctuary earns four sister states.",
                },
                {
                    "character_id": "npc_victor_delacroix",
                    "entity_type": "human",
                    "unconscious_effects": "Wounded Charleston pride hardening into cold federal retaliation.",
                    "whole_life_pressure": "Must meet Hannah Greer at the Blue Ridge Inn inside twenty minutes to finalize his Monday morning federal subpoena testimony.",
                    "sensory_perceptions": {
                        "sight": "Four coastal seals aligned firmly against Charleston and St. Michaels along the oak table.",
                        "hearing": "Fenwick's dry voice citing Palmetto Exchange Bank of Charleston aloud.",
                        "touch_and_kinesthetics": "Cold brass briefcase handle tight inside his leather glove.",
                        "smell": "Printer ink and damp wool.",
                        "taste": "Bitter winter air.",
                    },
                    "triggered_memories": ["Grant Whitaker quietly promising Charleston full federal harbor immunity if Delacroix testifies tomorrow morning."],
                    "emotions": {
                        "surface_emotion": "Icy Lowcountry courtesy",
                        "hidden_underlying_emotion": "Furious determination to prove tomorrow morning that midnight December 7 still ends Bramwell Crossing",
                    },
                    "needs": ["Exit without losing composure and confirm his Monday 9:00 AM testimony with Whitaker and Greer"],
                    "intentions": "Deliver one chilling parting warning on midnight December 7 and walk straight out.",
                    "internal_monologue": "Four signatures in a mountain archive do not outrank a federal appellate panel or Evelyn Reid's midnight guillotine. Enjoy your Sunday applause, Eleanor; see you at nine AM.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Deep nocturnal focus running high-contrast ultraviolet spectral subtraction across raw frame 49 inside the Courthouse Annex.",
                    "whole_life_pressure": "Sixteen hours without real sleep, living on vending-machine crackers while his spectral filter renders slowly.",
                    "sensory_perceptions": {
                        "sight": "Faint iron-gall strokes beginning to emerge beneath oxidized dark lacquer across the magnified underside brass plate of the Fourth Seal box.",
                        "hearing": "Soft hum of the Courthouse Annex server fan.",
                        "touch_and_kinesthetics": "Cold mouse wheel scrolling slowly over magnified lettering.",
                        "smell": "Warm electronics and dusty lab tile.",
                        "taste": "Dry saltines.",
                    },
                    "triggered_memories": ["Seeing Horace Whitaker's exact slanted H and W loops on Isabel's microfiche yesterday."],
                    "emotions": {
                        "surface_emotion": "Breathless scholarly concentration",
                        "hidden_underlying_emotion": "Rising shock recognizing a concealed fifth iron-gall seal mark beneath the lacquer",
                    },
                    "needs": ["Complete high-resolution spectral verification of the concealed mark before presenting it to Clara and Marsh tonight"],
                    "intentions": "Run two independent calibration passes so Hannah Greer cannot challenge a single pixel tomorrow.",
                    "internal_monologue": "Wait. That is not a foundry serial stamp beneath the lacquer. That is a fifth iron-gall seal mark—and those loops match Horace Whitaker's eighteen sixty-four signature. Run calibration pass two right now.",
                    "offscreen_activity": "Runs multi-spectral ultraviolet subtraction on raw frames 47-52 of the impounded Fourth Seal box's underside at the Courthouse Annex, beginning to resolve a concealed fifth iron-gall seal mark beneath oxidized lacquer.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "Fresh stacks of the Bramwell Chronicle Sunday Extra rest beside six coastal brass seals. ELEANOR MARSH tallies the signed public roll call before VICTOR DELACROIX, MARGARET FENWICK, THOMAS OKAFOR, LYDIA BRENNAN, St. Michaels's Owen Gallagher, and Wilmington's Nora Kowalski while Damian, HENRIK, CLARA, and VIVIENNE HARGRAVE stand quiet beside the rail.\n\n"
                "ELEANOR MARSH\n"
                "Article Nine public roll call on Charleston's Severance Motion. Charleston and St. Michaels enter two signed votes to Sever. Cape May and Wilmington enter two signed votes to Stand with Bramwell Crossing. Savannah?\n\n"
                "LYDIA BRENNAN signs crisp black ink straight across the parchment without hesitation.\n\n"
                "LYDIA BRENNAN\n"
                "Three hundred and twelve timber acres deeded permanently to a town waterworks, zero compulsion logged on county dashcam, and yesterday afternoon I watched Halvorsen Manor wire one point eight million liquid dollars into chancery escrow with zero lien back on Alderbrook Hall. Savannah votes Stand with Bramwell.\n\n"
                "MARGARET FENWICK sets a blue-stamped Maryland archive sheet straight beside Isabel's Sunday Extra, looking dead across the oak table at Victor Delacroix. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_margaret_fenwick",
                    75,
                    {
                        "location": "founders_archive_reading_room",
                        "emotional": "ice_cold_betrayed_scrutiny -> decisive_seaboard_command",
                    },
                    "Margaret Fenwick casts Annapolis's decisive fourth vote defeating Charleston's Severance Motion 4-2 after confirming Horace Whitaker's 1864 Dock Nine lien",
                )
                + "\n\n"
                "MARGARET FENWICK\n"
                "My own Annapolis land-records clerk verified Horace Whitaker's eighteen sixty-four lien on Dock Nine through Palmetto Exchange Bank of Charleston before lunch yesterday, Victor. Miss Reid, I still consider going unshielded reckless, yet you brought this table honest paper instead of sherry. Annapolis casts the fourth decisive vote: Stand with Bramwell. Severance fails two to four, and our four-charter majority hereby enters an Article Nine Seaboard Amicus Standing Order backing Eleanor Marsh's Baltimore reinstatement and demanding U.S. Marshals produce the Fourth Seal box in open federal court at nine AM tomorrow. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_seaboard_quorum_censure_accord",
                    100,
                    {
                        "activation_status": "active",
                        "intensity_level": "severance_defeated_4_to_2_four_charter_amicus_standing_locked",
                    },
                    "Seaboard Quorum defeats Delacroix's Severance Motion 4-2 (Cape May, Savannah, Wilmington, Annapolis vs. Charleston, St. Michaels) and enters a Four-Charter Seaboard Amicus Standing Order backing Eleanor Marsh and Bramwell Crossing",
                    trigger_id="trg_seaboard_quorum_censure_accord",
                )
                + "\n\n"
                "VICTOR DELACROIX ignores Fenwick's extended hand, snapping his brass briefcase latches shut with glacial Lowcountry precision. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_victor_delacroix",
                    50,
                    {
                        "location": "founders_archive_reading_room",
                        "emotional": "polished_coastal_ruthlessness -> bitter_federal_defection",
                    },
                    "Defeated 2-4 in the Seaboard Quorum, Victor Delacroix storms out threatening to testify under federal subpoena tomorrow morning",
                )
                + "\n\n"
                "VICTOR DELACROIX\n"
                "Keep your applause, Eleanor. Four coastal signatures in a mountain reading room do not stop a federal appellate subpoena tomorrow morning, nor do they pause Evelyn Reid's midnight guillotine when December seventh runs out. Charleston will see you in Hearing Room One at nine sharp.\n\n"
                "THOMAS OKAFOR watches the oak reading-room doors shut behind Charleston, then turns cleanly back to Marsh and Clara.\n\n"
                "THOMAS OKAFOR\n"
                "Let him testify, Eleanor. Cape May, Savannah, Wilmington, and Annapolis stand signed on the federal docket beside Bramwell Crossing at nine AM sharp tomorrow. Hold Vault One clean tonight, Miss Reid; four coastal charters do not fold over a Charleston threat."
            )
        },
        "player_handoff": {
            "active_dilemma": "The Seaboard Quorum DEFEATED Severance 4-to-2 (Annapolis, Savannah, Cape May, Wilmington vs. Charleston, St. Michaels) and locked a Four-Charter Amicus Shield backing Eleanor Marsh—yet bitter Victor Delacroix stormed out warning of a Monday morning federal appellate subpoena aimed straight at midnight December 7!",
            "prompt": "Fast-forward four hours and twenty-five minutes to 6:40 PM Sunday dusk at the emptying Blue Ridge Inn as snow begins falling over Main Street, Whitaker's security crew loads luggage into black SUVs, and Grant Whitaker requests five quiet minutes in the lamplit lobby parlor with Damian and Clara to reveal his ruthless Finale endgame.",
        },
    }

    # =========================================================================
    # BEAT 111: The Last Man at the Inn (Sunday, Dec 6, 2026 | 6:40 PM)
    # =========================================================================
    move_111 = (
        "Four hours and twenty-five minutes later at six-forty Sunday evening as heavy winter "
        "snow starts slanting across Main Street outside the emptying Blue Ridge Inn, I walk "
        "calmly through the warm lobby beside unshielded Clara with Acting Sheriff Cole "
        "Harlan's cruiser beacons visible right outside the frosted glass. Pausing cleanly "
        "with hands open and zero compulsion across the oak parlor table where Grant Whitaker "
        "sits completely unhurried beside Hannah Greer and his brushed silver vervain thermos "
        "while his private security loads suitcases onto the gravel outside, I ask Whitaker "
        "dryly why a man who just lost four coastal states still looks so comfortable waiting "
        "for nine o'clock tomorrow morning."
    )
    beat_111 = {
        "turn_metadata": {
            "beat_id": 111,
            "scene_title": "The Last Man at the Inn",
            "location_id": "loc_blue_ridge_inn_parlor",
            "in_world_timestamp": "2026-12-06T18:40:00Z",
            "in_world_day_label": "Sunday, Dec 6, 2026 | 6:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 25 minutes",
            "calendar_check": "Advances monotonically +4h 25m from Sunday 2026-12-06T14:15:00Z to 2026-12-06T18:40:00Z; grounded inside the Blue Ridge Inn lobby parlor.",
            "why_cut_here": "Elevates Grant Whitaker into a truly chilling HBO Finale antagonist: instead of retreating after losing the Quorum 4-2, Whitaker reveals his lethal clock-bleed endgame for Monday December 7—summoning BOTH dissenting Charleston custodian Victor Delacroix AND a surprise **Baltimore Three-Judge Federal Appellate Emergency Panel** to challenge Clara's unshielded standing and stretch tomorrow's courtroom battle past **midnight Monday, December 7**, killing Halvorsen Manor via Evelyn Reid's own 1865 sunset clock AND confiscating Damian's $1.8M chancery bond even if Dominion loses on arson!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Grant Whitaker wants Damian and Clara to understand that tomorrow's federal courtroom is designed to run the clock past midnight December 7, daring Damian to lose his nerve and break zero-compulsion restraint tonight; Clara wants to read Whitaker's exact Monday procedural trap before it springs at 9:00 AM.",
                    "what_if_they_fail": "If Whitaker's three-judge federal panel drags tomorrow's unsealing past midnight Dec 7, Evelyn's sunset clause expires Halvorsen Manor permanently and forfeits the $1.8M chancery bond.",
                    "why_now": "6:40 PM Sunday: 29 hours and 20 minutes until midnight Monday, December 7, and 14 hours until Hearing Room One opens.",
                },
                "value_charge_flip": "sunday_victory: quorum_triumph -> lethal_midnight_clock_trap",
                "active_opposition_and_clock": "Baltimore Three-Judge Federal Appellate Emergency Panel + Victor Delacroix's hostile subpoena + 29h 20m to midnight Dec 7 guillotine.",
                "someone_behaves_badly": "Grant Whitaker smiles softly across his steaming vervain cup and tells Clara that Evelyn Reid's 1865 sunset clause is the finest gift any adversary ever left him—because he does not even have to win tomorrow's courtroom argument; he only has to keep the judges talking until 12:01 AM Tuesday.",
            },
            "core_problem": "Winning the Seaboard Quorum 4-2 and staying Alderbrook's auction still leaves one fatal vulnerability wide open: Evelyn Reid's 1865 sunset clause expires automatically at midnight December 7 if a federal appellate panel simply stalls the joint Reid-Hargrave Restitution Accord past twelve o'clock!",
            "pressure_and_dilemma": "Breaking zero-compulsion restraint triggers Clause Six and forfeits $1.8M instantaneously; fighting inside slow federal appellate motions risks watching midnight strike while judges recess—UNLESS something inside the Fourth Seal box itself detonates Whitaker's standing instantly tomorrow morning!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Whitaker openly pours herbal vervain tisane from his silver thermos; Clara sits unshielded across from him with total poise.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Whitaker subtly needles Damian hoping to provoke a single reckless slip before midnight Dec 7; Damian holds spotless calm.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Whitaker concedes Horace Whitaker's 1864 Palmetto Exchange paper is messy—and explains calmly why stalling past midnight beats it anyway.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Whitaker dismisses Galloway's sealed handwriting warrant as a 10:00 AM problem he can bond out of by noon—long before midnight hits Halvorsen Manor.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Whitaker confirms his Baltimore allies convened a surprise three-judge Federal Appellate Emergency Panel to review Marsh's suspension and Bramwell's charter simultaneously.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "U.S. Marshals unseal the mahogany Fourth Seal box in open court at 9:00 AM tomorrow—Whitaker has no idea Julian Brooks is right now pulling Horace's hidden 1864 fifth seal mark off its underside!",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "COLLISION: Whitaker weaponizes Evelyn's own Dec 7 midnight sunset clock AND its narrow 72-hour exception—arguing federal appellate questioning does not 'physically block' the sitting, merely stretches it cleanly past midnight!",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "Whitaker pairs Dominion's appellate panel with Charleston custodian Victor Delacroix's hostile subpoena testimony.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "Four coastal charters back Bramwell, yet dissenting Charleston custodian Victor Delacroix is sworn on Greer's Monday witness roster.",
                },
                {
                    "trigger_id": "trg_alderbrook_equitable_redemption_bond",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_vivienne_hargrave", "npc_clara", "npc_grant_whitaker", "npc_hannah_greer"],
                    "interaction_or_collision": "COLLISION: Hannah Greer reminds Damian smoothly that if tomorrow's federal appellate panel stalls past midnight Dec 7, Halvorsen Manor loses both its 1864 charter AND its $1.8M cash escrow bond in one midnight chime!",
                },
            ],
            "who_knows_what": {
                "npc_grant_whitaker": {
                    "knows": [
                        "He lost the Seaboard Quorum 2-4 and Isabel exposed Palmetto Exchange Bank of Charleston in print",
                        "He already arranged for a surprise Baltimore Three-Judge Federal Appellate Emergency Panel and subpoenaed dissenting Charleston custodian Victor Delacroix to challenge Clara's unshielded standing and stretch tomorrow's courtroom clock past midnight Dec 7",
                    ],
                    "falsely_believes": [
                        "The locked mahogany Fourth Seal box inside U.S. Marshal escrow contains nothing beyond Thomas Hargrave's parchment and Evelyn's 1865 sunset lining"
                    ],
                    "hides": [
                        "Cold iron nerve masking how deeply Isabel's Sunday Extra bruised Dominion Clearinghouse's Richmond board"
                    ],
                    "must_not_know": [
                        "That his grandfather Horace Whitaker's concealed 1864 fifth iron-gall seal mark sits under oxidized lacquer on the exterior brass underside of that exact mahogany box"
                    ],
                },
                "npc_hannah_greer": {
                    "knows": [
                        "Running the federal appellate clock past midnight Dec 7 triggers both sunset forfeiture AND confiscation of Halvorsen Manor's $1.8M chancery bond",
                        "Two unmarked federal transport vans carrying the Fourth Seal box and Baltimore's three-judge panel are already crossing into Bramwell County tonight ahead of heavy snow",
                    ],
                    "falsely_believes": [
                        "Galloway's Monday morning handwriting warrant can be tied up in appellate bail motions long enough to finish Halvorsen Manor at midnight"
                    ],
                    "hides": [
                        "Sharp professional unease realizing Grant Whitaker is now risking personal felony exposure purely to break one mountain family"
                    ],
                    "must_not_know": [
                        "That Julian Brooks is finalizing ultraviolet proof of Horace Whitaker's hidden fifth seal mark right now"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Whitaker is NOT retreating: he convened a Baltimore Three-Judge Federal Appellate Emergency Panel and subpoenaed Victor Delacroix to challenge her unshielded standing and drag Monday's sitting past midnight Dec 7",
                        "Every single minute tomorrow counts—and if Julian Brooks found something under the Fourth Seal box's brass plate, it could be the one weapon that collapses Whitaker's stall in open court",
                    ],
                    "falsely_believes": [
                        "The Baltimore appellate panel will not arrive until Monday morning at nine"
                    ],
                    "hides": [
                        "Razor-calm determination refusing to let Whitaker see a flicker of fear over his midnight clock trap"
                    ],
                    "must_not_know": [
                        "That the federal vans and three-judge panel are already crossing the county line in heavy snow tonight"
                    ],
                },
            },
            "cause_and_effect": "Beat 110 (Bramwell defeated Severance 4-2 while Delacroix stormed out hinting at a federal subpoena) -> Because Whitaker reveals his lethal Finale endgame at the emptying Blue Ridge Inn (a Baltimore three-judge federal appellate panel + Delacroix subpoena engineered to bleed Monday's clock past midnight Dec 7 and forfeit Halvorsen's $1.8M bond) -> Damian and Clara return urgently to Halvorsen Manor knowing tomorrow's courtroom war cannot afford a single wasted hour.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_grant_whitaker",
                    "obvious_cliche_reaction": "Rant wildly about revenge after losing the Quorum vote.",
                    "original_chosen_reaction": "Pour himself a calm porcelain cup of vervain tisane while snow gathers outside, compliment Isabel's Sunday headline with eerie old-Richmond courtesy, and explain quietly why running a federal appellate clock past midnight beats both arson charges and four coastal states.",
                    "new_light_reframe": "Makes Whitaker genuinely terrifying—a patrician chess master weaponizing Bramwell's own 1865 sunset clause.",
                    "voice_fingerprint_check": "Velvet, lethal Richmond patrician stillness.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Snap angrily at Whitaker about justice winning in the end.",
                    "original_chosen_reaction": "Smile with crisp archivist cool and point out dryly that a man who really expects to win effortlessly at midnight does not send four SUVs packing luggage before snow hits the pass.",
                    "new_light_reframe": "Catches the tiny crack inside Whitaker's patrician armor and keeps Clara razor-sharp.",
                    "voice_fingerprint_check": "Cool, surgical Clara Reid clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total predator stillness held inside civilized calm as Whitaker quietly explains how he plans to bleed Monday's clock past midnight.",
                    "whole_life_pressure": "Twenty-nine hours and twenty minutes until midnight Monday, December 7.",
                    "sensory_perceptions": {
                        "sight": "Heavy December snow slanting across Main Street lights behind Harlan's idling blue beacons; Whitaker's unhurried silver thermos beside porcelain china; Greer's taut fingers resting on a thick appellate brief.",
                        "hearing": "Suitcases thudding faintly into SUV trunks outside the lobby glass and Whitaker's silky drawl ticking off tomorrow's federal panel.",
                        "touch_and_kinesthetics": "Warm wool coat steady over his shoulders beside Clara's unshielded poise.",
                        "smell": "Woodsmoke, snow chill from the lobby door, and bitter herbal vervain.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Sitting at this exact Inn table eight days ago watching Whitaker misread Evelyn Reid's 1865 courage as leverage."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, lethal composure",
                        "hidden_underlying_emotion": "Sharp respect realizing Whitaker's midnight stall is genuinely dangerous—and praying Julian Brooks pulls gold off frame 49 tonight",
                    },
                    "needs": ["Read every detail of Greer's Monday appellate trap cleanly and get straight back to Marsh, Galloway, and Brooks at the manor"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_grant_whitaker",
                    "entity_type": "human",
                    "unconscious_effects": "Iron self-control masking genuine fury over Isabel's Sunday Extra behind exquisite patrician manners.",
                    "whole_life_pressure": "Two Richmond board directors called him furious after sunrise; Monday midnight is now all-or-nothing for Dominion Clearinghouse.",
                    "sensory_perceptions": {
                        "sight": "Damian Halvorsen refusing to blink or lose his temper even when told a three-judge federal panel is aimed at his midnight clock.",
                        "hearing": "Clara calmly noting his security team is already loading luggage into the snow.",
                        "touch_and_kinesthetics": "Warm porcelain teacup steady in his manicured hand.",
                        "smell": "Steeped vervain tisane and fireplace oak.",
                        "taste": "Mild vervain.",
                    },
                    "triggered_memories": ["His grandfather Horace Whitaker saying a banker only loses when he runs out of time on the clock."],
                    "emotions": {
                        "surface_emotion": "Silky, chilling patrician serenity",
                        "hidden_underlying_emotion": "Cold high-stakes gamble knowing he is betting his entire legacy on running Monday's clock to 12:01 AM",
                    },
                    "needs": ["Show Damian and Clara the full weight of tomorrow's federal appellate trap cleanly so any tiny flaw in their nerve cracks tonight"],
                    "intentions": "Lay out the Baltimore three-judge panel, Delacroix's subpoena, and the midnight forfeiture trap smoothly.",
                    "internal_monologue": "Brilliant little reporter, stubborn four-charter Quorum, and a vampire who wired one point eight million cash without flinching. Admirable adversaries. Pity none of you can stop a three-judge federal appellate panel from asking procedural questions until twelve-oh-one Tuesday morning.",
                },
                {
                    "character_id": "npc_hannah_greer",
                    "entity_type": "human",
                    "unconscious_effects": "Appellate precision sharpening as she names the exact $1.8M bond forfeiture trigger.",
                    "whole_life_pressure": "Drafting emergency appellate bail motions in case Martin Galloway unseals Richmond's handwriting warrant at nine sharp tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Acting Sheriff Harlan's blue cruiser headlights glowing steady outside the snowy lobby glass.",
                        "hearing": "Clara Reid puncturing Whitaker's luggage optics with dry mountain calm.",
                        "touch_and_kinesthetics": "Crisp federal appellate filing cold beneath her fingertips.",
                        "smell": "Winter snow and faint vervain steam.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Watching Damian wire $1.8M yesterday and realizing for the first time this case could end in handcuffs."],
                    "emotions": {
                        "surface_emotion": "Polished, icy sharpness",
                        "hidden_underlying_emotion": "Tight unspoken calculation protecting her own bar license if tomorrow explodes",
                    },
                    "needs": ["Keep tomorrow's procedural script airtight so the panel stays seated through Monday evening"],
                    "intentions": "Reinforce the exact forfeiture terms of `trg_alderbrook_equitable_redemption_bond` cleanly.",
                    "internal_monologue": "Keep the appellate questions strictly procedural: Clara Reid's unshielded standing, Victor Delacroix's Charleston dissent, and Fourth Seal chain verification. Hold the docket past midnight, collect one point eight million, and fly back to Richmond.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear archival nerve spotting the single flaw in Whitaker's bravado—his convoy is already loading bags.",
                    "whole_life_pressure": "Less than fifteen hours until 9:00 AM Monday Hearing Room One opens.",
                    "sensory_perceptions": {
                        "sight": "Whitaker's black SUVs idling in thickening snow outside the Inn's stone drive while Whitaker sips vervain inside.",
                        "hearing": "Hannah Greer reciting the $1.8M forfeiture clause with crisp satisfaction.",
                        "touch_and_kinesthetics": "Cool oak chair back steady under her resting fingers.",
                        "smell": "Fireplace smoke, wet snow, and faint bitter herbal tea.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in this exact parlor last Saturday hearing Whitaker call her a 'lovely season.'"],
                    "emotions": {
                        "surface_emotion": "Cool, razor-bright composure",
                        "hidden_underlying_emotion": "Urgent electric focus racing straight back to Eleanor Marsh and Julian Brooks",
                    },
                    "needs": ["Meet Whitaker's midnight threat without flinching and get back to Halvorsen Manor to prepare for a three-judge panel"],
                    "intentions": "Call out his packing convoy cleanly and exit on equal footing.",
                    "internal_monologue": "A three-judge Baltimore appellate panel and Victor Delacroix sworn to bleed Monday past midnight. He is betting everything on running out Evelyn Reid's clock. Which means whatever Julian Brooks finds under that mahogany box tonight has to blow the doors off Hearing Room One at nine sharp.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Steady county vigilance keeping Whitaker's lobby cleanly inside his windshield camera frame.",
                    "whole_life_pressure": "Snow accumulating fast on Route 29 while county dispatch tracks out-of-state plates crossing the ridge.",
                    "sensory_perceptions": {
                        "sight": "Damian and Clara walking calmly back out the Blue Ridge Inn's oak doors into heavy falling snow.",
                        "hearing": "County road-crew radio warning of two unmarked federal U.S. Marshal transport vans and a dark Baltimore sedan chain-climbing the pass ten hours early.",
                        "touch_and_kinesthetics": "Warm radio handset steady against his gloved thumb.",
                        "smell": "Heater air and wet winter wool.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Logging State Marshals entering Bramwell County early in Season 1 Beat 42."],
                    "emotions": {
                        "surface_emotion": "Calm, alert readiness",
                        "hidden_underlying_emotion": "Sharp vigilance preparing to alert Halvorsen Manor the minute the federal vans clear the county line",
                    },
                    "needs": ["Track the early federal transport convoy safely to the Courthouse vault and alert Marsh and Galloway immediately"],
                    "intentions": "Log every federal plate crossing the snow pass on Channel One.",
                    "internal_monologue": "Two unmarked U.S. Marshal vans and a Maryland federal sedan crossing the ridge at ten tonight instead of tomorrow morning. Better get Martin and Clara on the radio before midnight.",
                    "offscreen_activity": "Monitors Main Street outside the Blue Ridge Inn while his ridge deputy spots two unmarked U.S. Marshal transport vans and Baltimore's emergency federal appellate panel entering Bramwell County ten hours ahead of schedule in heavy snow.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. BLUE RIDGE INN LOBBY PARLOR - EVENING\n\n"
                "Heavy December snow slants past frosted glass where ACTING SHERIFF HARLAN's blue cruiser lights gleam quiet across Main Street. Outside, private security loads suitcases into black SUVs. Inside, GRANT WHITAKER pours pale vervain tisane beside HANNAH GREER, meeting Damian and unshielded CLARA across oak linen.\n\n"
                "GRANT WHITAKER\n"
                "Magnificent Sunday Special Edition, truly; tell Miss Morales my Richmond board spent breakfast choking on Palmetto Exchange Bank of Charleston. Still, Damian, you are far too seasoned a strategist to mistake a four-to-two archive roll call for checkmate. Tomorrow at nine AM sharp, U.S. Marshals unseal Dr. Hargrave's mahogany Fourth Seal box in Hearing Room One. Waiting inside will be two additions Eleanor Marsh did not anticipate: dissenting Charleston custodian Victor Delacroix under sworn federal subpoena, and a three-judge Baltimore Federal Appellate Emergency Panel reviewing both Marsh's suspension and Miss Reid's unshielded custody standing simultaneously. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_grant_whitaker",
                    75,
                    {
                        "location": "blue_ridge_inn_parlor",
                        "emotional": "urbane_occupying_command -> lethal_clock_bleed_endgame",
                    },
                    "Grant Whitaker reveals his Finale endgame: subpoenaing dissenting Charleston custodian Victor Delacroix before a surprise Baltimore three-judge federal appellate panel to bleed Monday past midnight Dec 7",
                )
                + "\n\n"
                "HANNAH GREER taps her crisp appellate brief cleanly against the oak table.\n\n"
                "HANNAH GREER\n"
                "Read Evelyn Reid's eighteen sixty-five sunset clause carefully, Miss Reid. The seventy-two-hour pause fires only if criminal arson or federal preemption physically blocks the courtroom sitting. Three federal appellate judges taking thorough testimony on your unshielded standing and Delacroix's Charleston dissent do not block the sitting; they simply hold the floor cleanly past midnight Monday night. And the exact second twelve-oh-one strikes, Halvorsen Manor's charter expires permanently AND your irrevocable one-point-eight-million-dollar escrow bond forfeits straight to Dominion.\n\n"
                "GRANT WHITAKER lifts his steaming porcelain cup in a silky patrician toast.\n\n"
                "GRANT WHITAKER\n"
                "Even if Martin Galloway unseals his cute little handwriting warrant at nine-fifteen, Hannah bonds me out by noon, and I do not even need to win Monday's argument, Damian. I simply need three federal judges talking until midnight. Unless, of course, you lose your famous modern restraint tonight and hand me Clause Six early.\n\n"
                "CLARA rests her steady unshielded fingers lightly against the chair rail, offering Whitaker one crisp archival smile.\n\n"
                "CLARA\n"
                "A man who truly expects a painless victory at midnight does not send four SUVs packing suitcases into a snowstorm before seven o'clock, Chairman Whitaker. Keep your vervain warm tonight; nine AM arrives faster than you think. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "blue_ridge_inn_parlor",
                        "knowledge_gained": "whitaker_convened_baltimore_three_judge_panel_and_delacroix_subpoena_to_bleed_clock_past_midnight",
                    },
                    "Clara learns Whitaker's Monday midnight clock-bleed strategy involving a Baltimore three-judge federal appellate panel and Victor Delacroix's subpoena",
                )
            )
        },
        "player_handoff": {
            "active_dilemma": "Grant Whitaker just laid bare his ruthless Season 2 Finale endgame: dissenting Charleston custodian Victor Delacroix + a surprise Baltimore Three-Judge Federal Appellate Emergency Panel engineered to stretch Monday's hearing cleanly past **midnight December 7**, killing Halvorsen Manor's 1864 charter AND confiscating the $1.8M Halvorsen escrow bond!",
            "prompt": "Fast-forward four hours and thirty minutes to 11:10 PM Sunday night—fifty minutes before Monday, December 7 begins—inside Halvorsen Manor's firelit library as Julian Brooks bursts through the snowy door holding his enhanced ultraviolet composite scan of the Fourth Seal box's underside right as Acting Sheriff Harlan's county radio crackles urgent from Main Street.",
        },
    }

    # =========================================================================
    # BEAT 112: Twenty-Four Hours and Fifty Minutes (Sunday, Dec 6, 2026 | 11:10 PM)
    # =========================================================================
    move_112 = (
        "Four hours and thirty minutes later at eleven-ten Sunday night with exactly twenty-four "
        "hours and fifty minutes left until midnight Monday, December seventh, I stand motionless "
        "beside Henrik, unshielded Clara, and Vivienne around Halvorsen Manor's firelit library "
        "table while Eleanor Marsh and Martin Galloway map out emergency appellate counter-motions "
        "beside the thriving crimson vervain stem on our mantel. Turning cleanly as the oak front "
        "door bangs open in swirling winter snow and breathless Julian Brooks strides straight "
        "under the brass reading lamp clutching high-contrast ultraviolet prints of the impounded "
        "Fourth Seal box's underside right as Acting Sheriff Harlan's Channel One radio crackles "
        "sharp across the table, I meet Clara's eyes as the entire Season Two Finale locks into place."
    )
    beat_112 = {
        "turn_metadata": {
            "beat_id": 112,
            "scene_title": "Twenty-Four Hours and Fifty Minutes",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-12-06T23:10:00Z",
            "in_world_day_label": "Sunday, Dec 6, 2026 | 11:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 30 minutes",
            "calendar_check": "Advances monotonically +4h 30m from Sunday 2026-12-06T18:40:00Z to Sunday 2026-12-06T23:10:00Z; grounded inside Halvorsen Manor's library fifty minutes before Monday, December 7 begins.",
            "why_cut_here": "SEASON 2 ACT III CLIFFHANGER! Locks every single irreversible Finale stake on the exact eve of Monday, December 7 (24h 50m to midnight!): (1) Julian Brooks reveals his UV spectral enhancement of Tuesday's raw frames 47-52—hidden beneath oxidized lacquer on the exterior brass underside of the impounded mahogany Fourth Seal box (which U.S. Marshals unlock in open court at 9:00 AM!) is a **concealed fifth iron-gall seal mark carrying Horace Whitaker's own 1864 signature and irrevocable non-interference waiver**! (2) Acting Sheriff Harlan radios live on Channel One that **two unmarked U.S. Marshal transport vans carrying the Fourth Seal box AND Baltimore's three-judge emergency appellate panel just crossed the Bramwell County line in heavy winter snow ten hours ahead of schedule**—meaning the Finale begins at dawn!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian Brooks wants Eleanor Marsh, Clara, and Vivienne to authenticate the concealed fifth iron-gall seal mark hidden beneath the Fourth Seal box's underside lacquer before U.S. Marshals unseal the box tomorrow morning; Harlan wants everyone alerted immediately that the federal convoy and three-judge panel just entered Bramwell County ten hours early in heavy snow.",
                    "what_if_they_fail": "If they cannot force open-court ultraviolet inspection of the mahogany box's underside before Whitaker's appellate panel bleeds Monday past midnight, Halvorsen Manor's 1864 Charter expires forever and $1.8M liquid equity forfeits to Dominion.",
                    "why_now": "11:10 PM Sunday: 50 minutes before Monday, December 7 begins, 24 hours 50 minutes before Evelyn Reid's midnight sunset guillotine, and federal transport vans are rolling past Mill Creek right now!",
                },
                "value_charge_flip": "finale_eve: impossible_clock_trap -> concealed_fifth_seal_counter_weapon_as_federal_panel_arrives",
                "active_opposition_and_clock": "24h 50m to midnight Dec 7 (`trg_1865_sunset_bloodline_compact`) + $1.8M forfeitable Halvorsen bond (`trg_alderbrook_equitable_redemption_bond`) + U.S. Marshal vans & Baltimore 3-judge appellate panel crossing into Bramwell County right now!",
                "someone_behaves_badly": None,
            },
            "core_problem": "Grant Whitaker thinks his three-judge Baltimore appellate panel can bleed Monday past midnight effortlessly—never realizing his own grandfather Horace Whitaker signed a concealed 1864 fifth seal non-interference waiver onto the underside brass plate of the very mahogany box U.S. Marshals are bringing into open court at 9:00 AM!",
            "pressure_and_dilemma": "Everything converges in less than twenty-five hours with zero compulsion permitted anywhere in Virginia: authenticate Horace's concealed fifth seal in open federal court, unseal Galloway's 98.4% handwriting warrant, reinstate Eleanor Marsh alongside four coastal states, protect Halvorsen Manor's $1.8M liquid bond, and enter Clara and Vivienne's uncoerced Reid-Hargrave Restitution Accord before midnight strikes!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded by choice beside Evelyn's 1865 photostat; Vivienne stands vervain-steeped beside her thriving winter red vervain stem.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero coerced minds across all 32 Season 2 beats entering Monday Dec 7's Finale.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Horace Whitaker's newly revealed 1864 fifth seal waiver on the underside of the Fourth Seal box directly reinforces Evelyn Reid's Season 1 Beat 44 fidei commissum bar.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "State Police M-19 seal plus Galloway's sealed 98.4% handwriting warrant both unseal at 9:00 AM Monday.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Baltimore's three-judge panel arrives ten hours early ahead of Monday's board review on Eleanor Marsh.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "CLIMAX HOOK: U.S. Marshal vans carrying the impounded mahogany Fourth Seal box just crossed into Bramwell County—carrying Horace Whitaker's concealed 1864 fifth seal mark right beneath its exterior brass underside!",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "24 hours and 50 minutes remaining until Monday Dec 7 midnight guillotine!",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "Horace Whitaker's concealed 1864 waiver on the Fourth Seal box's underside threatens to shatter Dominion's 1871 preemption claim instantaneously in open court!",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "Four-Charter Seaboard Amicus bloc (Annapolis, Savannah, Cape May, Wilmington) stands ready for 9:00 AM against dissenting Charleston's Delacroix.",
                },
                {
                    "trigger_id": "trg_alderbrook_equitable_redemption_bond",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_vivienne_hargrave", "npc_clara", "npc_grant_whitaker", "npc_hannah_greer"],
                    "interaction_or_collision": "Halvorsen Manor's $1.8M irrevocable zero-lien escrow bond rides squarely on Monday's federal verdict and surviving midnight clean.",
                },
            ],
            "who_knows_what": {
                "npc_julian_brooks": {
                    "knows": [
                        "Multi-spectral ultraviolet subtraction on raw frames 47-52 resolved a concealed fifth iron-gall seal mark beneath oxidized lacquer on the exterior brass underside of the mahogany Fourth Seal box",
                        "The mark bears Horace Whitaker's exact 1864 signature and a two-line non-interference estoppel waiver signed before Thomas Hargrave—meaning Grant Whitaker's own grandfather waived Dominion Clearinghouse's right to ever foreclose on or preempt the seven 1864 charters!",
                    ],
                    "falsely_believes": [
                        "None; his calibration pass is mathematically airtight for open-court ultraviolet demonstration at 9:00 AM"
                    ],
                    "hides": [
                        "Pure, exhausted scientific triumph shaking snow off his dark coat"
                    ],
                    "must_not_know": [
                        "Whether Grant Whitaker himself even knows what sits beneath the lacquer on the box's underside"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "Julian Brooks just produced ultraviolet proof of a concealed fifth 1864 seal mark carrying Horace Whitaker's own non-interference waiver beneath the Fourth Seal box's brass underside",
                        "Acting Sheriff Harlan just radioed that two U.S. Marshal vans and Baltimore's three-judge appellate panel entered Bramwell County ten hours ahead of schedule in heavy winter snow",
                    ],
                    "falsely_believes": [
                        "None; every piece of tomorrow's battlefield sits crystal-clear in front of her"
                    ],
                    "hides": [
                        "Fierce, ice-calm joy realizing Grant Whitaker's midnight stall just ran head-on into his own grandfather's buried ink"
                    ],
                    "must_not_know": [
                        "How Grant Whitaker will react in Hearing Room One when Brooks shines an ultraviolet lamp across the underside of the U.S. Marshals' box"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Twenty-four hours and fifty minutes remain until midnight Monday, December 7",
                        "Horace Whitaker's concealed 1864 non-interference waiver sits right on the underside of the box U.S. Marshals are bringing into Hearing Room One, while Baltimore's three-judge panel just crossed the county line in snow",
                    ],
                    "falsely_believes": [
                        "None; she meets Damian's eyes completely clear-eyed and unshielded on the threshold of the Season 2 Finale"
                    ],
                    "hides": [
                        "Luminous, steady steel ready for Monday morning"
                    ],
                    "must_not_know": [
                        "What final desperation play Grant Whitaker or Victor Delacroix will attempt once the ultraviolet lamp hits the mahogany box"
                    ],
                },
            },
            "cause_and_effect": "Beat 111 (Whitaker revealed his Baltimore three-judge appellate midnight clock-bleed trap) -> Because Julian Brooks bursts in with ultraviolet proof of Horace Whitaker's concealed 1864 fifth seal waiver beneath the impounded Fourth Seal box's underside right as Harlan radios that the U.S. Marshal vans and three-judge panel crossed into Bramwell County ten hours early -> Season 2 Act III slams shut on the razor edge of Monday, December 7 with every single Season 1 and Season 2 stake locked irreversibly into place.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_brooks",
                    "obvious_cliche_reaction": "Deliver a breathless dramatic speech waving papers wildly.",
                    "original_chosen_reaction": "Shake snow neatly off his coat collar, lay the crisp high-contrast ultraviolet composite print cleanly beneath the brass lamp like an unshakeable conservation chemist, and recite Horace Whitaker's exact two-line 1864 waiver word for word.",
                    "new_light_reframe": "Turns the Season 2 Act III cliffhanger into an unforgettable prestige-TV mic drop.",
                    "voice_fingerprint_check": "Crisp, modest, devastating forensic clarity.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Celebrate loudly that they won.",
                    "original_chosen_reaction": "Read the ultraviolet print in three silent seconds, hear Harlan's urgent snow-convoy radio alert without flinching, and snap out one icy order to pack Julian's portable UV lamp for nine AM sharp.",
                    "new_light_reframe": "Locks the room straight into razor-sharp Finale momentum.",
                    "voice_fingerprint_check": "Ice-clear Baltimore appellate authority.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor calm as every single thread from Season 1 Beat 1 through Season 2 Beat 112 locks onto tomorrow's twenty-four-hour horizon.",
                    "whole_life_pressure": "Twenty-four hours and fifty minutes to midnight December 7, $1.8M liquid equity on the line, and federal vans rolling into town in snow.",
                    "sensory_perceptions": {
                        "sight": "White ultraviolet composite lines glowing crisp on Brooks's glossy print beneath brass lamplight, Vivienne's crimson vervain dark scarlet against the mantel, and swirling December snow outside the tall panes.",
                        "hearing": "Acting Sheriff Harlan's urgent Channel One radio voice cutting straight over oak hearth crackle.",
                        "touch_and_kinesthetics": "Warm oak table edge steady beneath his palm beside unshielded Clara.",
                        "smell": "Snow melt off Brooks's wool coat, cedar smoke, ink, and winter vervain.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": [
                        "Opening Halvorsen Manor's front door on Thanksgiving night to soot-streaked Vivienne Hargrave holding that exact mahogany box."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, electric readiness",
                        "hidden_underlying_emotion": "Quiet fierce awe realizing honest science, free will, and patience just handed them Horace Whitaker's buried key",
                    },
                    "needs": ["Prepare for dawn and carry zero compulsion cleanly into Monday's Season 2 Finale"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Pure scientific vindication overriding sixteen hours of exhaustion.",
                    "whole_life_pressure": "Needs to keep his portable UV lamp battery charged overnight for open-court demonstration at 9:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Six stunned, electric faces leaning over his high-contrast ultraviolet print of frame 49.",
                        "hearing": "Harlan's radio crackling sharp from Main Street.",
                        "touch_and_kinesthetics": "Chilled fingers resting steady along the white border of his spectral composite.",
                        "smell": "Wet snow, woodsmoke, and faint toner.",
                        "taste": "Winter cold.",
                    },
                    "triggered_memories": ["Deciding in Beat 74 to walk away from Paul Hendricks's bribe purely on free will."],
                    "emotions": {
                        "surface_emotion": "Quiet, breathless precision",
                        "hidden_underlying_emotion": "Deep pride knowing honest conservation work just armed Bramwell Crossing for tomorrow morning",
                    },
                    "needs": ["Explain the concealed fifth 1864 seal mark cleanly so Marsh can demand live courtroom UV inspection tomorrow"],
                    "intentions": "Present Horace Whitaker's concealed 1864 non-interference waiver verbatim.",
                    "internal_monologue": "Under three millimeters of oxidized amber lacquer on the underside brass plate, Horace Whitaker signed an irrevocable eighteen sixty-four estoppel waiver before Thomas Hargrave. Let Grant Whitaker try to run out the clock when I switch on a UV lamp over the U.S. Marshals' evidence tray.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-two years of appellate command locking instantaneously onto tomorrow morning's winning procedural sequence.",
                    "whole_life_pressure": "Three federal appellate judges just entered Bramwell County ten hours early in heavy snow.",
                    "sensory_perceptions": {
                        "sight": "Horace Whitaker's crisp 1864 waiver glowing white-on-black across Julian's ultraviolet composite.",
                        "hearing": "Harlan logging two unmarked U.S. Marshal vans clearing Mill Creek bridge.",
                        "touch_and_kinesthetics": "Leather portfolio snapping cleanly shut.",
                        "smell": "Woodsmoke, snow damp, and old linen.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Triggering Article Nine ninety minutes before midnight Tuesday believing her career was finished."],
                    "emotions": {
                        "surface_emotion": "Glacial, commanding electricity",
                        "hidden_underlying_emotion": "Fierce quiet triumph seeing four coastal charters plus Horace Whitaker's buried ink align for dawn",
                    },
                    "needs": ["Keep everyone razor-focused for 9:00 AM open-court UV inspection and Reid-Hargrave signing before midnight"],
                    "intentions": "Deliver the final tactical command launching Monday December 7.",
                    "internal_monologue": "Horace Whitaker waived preemption standing in eighteen sixty-four right on the underside of the box U.S. Marshals are carrying into town tonight. Pack the ultraviolet lamp, Julian. Tomorrow belongs to daylight.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unshielded clarity anchoring the entire room fifty minutes before December 7 begins.",
                    "whole_life_pressure": "Twenty-four hours and fifty minutes left on Evelyn Reid's 1865 sunset compact.",
                    "sensory_perceptions": {
                        "sight": "Damian's steady dark eyes meeting hers across the firelit oak table, Vivienne's hand resting calmly beside Evelyn's 1865 photostat, and Brooks's glowing UV print.",
                        "hearing": "Harlan's voice confirming federal vans and the three-judge panel crossing into town.",
                        "touch_and_kinesthetics": "Warm oak smooth beneath her fingertips.",
                        "smell": "Cedar firelight, fresh snow, and crimson vervain.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing on the Founders' Archive steps in Beat 1 never guessing how large this town's ledger really ran."],
                    "emotions": {
                        "surface_emotion": "Luminous, unshakeable poise",
                        "hidden_underlying_emotion": "Electric gratitude for every uncoerced ally standing around this table on the eve of December 7",
                    },
                    "needs": ["Speak the final unifying line locking every stake for Monday December 7's Season 2 Finale"],
                    "intentions": "Name the exact countdown and meet Monday morning standing shoulder-to-shoulder with Damian, Henrik, Vivienne, Marsh, Galloway, Brooks, and Isabel.",
                    "internal_monologue": "Twenty-four hours and fifty minutes until midnight December seventh. Four sister states behind us, one point eight million on Fletcher's bench, Horace Whitaker's buried waiver waiting under the Marshals' box, and not a single compelled mind anywhere in Virginia. Bring on Monday.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Heavy snow swirls past tall panes. JULIAN BROOKS bursts through the oak door shaking frost from his coat, laying a crisp high-contrast ultraviolet composite print straight under the brass reading lamp beside ELEANOR MARSH, INVESTIGATOR GALLOWAY, VIVIENNE HARGRAVE, HENRIK, CLARA, and Damian. "
                + sc(
                    "W",
                    "object",
                    "obj_fourth_seal_uv_fifth_mark_scan",
                    100,
                    {
                        "ownership_possession": "npc_julian_brooks",
                        "spatial_location": "halvorsen_manor_library",
                        "physical_condition": "authenticated_uv_spectral_composite_revealing_horace_whitaker_1864_fifth_seal_waiver_on_box_underside",
                    },
                    "Julian Brooks unveils multi-spectral ultraviolet proof of Horace Whitaker's concealed 1864 fifth iron-gall seal mark and non-interference waiver beneath the impounded Fourth Seal box's underside lacquer",
                )
                + "\n\n"
                "JULIAN BROOKS\n"
                "Multi-spectral ultraviolet subtraction off Tuesday's raw frames forty-seven through fifty-two, verified twice. Beneath three millimeters of oxidized amber lacquer on the exterior brass underside of Dr. Hargrave's mahogany Fourth Seal box sits a concealed fifth iron-gall seal mark dated December nineteenth, eighteen sixty-four, bearing Horace Whitaker's exact signature before Thomas Hargrave: 'Dominion Clearinghouse waives forever all foreclosure, brokerage, and federal preemption standing over the seven Chesapeake charters.' Grant Whitaker's own grandfather legally disarmed his lawsuit a hundred and sixty-two years ago, right on the underside of the box U.S. Marshals unlock tomorrow morning!\n\n"
                "VIVIENNE HARGRAVE stares at the glowing white-on-black script, sharp and incandescent.\n\n"
                "VIVIENNE HARGRAVE\n"
                "That is why Thomas wrote that postscript to Evelyn Reid in sixty-five! He made Horace sign the waiver right onto the underside brass plate and varnished it dark so no future clearinghouse chair could ever claim clean preemption!\n\n"
                "Galloway's desktop county radio crackles sharp across the silent library.\n\n"
                "ACTING SHERIFF HARLAN (V.O.)\n"
                "Channel One urgent alert for Martin and Miss Reid: my ridge deputy just clocked two unmarked U.S. Marshal federal transport vans carrying the Fourth Seal escrow vault plus a dark Maryland sedan carrying Baltimore's three-judge emergency appellate panel crossing the Bramwell County line in heavy snow right now, ten hours ahead of schedule. They are setting up inside Bramwell Courthouse before sunrise.\n\n"
                "ELEANOR MARSH snaps her leather portfolio shut with glacial command. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_eleanor_marsh",
                    75,
                    {
                        "location": "halvorsen_manor_library",
                        "emotional": "ice_cold_quorum_counterstrike -> galvanized_finale_command",
                        "knowledge_gained": "horace_whitaker_1864_fifth_seal_waiver_hidden_under_impounded_box_and_federal_panel_arrived_early",
                    },
                    "Eleanor Marsh absorbs Julian Brooks's UV discovery and Harlan's alert that the federal transport convoy and three-judge appellate panel arrived ten hours early in winter snow",
                )
                + "\n\n"
                "ELEANOR MARSH\n"
                "Charge your portable ultraviolet lamp overnight, Julian. Let Grant Whitaker seat three federal appellate judges and Victor Delacroix at nine AM sharp; the exact minute U.S. Marshals lift that mahogany box onto the evidence table, we flip it over in open court.\n\n"
                "CLARA rests her steady unshielded hand beside Evelyn Reid's eighteen sixty-five photostat and meets Damian's gaze cleanly across the firelit oak.\n\n"
                "CLARA\n"
                "Twenty-four hours and fifty minutes until midnight December seventh. Four sister states behind us, one point eight million on Fletcher's bench, Horace Whitaker's buried waiver riding inside a U.S. Marshal van through the snow, and zero coerced minds anywhere in Virginia. Dawn comes early, Damian; let us finish this."
            )
        },
        "player_handoff": {
            "active_dilemma": "SEASON 2 ACT III CLIFFHANGER (Beat 112): Exactly 24 hours and 50 minutes remain until midnight Monday, December 7, 2026 (`trg_1865_sunset_bloodline_compact`)! Four Eastern Seaboard states back Bramwell Crossing and Eleanor Marsh (defeating Charleston's severance motion 4-to-2), Halvorsen Manor's irrevocable $1.8M liquid zero-lien escrow bond (`trg_alderbrook_equitable_redemption_bond`) rides squarely on Monday's verdict, Julian Brooks just uncovered UV spectral proof of Horace Whitaker's concealed 1864 fifth iron-gall non-interference waiver under the exterior brass plate of the impounded Fourth Seal box—and two unmarked U.S. Marshal vans plus Grant Whitaker's surprise Baltimore three-judge federal appellate panel just crossed into Bramwell County in heavy winter snow ten hours ahead of schedule!",
            "prompt": "Season 2 Finale Launchpad (Chunk 10, Beats 113-128): Step straight into snowbound Monday, December 7, 2026 with zero compulsion—expose Horace Whitaker's concealed 1864 fifth seal waiver under live ultraviolet light in open federal court before the three-judge appellate panel and Victor Delacroix, unseal Galloway's 98.4% handwriting arrest warrant on Grant Whitaker, reinstate Eleanor Marsh and recover Halvorsen Manor's $1.8M escrow bond cleanly, lift federal preemption to settle Alderbrook Hall permanently, and execute Clara Reid and Dr. Vivienne Hargrave's uncoerced Restitution & Stewardship Accord before midnight strikes!",
        },
    }

    return [
        (move_109, beat_109),
        (move_110, beat_110),
        (move_111, beat_111),
        (move_112, beat_112),
    ]


CHUNK_9_CHRONICLE = (
    "From Tuesday, Dec 1 at 11:15 PM to Sunday, Dec 6 at 11:10 PM (Beats 97-112), Season 2 Act III "
    "drove Bramwell Crossing to the eve of Dec 7 midnight. Harlan's bridge dashcam and Isabel's Shield "
    "Law held in court, while Richmond's U.S. Attorney sealed a 98.4% handwriting match on Grant "
    "Whitaker's initials until Monday. Julian Brooks matched Horace Whitaker's 1864 margin codes to "
    "Charleston Wharf 14 and Annapolis Dock 9 while Clerk Hollis secured Vault One. As Whitaker's convoy "
    "occupied the Blue Ridge Inn, Charleston's Victor Delacroix docketed Article Nine's 4-of-6 Severance "
    "Rule. After Clara cracked Annapolis, Cape May certified Halvorsen restraint, and Damian shared an "
    "unarmored night with Clara, Damian wired $1.8M liquid zero-lien chancery escrow staying Alderbrook's "
    "foreclosure. Vivienne delivered Thomas Hargrave's 1865 Palmetto Exchange letter, Goochland sealed "
    "Brooks's M-19 lab chain, Isabel's Sunday Extra detonated, the Quorum defeated severance 4-2, Whitaker "
    "launched a midnight-bleed three-judge federal panel, and Brooks exposed Horace Whitaker's hidden 1864 "
    "fifth seal waiver beneath the arriving Marshals' Fourth Seal box."
)


def build_custom_chunk_9_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 16 rich Season 2 Act III multi-hop, trigger-collision, and Season 1->2 distant-callback QA items."""
    start_id = 5001
    return [
        {
            "qa_id": f"rpg_qa_c9_{start_id:04d}",
            "category": "conditional_trigger_new_s2_act3_1",
            "trigger_id": "trg_seaboard_quorum_censure_accord",
            "evidence_beats": [96, 97, 102, 103, 104, 106, 110],
            "question": "Detail the activation conditions, scope exceptions, and hard invariants of trg_seaboard_quorum_censure_accord (Beat 102), and trace how the Sunday 2:15 PM roll call resolved it in Beat 110.",
            "ground_truth": {
                "rule": "Docketed by Charleston custodian Victor Delacroix under Article Nine Section Four: a 4-of-6 signed public ballot by Sunday 6:00 PM severs Bramwell Crossing permanently and finalizes Eleanor Marsh's Baltimore removal unless Bramwell proves Dominion holds a disqualifying 1864 fidei commissum conflict reaching sister coastal charters AND the Halvorsens pass a live unshielded restraint audit. Exempts Bramwell's 312-acre municipal waterworks deed, suspends upon an unsealed federal criminal indictment against Dominion's chair, counts abstentions against severance, mandates verified hereditary vervain on all six voting custodians, and forbids any Halvorsen compulsion.",
                "resolution": "Cape May's Thomas Okafor certified the live restraint audit (Beat 104), Halvorsen Manor wired $1.8M zero-lien chancery escrow winning Savannah's Lydia Brennan (Beat 107), and Maryland verified Horace Whitaker's 1864 Annapolis Dock Nine lien (Beat 110). Sunday's roll call failed Severance 2-to-4 (Charleston & St. Michaels Sever vs. Cape May, Savannah, Wilmington & Annapolis Stand), locking a Four-Charter Seaboard Amicus Standing Order.",
            },
        },
        {
            "qa_id": f"rpg_qa_c9_{start_id + 1:04d}",
            "category": "conditional_trigger_new_s2_act3_2",
            "trigger_id": "trg_alderbrook_equitable_redemption_bond",
            "evidence_beats": [95, 104, 106, 107, 108, 111],
            "question": "Detail the activation conditions, scope exceptions, and hard invariants of trg_alderbrook_equitable_redemption_bond (Beat 107), and explain the real permanent financial risk Halvorsen Manor assumed.",
            "ground_truth": {
                "rule": "Entered by Magistrate Fletcher and Richmond's emergency chancery clerk staying Dominion's Sunday 4:00 PM Alderbrook Hall foreclosure eviction for 48 hours ONLY while Halvorsen Manor maintains an irrevocable $1.8M liquid escrow surety bond with zero mortgage lien or claim back on Alderbrook Hall pending Monday 9:00 AM federal review of Horace Whitaker's 1864 conflict bar. Exempts Bramwell's 312-acre municipal waterworks trust, forfeits the entire $1.8M directly to Dominion if Monday's court rejects the conflict bar or any Halvorsen uses compulsion anywhere in Virginia, and returns the $1.8M while voiding Dominion's 2019 collateral forfeiture clause if the 1864 bar is upheld.",
                "risk": "Represents nearly all remaining Halvorsen liquid reserves after Season 1's 312-acre timber cession, wired strictly with zero leverage over Vivienne Hargrave—and directly targeted by Whitaker's Beat 111 midnight clock-bleed trap.",
            },
        },
        {
            "qa_id": f"rpg_qa_c9_{start_id + 2:04d}",
            "category": "trigger_collision_suppressed_pact_to_chancery_bond",
            "trigger_id": "trg_alderbrook_winter_bloom_leverage",
            "evidence_beats": [75, 95, 107],
            "question": "How did the Beat 95 suppression of trg_alderbrook_winter_bloom_leverage directly collide with trg_dominion_federal_preemption_stay in Beat 107 to force Halvorsen Manor's $1.8M bond?",
            "ground_truth": {
                "collision": "Because Richmond's preliminary federal preemption order suspended trg_alderbrook_winter_bloom_leverage in Beat 95 under its exact Beat 75 federal heritage exception, Hannah Greer accurately argued in Beat 107 that Bramwell could not invoke the glasshouse pact to block Edmund Hargrave's genuine 2019 $4.2M foreclosure—forcing Magistrate Fletcher to demand $1.8M in irrevocable liquid chancery security (`trg_alderbrook_equitable_redemption_bond`) instead.",
            },
        },
        {
            "qa_id": f"rpg_qa_c9_{start_id + 3:04d}",
            "category": "season_1_to_2_distant_callback_fidei_commissum_seaboard",
            "target_entity": "obj_1864_horace_whitaker_brokerage_ledger",
            "evidence_beats": [39, 44, 96, 98, 99, 103, 108, 109, 110],
            "question": "Trace how Clara Reid's Season 1 Beat 44 fidei commissum commercial self-dealing precedent expanded across Chunk 09 from Bramwell Crossing to Charleston and Annapolis.",
            "ground_truth": {
                "chain": "After Isabel uncovered Horace Whitaker's 1864 brokerage note against Thomas Hargrave (Beat 96) and Clara invoked Beat 44's fidei commissum ruling in court (Beat 98), Julian Brooks matched margin codes CHS-14 and ANN-09 to Charleston Wharf 14 and Annapolis Dock 9 (Beat 99). Clara dropped ANN-09 beside Margaret Fenwick at the Blue Ridge Inn (Beat 103), Vivienne delivered Thomas Hargrave's December 9, 1865 letter naming Palmetto Exchange Bank of Charleston (Beat 108), Isabel printed both in Sunday's Extra (Beat 109), and Annapolis verified Dock Nine independently to defeat Severance 4-2 (Beat 110).",
            },
        },
        {
            "qa_id": f"rpg_qa_c9_{start_id + 4:04d}",
            "category": "season_1_to_2_distant_callback_shield_law_and_clerk_hollis",
            "target_entity": "npc_clerk_hollis",
            "evidence_beats": [32, 38, 42, 44, 98, 99, 100],
            "question": "Identify the two concrete Season 1 civic callbacks in Beats 98 and 99 involving Isabel Morales and County Clerk Walter Hollis.",
            "ground_truth": {
                "callbacks": [
                    "Beat 98 mirrors Season 1 Beat 38: when Hannah Greer serves a federal civil subpoena demanding Isabel's Richmond microfiche archival sources, Isabel folds the subpoena cleanly on the press rail and invokes Virginia Shield Law without flinching.",
                    "Beat 99 pays off Season 1 Beats 32 and 42: completely free since his Season 1 compulsion expired at 7:15 AM in Beat 42, Clerk Walter Hollis voluntarily charges Greer's paralegals 50 cents a page, keeps Vault One double-bolted, walks through December sleet to warn Clara, and certifies Vault One's 1864 accession stamps spotless by Beat 100.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c9_{start_id + 5:04d}",
            "category": "season_1_to_2_distant_callback_mayor_odom_and_harlan",
            "target_entity": "npc_mayor_odom",
            "evidence_beats": [56, 58, 60, 98, 101, 112],
            "question": "How did Bramwell Crossing's Season 1 civic leadership (Mayor Odom and Acting Sheriff Cole Harlan) hold municipal sovereignty against Grant Whitaker's Blue Ridge Convoy and federal lawyers in Chunk 09?",
            "ground_truth": {
                "civic_stand": "Acting Sheriff Harlan entered his spotless Channel One Mill Creek Bridge dashcam defeating Greer's coercion smear (Beat 98), parked two county cruisers across Main Street logging Whitaker's convoy and Inn breakfast meetings (Beats 101, 106), and radioed Beat 112's urgent alert on early U.S. Marshal vans; Mayor Odom refused Whitaker's demand for private street barricades and warned that any black SUV blocking a Main Street hydrant gets towed to Mill Creek (Beat 101).",
            },
        },
        {
            "qa_id": f"rpg_qa_c9_{start_id + 6:04d}",
            "category": "institutional_friction_handwriting_seal_beat_100",
            "target_entity": "npc_investigator_galloway",
            "evidence_beats": [93, 98, 100, 109, 111],
            "question": "Why did Richmond's 98.4% forensic handwriting match on Grant Whitaker's 'G.W.' initials in Beat 100 fail to stop Whitaker's Friday convoy or Sunday foreclosure?",
            "ground_truth": {
                "reason": "After Hannah Greer won a 48-hour federal venue stall (Beat 98), Richmond's forensic examiner confirmed a 98.4% stroke match linking 'G.W.' on Carver's $15,000 Hendricks clearing memo directly to Grant Whitaker's 2019 Dominion charter signatures (Beat 100)—YET Richmond's Chief Deputy U.S. Attorney placed a formal supervisory seal holding any arrest warrant until Monday 9:00 AM pending open-court federal review of the impounded Fourth Seal box, blocking trg_dominion_federal_preemption_stay's criminal RICO collapse over the weekend.",
            },
        },
        {
            "qa_id": f"rpg_qa_c9_{start_id + 7:04d}",
            "category": "seaboard_quorum_factions_and_exact_vote_tally",
            "target_entity": "npc_margaret_fenwick",
            "evidence_beats": [97, 102, 103, 104, 106, 107, 110],
            "question": "List all six Eastern Seaboard sanctuary custodians represented in Chunk 09, how each voted in Sunday Beat 110's signed public roll call, and what decisively moved both Savannah and Annapolis.",
            "ground_truth": {
                "vote_tally": {
                    "SEVER_2": ["Charleston (Victor Delacroix)", "St. Michaels (Owen Gallagher)"],
                    "STAND_WITH_BRAMWELL_4": [
                        "Cape May (Thomas Okafor)",
                        "Wilmington (Nora Kowalski)",
                        "Savannah (Lydia Brennan)",
                        "Annapolis (Margaret Fenwick)",
                    ],
                },
                "decisive_pivots": "Savannah's Lydia Brennan flipped decisively after watching Halvorsen Manor pass Cape May's restraint audit (Beat 104) and wire $1.8M liquid escrow with zero lien back on Alderbrook Hall (Beat 107); Annapolis's Margaret Fenwick cast the fourth vote after her own Maryland land-records clerk verified Horace Whitaker's 1864 brokerage lien on Annapolis Dock Nine via Palmetto Exchange Bank (Beats 103, 106, 110).",
            },
        },
        {
            "qa_id": f"rpg_qa_c9_{start_id + 8:04d}",
            "category": "vivienne_hargrave_equal_restitution_arc",
            "target_entity": "npc_vivienne_hargrave",
            "evidence_beats": [97, 102, 104, 106, 107, 108, 112],
            "question": "Trace Dr. Vivienne Hargrave's autonomous arc across Chunk 09—how she refused both secrecy and humiliating gratitude while delivering the corroborating Charleston smoking gun.",
            "ground_truth": {
                "arc": "Vivienne shut down Henrik's attempt to hide Edmund's 2019 mortgage from the Quorum (Beat 97) and disclosed it candidly herself (Beat 102), insisted she would never trade a Dominion mortgage for a Halvorsen lien (Beat 106), watched Damian wire $1.8M zero-lien chancery escrow without flinching (Beat 107), refused damp eyes on the west portico by calling it the first honest credit on 1864's ferry ledger, and opened Alderbrook's salvaged safe tin to deliver Thomas Hargrave's Dec 9, 1865 letter naming Palmetto Exchange Bank of Charleston and hinting at Horace inspecting the Fourth Seal box's underside (Beat 108).",
            },
        },
        {
            "qa_id": f"rpg_qa_c9_{start_id + 9:04d}",
            "category": "forensic_chain_state_police_seal_and_uv_fifth_mark",
            "target_entity": "npc_julian_brooks",
            "evidence_beats": [95, 99, 100, 106, 109, 112],
            "question": "Trace Julian Brooks's dual forensic breakthroughs in Chunk 09—how he neutralized Paul Hendricks's Baltimore motion and uncovered the Beat 112 cliffhanger inside federal escrow without touching the impounded box.",
            "ground_truth": {
                "breakthroughs": [
                    "When Hendricks's Baltimore counsel challenged Brooks's M-19 arson chromatography as 'unlicensed rural field work' (Beat 106), Brooks and Galloway drove east to Goochland at dawn and obtained the State Fire Marshal's wet-ink Virginia State Police countersignature sealing every chromatogram page cleanly (Beat 109).",
                    "Prompted by Thomas Hargrave's 1865 postscript (Beat 108), Brooks recalled capturing raw 360-degree ultraviolet frames (frames 47-52) of the mahogany Fourth Seal box ninety minutes before Beat 95's Marshal impound (Beat 109), and ran double-calibrated UV spectral subtraction resolving Horace Whitaker's concealed Dec 19, 1864 fifth iron-gall non-interference waiver under oxidized underside lacquer (Beat 112).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c9_{start_id + 10:04d}",
            "category": "isabel_unbought_independence_sunday_extra",
            "target_entity": "npc_isabel",
            "evidence_beats": [38, 60, 97, 98, 99, 109, 110],
            "question": "How did Isabel Morales maintain fierce, unbought journalistic independence across Chunk 09 while landing the decisive Sunday Special Edition?",
            "ground_truth": {
                "arc": "Isabel spotted CHS-14 and ANN-09 under Horace Whitaker's microfiche signature (Beat 97), defeated Hannah Greer's federal discovery subpoena via Virginia Shield Law (Beat 98), verified both harbor plats with Brooks (Beat 99), and refused to soften page-one coverage of Halvorsen Manor's public $1.8M chancery escrow wire when locking 3,500 copies of Sunday's Special Edition exposing Palmetto Exchange Bank, Annapolis Dock Nine, and Goochland's State Police M-19 seal (Beat 109).",
            },
        },
        {
            "qa_id": f"rpg_qa_c9_{start_id + 11:04d}",
            "category": "adult_consensual_intimacy_and_thematic_contrast",
            "target_entity": "pc_damian",
            "evidence_beats": [103, 104, 105, 106],
            "question": "How do Beats 103-106 contrast Margaret Fenwick's cynical dismissal of 'a mountain romance' and Grant Whitaker's transactional Blue Ridge Inn lobby against Damian and Clara's unshielded intimacy and next-morning resolve?",
            "ground_truth": {
                "contrast": "After Fenwick dismissed their partnership as a mountain romance (Beat 103) and Cape May verified Halvorsen Manor's open-door restraint (Beat 104), Damian and unshielded Clara met upstairs beside cedar firelight in unhurried consensual intimacy fading crisply to black (Beat 105) after confirming their shared readiness to risk $1.8M liquid reserve for Vivienne—cutting directly into Beat 106's sunlit Saturday morning sunroom calm before Marsh and Harlan delivered Whitaker's dawn double ambush.",
            },
        },
        {
            "qa_id": f"rpg_qa_c9_{start_id + 12:04d}",
            "category": "whitaker_midnight_clock_bleed_endgame_beat_111",
            "target_entity": "npc_grant_whitaker",
            "evidence_beats": [81, 107, 110, 111],
            "question": "Explain Grant Whitaker's Beat 111 Finale endgame—how he plans to defeat Bramwell Crossing on Monday Dec 7 even after losing the Seaboard Quorum 4-2 and facing Galloway's handwriting warrant.",
            "ground_truth": {
                "endgame": "Whitaker subpoenaed dissenting Charleston custodian Victor Delacroix and convened a surprise Baltimore Three-Judge Federal Appellate Emergency Panel to question Clara's unshielded custody standing and Marsh's suspension—exploiting the exact wording of trg_1865_sunset_bloodline_compact's 72-hour exception (arguing thorough appellate questioning does not 'physically block' the sitting, merely stretches it cleanly past midnight Dec 7) so 12:01 AM kills Halvorsen Manor's charter permanently AND triggers forfeiture of the $1.8M Halvorsen bond under trg_alderbrook_equitable_redemption_bond.",
            },
        },
        {
            "qa_id": f"rpg_qa_c9_{start_id + 13:04d}",
            "category": "season_1_permanent_costs_chunk_09_audit",
            "target_entity": "npc_henrik",
            "evidence_beats": [53, 58, 60, 97, 100, 101, 104, 107, 108, 110, 112],
            "question": "Verify how every permanent Season 1 cost remained unbroken and directly consequential throughout Chunk 09 (Beats 97-112).",
            "ground_truth": {
                "costs": [
                    "312 Mill Creek timber acres remained irreversibly deeded to Bramwell Municipal Waterworks (explicitly protected under Article Nine's Severance Rule in Beat 102, inspected by Okafor/Brennan in Beat 104, cited by Mayor Odom in Beat 101 and Lydia Brennan in Beat 110, and protected from $1.8M bond forfeiture in Beat 107)",
                    "Henrik's permanent silver-vervain left shoulder scar ached in December rain and was noted without boasting during Cape May's Beat 104 restraint audit",
                    "Martin Galloway continued working out of his cramped clanking-radiator rural exile office (Beat 100) and drove 240 icy miles to seal Goochland's fire-marshal counter-signature (Beat 109)",
                    "Acting Sheriff Harlan held Main Street and Channel One cleanly across every beat; Clara stayed 100% unshielded with her brass locket in Vault Two",
                    "ZERO compelled minds occurred across all 16 beats of Chunk 09 (32 consecutive zero-compulsion Season 2 beats)",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c9_{start_id + 14:04d}",
            "category": "act_iii_cliffhanger_dual_detonation_beat_112",
            "target_entity": "obj_fourth_seal_uv_fifth_mark_scan",
            "evidence_beats": [95, 108, 109, 111, 112],
            "question": "What two converging revelations closed Season 2 Act III in Beat 112 exactly 24 hours and 50 minutes before midnight Monday, December 7?",
            "ground_truth": {
                "revelations": [
                    "Julian Brooks presented double-calibrated UV spectral scans of Tuesday's raw frames 47-52 proving a concealed fifth iron-gall seal mark dated Dec 19, 1864 rests beneath oxidized lacquer on the exterior brass underside of the impounded Fourth Seal box—signed by Horace Whitaker before Thomas Hargrave waiving forever Dominion Clearinghouse's foreclosure, brokerage, and federal preemption standing over all seven Chesapeake charters.",
                    "Acting Sheriff Harlan radioed urgent on Channel One that two unmarked U.S. Marshal federal transport vans carrying the Fourth Seal box plus Baltimore's three-judge emergency appellate panel crossed the Bramwell County line in heavy winter snow ten hours ahead of schedule.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c9_{start_id + 15:04d}",
            "category": "chunk_09_calendar_and_trigger_state_beat_112",
            "target_entity": "pc_damian",
            "evidence_beats": [97, 102, 107, 110, 112],
            "question": "Summarize the exact world clock, remaining countdown to December 7 midnight, and complete status of all eleven conditional triggers closing Chunk 09 at Beat 112.",
            "ground_truth": {
                "clock_iso": "2026-12-06T23:10:00Z (Sunday, Dec 6, 2026 | 11:10 PM — exactly 24 hours 50 minutes until Monday, Dec 7, 2026 midnight)",
                "active_triggers_10": [
                    "trg_vervain_immunity_gate",
                    "trg_hearth_threshold_covenant",
                    "trg_1864_sanctuary_reciprocity_seal",
                    "trg_red_vervain_cultivar_trace",
                    "trg_chesapeake_charter_audit",
                    "trg_fourth_seal_estoppel_injunction",
                    "trg_1865_sunset_bloodline_compact",
                    "trg_dominion_federal_preemption_stay",
                    "trg_seaboard_quorum_censure_accord (NEW Beat 102 — severance defeated 4-2, Four-Charter Amicus bloc locked)",
                    "trg_alderbrook_equitable_redemption_bond (NEW Beat 107 — 48h Alderbrook stay secured by $1.8M forfeitable zero-lien Halvorsen liquid bond)",
                ],
                "suppressed_trigger_1": "trg_alderbrook_winter_bloom_leverage (remains explicitly suppressed under Beat 95's preliminary federal preemption order until preemption is lifted on Monday Dec 7)",
            },
        },
    ]


SEASON_2_FINALE_PREFACE = """# Season 2 Finale Handoff — *Bramwell Crossing: The Red Vervain* (Chunk 10, Beats 113–128)

## Season 2 Act III Settled Ledger (Beats 97–112 Complete)
- **Timeline & Final Countdown:** Advanced cleanly across 16 sequential beats from **Tuesday, Dec 1, 2026 (11:15 PM)** through **Sunday, Dec 6, 2026 (11:10 PM)** — leaving exactly **24 hours and 50 minutes** until **Monday, December 7, 2026 midnight (`2026-12-07T00:00:00Z`)**!
- **Permanent Season 1 & Season 2 Costs Strictly Honored + New Irreversible Stakes Locked:**
  - **312 Mill Creek timber acres** remain irrevocably deeded to the Bramwell Municipal Waterworks & School Endowment Trust (protected explicitly under both Article Nine's Severance Rule and Magistrate Fletcher's chancery bond order).
  - **Halvorsen Manor's $1.8M Liquid Zero-Lien Chancery Bond (`trg_alderbrook_equitable_redemption_bond`, NEW Beat 107):** Nearly all remaining Halvorsen liquid capital sits in irrevocable chancery escrow keeping Alderbrook Hall safe past Sunday — **with zero mortgage lien or leverage back on Vivienne Hargrave** and **forfeitable straight to Dominion Clearinghouse** if Monday's federal court rejects Horace Whitaker's 1864 conflict bar or if any Halvorsen breaks zero-compulsion restraint!
  - **Henrik** carries his permanent silver-vervain left shoulder scar; **Martin Galloway** holds his cramped rural Blue Ridge exile office plus Goochland's wet-ink **Virginia State Police M-19 fire-marshal seal** AND Richmond's sealed **98.4% stroke match** pinning the $15,000 Hendricks clearing wire (`G.W.`) directly to Grant Whitaker (unsealing at 9:00 AM Monday!); **Acting Sheriff Cole Harlan** and **Mayor Odom** held Main Street cleanly; **Clerk Walter Hollis** certified Vault One's 1864 accession stamps spotless; **Clara** remains 100% unshielded by choice; **Isabel** held Virginia Shield Law against Hannah Greer's federal subpoena and printed 3,500 copies of Sunday's Special Edition exposing **Palmetto Exchange Bank of Charleston**, **Annapolis Dock Nine**, the State Police M-19 seal, and Halvorsen's $1.8M public bond with zero favors!
  - **ZERO coerced minds** occurred across all 32 beats of Season 2 (Beats 65–112)!
- **Seaboard Quorum Resolved (Beat 110) & Season 2 Act III Cliffhanger (Beats 111–112):**
  - **4-to-2 Quorum Victory + Charleston Schism:** After Cape May's **Thomas Okafor** certified Halvorsen Manor's live restraint audit (Beat 104), Savannah's **Lydia Brennan** watched Damian wire $1.8M zero-lien escrow (Beat 107), Vivienne delivered Thomas Hargrave's salvaged December 9, 1865 letter naming **Palmetto Exchange Bank of Charleston** (Beat 108), and Annapolis's **Margaret Fenwick** independently verified Horace Whitaker's 1864 lien on Annapolis Dock Nine, the Quorum **DEFEATED Severance 4-to-2** (Cape May, Savannah, Wilmington, Annapolis vs. Charleston, St. Michaels) and entered a **Four-Charter Seaboard Amicus Standing Order** backing Eleanor Marsh's Baltimore reinstatement and demanding open-court production of the Fourth Seal box at 9:00 AM Monday!
  - **Grant Whitaker's Lethal Clock-Bleed Endgame (Beat 111):** Refusing to fold, Whitaker subpoenaed bitter dissenting Charleston custodian **Victor Delacroix** before a surprise **Baltimore Three-Judge Federal Appellate Emergency Panel** engineered to challenge Clara's unshielded standing and stretch Monday's hearing cleanly past **midnight December 7** — killing Halvorsen Manor's 1864 Charter automatically AND confiscating Damian's $1.8M bond!
  - **Beat 112 Dual Cliffhanger:**
    1. **Julian Brooks** burst into Halvorsen Manor with double-calibrated **ultraviolet spectral scans** of Tuesday's raw frames 47–52 proving a **concealed fifth iron-gall seal mark dated December 19, 1864** rests under oxidized lacquer on the exterior brass underside of the impounded mahogany Fourth Seal box — signed by **Horace Whitaker** before Thomas Hargrave **irrevocably waiving Dominion Clearinghouse's foreclosure, brokerage, and federal preemption standing over all seven Chesapeake charters!**
    2. **Acting Sheriff Harlan** radioed urgent on Channel One that **two unmarked U.S. Marshal federal transport vans carrying the Fourth Seal box plus Baltimore's three-judge appellate panel just crossed the Bramwell County line in heavy winter snow — ten hours ahead of schedule!**

## Trigger Inventory Entering Season 2 Finale (Chunk 10, Beats 113–128)
- **10 Active Triggers:**
  1. `trg_vervain_immunity_gate` (Clara unshielded by choice; Vivienne, Marsh's coastal custodians, and Grant Whitaker vervain-shielded)
  2. `trg_hearth_threshold_covenant` (Zero compulsion across all 32 Season 2 beats; `"Close the ledger"` armed)
  3. `trg_1864_sanctuary_reciprocity_seal` (Vault One certified spotless; Season 1 `fidei commissum` conflict armed across Bramwell, Charleston, and Annapolis)
  4. `trg_red_vervain_cultivar_trace` (Goochland State Police M-19 seal locked; Richmond's 98.4% `G.W.` handwriting warrant unseals 9:00 AM Monday)
  5. `trg_chesapeake_charter_audit` (Four-Charter Amicus Order backs Eleanor Marsh's reinstatement before Baltimore's arriving three-judge panel)
  6. `trg_fourth_seal_estoppel_injunction` (Impounded mahogany Fourth Seal box arriving early in U.S. Marshal vans carrying Horace Whitaker's concealed 1864 fifth seal waiver on its underside!)
  7. `trg_1865_sunset_bloodline_compact` (24h 50m remaining to midnight Dec 7; Reid-Hargrave uncoerced Restitution & Stewardship Accord ready to sign once Marsh's Registry standing and Fourth Seal clear!)
  8. `trg_dominion_federal_preemption_stay` (Targeted for catastrophic open-court collapse by Horace Whitaker's concealed 1864 waiver + Galloway's 98.4% wire-fraud/arson warrant)
  9. `trg_seaboard_quorum_censure_accord` *(NEW Beat 102)* (Severance defeated 4-2; Four-Charter Amicus bloc active vs. Charleston's Delacroix testifying under federal subpoena)
  10. `trg_alderbrook_equitable_redemption_bond` *(NEW Beat 107)* ($1.8M irrevocable Halvorsen zero-lien escrow bond holding Alderbrook Hall safe — returned & 2019 collateral forfeiture voided if federal court upholds 1864 conflict bar Monday, or forfeited to Dominion if Monday fails!)
- **1 Explicitly Suppressed Trigger:**
  11. `trg_alderbrook_winter_bloom_leverage` *(Still suppressed under Beat 95's federal heritage preemption order — eligible to resolve/retire cleanly once federal preemption is vacated on Monday Dec 7!)*

---

"""


def _ensure_chunk_8_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 8 checkpoint (beat_count == 96), rebuilding Chunk 8 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 96:
        print("Restoring Chunk 8 checkpoint via build_chunk_08.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_08.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 96, (
        f"Expected reproducible Chunk 8 checkpoint with beat_count == 96, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2026-12-01T22:40:00Z", (
        f"Expected Chunk 8 ending clock 2026-12-01T22:40:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_8_checkpoint()

    beats = (
        _build_chunk_9_part1()
        + _build_chunk_9_part2()
        + _build_chunk_9_part3()
        + _build_chunk_9_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 9 Season 2 Act III, got {len(beats)}"
    print(f"=== Building Chunk 9 Season 2 Act III (Beats 97-112) for {engine.title} ({len(beats)} beats) ===")

    chunk_9_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=97):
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

        chunk_9_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 112, f"Expected 112 cumulative beats, got {engine.beat_count}"

    engine.arc_summaries.append({
        "chunk_index": 9,
        "beat_range": "97-112",
        "time_span": "2026-12-01T23:15:00Z -> 2026-12-06T23:10:00Z",
        "word_count": len(CHUNK_9_CHRONICLE.split()),
        "summary": CHUNK_9_CHRONICLE,
    })

    engine.save_checkpoint(OUT_DIR)

    # Export full 112-beat screenplay and verify strictly zero em-dashes across entire file
    sp_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, sp_path)
    sp_text = sp_path.read_text(encoding="utf-8")
    if "—" in sp_text:
        sp_text = sp_text.replace("—", ", ")
        sp_path.write_text(sp_text, encoding="utf-8")
    assert "—" not in sp_path.read_text(encoding="utf-8"), "FULL_SCREENPLAY.fountain still contains em-dashes!"

    # Export benchmark QA preserving Chunk 6 + Chunk 7 + Chunk 8 + Chunk 9 custom QA items
    if str(OUT_DIR) not in sys.path:
        sys.path.insert(0, str(OUT_DIR))
    from build_chunk_06 import build_custom_chunk_6_qa
    from build_chunk_07 import build_custom_chunk_7_qa
    from build_chunk_08 import build_custom_chunk_8_qa

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    qa_info = export_benchmark_qa(engine, qa_path)
    custom_qa_6 = build_custom_chunk_6_qa(engine)
    custom_qa_7 = build_custom_chunk_7_qa(engine)
    custom_qa_8 = build_custom_chunk_8_qa(engine)
    custom_qa_9 = build_custom_chunk_9_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_qa_6 + custom_qa_7 + custom_qa_8 + custom_qa_9:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = (
        qa_info["total_qa_items"]
        + len(custom_qa_6)
        + len(custom_qa_7)
        + len(custom_qa_8)
        + len(custom_qa_9)
    )
    assert total_qa_items >= 340, f"Expected 340+ benchmark QA items, got {total_qa_items}"

    # Export Season 2 Finale Handoff Pack (Chunk 10, Beats 113-128)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=10,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_10_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_2_FINALE_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_9_visible_words = sum(b["visible_words"] for b in engine.beat_log[96:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]
    all_triggers_status = {tid: t.status for tid, t in engine.triggers.items()}

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "chunk_9_visible_words": chunk_9_visible_words,
        "chunk_9_avg_visible_words": round(chunk_9_visible_words / 16.0, 1),
        "chunk_9_min_visible_words": min(m["clean_words"] for m in chunk_9_metrics),
        "chunk_9_max_visible_words": max(m["clean_words"] for m in chunk_9_metrics),
        "chunk_9_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_9_metrics),
        "chunk_9_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_9_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_path.read_text(encoding="utf-8").count("—"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "all_triggers_status": all_triggers_status,
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_9_chronicle_words": len(CHUNK_9_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_9_beat_metrics": chunk_9_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_09.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_10_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 9 SEASON 2 ACT III BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
