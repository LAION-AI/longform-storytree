#!/usr/bin/env python3
"""Build Chunk 13 (Beats 161-176, Season 3 Act III: King's Theatre Counter-Strike & The Thirty-Day Solvency Wall)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 12 checkpoint (beat_count == 160,
running build_chunk_12.py first if needed), advances 16 sequential HBO-grade beats
(Beats 161-176) with monotonic ISO timestamps (2027-05-16 -> 2027-06-14, 19 hours
before the June 15 5:00 PM BST cutoff), validates every beat via validate_beat()
asserting 0 errors, 0 warnings, 350-500 visible words, and >=80% dialogue
discipline, folds all inline W/M/N state changes, collides existing active
Season 3 triggers live (Week 25 dipping to 89.6% colliding Clause Four with
Ronald Weiss's Cross-Default Covenant and September Lock-Up, before Weeks 26-27
roar back to 92.4% and 93.8% to satisfy and explicitly retire
trg_weiss_fourteen_day_broadway_cure), introduces grounded Scottish union master
carpenter Ewan MacAllister (Clydebank Scenic & Rigging Co-Op) alongside Peter
Halvorsen's daylight Edinburgh confrontation, plants 2 new intricate conditional
triggers (trg_weiss_fourteen_day_broadway_cure and
trg_clydebank_scottish_timber_escrow_pact), weaves Season 1 & Season 2 callbacks
(Beat 1 white spike tape, Beat 6 $400 checking account, Beat 39 billing-demotion
rider, Beat 42 File 44-B & Equal-Billing Covenant, Beat 45 Halvorsen's silver
pen, Beat 64 Grove Street brass key, Beat 114 bare timber boards, Beat 118
Callum's sideways chair, Beat 124 Hannah's corner-signed notebook), honors 50%
soft-erotic / 50% fade-to-black consensual adult intimacy across two earned Grove
Street sequences with crisp morning reckonings, closes on an irreversible
19-hour Season 3 Act III Cliffhanger (Beat 176), appends a ~140-word Chunk 13
chronicle summary to engine.arc_summaries, and exports:
  - world_state.json (176 cumulative beats)
  - beats.jsonl (176 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 176 beats, zero em-dashes)
  - benchmark_qa.jsonl (cross-season Beat 1->176 multi-hop & trigger-collision QA)
  - chunk_14_handoff.md (Season 3 Finale handoff brief for Beats 177-192)
"""

from __future__ import annotations

import json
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

OUT_DIR = REPO_ROOT / "rpg_rollouts/02_broadway_avant_garde_director"
CHUNK12_SCRIPT = OUT_DIR / "build_chunk_12.py"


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
    """Format a guaranteed-valid inline state_change JSON object for screenplay_beat.script."""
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


def ensure_chunk_12_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-160 Chunk 12 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 160:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 12 checkpoint (Beats 1-160) first...")
        subprocess.run([sys.executable, str(CHUNK12_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 160, f"Expected Chunk 12 checkpoint at beat_count==160, got {engine.beat_count}"
    return engine


def build_chunk_13_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 161-164: No Cages on the Walnut Table, Deputy Baptiste on White Spike Tape, Schedule Six in Plain Ink, Grove Street Adult Intimacy #1."""

    # =========================================================================
    # BEAT 161: Sun May 16, 2027 - 21:10:00Z (+25m from Beat 160; 5:10 PM EDT)
    # St. Mark Mezzanine Lounge, NYC + Four-City Video Link.
    # Direct payoff to Beat 160's Midpoint Cliffhanger: Rafael's triple-scale
    # Halvorsen offer, Naomi's Sept 1 Chicago residency, and Claire's double-scale
    # Halvorsen email sit openly on the walnut table. Martha flares sharply at
    # Julian's no-cage idealism; Julian & incoming Week 5 Deputy Simone back
    # real adult freedom with zero guilt-tripping.
    # =========================================================================
    p161 = (
        "Twenty-five minutes after Beat One-Sixty's stunned silence around St. Mark's walnut mezzanine table, "
        "with Rafael's triple-scale King's Theatre offer, Naomi Delgado's September first Chicago directing "
        "residency, and Claire's Halvorsen email still sitting openly beside Greg Okafor's ninety-point-three "
        "percent Week Twenty-Four sheet, Martha Rosen snaps across the table that letting a co-lead spend "
        "seventy-two hours weighing Alistair Finch's triple scale while Ronald Weiss holds a Cross-Default knife "
        "over Broadway is romantic suicide. Refusing to flinch or turn our new covenant into a moral trap, I "
        "keep both hands open beside incoming Week Five Deputy Simone Baptiste and answer every adult at that "
        "table straight: "
        '"You told me back in November with four hundred dollars in your checking account that you came here '
        "to build a real career, Rafael, not take a vow of poverty for my pride. Read Peter Halvorsen's full "
        "long-form West End contract line by line with Greg Okafor and Equity counsel over the next seventy-two "
        "hours, zero guilt from me, zero secret whispers. Naomi, nobody asks you to turn down directing in "
        "Chicago; tomorrow on Beat One's white spike tape, Deputy Baptiste and you can build an August "
        "twenty-fifth handoff so you open Chicago September first clean. Claire, answer Halvorsen on your own "
        'terms. If this Co-Op only survives by locking grown artists inside a room, it deserves to close."'
    )
    script161 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - EARLY EVENING",
        "",
        "5:10 PM EDT. Late sun slants across the walnut table. Claire's printed Halvorsen email and Naomi's Chicago envelope sit beside Greg Okafor's 90.3% sheet as Royal Court, Edinburgh, and South Bank watch live on screen.",
        "",
        "MARTHA",
        f"""Forgive me for sounding like a producer instead of a poet, Julian, but St. Mark just cleared ninety percent by three-tenths of a point, Ronald Weiss wants blood, and we owe one hundred thirteen thousand five hundred pounds in thirty days! Telling Rafael to go shop Alistair Finch's triple scale for seventy-two hours while Harriet Benton's sixty thousand hangs on this room is suicidal! {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "vigilant_margin_alertness -> sharp_cornered_producer_friction"}, "Martha snapped against Julian's anti-cage stance under acute Cross-Default and £113.5K pressure")}""",
        "",
        "CLAIRE",
        f"""Leave my email off your panic list, Martha. I already drafted a two-line reply to Peter Halvorsen copying both Equity desks: I am under Co-Op contract through August twenty-ninth; ring my union office on August thirtieth if you want to talk autumn. Done. {sc("M", "person_or_agent", "npc_claire", 50, {"emotional": "deep_settled_command -> crisp_unsentimental_steadiness", "knowledge_gained": "Formally declined Halvorsen's contingent August King's Theatre offer on open Equity record"}, "Claire answered Halvorsen cleanly in daylight without theatrics")}""",
        "",
        "Simone rests one calm palm flat beside Naomi's envelope, stepping squarely into her Week Five authority.",
        "",
        "SIMONE",
        f"""Take a breath, Martha. Week Five Deputy starts tomorrow morning, and nobody in this room gets bullied into loyalty. Six months ago I laid my Montreal film offer on Julian's kitchen counter and he tore up your non-compete instead of trapping me. Naomi and Rafael earned the exact same daylight tonight. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "deeply_unguarded_luminous_intimacy -> clear_commanding_deputy_poise", "social_relational": "defended_rafael_and_naomi_career_autonomy_as_incoming_week_5_deputy"}, "Simone anchored Week 5 Deputy leadership on genuine adult parity")}""",
        "",
        "JULIAN",
        "You told me back in November with four hundred dollars in your checking account that you came here to build a real career, Rafael, not take a vow of poverty for my pride. Read Peter Halvorsen's full long-form West End contract line by line with Greg Okafor and Equity counsel over the next seventy-two hours, zero guilt from me, zero secret whispers. Naomi, nobody asks you to turn down directing in Chicago; tomorrow on Beat One's white spike tape, Deputy Baptiste and you can build an August twenty-fifth handoff so you open Chicago September first clean. Claire, answer Halvorsen on your own terms. If this Co-Op only survives by locking grown artists inside a room, it deserves to close.",
        "",
        "Naomi exhales once, surprise yielding to razor-sharp focus as she pulls her calendar closer.",
        "",
        "NAOMI",
        f"""Wait, August twenty-fifth out of Edinburgh leaves me four full weeks at the Lyceum AND puts me in Chicago tech by August twenty-seventh for September first? Simone, if you and Hannah can carry the last four August nights, I do not have to choose between this stage and my own company! {sc("M", "person_or_agent", "npc_naomi", 50, {"cognitive_beliefs": "False belief shattered: her September 1 Chicago directing residency can coexist cleanly with four weeks of Edinburgh via an August 25 handoff", "emotional": "candid_crossroads_poise -> energized_practical_hope"}, "Naomi realized an August 25 Edinburgh handoff bridges directly to Chicago September 1")}""",
        "",
        "RAFAEL",
        "Thanks for remembering the four hundred bucks, Julian. I am requesting Halvorsen's full Duke of York's long-form contract tonight, and I am reading every word with Greg before Wednesday. Zero hiding.",
        "",
        "DANIEL (ON SCREEN)",
        "Good. Meanwhile, Tessa and I are calling independent Scottish timber mills at eight AM London time to cut Alistair Finch's twenty-eight-thousand-pound freight tax off my deck.",
    ])

    beat161 = {
        "turn_metadata": {
            "beat_id": 161,
            "scene_title": "No Cages on the Walnut Table",
            "location_id": "st_mark_mezzanine_lounge",
            "in_world_timestamp": "2027-05-16T21:10:00Z",
            "in_world_day_label": "Sunday, May 16, 2027 | 5:10 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "25 minutes",
            "calendar_check": "Advances monotonically +25m from Beat 160 (Sun May 16 20:45:00Z -> Sun May 16 21:10:00Z; 5:10 PM EDT / 10:10 PM BST).",
            "why_cut_here": "Pays off Beat 160's Midpoint Cliffhanger immediately: tests the brand-new no-cage invariant against Martha's raw producer panic, unlocks Naomi's Aug 25 Chicago bridge, settles Claire's crisp refusal, and sets Rafael's 72-hour legal audit of Halvorsen's long-form contract.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants Julian to lock Rafael down before Broadway cracks; Julian and Simone demand genuine adult freedom under the 72-hour disclosure pact.",
                    "what_if_they_fail": "Guilting Rafael turns the Co-Op into a hypocritical cage; losing Rafael without honesty fractures Week 25 under Ronald Weiss's Cross-Default Covenant.",
                    "why_now": "Twenty-five minutes after Beat 160's dual disclosures with 30 days on the £113,500 clock.",
                },
                "value_charge_flip": "ensemble_panic: frozen_shock -> tense_adult_agency",
                "active_opposition_and_clock": "30 days to June 15 £113,500 wall; 72-hour window on Rafael's Halvorsen offer; St. Mark at 90.3% under Weiss Cross-Default.",
                "someone_behaves_badly": "Martha Rosen breaks polite consensus and snaps sharply across the walnut table that Julian's no-cage ethos is suicidal under Weiss's 90.3% margin.",
            },
            "core_problem": "IS: Three key company members hold competing career offers while St. Mark sits 0.3% above Cross-Default. SHOULD: Honor grown-up autonomy without collapsing the Co-Op.",
            "pressure_and_dilemma": "Hold firm to zero non-competes and risk watching Rafael walk away rich to King's Theatre, or coerce loyalty and violate the Co-Op's founding soul.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone echoes Beat 62's Grove Street kitchen candor openly to back Naomi and Rafael without director games.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark's 90.3% margin drives Martha's sharp producer pushback against letting Rafael inspect Halvorsen's contract.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Naomi's Aug 25 bridge preserves the Edinburgh twin-bill while Daniel hunts Scottish timber mills to cut £28K.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Simone steps into Week 5 Deputy command, owning tomorrow's white-spike-tape schedule bridge with Naomi.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Julian's £35K and Daniel's £40K stay locked until Sept 15 while Broadway wobbles at 90.3%.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "Anti-guilt hard invariant tested immediately: Claire declines cleanly, Naomi finds a lawful Aug 25 bridge, Rafael begins 72-hour legal review.",
                },
            ],
            "who_knows_what": {
                "npc_rafael": {
                    "knows": [
                        "Julian remembered his Beat 6 $400 checking account truth and refused to guilt him",
                        "Claire already declined Halvorsen's contingent August email cleanly on Equity record",
                        "He is requesting Alistair Finch's full long-form Duke of York's contract tonight to review with Greg Okafor",
                    ],
                    "falsely_believes": [
                        "Halvorsen's long-form Duke of York's contract will match the clean terms of the one-page summary PDF",
                    ],
                    "hides": [
                        "Sharp relief mixed with lingering unease that reading Finch's contract still feels like testing the people who stood beside him in November",
                    ],
                    "must_not_know": [
                        "That Alistair Finch buried a Schedule Six unilateral billing-reorder clause inside the long-form Duke of York's agreement",
                    ],
                    "nested_tom": [
                        "Rafael believes Martha is furious at him while Julian and Simone are genuinely keeping their word",
                    ],
                },
                "npc_naomi": {
                    "knows": [
                        "An August 25 Edinburgh handoff lets her perform four weeks at the Royal Lyceum AND open Chicago directing September 1",
                        "Simone wants to map the exact handoff tomorrow at 2 PM on Beat 1's white spike tape",
                    ],
                    "falsely_believes": [
                        "Rafael will turn Halvorsen down within twenty-four hours once he sleeps on it",
                    ],
                    "hides": [
                        "Fierce gratitude that Julian did not treat her directing ambition as disloyalty",
                    ],
                    "must_not_know": [
                        "How sharply Week 25 advance sales are about to dip under Halvorsen's press wave",
                    ],
                    "nested_tom": [
                        "Naomi believes Simone's Week 5 Deputy leadership will hold the five leads together if Broadway survives next Sunday",
                    ],
                },
            },
            "cause_and_effect": "Rafael and Naomi laid their outside offers on the table in Beat 160 -> Because of that, Martha erupts over the 90.3% Cross-Default risk while Julian and Simone enforce zero cages, unlocking Naomi's Aug 25 Chicago bridge and Claire's crisp refusal -> Irreversible consequence: Rafael requests Finch's full long-form Duke of York's contract for a 72-hour union review in daylight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Applauds Julian's noble speech about freedom and smiles warmly.",
                    "original_chosen_reaction": "Interrupts sharply as a real producer staring down a 0.3% Cross-Default cliff, calling his 72-hour freedom rule suicidal.",
                    "new_light_reframe": "Grounds the scene in authentic Broadway survival pressure so Julian's no-cage vow actually costs social friction.",
                    "voice_fingerprint_check": "Blunt, cash-first New York producer snap ('Forgive me for sounding like a producer instead of a poet').",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Gives a sentimental speech about loyalty to the St. Mark family.",
                    "original_chosen_reaction": "Cuts through the heat in two crisp stage-manager sentences, copying both Equity unions and leaving autumn strictly open.",
                    "new_light_reframe": "Reinforces Claire's dry professional autonomy without turning her into a mascot.",
                    "voice_fingerprint_check": "Clipped, practical PSM precision ('ring my union office on August thirtieth if you want to talk autumn').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet pride mixed with real stomach tension hearing Martha name the exact 0.3% cliff beneath his no-cage stance.",
                    "whole_life_pressure": "Jet lag from last night's Heathrow landing; £35,000 locked until Sept 15 while Broadway sits 0.3% above Clause Four.",
                    "sensory_perceptions": {
                        "sight": "Martha's red-underlined 90.3% sheet beside Naomi's crisp Chicago envelope.",
                        "hearing": "The low hum of West 44th Street traffic under Martha's sharp New York cadence.",
                        "touch_and_kinesthetics": "Warm walnut grain beneath both open palms.",
                        "smell": "Stale afternoon espresso and old plaster.",
                        "taste": "Dry coffee bitterness.",
                    },
                    "triggered_memories": ["Beat 6 standing by the wedged green-room door hearing Rafael admit he had $400 left in his checking account."],
                    "emotions": {
                        "surface_emotion": "level_unblinking_resolve",
                        "hidden_underlying_emotion": "real_awareness_that_rafael_could_lawfully_walk_away_this_week",
                    },
                    "needs": ["Keep the ensemble honest without cages and crack the £113,500 Scottish build problem"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Surprised genuine respect that Julian remembered his Beat 6 $400 checking account truth without weaponizing it.",
                    "whole_life_pressure": "His mother's dental invoice is due June 1; his Washington Heights lease renews in August.",
                    "sensory_perceptions": {
                        "sight": "Claire's calm nod and Martha's stiff posture across the walnut.",
                        "hearing": "Julian naming four hundred dollars without a shred of condescension.",
                        "touch_and_kinesthetics": "Phone resting heavy inside his jeans pocket.",
                        "smell": "Coffee and wool coats.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 42 signing the Equal-Billing Covenant beside Simone and Daniel before Peter Halvorsen sat in Row Six."],
                    "emotions": {
                        "surface_emotion": "sober_measured_candor",
                        "hidden_underlying_emotion": "determined_to_read_every_single_clause_of_finchs_contract_like_a_grown_man",
                    },
                    "needs": ["See the actual long-form Duke of York's contract with Equity counsel before making a life-altering decision"],
                    "intentions": "Email his agent tonight demanding Alistair Finch's full long-form contract rather than the glossy one-page summary.",
                    "internal_monologue": "He actually remembered the four hundred bucks and still told me to read the whole contract with Greg. Martha thinks I am a flight risk, and maybe she is half right until I see Finch's real ink. Tomorrow I read every page.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Old commercial survival reflex flaring hard at 90.3% after surviving six months of razor-thin margins.",
                    "whole_life_pressure": "Ronald Weiss's lawyer expects Monday morning Week 25 advance updates at 9:00 AM sharp.",
                    "sensory_perceptions": {
                        "sight": "Greg Okafor's yellow compliance clipboard beside Weiss's Cross-Default memo.",
                        "hearing": "Claire and Simone refusing to panic.",
                        "touch_and_kinesthetics": "Tight grip on her silver pen.",
                        "smell": "Paper toner and espresso.",
                        "taste": "Sharp black tea.",
                    },
                    "triggered_memories": ["Beat 63 when Simone and Julian blocked her six-month non-compete rider—and somehow survived winter anyway."],
                    "emotions": {
                        "surface_emotion": "sharp_cornered_impatience",
                        "hidden_underlying_emotion": "grudging_awareness_that_cages_never_worked_on_this_cast",
                    },
                    "needs": ["Keep St. Mark above 90.0% next week so Ronald Weiss cannot claw back £45,000"],
                    "intentions": "Watch Week 25 advance sales like a hawk starting Monday 9 AM.",
                    "internal_monologue": "Fine, let them all be saints in daylight. Just wait until Ronald Weiss sees Monday morning's advance numbers if Halvorsen's press blast eats into Forty-Fourth Street.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Pragmatic playwright fury channeled straight into engineering away Finch's £28,000 freight trap.",
                    "whole_life_pressure": "10:10 PM in London; his Brooklyn mortgage bridge is already paid for 90 days, making September 15 survivable ONLY if Edinburgh happens.",
                    "sensory_perceptions": {
                        "sight": "His modular timber CAD drawings spread across Royal Court's oak table.",
                        "hearing": "Tessa pulling a list of independent Scottish scenic workshops from Moira's email.",
                        "touch_and_kinesthetics": "Worn red pencil tapped against timber dimensions.",
                        "smell": "Cold London tea.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Beat 114 watching Tessa cut £13,000 of mahogany scenery down to raw boards and make the play sharper."],
                    "emotions": {
                        "surface_emotion": "clipped_engineering_focus",
                        "hidden_underlying_emotion": "grim_satisfaction_building_around_finch_instead_of_begging_him",
                    },
                    "needs": ["Find an independent Scottish union scenic workshop capable of milling the modular deck locally"],
                    "intentions": "Call Moira MacLeod's top Edinburgh/Glasgow scenic cooperative first thing Monday morning.",
                    "internal_monologue": "Alistair Finch thinks locking Lothian Stage Freight adds twenty-eight thousand pounds to our bill. Fine; let us see what happens when we mill the whole deck out of Scottish spruce twenty minutes from the Lyceum.",
                    "offscreen_activity": "Reviews Moira MacLeod's short list of independent union Scottish scenic workshops with Tessa Byrne in Sloane Square, circling Clydebank Scenic & Rigging Co-Op.",
                },
            ],
        },
        "screenplay_beat": {"script": script161},
        "player_handoff": {
            "active_dilemma": "Claire declined Halvorsen cleanly and Naomi sees an August 25 Chicago bridge, yet Martha's warning over Broadway's 90.3% floor hangs heavy as Rafael requests Alistair Finch's full long-form West End contract.",
            "prompt": "Step into Monday's Week 5 rehearsal chaired by Deputy Simone Baptiste on Beat 1's white spike tape.",
        },
    }

    # =========================================================================
    # BEAT 162: Mon May 17, 2027 - 18:00:00Z (+20h 50m from Beat 161; 2:00 PM EDT)
    # St. Mark Rehearsal Stage (Beat 1's worn white spike tape).
    # Week 5 Deputy Simone Baptiste chairs her first floor session mapping the
    # Aug 25-29 Edinburgh-to-Chicago bridge with Naomi Delgado. Genuine adult
    # friction erupts when Rafael arrives carrying Halvorsen's long-form PDF and
    # bristles sharply at Simone; Julian keeps Beat 124's corner-signed notebook
    # shut in Row Four under the 72-hour floor-suspension rail!
    # =========================================================================
    p162 = (
        "Twenty-one hours later on Monday afternoon, May 17, at 2:00 PM EDT under St. Mark's bright work-lights "
        "on Beat One's scuffed white spike tape, I sit completely silent in Row Four with Hannah's corner-signed "
        "stitched notebook closed flat across my knee as Week Five Deputy Simone Baptiste chairs our joint "
        "transatlantic schedule drill with Naomi Delgado, Claire, and Rafael while Hannah Doyle, Callum Reid, "
        "and Daniel listen on the stage monitor from Sloane Square. As Simone and Naomi nail down a clean "
        "August twenty-fifth Edinburgh handoff freeing Naomi for Chicago September first, sharp friction flares "
        "when Rafael walks onto the tape carrying Halvorsen's newly arrived forty-page Duke of York's contract "
        "and snaps bitterly at Simone for scheduling August around him like his vote is already bought. Keeping "
        "my boots planted in Row Four under our seventy-two-hour suspension rail, I refuse to mediate or scold "
        "him and throw the raw truth straight back onto the open floor: "
        '"My notebook stays shut and my boots stay off Beat One\'s white spike tape, Rafael, because last Monday '
        "stepping two paces onto Callum's floor cost me seventy-two hours behind glass and taught me a lesson "
        "worth keeping. You are right to call Simone out if our August calendar sounded like we already spent "
        "your signature. We did not. Deputy Baptiste is solving Naomi's September first Chicago bridge today, "
        "nothing else. Put your forty-page London contract on Greg Okafor's table tomorrow, bring Peter "
        "Halvorsen onto the Wednesday noon speaker if you want every clause tested in daylight, and nobody in "
        'Row Four speaks until you tell us what you read."'
    )
    script162 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - AFTERNOON",
        "",
        "2:00 PM EDT. Bright overhead work-lights wash Beat One's worn white spike tape. Simone and Naomi mark an August wall chart beside Claire as Hannah, Callum, and Daniel watch on the rolling London monitor. Rafael enters holding a thick folded contract.",
        "",
        "SIMONE",
        "Logged clean, Claire: Naomi plays every Lyceum preview and prime week through August twenty-fourth, catches the morning Heathrow-O'Hare flight August twenty-fifth, and Hannah, Callum, and I fold the closing four nights into two extra Winter Quarters matinees. Zero lost seats, and Naomi directs Chicago September first.",
        "",
        "NAOMI",
        "That actually works, Simone. Four full Scottish weeks and zero broken promises to my Chicago company. Put my signature on that bridge today, Claire.",
        "",
        "Rafael drops his forty-page West End contract loudly onto Claire's folding music stand, bristling with defensive heat.",
        "",
        "RAFAEL",
        f"""Neat calendar, Deputy Baptiste! Nice to see you and Naomi already carved up August twenty-fifth through twenty-ninth while I am standing here holding forty pages of triple-scale West End ink! Do I even get to breathe for forty-eight hours before you pencil my name into the closing curtain? {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "stark_conflicted_candor -> bristling_defensive_friction"}, "Rafael flared sharply feeling his August decision was being assumed before his 72-hour review closed")}""",
        "",
        "Simone pauses cleanly beside the scuffed white tape, letting her quick defensive sting drop without shrinking an inch.",
        "",
        "SIMONE",
        f"""Fair shot, Rafael. I got ahead of myself mapping closing week before you finished reading your London pages, and I apologize cleanly. My gavel covers Naomi's Chicago date, not your signature. {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "clear_commanding_deputy_poise -> grounded_unflinching_accountability"}, "Simone owned her overstep immediately without weaponizing deputy rank")}""",
        "",
        "HANNAH (ON SCREEN)",
        "Careful, Julian, I can see your hand twitching toward my corner-signed notebook from London. Stay in Row Four.",
        "",
        "Julian keeps both hands resting flat atop the closed stitched notebook in Row Four.",
        "",
        "JULIAN",
        "My notebook stays shut and my boots stay off Beat One's white spike tape, Rafael, because last Monday stepping two paces onto Callum's floor cost me seventy-two hours behind glass and taught me a lesson worth keeping. You are right to call Simone out if our August calendar sounded like we already spent your signature. We did not. Deputy Baptiste is solving Naomi's September first Chicago bridge today, nothing else. Put your forty-page London contract on Greg Okafor's table tomorrow, bring Peter Halvorsen onto the Wednesday noon speaker if you want every clause tested in daylight, and nobody in Row Four speaks until you tell us what you read.",
        "",
        "Rafael exhales once, tapping the thick forty-page packet against his thigh as his anger cools into sharp, sober curiosity.",
        "",
        "RAFAEL",
        "Good. Because Peter Halvorsen emailed me ten minutes ago saying he is happy to join our Wednesday noon Equity call on video if I have questions about Duke of York's. And Claire, log Naomi's August twenty-fifth bridge cleanly; at least one of us should take a win today.",
        "",
        "CLAIRE",
        "Logged in open Equity minutes at two-fifteen PM: Naomi Delgado's August twenty-fifth Chicago bridge ratified; zero director floor intervention; Rafael's Wednesday noon open contract review scheduled.",
    ])

    beat162 = {
        "turn_metadata": {
            "beat_id": 162,
            "scene_title": "Deputy Baptiste on White Spike Tape",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2027-05-17T18:00:00Z",
            "in_world_day_label": "Monday, May 17, 2027 | 2:00 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 50 minutes",
            "calendar_check": "Advances monotonically +20h 50m from Beat 161 (Sun May 16 21:10:00Z -> Mon May 17 18:00:00Z; Monday 2:00 PM EDT / 7:00 PM BST).",
            "why_cut_here": "Locks Naomi's Aug 25 Chicago bridge while staging real adult friction on Beat 1's white spike tape: Rafael snaps at Simone, Hannah checks Julian via Beat 124's corner-signed notebook, and Rafael sets up Wednesday's daylight face-off with Peter Halvorsen.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone wants to lock August scheduling cleanly; Rafael demands real space to weigh 40 pages of triple-scale ink without being presumed.",
                    "what_if_they_fail": "If Julian steps onto the tape to smooth over friction, he triggers another 72-hour floor suspension and confirms Rafael's fear of director control.",
                    "why_now": "Monday 2:00 PM, Week 5 Deputy Simone's opening session, 40-page London contract just arrived.",
                },
                "value_charge_flip": "rehearsal_trust: polite_tension -> bruised_then_honest_parity",
                "active_opposition_and_clock": "48 hours left on Rafael's 72-hour window; 29 days to June 15 £113,500 wall.",
                "someone_behaves_badly": "Rafael slams his 40-page contract onto Claire's stand and snaps sarcastically at Simone for carving up August around his un-signed seat.",
            },
            "core_problem": "IS: Even well-intentioned planning feels like pressure to a peer holding triple-scale paper. SHOULD: Prove shared governance respects messy friction without a director stepping onstage.",
            "pressure_and_dilemma": "Stay quiet in Row Four while two leads clash on live London video, or step onto the boards to fix it and break the Five-Lead Compact again.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian backs Simone's deputy autonomy onstage without patronizing or rescuing her.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Zero marquee coercion while Week 25 Broadway advance sits vulnerable.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Aug 25 Chicago handoff locks Naomi into four full Edinburgh weeks without losing her Sept 1 residency.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Julian actively honors his Beat 153 lesson by keeping boots off Beat 1's white spike tape and Hannah's Beat 124 notebook closed.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Holds steady while Daniel hunts Scottish timber mills in parallel.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "72-hour daylight disclosure expands to an open Wednesday Equity video review with Peter Halvorsen himself.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Naomi's Aug 25-29 Edinburgh-to-Chicago handoff is logged cleanly in Equity minutes",
                        "Rafael received a 40-page Duke of York's long-form contract and Peter Halvorsen agreed to join Wednesday noon on video",
                    ],
                    "falsely_believes": [
                        "Peter Halvorsen is joining Wednesday's call strictly to twist the knife in front of Julian",
                    ],
                    "hides": [
                        "Brief sting from Rafael's snap, quickly replaced by respect for his honesty",
                    ],
                    "must_not_know": [
                        "That Alistair Finch inserted Schedule Six into the 40-page contract without highlighting it to Halvorsen's New York agent",
                    ],
                    "nested_tom": [
                        "Simone believes Julian holding his seat in Row Four proved Monday's Beat 153 exile actually changed him",
                    ],
                },
                "npc_hannah": {
                    "knows": [
                        "Naomi's Aug 25 bridge works cleanly with two extra Winter Quarters matinees in Edinburgh closing week",
                        "Julian kept his stitched notebook shut without crossing onto the boards",
                    ],
                    "falsely_believes": [
                        "Rafael is mostly venting nerves and already leans toward staying",
                    ],
                    "hides": [
                        "Dry amusement catching Julian's hand before it could touch her corner-signed notebook",
                    ],
                    "must_not_know": [
                        "That St. Mark's midweek advance is already softening toward 89% under Halvorsen's publicity blitz",
                    ],
                    "nested_tom": [
                        "Hannah believes Peter Halvorsen agreeing to appear live on Wednesday's Equity call means Halvorsen genuinely believes his offer is clean",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 161's no-cage vow, Simone chairs Week 5 on Beat 1's white spike tape and solves Naomi's Aug 25 Chicago bridge -> Because of that, Rafael flares over feeling penciled in while holding 40 pages of Finch's ink, and Julian honors Beat 153 by staying silent in Row Four -> Irreversible consequence: Naomi's August bridge locks into union minutes and Peter Halvorsen enters Wednesday noon's open Equity call.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Apologizes meekly for even receiving Halvorsen's contract.",
                    "original_chosen_reaction": "Slams the 40-page packet onto Claire's stand and calls Simone out sharply for scheduling closing week before he has decided.",
                    "new_light_reframe": "Shows the genuine human friction of freedom: real autonomy means uncomfortable rooms, not obedient smiles.",
                    "voice_fingerprint_check": "Direct, unpolished Broadway-actor bluntness ('Do I even get to breathe for forty-eight hours before you pencil my name into the closing curtain?').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Snaps back defensively about everything she sacrificed for Rafael in November.",
                    "original_chosen_reaction": "Owns her scheduling overstep cleanly in two sentences without shrinking or surrendering her deputy gavel.",
                    "new_light_reframe": "Demonstrates mature peer authority that earns Rafael's instant cooling down.",
                    "voice_fingerprint_check": "Clean, crisp Simone poise ('Fair shot, Rafael... My gavel covers Naomi's Chicago date, not your signature').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Old Beat 153 rescue reflex twitching in his fingers before Hannah's dry London reminder anchors him cleanly in Row Four.",
                    "whole_life_pressure": "St. Mark Week 25 advance updates land from Martha at 5 PM; Daniel is awaiting his call on Scottish timber quotes.",
                    "sensory_perceptions": {
                        "sight": "Beat One's scuffed white spike tape under bright work-lamps and Rafael's thick 40-page packet on Claire's stand.",
                        "hearing": "The crisp slap of paper on steel and Hannah's wry Scottish-cadenced tease from the monitor.",
                        "touch_and_kinesthetics": "Worn fabric cover of Beat 124's corner-signed notebook flat under his palms.",
                        "smell": "Stage dust and dry marker ink.",
                        "taste": "Plain black coffee.",
                    },
                    "triggered_memories": ["Beat 153 lifting his red floor lanyard over his head in front of Dr. Fiona Campbell after stepping two paces onto Callum's boards."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_restraint",
                        "hidden_underlying_emotion": "quiet_admiration_watching_simone_handle_rafaels_heat_cleanly",
                    },
                    "needs": ["Keep his Row Four discipline airtight and face Peter Halvorsen cleanly on Wednesday's open call"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Brief adrenaline spike at Rafael's sharp tone, instantly steadied by remembering Beat 62's mutual candor.",
                    "whole_life_pressure": "Eight-show Broadway week begins tomorrow night; her vocal coach moved Thursday's warm-up earlier.",
                    "sensory_perceptions": {
                        "sight": "Naomi's bright smile over the August 25 bridge beside Rafael's stiff shoulders.",
                        "hearing": "Claire's pen scratching cleanly across open Equity minutes.",
                        "touch_and_kinesthetics": "Cool wooden marker cap between her fingers.",
                        "smell": "Dry-erase ink and theater canvas.",
                        "taste": "Mint lozenge.",
                    },
                    "triggered_memories": ["Beat 41 standing with Rafael in the wet stage-door alley clearing the air without a director refereeing."],
                    "emotions": {
                        "surface_emotion": "calm_accountable_command",
                        "hidden_underlying_emotion": "sharp_curiosity_about_what_peter_halvorsen_will_actually_say_on_wednesday",
                    },
                    "needs": ["Keep Naomi's Chicago bridge locked and give Rafael genuine space through Wednesday"],
                    "intentions": "Finish blocking transitions cleanly and meet Julian off-clock after Wednesday's reckoning.",
                    "internal_monologue": "Rafael was right: I mapped August twenty-ninth before he even finished reading page ten. Owning that clean took five seconds, and Julian actually stayed bolted to Row Four. Bring on Peter Halvorsen Wednesday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine intellectual enjoyment accepting Rafael's invitation to an open Equity contract call rather than hiding in a Mayfair hotel.",
                    "whole_life_pressure": "First King's Theatre lighting plot meeting with Alistair Finch's production manager starts in an hour.",
                    "sensory_perceptions": {
                        "sight": "King's Theatre 1,300-seat ground plan pinned to a sunlit Covent Garden studio wall.",
                        "hearing": "Rain tapping London studio skylights.",
                        "touch_and_kinesthetics": "Smooth Beat 45 silver pen resting between thumb and forefinger.",
                        "smell": "Fresh architectural blueprints and Earl Grey.",
                        "taste": "Bergamot tea.",
                    },
                    "triggered_memories": ["Beat 46 nodding respectfully to Julian on St. Mark's stage after his cast breathed clean through the double pen-click."],
                    "emotions": {
                        "surface_emotion": "urbane_sporting_clarity",
                        "hidden_underlying_emotion": "unaware_that_alistair_finchs_solicitor_slipped_schedule_six_billing_discretion_into_rafaels_long_form_draft",
                    },
                    "needs": ["Answer Rafael's artistic questions straight on Wednesday and see whether Julian's Co-Op survives real commercial gravity"],
                    "intentions": "Speak cleanly on Wednesday's Equity link without taking cheap shots at Julian.",
                    "internal_monologue": "Rafael wants an open Equity call with Julian sitting right beside him? Splendid. I have zero need to whisper in corners; triple scale and thirteen hundred seats speak loud enough in daylight.",
                    "offscreen_activity": "Confirms his Wednesday 5:30 PM BST / 12:30 PM EDT open video link with Rafael and Greg Okafor while finalizing King's Theatre rehearsal dates.",
                },
            ],
        },
        "screenplay_beat": {"script": script162},
        "player_handoff": {
            "active_dilemma": "Naomi's August 25 Chicago bridge is locked in union ink, while Rafael carries Alistair Finch's 40-page long-form Duke of York's contract straight into Wednesday noon's open Equity call with Peter Halvorsen.",
            "prompt": "Enter St. Mark's green room Wednesday at 12:30 PM as Greg Okafor, Rafael, Daniel, and Peter Halvorsen put every clause of the 40-page contract under daylight.",
        },
    }

    # =========================================================================
    # BEAT 163: Wed May 19, 2027 - 16:30:00Z (+46h 30m from Beat 162; 12:30 PM EDT)
    # St. Mark Green Room, NYC (12:30 PM EDT / 5:30 PM BST London).
    # DAYLIGHT CONTRACT SHOWDOWN WITH PETER HALVORSEN!
    #   - Rafael and Greg Okafor dissect Alistair Finch's 40-page Duke of York's
    #     long-form agreement live on video with Peter Halvorsen.
    #   - CALLBACK TO BEAT 39 & BEAT 42: Buried inside Schedule Six is Alistair
    #     Finch's unilateral right to reorder above-the-title billing in October
    #     for a bankable screen name + 9-month West End exclusivity blackout!
    #   - Zero cartoonishness: Halvorsen is genuinely stung/dryly candid that he
    #     cannot override Finch's commercial financing clause — and turns the
    #     mirror straight back on Julian: what does your Co-Op actually pay?
    #   - Martha & Tessa establish an equal-share Co-Op Edinburgh Touring Profit
    #     Pool across ALL five leads & stage management (zero private bribe!).
    #   - Rafael promises his signed answer before midnight tonight.
    # =========================================================================
    p163 = (
        "Forty-six and a half hours later on Wednesday at 12:30 PM EDT inside St. Mark's sunlit green room, "
        "sitting quietly beside Rafael, Greg Okafor, Simone, Naomi Delgado, and Martha Rosen while Tessa Byrne "
        "and Daniel join from London and Peter Halvorsen appears crisp and unruffled on the third screen from "
        "Covent Garden, I watch Rafael turn straight to page thirty-four of Alistair Finch's long-form Duke of "
        "York's contract and read Schedule Six aloud: unilateral West End producer discretion to reorder above-"
        "the-title billing in October for a bankable screen lead plus a nine-month commercial exclusivity blackout. "
        "When Halvorsen admits with dry, unsentimental candor that he cannot strike Alistair Finch's financing "
        "clause yet asks evenly whether my open-ledger republic actually pays Rafael's family bills against "
        "triple scale, I refuse to smear Halvorsen or offer Rafael a secret side-deal, answering straight across "
        "the screen: "
        '"Credit to you for telling Rafael the unvarnished truth on union record, Peter: Alistair Finch wrote '
        "Arthur Lindholm's exact November billing trap into Schedule Six, and as a hired director you cannot "
        "strike your producer's ink. Still, your question back to me is dead fair: dignity does not pay dental "
        "invoices in Washington Heights. We will not offer Rafael one penny of secret side-money because that "
        "destroys Beat Forty-Two's parity. Instead, Martha and Tessa just drafted an open-book Edinburgh "
        "Touring Profit-Share Pool splitting forty percent of net festival receipts equally across all five "
        "leads and stage management once escrow clears. Triple scale with Finch owning your marquee, or real "
        'profit ownership beside four equals: take until midnight, Rafael, zero pressure."'
    )
    script163 = "\n".join([
        "INT. ST. MARK REPERTORY - GREEN ROOM - DAY",
        "",
        "12:30 PM EDT. Bright noon sun hits the scuffed green-room table. Rafael lays page thirty-four of Alistair Finch's 40-page contract beside Greg Okafor's yellow highlighter as Peter Halvorsen watches calmly on screen from London beside Tessa and Daniel.",
        "",
        "RAFAEL",
        f"""Zero games, Peter: your directing offer is real, and triple Broadway scale clears every bill my mother owes in one autumn. Now read Schedule Six on page thirty-four that Greg Okafor flagged at ten AM: Alistair Finch reserves unilateral commercial discretion to reorder above-the-title billing at Duke of York's in October if a film lead joins, plus a nine-month repertory exclusivity blackout. Can you strike Schedule Six today? {sc("M", "person_or_agent", "npc_rafael", 50, {"cognitive_beliefs": "False belief shattered: Alistair Finch buried a Beat 39-style unilateral billing-reorder clause and 9-month exclusivity blackout inside Schedule Six of the Duke of York's contract", "knowledge_gained": "Exposed Schedule Six live in daylight directly to Peter Halvorsen and Equity counsel"}, "Rafael caught Alistair Finch's hidden billing-reorder cage inside the long-form contract")}""",
        "",
        "Peter Halvorsen pauses one crisp beat on screen, genuine dry annoyance flickering past his urbane composure before blunt candor settles in.",
        "",
        "HALVORSEN (ON SCREEN)",
        f"""No, Rafael, I will not lie to an Equity officer. Alistair Finch underwrites thirteen hundred seats and West End capitalization; Schedule Six is his syndicate boilerplate, and I cannot strike it. Still, ask Julian one adult question before you play martyr: triple scale in sterling clears your family's mortgage by Christmas even if your name drops one line in October. What exactly is Julian's open-ledger republic paying you besides applause? {sc("M", "person_or_agent", "npc_halvorsen", 50, {"emotional": "razor_analytical_reentry -> candid_unsentimental_realism", "knowledge_gained": "Discovered Alistair Finch inserted Schedule Six billing discretion into Rafael's long-form draft and refused to lie about it on union record"}, "Halvorsen answered honestly without hiding Finch's commercial reality while pressing Julian on real actor economics")}""",
        "",
        "JULIAN",
        "Credit to you for telling Rafael the unvarnished truth on union record, Peter: Alistair Finch wrote Arthur Lindholm's exact November billing trap into Schedule Six, and as a hired director you cannot strike your producer's ink. Still, your question back to me is dead fair: dignity does not pay dental invoices in Washington Heights. We will not offer Rafael one penny of secret side-money because that destroys Beat Forty-Two's parity. Instead, Martha and Tessa just drafted an open-book Edinburgh Touring Profit-Share Pool splitting forty percent of net festival receipts equally across all five leads and stage management once escrow clears. Triple scale with Finch owning your marquee, or real profit ownership beside four equals: take until midnight, Rafael, zero pressure.",
        "",
        "TESSA (ON SCREEN)",
        "Audited and posted on both union portals at five-thirty-five London time, Rafael: equal profit points across Simone, Naomi, Hannah, Callum, Claire, and yourself, zero private side-letters.",
        "",
        "GREG",
        "Schedule Six logged verbatim on Equity US record, along with Mr. Halvorsen's candid confirmation. Rafael's seventy-two-hour disclosure window closes cleanly at midnight tonight.",
        "",
        "Rafael folds page thirty-four neatly along the crease, meeting Halvorsen's steady gaze first and Julian's second.",
        "",
        "RAFAEL",
        "Thank you for not lying to me, Peter. And thank you for putting equal profit points in black ink instead of lecturing me on art, Martha and Julian. You all get my signed answer before midnight.",
        "",
        "HALVORSEN (ON SCREEN)",
        "Fair fight, Julian. Enjoy your Wednesday evening curtain; I expect we will meet on Lothian Road soon enough.",
    ])

    beat163 = {
        "turn_metadata": {
            "beat_id": 163,
            "scene_title": "Schedule Six in Plain Ink",
            "location_id": "st_mark_green_room",
            "in_world_timestamp": "2027-05-19T16:30:00Z",
            "in_world_day_label": "Wednesday, May 19, 2027 | 12:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "46 hours 30 minutes",
            "calendar_check": "Advances monotonically +46h 30m from Beat 162 (Mon May 17 18:00:00Z -> Wed May 19 16:30:00Z; Wednesday 12:30 PM EDT / 5:30 PM BST).",
            "why_cut_here": "Delivers a sharp, wholly non-cartoonish contract showdown: Rafael exposes Finch's Beat 39-style Schedule Six billing cage, Halvorsen refuses to lie while challenging Julian on actor pay, and the Co-Op answers with an equal-share touring profit pool rather than a private bribe.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rafael wants straight truth from both Peter Halvorsen and Julian before deciding his autumn; Halvorsen wants Rafael on clear commercial realism.",
                    "what_if_they_fail": "If Julian offers Rafael a secret side-bonus he shatters Beat 42 parity; if he offers only lofty rhetoric, triple scale wins.",
                    "why_now": "12:30 PM Wednesday May 19, 11.5 hours before Rafael's 72-hour disclosure window closes.",
                },
                "value_charge_flip": "commercial_allure: clean_triple_scale -> exposed_velvet_cage_vs_real_profit_parity",
                "active_opposition_and_clock": "11.5 hours to Rafael's midnight decision; 27 days to June 15 £113,500 wall.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Triple scale comes wrapped in Alistair Finch's Schedule Six billing cage, yet independent theater often asks artists to subsidize virtue with poverty. SHOULD: Build real shared economic upside without breaking Beat 42's equal parity.",
            "pressure_and_dilemma": "Rafael still holds two genuine adult horns until midnight: guaranteed triple scale under Finch's marquee control, or uncertain Co-Op profit points alongside four equals.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone witnesses Julian refuse private side-bribes and speak straight peer-to-peer with Halvorsen.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Open-book profit-sharing clause operationalized directly into a 40% net Edinburgh Touring Profit-Share Pool across all five leads and stage management.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Touring profit pool gives the five leads real ownership in Edinburgh if they clear June 15.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Equal profit points preserve five-lead sovereignty with zero star-favoritism.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Stands intact; touring profit pool pays strictly from post-escrow festival receipts without touching charity reserves.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "72-hour open disclosure pact reaches its climax as Rafael confronts Halvorsen live in Equity daylight with midnight deadline set.",
                },
            ],
            "who_knows_what": {
                "npc_rafael": {
                    "knows": [
                        "Alistair Finch's Schedule Six allows unilateral October billing demotion and imposes a 9-month exclusivity blackout",
                        "Peter Halvorsen honestly cannot remove Schedule Six",
                        "Martha and Tessa posted a 40% net Edinburgh Touring Profit-Share Pool equally across all five leads and stage management",
                    ],
                    "falsely_believes": [
                        "Walking away from triple scale will still leave St. Mark comfortably above 90% this week",
                    ],
                    "hides": [
                        "Clear, steady conviction finally crystallizing inside him as he prepares to play Wednesday night's show before emailing at midnight",
                    ],
                    "must_not_know": [
                        "That Week 25 Broadway advance is already dipping to 89.4% behind the curtain",
                    ],
                    "nested_tom": [
                        "Rafael believes Halvorsen actually respected him more for catching Schedule Six than for flattering his directing credits",
                    ],
                },
                "npc_halvorsen": {
                    "knows": [
                        "Alistair Finch inserted Schedule Six billing discretion into Rafael's long-form Duke of York's draft",
                        "Julian did not offer a private side-bribe and answered with a structural 40% equal touring profit pool",
                    ],
                    "falsely_believes": [
                        "Rafael might still take triple scale before midnight once he calculates his family's bills",
                    ],
                    "hides": [
                        "Quiet irritation with Alistair Finch for burying Schedule Six without telling his own director",
                    ],
                    "must_not_know": [
                        "That Daniel and Tessa are already pricing an independent Glasgow/Leith timber cooperative to bypass Lothian Stage Freight",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Julian finally grew out of Svengali vanity into a genuinely dangerous institutional rival",
                    ],
                },
            },
            "cause_and_effect": "Rafael brings Alistair Finch's 40-page long-form contract into Wednesday's open Equity call -> Because of that, Schedule Six's Beat 39-style billing trap is exposed in daylight and Halvorsen presses Julian on real actor compensation -> Irreversible consequence: the Co-Op establishes a 40% equal touring profit pool with zero side-bribes as Rafael takes until midnight to decide.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Sneers villainously or lies about Schedule Six being harmless.",
                    "original_chosen_reaction": "Refuses to lie on Equity record, admits Finch owns commercial billing, and delivers a genuinely devastating adult counter-argument about paying a mother's bills by Christmas.",
                    "new_light_reframe": "Elevates Halvorsen into a prestige-TV philosophical foil rather than a melodramatic cartoon.",
                    "voice_fingerprint_check": "Crisp, unsentimental Chicago-to-London candor ('triple scale in sterling clears your family's mortgage by Christmas even if your name drops one line in October').",
                },
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Tears up Finch's contract dramatically on camera.",
                    "original_chosen_reaction": "Folds page thirty-four cleanly, thanks BOTH Halvorsen and Julian for straight talk, and keeps his midnight deadline intact.",
                    "new_light_reframe": "Preserves real suspense through Beat 164's night while honoring Rafael's dignity.",
                    "voice_fingerprint_check": "Steady, grounded Rafael voice ('Thank you for not lying to me, Peter... You all get my signed answer before midnight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp, lucid calm realizing Halvorsen's counter-question actually forced the Co-Op to build something fairer than virtuous austerity.",
                    "whole_life_pressure": "Three hours until Wednesday evening call; £113,500 still looms across the Atlantic.",
                    "sensory_perceptions": {
                        "sight": "Greg Okafor's yellow highlighter strip across Schedule Six on page thirty-four.",
                        "hearing": "Peter Halvorsen's cool, unhurried cadence over the green-room speaker.",
                        "touch_and_kinesthetics": "Dry paper edge resting beside his elbow.",
                        "smell": "Fresh printer toner and burnt coffee.",
                        "taste": "Plain tap water.",
                    },
                    "triggered_memories": ["Beat 39 staring down Arthur Lindholm's $150K bonus rider demanding Rafael's billing demotion."],
                    "emotions": {
                        "surface_emotion": "composed_analytical_candor",
                        "hidden_underlying_emotion": "quiet_respect_for_rafaels_adult_discipline_and_real_fear_of_midnight",
                    },
                    "needs": ["Honor Rafael's midnight window with zero lobbying and carry Wednesday night's show clean"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Deep inner clarity finally snapping into focus once Schedule Six sat naked beside Beat 42's Equal-Billing Covenant.",
                    "whole_life_pressure": "Needs to call his mother in Washington Heights between matinee notes and eight o'clock half-hour.",
                    "sensory_perceptions": {
                        "sight": "Simone's steady eyes across the table and Julian keeping zero pressure in his voice.",
                        "hearing": "Tessa reading equal profit points into the union ledger.",
                        "touch_and_kinesthetics": "Sharp crease of page thirty-four folded cleanly between his palms.",
                        "smell": "Green-room tea and radiator dust.",
                        "taste": "Cool water.",
                    },
                    "triggered_memories": ["Beat 43 exposing Lindholm's $150K bribe on Nadia Osei's tape because Julian refused to sell his name."],
                    "emotions": {
                        "surface_emotion": "poised_deliberate_gravity",
                        "hidden_underlying_emotion": "quiet_certainty_that_he_will_never_hand_his_name_to_alistair_finch",
                    },
                    "needs": ["Play tonight's performance completely present and send his formal signed answer before midnight"],
                    "intentions": "Play Act Two cleanly tonight and email his daylight refusal of King's Theatre at 11:52 PM.",
                    "internal_monologue": "Triple scale is real, and Halvorsen did not insult me by lying. Still, Alistair Finch put Arthur Lindholm's exact billing leash on page thirty-four. After tonight's bows I send my answer in black ink.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Anxious focus watching box-office telemetry right outside the green-room door.",
                    "whole_life_pressure": "St. Mark's Wednesday evening and Thursday advance tally just refreshed on her office laptop.",
                    "sensory_perceptions": {
                        "sight": "Red Broadway box-office ticker reading 89.4% projected Week 25 close.",
                        "hearing": "Phones ringing lightly at the ticket window downstairs.",
                        "touch_and_kinesthetics": "Cold coffee mug forgotten beside her keyboard.",
                        "smell": "Office carpet and printer ink.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 132 snapping at Daniel and Julian when Clause Four first froze fees at 89.1%."],
                    "emotions": {
                        "surface_emotion": "taut_financial_alarm",
                        "hidden_underlying_emotion": "dread_over_telling_julian_tomorrow_morning_about_weiss_and_89_4_percent",
                    },
                    "needs": ["Hold Ronald Weiss off until Sunday's final Week 25 tally without panicking the cast before tonight's curtain"],
                    "intentions": "Let tonight's show run clean, then call Julian first thing Thursday morning.",
                    "internal_monologue": "Eighty-nine-point-four percent midweek while Halvorsen floods every arts page in London and New York. If Sunday closes under ninety, Weiss pulls forty-five grand Monday morning. I will tell Julian at eight AM sharp.",
                    "offscreen_activity": "Audits St. Mark's Wednesday box-office dip to 89.4% projected Week 25 capacity and drafts an urgent Thursday 8:00 AM briefing for Julian.",
                },
            ],
        },
        "screenplay_beat": {"script": script163},
        "player_handoff": {
            "active_dilemma": "Schedule Six exposed Alistair Finch's billing trap in daylight and the Co-Op countered with a 40% equal touring profit pool; Rafael holds his final decision until midnight while Broadway quietly softens behind the scenes.",
            "prompt": "Step off Forty-Fourth Street into Simone's Grove Street walk-up tonight at 10:30 PM under the Offstage Parity Rule.",
        },
    }

    # =========================================================================
    # BEAT 164: Thu May 20, 2027 - 02:30:00Z (+10h 00m from Beat 163; Wed 10:30 PM EDT)
    # Simone's Grove Street Walk-Up, NYC.
    # CONSENSUAL ADULT INTIMACY SEQUENCE #1 (50% Soft-Erotic / 50% Fade-to-Black)
    #   - Honors trg_offstage_parity_vow: Beat 64 spare brass key on the sill,
    #     phones silenced before Rafael's midnight email lands.
    #   - Julian speaks unarmored truth about fearing the Co-Op isn't enough when
    #     real commercial money tests people he loves; Simone meets him with warm
    #     unguarded closeness -> lush non-graphic sensual prose -> FADE TO BLACK.
    # =========================================================================
    p164 = (
        "Ten hours later on Wednesday night, May 19, at 10:30 PM EDT inside Simone's quiet fourth-floor Grove "
        "Street walk-up after returning from St. Mark's evening curtain with ninety minutes still left on "
        "Rafael's midnight clock, I drop my coat across the hallway chair, silence my phone face-down beside "
        "her Beat Sixty-Four spare brass key on the wooden sill, and step into the warm amber lamplight where "
        "Simone stands by the window in a soft dark silk camisole with her hair loose across her shoulders. "
        "Honoring our Offstage Parity Rule cleanly without pretending Peter Halvorsen's noon question did not "
        "cut deep, I meet her steady dark eyes unadorned before closing the distance between us: "
        '"Phone silenced beside your brass key, ninety minutes until Rafael sends whatever email he chooses, '
        "and zero director armor left in my pockets tonight. Take one plain truth under our rule before I touch "
        "you, Simone: when Halvorsen asked me at noon what our open ledger actually pays against triple scale, "
        "part of me hated how fair his question sounded. Loving this ensemble means letting people walk out "
        "that door if they need to, and pretending that does not scare me would be a lie. Now leave Forty-"
        'Fourth Street on the landing and come close to me."'
    )
    script164 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "10:30 PM EDT. Warm May air moves sheer curtains beside one amber lamp and Simone's Beat 64 brass key on the sill. Julian lays his silenced phone face-down as Simone turns from the window in a soft espresso silk camisole.",
        "",
        "JULIAN",
        "Phone silenced beside your brass key, ninety minutes until Rafael sends whatever email he chooses, and zero director armor left in my pockets tonight. Take one plain truth under our rule before I touch you, Simone: when Halvorsen asked me at noon what our open ledger actually pays against triple scale, part of me hated how fair his question sounded. Loving this ensemble means letting people walk out that door if they need to, and pretending that does not scare me would be a lie. Now leave Forty-Fourth Street on the landing and come close to me.",
        "",
        "Simone crosses the warm floorboards slowly, resting both palms gently against his chest before sliding her fingers up around the nape of his neck.",
        "",
        "SIMONE",
        f"""You stopped pretending you are bulletproof inside my doorway, Julian, and that is why I never once doubted whose room I wanted to walk home to tonight. Rafael played Act Two beside me like a man whose spine just locked straight back into iron, whatever email lands at midnight. Still, midnight can wait on the windowsill. Right now nobody in London or Manhattan owns a single minute of us. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "grounded_unflinching_accountability -> deeply_unguarded_sensual_parity", "social_relational": "met_julian_unarmed_candor_under_offstage_parity_before_midnight_reckoning"}, "Simone met Julian's honest admission with total unguarded adult closeness")}""",
        "",
        "She tilts her face slowly up to his, lips parting warm beneath his unhurried kiss as his palms glide down the smooth silk along her back and waist.",
        "",
        "SIMONE",
        "Stay slow right here. Let me feel your mouth warm against my throat instead of listening to lawyers all afternoon.",
        "",
        "His lips move softly from the corner of her mouth along her heated jawline to the quiet pulse below her ear and down across her smooth collarbone. Her breath warms against his skin as her fingertips unfasten the top buttons of his dark linen shirt, gliding gently over the steady heat of his chest without rush.",
        "",
        "SIMONE",
        f"""Right there, Julian. Keep your hands warm on me and let the whole city quiet down outside that glass. Come inside with me until morning wakes up. {sc("M", "person_or_agent", "pc_julian", 50, {"emotional": "radiant_unarmored_belonging -> deeply_grounded_intimate_trust", "location": "simone_apartment"}, "Julian met Simone in unhurried consensual adult parity ahead of Thursday's reckoning")}""",
        "",
        "Warm fingers ease the dark silk strap gently off her shoulder, skin meeting heated skin in the soft amber glow as she kisses him deep once more by the doorway and draws him cleanly into the shadowed bedroom.",
        "",
        "FADE TO BLACK.",
    ])

    beat164 = {
        "turn_metadata": {
            "beat_id": 164,
            "scene_title": "Half-Past Ten on Grove Street",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2027-05-20T02:30:00Z",
            "in_world_day_label": "Wednesday, May 19, 2027 | 10:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "10 hours",
            "calendar_check": "Advances monotonically +10h from Beat 163 (Wed May 19 16:30:00Z -> Thu May 20 02:30:00Z; Wed 10:30 PM EDT).",
            "why_cut_here": "Delivers Chunk 13's first earned consensual adult intimacy sequence (50% non-graphic soft-erotic prose + 50% crisp HBO fade-to-black) honoring trg_offstage_parity_vow right before Thursday dawn's twin reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone want one wholly unarmored night of adult closeness free of director/instrument armor before midnight's verdict.",
                    "what_if_they_fail": "Carrying strategic armor across Grove Street's deadbolt breaks trg_offstage_parity_vow and turns belonging back into isolation.",
                    "why_now": "10:30 PM Wednesday May 19, 90 minutes before Rafael's midnight decision.",
                },
                "value_charge_flip": "guarded_exhaustion: tense_anticipation -> deeply_earned_unarmored_intimacy",
                "active_opposition_and_clock": "90 minutes to Rafael's midnight answer; St. Mark quietly dipping toward 89.4% off-screen ahead of Thursday 8:15 AM.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Authentic belonging cannot be commanded with contracts; it has to be chosen freely even when fear is real. SHOULD: Hold complete emotional and sensual parity under trg_offstage_parity_vow.",
            "pressure_and_dilemma": "Power the phone down and trust Rafael's free choice overnight while giving Simone complete unmasked truth.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Fully honored: Beat 64 brass key on the sill, zero rehearsal cues or director armor, unguarded candor unlocking unhurried intimacy.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Left outside the deadbolt tonight while Martha prepares Thursday's 89.4% warning off-screen.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "26 days remaining on June 15's £113,500 wall.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Simone's Week 5 Deputy authority rests cleanly off theater property.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Julian's £35K and Daniel's £40K stay locked until Sept 15.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "90 minutes remain on Rafael's 72-hour disclosure clock.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian admitted honestly that Halvorsen's noon pay question rattled him and he refuses to cage anyone",
                        "Rafael played tonight's Act Two with steady, locked-in focus",
                    ],
                    "falsely_believes": [
                        "Thursday morning will bring only Rafael's email and normal Week 25 matinee prep",
                    ],
                    "hides": [
                        "Quiet joy seeing how completely Julian shed his November Svengali shell",
                    ],
                    "must_not_know": [
                        "That Martha Rosen is already staring at an 89.4% midweek Broadway projection ahead of Ronald Weiss's Cross-Default Covenant",
                    ],
                    "nested_tom": [
                        "Simone believes Rafael has already decided in his own gut to reject Finch's Schedule Six cage",
                    ],
                },
            },
            "cause_and_effect": "After Wednesday noon's honest contract clash with Peter Halvorsen and evening bows, Julian walks through Grove Street's deadbolt without armor -> Because of that, trg_offstage_parity_vow fires into an unhurried, deeply earned consensual night -> Irreversible consequence: cuts cleanly via FADE TO BLACK straight into Thursday morning's twin reckoning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gives a dramatic speech assuring Julian that love conquers Broadway box office.",
                    "original_chosen_reaction": "Grounds her warmth in concrete craft observation (Rafael's Act Two spine) before closing every inch of physical distance unhurriedly.",
                    "new_light_reframe": "Balances non-graphic sensual tenderness with Simone's unmistakable adult lucidity.",
                    "voice_fingerprint_check": "Warm, unadorned, confident Simone cadence ('You stopped pretending you are bulletproof inside my doorway, Julian').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Full release of strategic hyper-vigilance once the phone sits dark beside Beat 64's spare brass key.",
                    "whole_life_pressure": "90 minutes until Rafael's midnight decision; 8:00 AM morning rehearsal schedule.",
                    "sensory_perceptions": {
                        "sight": "Amber lamplight across dark silk and exposed West Village brick.",
                        "hearing": "Distant evening cabs on Hudson Street and Simone's quiet breath.",
                        "touch_and_kinesthetics": "Warmth of Simone's palms along his neck and smooth silk beneath his fingers.",
                        "smell": "Warm skin, cedar soap, and May night air.",
                        "taste": "Soft warmth of her mouth.",
                    },
                    "triggered_memories": ["Beat 64 holding her ordinary Grove Street house key in his empty palm on white spike tape."],
                    "emotions": {
                        "surface_emotion": "deeply_settled_tenderness",
                        "hidden_underlying_emotion": "unarmored_belonging_earned_without_a_single_trick",
                    },
                    "needs": ["Stay wholly present with Simone through the night before morning's arithmetic arrives"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unguarded ease seeing Julian honor Offstage Parity without needing a reminder.",
                    "whole_life_pressure": "Thursday two-show call ahead; her voice feels clear and rested tonight.",
                    "sensory_perceptions": {
                        "sight": "Julian's steady eyes catching low amber light across the floorboards.",
                        "hearing": "Soft rustle of linen and quiet breath beside her ear.",
                        "touch_and_kinesthetics": "Warm lips tracing along her jaw and collarbone, steady palms at her waist.",
                        "smell": "Clean wool, cedar, and warm night air.",
                        "taste": "Warmth of his kiss.",
                    },
                    "triggered_memories": ["Beat 150 dropping his keys into the stoneware dish and telling her honestly his stomach dropped."],
                    "emotions": {
                        "surface_emotion": "warm_unhurried_desire",
                        "hidden_underlying_emotion": "deep_steady_love_for_a_man_who_finally_stopped_performing_control",
                    },
                    "needs": ["Hold tonight completely unhurried and unadorned until dawn"],
                    "intentions": "Draw Julian into the bedroom and shut out every clock until sunrise.",
                    "internal_monologue": "No brass lighter, no slick speeches, just an honest man admitting he gets scared too. Tomorrow can bring whatever Rafael writes at midnight; tonight belongs strictly to us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp, quiet peace drafting his 11:52 PM open-ledger email at his Washington Heights kitchen table.",
                    "whole_life_pressure": "Calls his mother first to make sure her June dental payment plan is covered cleanly out of Broadway scale.",
                    "sensory_perceptions": {
                        "sight": "Page thirty-four's highlighted Schedule Six sitting beside his open laptop.",
                        "hearing": "Radiator clink and late train rumble outside.",
                        "touch_and_kinesthetics": "Cool aluminum laptop edge under his wrists.",
                        "smell": "Chamomile tea and lemon.",
                        "taste": "Warm honey.",
                    },
                    "triggered_memories": ["Beat 45 breathing clean straight through Peter Halvorsen's double pen-click on Cue Forty-Two."],
                    "emotions": {
                        "surface_emotion": "clear_unsentimental_conviction",
                        "hidden_underlying_emotion": "fierce_pride_choosing_equal_ownership_over_finchs_velvet_leash",
                    },
                    "needs": ["Send his formal refusal to Halvorsen and CC both Equity unions before midnight"],
                    "intentions": "Hit send at 11:52 PM cleanly in daylight and sleep like a stone.",
                    "internal_monologue": "Triple scale is not worth handing Alistair Finch the right to scratch my name off a poster in October. Beat Forty-Two meant something. Sending at eleven-fifty-two.",
                    "offscreen_activity": "Emails Peter Halvorsen at 11:52 PM EDT copying Greg Okafor, Gareth Price, and the full Co-Op, declining King's Theatre and Duke of York's cleanly over Schedule Six.",
                },
            ],
        },
        "screenplay_beat": {"script": script164},
        "player_handoff": {
            "active_dilemma": "FADE TO BLACK on Grove Street parity while Rafael's 11:52 PM email and Martha Rosen's 89.4% Broadway alarm wait at sunrise.",
            "prompt": "FADE IN Thursday morning May 20 at 8:15 AM EDT inside Simone's kitchen as both morning messages detonate across the counter.",
        },
    }

    return [(p161, beat161), (p162, beat162), (p163, beat163), (p164, beat164)]


def build_chunk_13_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 165-168: Morning After (Rafael's Receipt & 89.4% Warning), 89.6% Cross-Default Firing + Planting trg_weiss_fourteen_day_broadway_cure, Clydebank Scottish Spruce (Ewan MacAllister), Planting trg_clydebank_scottish_timber_escrow_pact."""

    # =========================================================================
    # BEAT 165: Thu May 20, 2027 - 12:15:00Z (+9h 45m from Beat 164; 8:15 AM EDT)
    # Simone's Grove Street Walk-Up Kitchen, NYC.
    # FADE IN morning aftermath of Beat 164: Rafael's 11:52 PM open-ledger
    # refusal of King's Theatre lands clean, colliding instantly with Martha
    # Rosen's urgent speaker call warning that Halvorsen's press wave pushed
    # Week 25 advance down to 89.4% ahead of Sunday's Cross-Default line!
    # =========================================================================
    p165 = (
        "Cutting nearly ten hours past the fade-to-black into bright Thursday morning light, May 20, at 8:15 AM "
        "EDT inside Simone's sunlit Grove Street kitchen, I power my phone back on beside two stoneware mugs of "
        "hot black coffee as two conflicting morning alerts hit the oak counter at once: Rafael's 11:52 PM "
        "open-ledger email declining King's Theatre and Duke of York's cleanly over Schedule Six while locking "
        "in for St. Mark and Edinburgh, followed straight by Martha Rosen ringing sharp on speaker warning that "
        "Alistair Finch's King's Theatre press blitz and summer Forty-Fifth Street revivals dragged our Week "
        "Twenty-Five Broadway advance down to eighty-nine-point-four percent ahead of Sunday's Cross-Default "
        "floor. Setting the coffee pot cleanly on the trivet beside Simone's steady hand, I answer both the "
        "triumph and the fire without flinching: "
        '"Read Rafael\'s email aloud once more so we do not forget what just happened in daylight, Simone: he '
        "turned down triple scale without a single non-compete cage because Beat Forty-Two's equal billing "
        "outweighed Alistair Finch's Schedule Six leash. Now hear Martha's red number clean: eighty-nine-point-"
        "four percent midweek means Sunday night decides whether Ronald Weiss invokes Cross-Default on his "
        "forty-five thousand pounds AND starts Clause Four's two-week clock again. Zero flash discount codes, "
        "Martha, zero solo-star stunts: let Nadia Osei and Owen Pritchard print Rafael's open-ledger refusal "
        "and Naomi's August twenty-fifth Chicago bridge together tomorrow, and tell Daniel I fly to Scotland "
        'Monday night right after Sunday\'s Week Twenty-Five tally."'
    )
    script165 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - KITCHEN - MORNING",
        "",
        "FADE IN.",
        "",
        "8:15 AM EDT. Crisp May sun crosses two steaming coffee mugs. Simone sits on a wooden stool in an oversized cotton shirt reading Rafael's 11:52 PM email aloud as Martha Rosen cuts in urgent on speaker.",
        "",
        "SIMONE",
        f"""Listen to Rafael's eleven-fifty-two email copying Greg Okafor, Gareth Price, and Peter Halvorsen: 'Thank you for straight talk, Peter. Triple scale is real, yet I am not trading Beat Forty-Two's equal billing for Alistair Finch's Schedule Six cage or a nine-month blackout. My name stays on St. Mark and the Royal Lyceum under equal profit points.' Every single lead stood firm without one leash, Julian. {sc("M", "person_or_agent", "npc_rafael", 75, {"emotional": "bristling_defensive_friction -> grounded_unshakeable_ownership", "social_relational": "declined_halvorsen_triple_scale_in_daylight_and_locked_into_coop_profit_pool"}, "Rafael formally declined King's Theatre over Schedule Six in open Equity daylight")}""",
        "",
        "Martha's sharp Manhattan voice crackles urgent across the sunlit counter.",
        "",
        "MARTHA (V.O.)",
        f"""Thank God Rafael stayed, Simone, because now hear the ugly half before nine AM! Alistair Finch saturated London and New York arts desks with King's Theatre opening ads all week, two summer revivals opened down Forty-Fifth Street, and St. Mark's Week Twenty-Five advance just dropped to eighty-nine-point-four percent! Ronald Weiss's counsel already emailed reminding me ONE week below ninety fires his Cross-Default clawback notice on forty-five thousand pounds Monday morning! {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "sharp_cornered_producer_friction -> acute_cross_default_alarm", "knowledge_gained": "Confirmed St. Mark Week 25 advance slipped to 89.4% putting Weiss's £45K escrow at acute Sunday risk"}, "Martha alerted Julian and Simone to Broadway's 89.4% midweek slide under Halvorsen's press wave")}""",
        "",
        "Julian sets the coffee carafe neatly onto the wooden trivet, meeting Simone's sharp morning gaze straight.",
        "",
        "JULIAN",
        "Read Rafael's email aloud once more so we do not forget what just happened in daylight, Simone: he turned down triple scale without a single non-compete cage because Beat Forty-Two's equal billing outweighed Alistair Finch's Schedule Six leash. Now hear Martha's red number clean: eighty-nine-point-four percent midweek means Sunday night decides whether Ronald Weiss invokes Cross-Default on his forty-five thousand pounds AND starts Clause Four's two-week clock again. Zero flash discount codes, Martha, zero solo-star stunts: let Nadia Osei and Owen Pritchard print Rafael's open-ledger refusal and Naomi's August twenty-fifth Chicago bridge together tomorrow, and tell Daniel I fly to Scotland Monday night right after Sunday's Week Twenty-Five tally.",
        "",
        "MARTHA (V.O.)",
        "Nadia Osei already rang asking for Rafael's email on the record! Still, forty-eight hours of press might not drag four remaining shows over ninety by Sunday night, Julian. Brace yourself for Ronald Weiss Monday morning!",
        "",
        "Simone taps her phone once, slipping off the wooden stool with crisp, unsentimental focus.",
        "",
        "SIMONE",
        "All five of us are intact, Claire answered Halvorsen clean, and Week Five belongs to my gavel through Sunday bows. Drink your coffee, Julian; we fight for every seat on Forty-Fourth Street until Sunday five o'clock.",
    ])

    beat165 = {
        "turn_metadata": {
            "beat_id": 165,
            "scene_title": "Morning After: Rafael's Receipt and Weiss's Warning",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2027-05-20T12:15:00Z",
            "in_world_day_label": "Thursday, May 20, 2027 | 8:15 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 45 minutes",
            "calendar_check": "Advances monotonically +9h 45m from Beat 164 (Thu May 20 02:30:00Z -> Thu May 20 12:15:00Z; Thursday 8:15 AM EDT).",
            "why_cut_here": "Delivers the sharp morning reckoning straight after Beat 164's fade-to-black: Rafael's daylight refusal of triple scale lands as a genuine victory ('yes, but at a steep cost') instantly undercut by St. Mark dipping to 89.4% midweek ahead of Ronald Weiss's Cross-Default knife.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants immediate box-office rescue before Sunday triggers Weiss's £45K Cross-Default; Julian refuses shortcuts and bets on honest press plus craft.",
                    "what_if_they_fail": "Closing Week 25 below 90.0% fires Week 1 of Clause Four AND activates Weiss's Cross-Default clawback on £45K of already-cleared Edinburgh escrow.",
                    "why_now": "8:15 AM Thursday May 20, four shows left before Sunday's Week 25 audit.",
                },
                "value_charge_flip": "morning_relief: ensemble_solidarity_triumph -> acute_broadway_cross_default_siege",
                "active_opposition_and_clock": "72 hours to Sunday Week 25 close (currently 89.4%); 26 days to June 15 £113,500 wall.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning the moral/human battle with Rafael does not magically override Broadway's 89.4% box-office drop under Halvorsen's publicity wave. SHOULD: Hold strict zero-discount discipline through Sunday even if Weiss swings his clawback.",
            "pressure_and_dilemma": "Hold clean 4/4 parity and risk closing Week 25 below 90.0%, or panic-discount tickets and shatter the Co-Op's hard invariants.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Clean morning handoff from Grove Street intimacy straight into shared professional resolve.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "89.4% midweek advance threatens to trigger Week 1 below 90.0% Sunday night.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "All five leads confirmed for Edinburgh (with Naomi's Aug 25 bridge), yet Weiss's £45K clawback threatens cleared escrow.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Week 5 Deputy Simone holds Broadway steady through Sunday's four remaining shows.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Julian's £35K stays locked until Sept 15 even as Clause Four threatens his Broadway fees again.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "72-hour disclosure clause resolved cleanly (Rafael, Claire, Naomi all settled in daylight); solvency & >=90% floor prong now under acute fire.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Rafael declined Halvorsen's triple-scale King's Theatre offer cleanly at 11:52 PM over Schedule Six",
                        "St. Mark Week 25 advance slipped to 89.4% putting Ronald Weiss's £45K escrow at acute Sunday risk",
                    ],
                    "falsely_believes": [
                        "Nadia Osei's Friday story might push weekend walk-up sales just above 90.0% in time for Sunday close",
                    ],
                    "hides": [
                        "Deep pride in Rafael paired with grim readiness for a brutal weekend push",
                    ],
                    "must_not_know": [
                        "That Week 25 will finish at 89.6% Sunday night, missing 90.0% by four-tenths of a point",
                    ],
                    "nested_tom": [
                        "Simone believes Ronald Weiss is praying for an 89% close so he can pull his £45K out of Barclays cleanly",
                    ],
                },
            },
            "cause_and_effect": "Rafael sends his 11:52 PM refusal in daylight after Beat 163's Schedule Six reveal -> Because of that, the entire five-lead ensemble stands unified without cages, YET Halvorsen's press blitz drags St. Mark midweek advance to 89.4% -> Irreversible consequence: Julian refuses flash discounts and bets on honest transatlantic press heading straight into Sunday's Week 25 cliff.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Weeps with gratitude over Rafael's loyalty.",
                    "original_chosen_reaction": "Gives Rafael's refusal three seconds of relief before immediately dropping the 89.4% Cross-Default grenade onto breakfast.",
                    "new_light_reframe": "Maintains relentless HBO realism: solving one human crisis never suspends box-office gravity.",
                    "voice_fingerprint_check": "Sharp, urgent New York producer pacing ('Thank God Rafael stayed, Simone, because now hear the ugly half before nine AM!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet exhilaration over Rafael's 11:52 PM email colliding cleanly with sharp tactical focus over Weiss's 89.4% threat.",
                    "whole_life_pressure": "Needs to confirm flights to Scotland for Monday night while guarding Broadway's weekend run.",
                    "sensory_perceptions": {
                        "sight": "Sunlight across stoneware mugs and Rafael's crisp black-text email on Simone's phone.",
                        "hearing": "Martha's fast New York urgency rattling the kitchen speaker.",
                        "touch_and_kinesthetics": "Warm ceramic carafe handle set squarely on cork.",
                        "smell": "Fresh dark roast coffee and toasted sourdough.",
                        "taste": "Rich bitter coffee.",
                    },
                    "triggered_memories": ["Beat 138 refusing Ronald Weiss's off-book personal side-guarantee in front of Nadia Osei and Owen Pritchard."],
                    "emotions": {
                        "surface_emotion": "crisp_unrattled_clarity",
                        "hidden_underlying_emotion": "deep_pride_in_rafael_and_readiness_for_a_hard_sunday_fight",
                    },
                    "needs": ["Keep St. Mark clean through Sunday and prepare for Scotland's timber build Monday night"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Warm residual calm from last night instantly sharpening into Week 5 Deputy steel.",
                    "whole_life_pressure": "Evening call at St. Mark in ten hours; vocal coach appointment at noon.",
                    "sensory_perceptions": {
                        "sight": "Julian calm across the oak counter with zero panic in his shoulders.",
                        "hearing": "Martha warning about Weiss's Monday lawyer email.",
                        "touch_and_kinesthetics": "Cool tile under her bare heels beside the wooden stool.",
                        "smell": "Hot coffee and May breeze through the window.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 151 reading Fiona Campbell's zero-intervention caveat over Monday morning coffee."],
                    "emotions": {
                        "surface_emotion": "lucid_fighting_focus",
                        "hidden_underlying_emotion": "fierce_gratitude_that_rafael_chose_them_with_eyes_wide_open",
                    },
                    "needs": ["Rally St. Mark's weekend run cleanly under her Week 5 gavel"],
                    "intentions": "Meet Naomi and Rafael at the theater early and carry the weekend cleanly.",
                    "internal_monologue": "Rafael stayed on his own feet, Claire answered straight, and Naomi got her Chicago bridge. Now Forty-Fourth Street wants eighty-nine-point-four to scare us into discounts. Not on my watch.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Cool, genuinely amused respect reading Rafael's 11:52 PM refusal over London lunch.",
                    "whole_life_pressure": "Casting a British classical actor for King's Theatre co-lead by Friday so August rehearsals stay on schedule.",
                    "sensory_perceptions": {
                        "sight": "Rafael's crisp refusal email printed beside Alistair Finch's Schedule Six rider.",
                        "hearing": "Alistair Finch brushing off the loss lightly across a Covent Garden lunch table.",
                        "touch_and_kinesthetics": "Beat 45 silver pen tapped once softly against his linen napkin.",
                        "smell": "Roast sea bass and lemon.",
                        "taste": "Crisp white wine.",
                    },
                    "triggered_memories": ["Beat 45 nodding silently from Row Six when Rafael and Simone breathed clean through his pen-click."],
                    "emotions": {
                        "surface_emotion": "dry_appreciative_poise",
                        "hidden_underlying_emotion": "sharp_curiosity_to_meet_julian_face_to_face_in_edinburgh_next_week",
                    },
                    "needs": ["Lock his British co-lead for King's Theatre and observe whether St. Mark cracks under 90% Sunday"],
                    "intentions": "Fly up to Edinburgh next week for King's Theatre tech walkthrough and leave a daylight coffee note for Julian.",
                    "internal_monologue": "Rafael caught Schedule Six and walked away from triple scale in plain ink. Good for the kid. Let us see how long Julian's Co-Op survives when Broadway's weekend tally lands Sunday night.",
                    "offscreen_activity": "Acknowledges Rafael's email graciously with zero hostility and books his own Edinburgh rail ticket for King's Theatre technical walkthrough next week.",
                },
            ],
        },
        "screenplay_beat": {"script": script165},
        "player_handoff": {
            "active_dilemma": "Rafael locked in cleanly in daylight, yet St. Mark sits at 89.4% midweek ahead of Sunday's Week 25 close and Ronald Weiss's Cross-Default knife.",
            "prompt": "Fast-forward four days to Monday morning May 24 at 10:00 AM EDT as Week 25's audited 89.6% tally collides head-on with Clause Four and Ronald Weiss's Cross-Default clawback notice!",
        },
    }

    # =========================================================================
    # BEAT 166: Mon May 24, 2027 - 14:00:00Z (+4d 1h 45m from Beat 165; 10:00 AM EDT)
    # St. Mark Mezzanine Lounge, NYC + Transatlantic Link.
    # MAJOR LIVE TRIGGER COLLISION + PLANTS NEW TRIGGER #1:
    #   `trg_weiss_fourteen_day_broadway_cure`
    #   - Week 25 closes Sunday night at 89.6% (0.4% shy of 90.0%!).
    #   - COLLISION: Fires Week 1 below 90% under Clause Four (one more sub-90
    #     week re-freezes Julian's & Martha's fees while Julian's £35K stays
    #     locked until Sept 15!) AND triggers Ronald Weiss's Cross-Default
    #     Escrow Clawback Notice demanding £45,000 back from Barclays!
    #   - Julian, Martha, and Greg pin Weiss's counsel to the exact 14-day
    #     Statutory Cure Compact (Weeks 26 & 27 >=91.0% zero discounts/demotions
    #     to extinguish Cross-Default permanently, or Weiss pulls £45K!).
    #   - Simone hands the rotating gavel cleanly to Week 6 Deputy Naomi Delgado.
    # =========================================================================
    p166 = (
        "Four days later on Monday morning, May 24, at 10:00 AM EDT around St. Mark's walnut mezzanine table "
        "after a brutal weekend where St. Mark closed Week Twenty-Five at eighty-nine-point-six percent, four-"
        "tenths short of ninety despite Rafael's and Simone's incandescent Sunday bows, I sit beside Martha "
        "Rosen, Greg Okafor, Simone, Naomi Delgado, Rafael, and Claire facing Royal Court on screen as Ronald "
        "Weiss's banking attorney serves a live Cross-Default Clawback Notice threatening to yank forty-five "
        "thousand pounds straight out of Barclays Edinburgh escrow. With Clause Four's Week One warning flashing "
        "live on Greg's sheet while my own thirty-five thousand stays locked until September fifteenth, I refuse "
        "both discount codes and off-book personal guarantees and pin Ronald Weiss straight onto his own "
        "statutory cure paragraph in open union minutes: "
        '"Log Week Twenty-Five at eighty-nine-point-six percent cleanly, Greg: zero fake numbers, Week One '
        "below Clause Four's line recorded in ink. Now tell Ronald Weiss's attorney that under Section Nine of "
        "his own escrow deed, a single four-tenths dip does NOT let him yank forty-five thousand pounds out of "
        "Barclays today without a fourteen-day cure window. Stamp our Fourteen-Day Cross-Default Cure and Open-"
        "Box Compact across both unions right now: Weeks Twenty-Six and Twenty-Seven, through Sunday June sixth, "
        "St. Mark clears ninety-one-point-zero percent two consecutive weeks with zero discount codes, zero "
        "billing demotions, and zero off-book director guarantees. Clear ninety-one both Sundays and Weiss's "
        "Cross-Default dies permanently; miss either Sunday, and he withdraws forty-five thousand while Clause "
        "Four freezes my fees dead. Simone hands Week Six Deputy cleanly to Naomi Delgado this morning; tonight "
        'I fly to Scotland with Daniel to break Alistair Finch\'s Lothian Freight tax."'
    )
    script166 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING",
        "",
        "10:00 AM EDT. Gray Monday light hits the walnut table. Greg Okafor stamps Week Twenty-Five's 89.6% audit sheet right beside Ronald Weiss's formal Cross-Default Clawback Notice as Tessa, Daniel, Hannah, Callum, and Gareth watch grimly from London.",
        "",
        "GREG",
        f"""Certified Week Twenty-Five close at St. Mark: eighty-nine-point-six percent, four-tenths under Clause Four. Week One below ninety logged cleanly at ten-oh-one AM; one more sub-ninety week re-freezes Julian's and Martha's fees automatically while Julian's Chelsea savings remain locked through September fifteenth. {sc("N", "rule_or_effect", "trg_transatlantic_coop_guild_charter", 75, {"activation_status": "firing", "intensity_level": "week_25_89_6pct_fires_week_one_below_90_collision_with_weiss_cross_default"}, "St. Mark Week 25 closed at 89.6% firing Week 1 of Clause Four")}""",
        "",
        "MARTHA",
        f"""And read the fax Ronald Weiss's attorney served at nine-fifteen, everybody: formal Cross-Default Notice demanding return of his forty-five thousand pounds from Barclays escrow! Pull forty-five thousand out of ninety-four thousand five hundred, and Edinburgh collapses before June even opens! {sc("W", "group_or_faction", "grp_production_equity", 75, {"alert_level": "acute_cross_default_and_clause_four_dual_collision", "resources": "45k_weiss_escrow_under_14_day_cure_threat_while_113500_june_15_wall_ticks"}, "Ronald Weiss served formal Cross-Default clawback notice after Week 25 closed at 89.6%")}""",
        "",
        "JULIAN",
        "Log Week Twenty-Five at eighty-nine-point-six percent cleanly, Greg: zero fake numbers, Week One below Clause Four's line recorded in ink. Now tell Ronald Weiss's attorney that under Section Nine of his own escrow deed, a single four-tenths dip does NOT let him yank forty-five thousand pounds out of Barclays today without a fourteen-day cure window. Stamp our Fourteen-Day Cross-Default Cure and Open-Box Compact across both unions right now: Weeks Twenty-Six and Twenty-Seven, through Sunday June sixth, St. Mark clears ninety-one-point-zero percent two consecutive weeks with zero discount codes, zero billing demotions, and zero off-book director guarantees. Clear ninety-one both Sundays and Weiss's Cross-Default dies permanently; miss either Sunday, and he withdraws forty-five thousand while Clause Four freezes my fees dead. Simone hands Week Six Deputy cleanly to Naomi Delgado this morning; tonight I fly to Scotland with Daniel to break Alistair Finch's Lothian Freight tax.",
        "",
        "Martha checks her vibrating screen as Weiss's Manhattan banking counsel replies sharply in black ink.",
        "",
        "MARTHA",
        f"""Weiss's lawyer just countersigned Section Nine's fourteen-day cure window at ten-oh-seven AM: ninety-one-point-zero percent both Sundays through June sixth, zero discounts, exceptions strictly certified venue force majeure or unanimous cash replacement of his forty-five thousand before June seventh nine AM! Miss by one-tenth on May thirtieth or June sixth, and forty-five thousand walks out the door! {sc("N", "rule_or_effect", "trg_weiss_fourteen_day_broadway_cure", 100, {"name": "The Fourteen-Day Cross-Default Cure & Open-Box Compact", "activation_status": "active", "condition": "Triggered by St. Mark Week 25 closing at 89.6% (firing Week 1 of Clause Four and Ronald Weiss's Cross-Default Clawback Notice on his £45,000 Barclays escrow): binds the Co-Op to a strict 14-day cure window across Weeks 26 (May 30) and 27 (June 6) requiring two consecutive weeks >=91.0% paid capacity with zero discount codes, zero co-lead billing demotions, and zero off-book director guarantees; clearing >=91.0% both Sundays permanently extinguishes Weiss's Cross-Default clawback and locks his £45,000 through August 29, whereas missing 91.0% on either Sunday allows Weiss to withdraw £45,000 Monday morning while colliding with Clause Four's automatic fee re-freeze.", "exceptions": ["Certified St. Mark structural or municipal force majeure closure", "Unanimous replacement of Weiss's £45,000 escrow with verified conflict-free patron funds before June 7 9:00 AM"], "hard_invariants": ["Forbids discounting tickets below face value, breaking Simone and Naomi's 4/4 co-lead split, or pressuring any lead on outside career decisions to chase Broadway percentages"], "intensity_driver": "14_day_91pct_dual_sunday_cure_window_protecting_45k_escrow_and_blocking_clause_four_refreeze", "cooldown_or_timer_hours": 336.0}, "Planted trg_weiss_fourteen_day_broadway_cure after Week 25 slipped to 89.6% colliding Clause Four with Weiss Cross-Default", trigger_id="trg_weiss_fourteen_day_broadway_cure", targets=["pc_julian", "npc_martha", "npc_simone", "npc_naomi", "npc_rafael", "npc_claire", "npc_greg"])}""",
        "",
        "SIMONE",
        "Week Five Deputy closes cleanly, Naomi. Your gavel for Week Six; Rafael, Nadia Osei's joint Sunday piece with Owen Pritchard just broke online twenty minutes ago, and box office phones are already ringing downstairs.",
        "",
        "NAOMI",
        f"""Gavel accepted, Simone. Ninety-one percent two Sundays straight, zero flash codes. Go break Finch's timber monopoly in Scotland, Julian; we hold Forty-Fourth Street. {sc("M", "person_or_agent", "npc_naomi", 50, {"social_relational": "assumed_week_six_rotating_lead_deputy_gavel_starting_second_rotation", "emotional": "energized_practical_hope -> razor_focused_deputy_command"}, "Naomi Delgado took the Week 6 Deputy gavel for the 14-day Broadway cure sprint")}""",
    ])

    beat166 = {
        "turn_metadata": {
            "beat_id": 166,
            "scene_title": "Eighty-Nine Point Six: Cross-Default Fires",
            "location_id": "st_mark_mezzanine_lounge",
            "in_world_timestamp": "2027-05-24T14:00:00Z",
            "in_world_day_label": "Monday, May 24, 2027 | 10:00 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 days 1 hour 45 minutes",
            "calendar_check": "Advances monotonically +4d 1h 45m from Beat 165 (Thu May 20 12:15:00Z -> Mon May 24 14:00:00Z; Monday 10:00 AM EDT / 3:00 PM BST).",
            "why_cut_here": "Collides three active triggers LIVE (Clause Four Week 1 at 89.6% x September Lock-Up x June 15 Solvency Covenant) and plants New Trigger #1 (trg_weiss_fourteen_day_broadway_cure) with explicit conditions, exceptions, and hard invariants while rotating Week 6 Deputy cleanly to Naomi Delgado.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ronald Weiss wants to yank £45,000 out of Barclays over an 89.6% week; Julian and Martha force him onto Section Nine's 14-day 91.0% cure compact.",
                    "what_if_they_fail": "Missing 91.0% on May 30 or June 6 rips £45K straight out of Edinburgh escrow AND freezes Julian's/Martha's fees while Julian's £35K stays locked until Sept 15.",
                    "why_now": "10:00 AM Monday May 24, 45 minutes after Weiss's lawyer served Cross-Default Notice.",
                },
                "value_charge_flip": "broadway_margin: precarious_90_3pct -> live_89_6pct_cross_default_siege",
                "active_opposition_and_clock": "14-day cure clock (Weeks 26-27 >=91.0% through June 6); 22 days to June 15 £113,500 wall.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Missing 90.0% by four-tenths puts £45,000 of already-cleared Edinburgh escrow on the chopping block simultaneously with Clause Four. SHOULD: Cure Broadway cleanly above 91.0% two straight Sundays without discounts while flying north to break Finch's Scottish freight monopoly.",
            "pressure_and_dilemma": "Split leadership cleanly across the Atlantic: trust Week 6 Deputy Naomi, Simone, and Rafael to hold 91.0% in New York while Julian and Daniel confront Lothian Stage Freight in Scotland.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Transatlantic separation resumes cleanly tonight with zero triage friction.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "COLLISION LIVE: Week 25 closed at 89.6%, logging Week 1 below 90.0% under Clause Four.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Weiss's £45K Cross-Default clawback directly threatens Edinburgh's cleared May 15 base.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Simone completes full first 5-lead rotation and passes Week 6 gavel cleanly to Naomi Delgado.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "COLLISION LIVE: Julian's £35K stays locked until Sept 15 even as Clause Four threatens to freeze his Broadway fees again next Sunday.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "COLLISION LIVE: Week 25 dip below 90.0% spawns trg_weiss_fourteen_day_broadway_cure raising Broadway's required cure bar to >=91.0% for two straight weeks.",
                },
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": [
                        "St. Mark closed Week 25 at 89.6% triggering Ronald Weiss's 14-day 91.0% Cross-Default cure compact",
                        "Nadia Osei and Owen Pritchard's joint story on Rafael's daylight refusal and her Aug 25 bridge just dropped online",
                        "She holds the Week 6 Deputy gavel while Julian flies to Scotland",
                    ],
                    "falsely_believes": [
                        "Hitting 91.0% this Sunday will quiet Ronald Weiss completely right away",
                    ],
                    "hides": [
                        "Electric competitive thrill carrying the Week 6 gavel into a high-stakes Broadway rally",
                    ],
                    "must_not_know": [
                        "That Peter Halvorsen is already flying north to Edinburgh for a daylight face-off with Julian on Lothian Road",
                    ],
                    "nested_tom": [
                        "Naomi believes Julian trusting her, Simone, and Rafael alone on Forty-Fourth Street while flying to Scotland proves his confidence is real",
                    ],
                },
            },
            "cause_and_effect": "Halvorsen's publicity wave and summer competition pull St. Mark Week 25 to 89.6% -> Because of that, Clause Four fires Week 1 AND Ronald Weiss serves Cross-Default Notice on £45K -> Irreversible consequence: Julian plants New Trigger #1 (trg_weiss_fourteen_day_broadway_cure) locking a 14-day >=91.0% cure window and departs for Scotland while Week 6 Deputy Naomi holds Broadway.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Panics at taking the deputy gavel during a Cross-Default crisis.",
                    "original_chosen_reaction": "Accepts Week 6 Deputy with crisp, steady Chicago grit and sends Julian north to break Finch's timber lock.",
                    "new_light_reframe": "Shows a truly mature transatlantic ensemble where no single person carries the roof alone.",
                    "voice_fingerprint_check": "Sharp, unsentimental Naomi rhythm ('Ninety-one percent two Sundays straight, zero flash codes. Go break Finch's timber monopoly in Scotland').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, razor-sharp tactical composure snapping into place the moment Cross-Default hits the table.",
                    "whole_life_pressure": "Overnight flight to Edinburgh via London tonight; personal checking cushion still razor-thin with £35K locked until Sept 15.",
                    "sensory_perceptions": {
                        "sight": "Greg's red 89.6% circle beside Ronald Weiss's stamped Section Nine cure fax.",
                        "hearing": "The low buzz of St. Mark's downstairs box-office lines starting to wake up after Nadia's article.",
                        "touch_and_kinesthetics": "Cool black pen set neatly beside his folded passport.",
                        "smell": "Coffee and damp Monday Manhattan air.",
                        "taste": "Sharp black tea.",
                    },
                    "triggered_memories": ["Beat 94 staking Q1 royalties under January's Bridge Cure Compact and watching Naomi beat the 92% line clean."],
                    "emotions": {
                        "surface_emotion": "cool_surgical_steadiness",
                        "hidden_underlying_emotion": "deep_trust_in_simone_naomi_and_rafael_holding_new_york",
                    },
                    "needs": ["Board the overnight flight to Scotland and cut Finch's £28K freight penalty cleanly in Leith"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Grim producer relief that Section Nine bought fourteen clean days instead of an immediate Monday bank freeze.",
                    "whole_life_pressure": "Must monitor hourly ticket tallies all week while keeping Weiss's attorney briefed without blinking.",
                    "sensory_perceptions": {
                        "sight": "Weiss's countersigned Section Nine fax warm on her tablet screen.",
                        "hearing": "Naomi taking the gavel without a shred of flinch.",
                        "touch_and_kinesthetics": "Phone warming steadily in her palm.",
                        "smell": "Paper ink and strong coffee.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Beat 117 watching Judge Halpern throw out Lindholm's bad-faith freeze after St. Mark closed 95.3%."],
                    "emotions": {
                        "surface_emotion": "taut_fighting_focus",
                        "hidden_underlying_emotion": "real_hope_seeing_nadias_joint_story_move_phones_instantly",
                    },
                    "needs": ["Push Weeks 26 and 27 cleanly past 91.0% without touching discounts"],
                    "intentions": "Send hourly sales reports to Naomi and Julian without interfering in 4/4 parity.",
                    "internal_monologue": "Ninety-one percent twice in fourteen days or Weiss tears forty-five thousand out of Barclays. At least Nadia's piece woke up the box office ten minutes ago. Hold steady, kids.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Bristling anticipation preparing his modular deck CAD sheets for Wednesday's Scottish timber workshop inspection.",
                    "whole_life_pressure": "Packing his red pencil and Callum's Beat 118 wooden chair measurements for the Edinburgh train.",
                    "sensory_perceptions": {
                        "sight": "Rolled blueprint tubes tied neatly beside Tessa's carry-on in Royal Court's hallway.",
                        "hearing": "Callum laughing softly with Hannah over loading a plain wooden chair onto a King's Cross train.",
                        "touch_and_kinesthetics": "Smooth cardboard tube tucked under his arm.",
                        "smell": "London rain and blueprint paper.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Beat 118 watching Callum turn the wooden chair sideways in half-shadow and make Act Two lethal."],
                    "emotions": {
                        "surface_emotion": "restless_practical_resolve",
                        "hidden_underlying_emotion": "quiet_pride_taking_bare_boards_north_to_scotland",
                    },
                    "needs": ["Get Ewan MacAllister's Scottish timber co-op to sign an audited build quote under £28,000"],
                    "intentions": "Meet Julian off the Edinburgh flight and walk straight into Clydebank Scenic & Rigging Co-Op Wednesday afternoon.",
                    "internal_monologue": "Fourteen days on Broadway, twenty-two days to June fifteenth, and Alistair Finch thinks Lothian Stage Freight owns every plank in Scotland. Wait until he meets Clydebank.",
                    "offscreen_activity": "Packs modular CAD drawings and Beat 118 chair dimensions with Tessa, Hannah, and Callum for their King's Cross train north to Edinburgh.",
                },
            ],
        },
        "screenplay_beat": {"script": script166},
        "player_handoff": {
            "active_dilemma": "St. Mark's 89.6% Week 25 close ignited trg_weiss_fourteen_day_broadway_cure (14 days to hit >=91.0% twice or lose £45K and re-freeze Clause Four) while Julian flies north to break Finch's £28K Lothian Stage Freight lock.",
            "prompt": "Step into Clydebank Scenic & Rigging Co-Op's sawdust-bright Leith timber workshop Wednesday afternoon May 26 to meet veteran Scottish master carpenter Ewan MacAllister.",
        },
    }

    # =========================================================================
    # BEAT 167: Wed May 26, 2027 - 14:30:00Z (+2d 0h 30m from Beat 166; 3:30 PM BST)
    # Clydebank Scenic & Rigging Co-Op Workshop, Leith / Edinburgh.
    # INTRODUCES NEW GROUNDED NPC: EWAN MACALLISTER (54, union Scottish master
    # carpenter, Clydebank Scenic & Rigging Co-Op — zero promptonyms!).
    #   - Genuine craft friction: Ewan snaps bluntly at Daniel when Daniel
    #     micro-manages mortise pin tolerances!
    #   - Concrete engineering breakthrough: Inspecting Callum's Beat 118 wooden
    #     chair and Daniel's modular CAD, Ewan proves milling local Scottish
    #     spruce locally cuts Finch's £28,000 freight shock down to £21,000
    #     (-£7,000 -> audited June 15 wall drops from £268,000 to £261,000!)
    #     AND legally satisfies Dr. Fiona Campbell's Scottish-crew rider!
    # =========================================================================
    p167 = (
        "Two days later on Wednesday afternoon, May 26, at 3:30 PM BST inside the sawdust-bright timber bay of "
        "Clydebank Scenic and Rigging Co-Op down by Leith docks, standing beside Daniel, Tessa Byrne, Hannah "
        "Doyle, Callum Reid, and Moira MacLeod across a raw spruce workbench from fifty-four-year-old Scottish "
        "union master carpenter Ewan MacAllister, I watch sparks fly fast when Daniel frets sharply over his "
        "modular locking-pin tolerances and Ewan snaps back in thick Glasgow brogue telling the New York writer "
        "not to lecture Clydeside shipwrights on cutting a flush hardwood mortise. Letting Callum set his plain "
        "Beat One-Eighteen Chelsea wooden chair right beside Ewan's chalked spruce planks without stepping "
        "between them, I listen as Ewan lays down an audited twenty-one-thousand-pound local Scottish timber "
        "and union-crew quote bypassing Lothian Stage Freight entirely, cutting seven thousand pounds straight "
        "off Alistair Finch's twenty-eight-thousand-pound haulage shock while satisfying Dr. Fiona Campbell's "
        "Scottish-crew rider, and answer straight across the sawdust: "
        '"Fair warning, Daniel, never tell a Clydeside carpenter how to plane a locking pin; look at Callum\'s '
        "sideways Chelsea chair sitting right beside your drawing. Hear what Ewan MacAllister just gave us in "
        "plain Scottish ink: milling local spruce twenty minutes from the Royal Lyceum with a full Scottish "
        "union rigging crew drops Alistair Finch's twenty-eight-thousand-pound Lothian Freight penalty straight "
        "down to twenty-one thousand, bringing our audited June fifteenth ceiling from two hundred sixty-eight "
        "thousand down to two hundred sixty-one thousand AND fulfilling Dr. Fiona Campbell's Scottish-crew "
        "condition clean. Ewan, bring that signed union estimate onto the Royal Lyceum stage Friday at two PM "
        'before Fiona Campbell; we buy zero velvet and pay Scottish craft full union scale."'
    )
    script167 = "\n".join([
        "INT. CLYDEBANK SCENIC & RIGGING CO-OP - LEITH WORKSHOP - AFTERNOON",
        "",
        "3:30 PM BST. Pale Scottish sun cuts through drifting spruce sawdust. EWAN MACALLISTER (54, chalk-dusted flannel, thick Glasgow cadence) taps Daniel's rolled CAD blueprints beside Callum's plain Chelsea wooden chair while Julian, Tessa, Hannah, and Moira watch.",
        "",
        "DANIEL",
        "Wait a second, Ewan: if that center pivot pin swells two millimeters in August Edinburgh damp, five actors jam mid-transition in front of six hundred fifty people! We already lived through one stuck pin on May tenth!",
        "",
        "Ewan drops his brass carpenter's square loudly onto the spruce plank, glaring straight past Daniel's glasses with bristling Clydeside pride.",
        "",
        "EWAN",
        f"""Hold your tongue a minute, New York! My father built timber hulls on the Clyde before your grandfather bought a theater ticket, and you are lecturing my workshop on Scottish damp? Cut the mortise in kiln-dried Sitka spruce with brass bushings instead of soft London pine, and your locking pin glides smooth in a gale! {sc("M", "person_or_agent", "npc_ewan", 50, {"age": 54, "role": "scottish_union_master_carpenter", "location": "edinburgh_clydebank_workshop", "emotional": "crisp_clydeside_pride -> bristling_craft_authority"}, "Ewan MacAllister pushed back sharply on Daniel's tolerance fretting with real Scottish workshop authority")}""",
        "",
        "Callum grins dryly, setting his plain Beat 118 wooden chair squarely onto Ewan's spruce work-deck.",
        "",
        "CALLUM",
        "Easy, Daniel; the man just solved our May tenth jam in one sentence and liked our sideways chair. Read us the actual bill, Ewan, because Alistair Finch locked Lothian Stage Freight to slap twenty-eight grand onto our heads.",
        "",
        "Ewan slides a crisp carbon-copied union estimate across the sawdust toward Tessa and Moira MacLeod.",
        "",
        "EWAN",
        f"""Lothian Stage Freight charges London producers through the nose to haul dead scenery four hundred miles up the motorway. Mill your entire modular twin-bill deck right here in Leith from Scottish spruce, load in four blocks across town with six contracted Scottish BECTU union riggers, and the whole build plus rigging runs twenty-one thousand pounds flat. Seven thousand below Finch's freight trap, zero non-union cuts. {sc("W", "group_or_faction", "grp_production_equity", 75, {"resources": "clydebank_local_spruce_quote_21k_cuts_7k_off_28k_freight_shock_revising_june_15_ceiling_to_261k"}, "Clydebank Scenic Co-Op cut £7,000 off Finch's £28K freight penalty via local Scottish spruce and union crew")}""",
        "",
        "JULIAN",
        "Fair warning, Daniel, never tell a Clydeside carpenter how to plane a locking pin; look at Callum's sideways Chelsea chair sitting right beside your drawing. Hear what Ewan MacAllister just gave us in plain Scottish ink: milling local spruce twenty minutes from the Royal Lyceum with a full Scottish union rigging crew drops Alistair Finch's twenty-eight-thousand-pound Lothian Freight penalty straight down to twenty-one thousand, bringing our audited June fifteenth ceiling from two hundred sixty-eight thousand down to two hundred sixty-one thousand AND fulfilling Dr. Fiona Campbell's Scottish-crew condition clean. Ewan, bring that signed union estimate onto the Royal Lyceum stage Friday at two PM before Fiona Campbell; we buy zero velvet and pay Scottish craft full union scale.",
        "",
        "DANIEL",
        "Kiln-dried Sitka spruce with brass bushings? Fine. Apologies to Clydeside, Ewan; teach me where to sign the timber spec.",
        "",
        "MOIRA",
        "Friday at two PM on the Royal Lyceum stage, everybody. Fiona Campbell already cleared her Glasgow diary, and Martha just texted from New York: Week Twenty-Six midweek advance just jumped past ninety-one-point-eight!",
    ])

    beat167 = {
        "turn_metadata": {
            "beat_id": 167,
            "scene_title": "Scottish Spruce Against Lothian Freight",
            "location_id": "edinburgh_clydebank_workshop",
            "in_world_timestamp": "2027-05-26T14:30:00Z",
            "in_world_day_label": "Wednesday, May 26, 2027 | 3:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "2 days 30 minutes",
            "calendar_check": "Advances monotonically +2d 30m from Beat 166 (Mon May 24 14:00:00Z -> Wed May 26 14:30:00Z; Wednesday 3:30 PM BST Edinburgh).",
            "why_cut_here": "Introduces grounded Scottish union carpenter Ewan MacAllister with real craft friction, turns Finch's Lothian Stage Freight blockade against itself (-£7K -> £261K revised June 15 ceiling + satisfies Fiona's Scottish crew rider), and flashes Broadway's Week 26 midweek rebound.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Tessa want a legally clean Scottish timber build that undercuts Finch's £28K freight penalty and satisfies Fiona Campbell; Ewan demands full union scale and craft respect.",
                    "what_if_they_fail": "Without Scottish union crew and a local build, Fiona Campbell's £35K second tranche stays dead and June 15's £268K wall becomes unscalable.",
                    "why_now": "Wednesday May 26, 20 days to June 15, two days before Fiona Campbell's Royal Lyceum inspection.",
                },
                "value_charge_flip": "freight_blockade: crippling_28k_trap -> 21k_local_scottish_spruce_advantage",
                "active_opposition_and_clock": "20 days to June 15 £261,000 wall (£106,500 remaining); 4 days to Week 26 Sunday cure test.",
                "someone_behaves_badly": "Ewan MacAllister drops his brass square loudly and snaps sharply at Daniel for lecturing Clydeside shipwrights on Scottish damp.",
            },
            "core_problem": "IS: Alistair Finch assumed London theater companies depend on cross-border hauliers like Lothian Stage Freight. SHOULD: Build locally with Scottish union craft so Finch's blockade strengthens the Co-Op's Caledonian grant case.",
            "pressure_and_dilemma": "Even saving £7,000 still leaves £106,500 to verify in 20 days (£71,500 cash needed to unlock Fiona's £35,000).",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian works in Edinburgh while Simone and Naomi hold Broadway cleanly.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Full union BECTU scale paid to Scottish crew honors open-ledger labor ethics.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Local Scottish spruce deck trims revised June 15 requirement from £268K to £261K.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Week 6 Deputy Naomi drives Broadway advance back to 91.8% midweek.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Holds cleanly while Daniel collaborates directly with Ewan on the Leith build.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "Local timber rebuild prong advances cleanly toward Friday's Royal Lyceum ratification with Fiona Campbell.",
                },
                {
                    "trigger_id": "trg_weiss_fourteen_day_broadway_cure",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_simone", "npc_naomi", "npc_rafael", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Week 26 midweek rebounds to 91.8% ahead of Sunday May 30's first 91.0% cure checkpoint.",
                },
            ],
            "who_knows_what": {
                "npc_ewan": {
                    "knows": [
                        "Alistair Finch locked Lothian Stage Freight exclusively for King's Theatre",
                        "His Clydebank Scenic Co-Op can mill Daniel's Sitka spruce modular deck with brass bushings and six BECTU riggers for £21,000 flat",
                        "Dr. Fiona Campbell inspects the signed estimate Friday 2 PM at the Royal Lyceum",
                    ],
                    "falsely_believes": [
                        "Once Fiona Campbell approves his union crew, June 15's cash will close smoothly without municipal roadblocks",
                    ],
                    "hides": [
                        "Quiet pleasure putting six Scottish riggers onto a festival mainstage that actually respects raw timber",
                    ],
                    "must_not_know": [
                        "That Edinburgh City Council is going to slap a £14,000 municipal rigging and timber-inspection bond on non-Lothian delivery routes in June",
                    ],
                    "nested_tom": [
                        "Ewan believes Daniel and Julian actually listen to working craftsmen rather than Mayfair glossy brochures",
                    ],
                },
            },
            "cause_and_effect": "Alistair Finch locked Lothian Stage Freight exclusively in Beat 159 to spike build costs by £28K -> Because of that, Julian and Daniel partner with Ewan MacAllister's Clydebank Scenic Co-Op in Leith -> Irreversible consequence: local Scottish Sitka spruce trims £7,000 off the freight shock (revising June 15's wall to £261,000) and satisfies Fiona Campbell's Scottish technical crew condition.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ewan",
                    "obvious_cliche_reaction": "Gratefully bows to famous Broadway visitors and promises a charity discount.",
                    "original_chosen_reaction": "Drops his brass square loudly, snaps at Daniel over Clydeside joinery pride, and insists on full union BECTU scale with zero discounts.",
                    "new_light_reframe": "Grounds Scotland in authentic working-class craft dignity rather than sentimental local color.",
                    "voice_fingerprint_check": "Blunt, salty Glasgow craftsman rhythm ('My father built timber hulls on the Clyde before your grandfather bought a theater ticket').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine delight watching real physical craft cut clean through Mayfair financial maneuvering.",
                    "whole_life_pressure": "20 days left to June 15; still £106,500 short even after saving £7,000.",
                    "sensory_perceptions": {
                        "sight": "Pale spruce shavings curled around Callum's battered Beat 118 wooden chair.",
                        "hearing": "The metallic smack of Ewan's brass square and distant gulls off Leith docks.",
                        "touch_and_kinesthetics": "Dry sawdust film on his coat cuff.",
                        "smell": "Fresh-planed Sitka spruce and cold North Sea air.",
                        "taste": "Plain strong tea.",
                    },
                    "triggered_memories": ["Beat 114 watching Tessa slash £13,000 of mahogany walls down to raw boards—turning constraint into strength."],
                    "emotions": {
                        "surface_emotion": "wry_grounded_momentum",
                        "hidden_underlying_emotion": "relief_hearing_broadway_rebounded_to_91_8_midweek",
                    },
                    "needs": ["Lock Fiona Campbell's £35K Second-Tranche release deed on the Royal Lyceum stage Friday afternoon"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ewan",
                    "entity_type": "human",
                    "unconscious_effects": "Immediate warmth beneath his gruff shell once Daniel apologizes straight without Manhattan arrogance.",
                    "whole_life_pressure": "Needs to confirm kiln-dried spruce yard allocation before Friday's bank holiday weekend.",
                    "sensory_perceptions": {
                        "sight": "Daniel holding out his red pencil over the mortise diagram without ego.",
                        "hearing": "Moira setting Friday 2 PM on the Royal Lyceum deck.",
                        "touch_and_kinesthetics": "Rough cedar-stained knuckles resting over the carbon estimate.",
                        "smell": "Resinous spruce and machine oil.",
                        "taste": "Bitter builder's tea.",
                    },
                    "triggered_memories": ["Twenty years ago building touring flats for Traverse Theatre on a shoestring budget that outshone West End transfers."],
                    "emotions": {
                        "surface_emotion": "gruff_respectful_satisfaction",
                        "hidden_underlying_emotion": "pride_showing_london_producers_what_scottish_union_riggers_build",
                    },
                    "needs": ["Get his union estimate countersigned Friday before Fiona Campbell so timber milling starts Monday"],
                    "intentions": "Walk onto the Royal Lyceum stage Friday at 2 PM with clean BECTU crew rosters.",
                    "internal_monologue": "Fair play to the playwright: took a Clydeside earful and apologized straight. Twenty-one grand, kiln-dried Sitka spruce, and six Scottish riggers on the Lyceum deck. Let Alistair Finch keep his motorway lorries.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_fiona",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp Scottish legal interest reviewing Clydebank Scenic Co-Op's BECTU certification ahead of Friday.",
                    "whole_life_pressure": "Caledonian Arts Trust quarterly board audit closes June 16, making June 15 5:00 PM an immovable statutory wall.",
                    "sensory_perceptions": {
                        "sight": "Moira MacLeod's email attaching Clydebank Co-Op's union registration.",
                        "hearing": "Rain tapping Glasgow solicitor chambers.",
                        "touch_and_kinesthetics": "Cool silver fountain pen resting on her desk blotter.",
                        "smell": "Leather bindings and wet wool.",
                        "taste": "Earl Grey.",
                    },
                    "triggered_memories": ["Beat 153 watching Callum Reid suspend Julian cleanly on Royal Court's bare boards."],
                    "emotions": {
                        "surface_emotion": "forensic_unsentimental_readiness",
                        "hidden_underlying_emotion": "admiration_that_the_coop_answered_lothian_freight_with_local_scottish_labour",
                    },
                    "needs": ["Draft airtight simultaneous-release terms for her £35,000 second tranche plus a strict non-sabotage rule between the two Edinburgh venues"],
                    "intentions": "Ride east to the Royal Lyceum Friday at 2:00 PM with the final Caledonian deed ready to sign.",
                    "internal_monologue": "They answered Finch's freight monopoly by hiring Clydeside union carpenters. Smart. Friday at two o'clock I lock thirty-five thousand pounds to their exact two-twenty-six threshold—and forbid dirty tricks four blocks south.",
                    "offscreen_activity": "Drafts Caledonian Arts Trust's simultaneous-release escrow covenant and four-block daylight non-sabotage clause ahead of Friday 2:00 PM at the Royal Lyceum.",
                },
            ],
        },
        "screenplay_beat": {"script": script167},
        "player_handoff": {
            "active_dilemma": "Ewan MacAllister's Clydebank Co-Op cut Finch's £28K freight trap to £21K (revising June 15's wall to £261,000) and fulfilled Scottish union crew terms; Friday at 2 PM Dr. Fiona Campbell inspects the Royal Lyceum deck.",
            "prompt": "Step onto the Royal Lyceum's historic Edinburgh stage Friday afternoon May 28 to plant New Trigger #2 (trg_clydebank_scottish_timber_escrow_pact) and receive Peter Halvorsen's daylight invitation.",
        },
    }

    # =========================================================================
    # BEAT 168: Fri May 28, 2027 - 13:00:00Z (+1d 22h 30m from Beat 167; 2:00 PM BST)
    # Royal Lyceum Theatre Stage, Edinburgh.
    # PLANTS NEW TRIGGER #2: `trg_clydebank_scottish_timber_escrow_pact`!
    #   - Dr. Fiona Campbell verifies Ewan MacAllister's BECTU Scottish crew and
    #     locks Caledonian's £35,000 Second Tranche for automatic simultaneous
    #     release the moment Barclays reaches £226,000 (£261,000 total) before
    #     June 15 5:00 PM BST!
    #   - Adds strict Four-Block Daylight Non-Sabotage Clause barring any Co-Op
    #     interference with King's Theatre's load-in or press notices!
    #   - CLIFFHANGER BUTTON: Owen Pritchard arrives with a crisp handwritten
    #     note from Peter Halvorsen four blocks down Lothian Road asking Julian
    #     for twenty minutes of black coffee at 4:00 PM in plain sight.
    # =========================================================================
    p168 = (
        "Two days later on Friday afternoon, May 28, at 2:00 PM BST standing on the wide dark wooden stage of "
        "Edinburgh's six-hundred-fifty-seat Royal Lyceum Theatre beside Tessa Byrne, Daniel, Hannah Doyle, "
        "Callum Reid, Gareth Price, Moira MacLeod, Harriet Benton, and Clydebank master carpenter Ewan "
        "MacAllister with St. Mark linked live on speaker, I watch Caledonian Arts Trust chair Dr. Fiona "
        "Campbell inspect Ewan's BECTU Scottish crew roster and lay down her final statutory terms: automatic "
        "simultaneous release of her thirty-five-thousand-pound second tranche the instant Barclays clears "
        "two hundred twenty-six thousand conflict-free pounds ahead of June fifteenth five PM, paired with a "
        "strict Four-Block Daylight Non-Sabotage rule barring any dirty tricks against King's Theatre. Just as "
        "Owen Pritchard steps from the stalls holding a crisp handwritten note from Peter Halvorsen inviting me "
        "for twenty minutes of black coffee halfway down Lothian Road at four o'clock, I countersign Fiona's "
        "accord clean and answer both rooms straight: "
        '"Stamp this Clydebank Local Timber and Four-Block Daylight Accord across Edinburgh, London, and '
        "New York right now, Dr. Campbell. Twenty-one thousand pounds for Ewan MacAllister's Scottish Sitka "
        "spruce deck and union riggers, revising June fifteenth cleanly to two hundred sixty-one thousand; "
        "your thirty-five-thousand-pound Caledonian second tranche locked for automatic release the second we "
        "clear two hundred twenty-six thousand conflict-free pounds before June fifteenth five PM; and zero "
        "sabotage against King's Theatre four blocks south because we beat Peter Halvorsen on stagecraft, not "
        "alley tricks. And yes, Owen, tell Halvorsen four o'clock in the corner window cafe on Lothian Road "
        'suits me fine; Hannah Doyle sits two tables over in plain sight so zero secrets enter our ledger."'
    )
    script168 = "\n".join([
        "INT. ROYAL LYCEUM THEATRE EDINBURGH - MAINSTAGE - AFTERNOON",
        "",
        "2:00 PM BST. Warm amber work-lights reveal the 650-seat red-and-gold auditorium. Dr. Fiona Campbell signs Ewan MacAllister's BECTU roster atop a trestle table beside Julian, Tessa, Daniel, Hannah, Callum, Gareth, Moira, and Harriet as St. Mark listens on speaker.",
        "",
        "FIONA",
        f"""Six contracted Scottish BECTU riggers and locally milled Sitka spruce at twenty-one thousand flat: Caledonian Arts Trust certifies your Scottish-crew rider satisfied cleanly. Here are my exact two statutory rails for our remaining thirty-five thousand pounds, Julian: first, automatic simultaneous wire the instant Barclays certifies two hundred twenty-six thousand conflict-free pounds before June fifteenth five PM, reaching your audited two-hundred-sixty-one-thousand total; second, a binding Four-Block Daylight Non-Sabotage rule barring any interference with King's Theatre's load-in or press. Exceptions strictly verified Scottish timber force majeure or unanimous written extension signed by Moira, Harriet, and myself. {sc("M", "person_or_agent", "npc_fiona", 50, {"emotional": "startled_unsentimental_respect -> crisp_statutory_partnership", "knowledge_gained": "Certified Clydebank Scenic Co-Op's BECTU Scottish crew roster fulfilling Caledonian's rider"}, "Fiona Campbell certified Clydebank's Scottish union crew and locked her £35K simultaneous-release rails")}""",
        "",
        "From the velvet stalls, Sunday Times correspondent Owen Pritchard climbs three apron steps holding a plain folded cream card.",
        "",
        "OWEN",
        "Before you cap your pens, Julian: Peter Halvorsen walked off the King's Cross train at noon to walk King's Theatre four blocks down Lothian Road. He handed me this unsealed note in the lobby asking for twenty minutes of black coffee at four o'clock in plain public view.",
        "",
        "JULIAN",
        "Stamp this Clydebank Local Timber and Four-Block Daylight Accord across Edinburgh, London, and New York right now, Dr. Campbell. Twenty-one thousand pounds for Ewan MacAllister's Scottish Sitka spruce deck and union riggers, revising June fifteenth cleanly to two hundred sixty-one thousand; your thirty-five-thousand-pound Caledonian second tranche locked for automatic release the second we clear two hundred twenty-six thousand conflict-free pounds before June fifteenth five PM; and zero sabotage against King's Theatre four blocks south because we beat Peter Halvorsen on stagecraft, not alley tricks. And yes, Owen, tell Halvorsen four o'clock in the corner window cafe on Lothian Road suits me fine; Hannah Doyle sits two tables over in plain sight so zero secrets enter our ledger.",
        "",
        "Fiona Campbell countersigns cleanly beside Gareth Price, Moira MacLeod, and Ewan MacAllister's thick ink.",
        "",
        "FIONA",
        f"""Accord executed at two-oh-eight PM. Put seventy-one thousand five hundred clean pounds beside your existing one hundred fifty-four thousand five hundred before June fifteenth five o'clock, Julian, and my thirty-five thousand lands in the same hour. {sc("N", "rule_or_effect", "trg_clydebank_scottish_timber_escrow_pact", 100, {"name": "The Clydebank Local Timber & Four-Block Daylight Accord", "activation_status": "active", "condition": "Binds the Co-Op, Clydebank Scenic & Rigging Co-Op (Ewan MacAllister), Royal Lyceum, and Caledonian Arts Trust (Dr. Fiona Campbell): commits the Co-Op to mill Daniel's modular Sitka spruce twin-bill deck wholly inside Scotland with contracted Scottish BECTU union crew for an audited £21,000 (cutting £7,000 off Lothian Stage Freight's £28,000 penalty and revising June 15's total ceiling to £261,000), locks Dr. Fiona Campbell's £35,000 Second-Tranche grant for automatic simultaneous release ONLY when Barclays reaches £226,000 conflict-free (£261,000 total) before June 15 5:00 PM BST, and enforces a strict Four-Block Daylight Non-Sabotage rule barring any Co-Op interference with King's Theatre's technical load-in or press notices.", "exceptions": ["Verified Scottish Forestry timber supply force majeure certified by Clydebank Co-Op and Royal Lyceum technical director", "Unanimous written extension ratified jointly by Fiona Campbell, Moira MacLeod, and Harriet Benton"], "hard_invariants": ["Forbids hidden sub-contracting to Lothian Stage Freight, non-union Scottish wage cuts, or retaliatory dirty tricks against Peter Halvorsen's King's Theatre crew"], "intensity_driver": "226k_cash_threshold_gating_35k_caledonian_second_tranche_before_june_15_5pm", "cooldown_or_timer_hours": 435.0}, "Planted trg_clydebank_scottish_timber_escrow_pact on the Royal Lyceum stage locking Fiona Campbell's £35K simultaneous release and Four-Block Non-Sabotage rule", trigger_id="trg_clydebank_scottish_timber_escrow_pact", targets=["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"])}""",
        "",
        "HANNAH",
        "Four o'clock on Lothian Road, two tables over with my corner-signed notebook open. Just do not let Chicago charm you into turning August into a two-director ego contest, Julian.",
        "",
        "SIMONE (V.O.)",
        "And remind Peter Halvorsen while you drink that coffee: St. Mark just crossed ninety-two-point-one percent for Sunday!",
    ])

    beat168 = {
        "turn_metadata": {
            "beat_id": 168,
            "scene_title": "The Clydebank Accord and Four Blocks South",
            "location_id": "royal_lyceum_edinburgh",
            "in_world_timestamp": "2027-05-28T13:00:00Z",
            "in_world_day_label": "Friday, May 28, 2027 | 2:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 22 hours 30 minutes",
            "calendar_check": "Advances monotonically +1d 22h 30m from Beat 167 (Wed May 26 14:30:00Z -> Fri May 28 13:00:00Z; Friday 2:00 PM BST Edinburgh).",
            "why_cut_here": "Plants New Trigger #2 (trg_clydebank_scottish_timber_escrow_pact) locking Fiona Campbell's £35K simultaneous-release rail at £226K (£71.5K net cash needed) + Four-Block Non-Sabotage invariant, and sets up the razor-sharp 4:00 PM daylight confrontation with Peter Halvorsen.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Tessa want Fiona Campbell's £35K locked onto Clydebank's £21K Scottish timber build; Fiona demands strict £226K simultaneous verification and zero sabotage against King's Theatre.",
                    "what_if_they_fail": "Falling one pound short of £226,000 by June 15 5 PM leaves Fiona's £35K legally frozen, collapsing the £261K threshold.",
                    "why_now": "2:00 PM Friday May 28, 18 days to June 15, two hours before Peter Halvorsen waits down Lothian Road.",
                },
                "value_charge_flip": "caledonian_grant: conditional_uncertainty -> ironclad_226k_simultaneous_gate",
                "active_opposition_and_clock": "18 days to June 15 £226,000 cash threshold (£71,500 needed to unlock Fiona's £35K -> £261K); 2 hours to Halvorsen coffee.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Securing Fiona's Scottish-crew certification trims the mountain to £71,500 net cash, yet sets a razor-unforgiving £226,000 simultaneous wall while Peter Halvorsen stands four blocks away. SHOULD: Lock the Clydebank Accord cleanly and face Halvorsen in broad daylight with Hannah as open witness.",
            "pressure_and_dilemma": "Meet Peter Halvorsen in daylight without slipping back into Beat 1's Svengali rivalry, while racing to raise £71,500 in 18 days.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone backs Julian live from Manhattan as St. Mark climbs to 92.1%.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Open union minutes enforced across Edinburgh and New York simultaneously.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Revised audited total stands at £261,000 (£154.5K locked + £35K Fiona pending £71.5K clean cash).",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Hannah Doyle enforces accountability directly beside Julian via Beat 124's corner-signed notebook.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Holds cleanly while Barclays prepares to verify incoming June tranches.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "Revised local Scottish timber rebuild lowers gap from £113,500 to £106,500 (£71,500 net cash ahead of Fiona's £35K).",
                },
                {
                    "trigger_id": "trg_weiss_fourteen_day_broadway_cure",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_simone", "npc_naomi", "npc_rafael", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Week 26 Broadway advance climbs to 92.1% ahead of Sunday May 30's 91.0% checkpoint.",
                },
            ],
            "who_knows_what": {
                "npc_fiona": {
                    "knows": [
                        "Ewan MacAllister's Clydebank Co-Op meets her Scottish technical crew rider cleanly at £21,000",
                        "Caledonian's £35,000 Second Tranche is bound for automatic release ONLY when Barclays clears £226,000 before June 15 5:00 PM BST",
                        "Julian accepted the Four-Block Non-Sabotage Clause without hesitation",
                    ],
                    "falsely_believes": [
                        "Clearing £71,500 over eighteen days with Royal Lyceum box office opening next week looks firmly within reach",
                    ],
                    "hides": [
                        "Genuine Scottish satisfaction watching this Co-Op fight cleaner than Mayfair at every turn",
                    ],
                    "must_not_know": [
                        "That Alistair Finch's June 4 King's Theatre gala push and a municipal rigging bond will strip £14,000 off their final margin on June 14",
                    ],
                    "nested_tom": [
                        "Fiona believes Julian meeting Peter Halvorsen openly with Hannah Doyle two tables over proves zero backroom vanity remains",
                    ],
                },
            },
            "cause_and_effect": "Ewan MacAllister's £21K Scottish Sitka spruce quote solves Lothian Stage Freight -> Because of that, Dr. Fiona Campbell signs New Trigger #2 (trg_clydebank_scottish_timber_escrow_pact) locking £35K to the exact £226K threshold and non-sabotage rule -> Irreversible consequence: Julian accepts Peter Halvorsen's 4:00 PM Lothian Road coffee invitation in open daylight with Hannah Doyle as witness.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Forbids Julian from speaking to Peter Halvorsen out of melodramatic suspicion.",
                    "original_chosen_reaction": "Volunteers to sit two tables over with Beat 124's corner-signed notebook and warns Julian bluntly not to turn August into a two-director ego contest.",
                    "new_light_reframe": "Keeps the theme of ego vs. shared craft razor-sharp without policing Julian like a child.",
                    "voice_fingerprint_check": "Dry, piercing London-peer candor ('do not let Chicago charm you into turning August into a two-director ego contest, Julian').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp, electric focus standing on the historic Royal Lyceum timber knowing Peter Halvorsen waits four blocks down Lothian Road.",
                    "whole_life_pressure": "18 days to raise £71,500 clean cash; Sunday Week 26 cure test looming in New York.",
                    "sensory_perceptions": {
                        "sight": "Red-and-gold Lyceum tiers rising above Ewan's fresh signatures and Owen's folded cream card.",
                        "hearing": "Simone's bright 92.1% update crackling cleanly off the stage trestle.",
                        "touch_and_kinesthetics": "Crisp cream card edge resting flat between two fingers.",
                        "smell": "Old Scottish theater timber and rain-washed wool.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 45 listening to Peter Halvorsen's double silver pen-click from Row Six during St. Mark's Sunday matinee."],
                    "emotions": {
                        "surface_emotion": "steady_curious_command",
                        "hidden_underlying_emotion": "eager_to_test_his_own_growth_opposite_halvorsen_without_old_vanity",
                    },
                    "needs": ["Meet Peter Halvorsen openly at 4:00 PM on Lothian Road and read whatever counter-move Alistair Finch is preparing next"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Watchful peer guardianship knowing how easily two brilliant directors can slip back into private chess.",
                    "whole_life_pressure": "Starts Week 7 Deputy Monday May 31; needs to finalize Edinburgh accommodation flats for Callum and herself.",
                    "sensory_perceptions": {
                        "sight": "Fiona Campbell capping her fountain pen beside Ewan MacAllister's broad hand.",
                        "hearing": "Owen Pritchard relaying Halvorsen's unsealed note with crisp Fleet Street dryness.",
                        "touch_and_kinesthetics": "Beat 124's stitched notebook tucked securely inside her trench coat pocket.",
                        "smell": "Stage wood and damp Edinburgh stone.",
                        "taste": "Dry coffee.",
                    },
                    "triggered_memories": ["Beat 101 slamming her hand flat over Julian's notebook in Sloane Square to stop an anonymous leak."],
                    "emotions": {
                        "surface_emotion": "crisp_unsentimental_alertness",
                        "hidden_underlying_emotion": "quiet_respect_that_julian_asked_her_to_sit_in_plain_sight_without_prompting",
                    },
                    "needs": ["Witness the 4:00 PM Lothian Road coffee cleanly so zero backroom narrative ever sticks"],
                    "intentions": "Walk four blocks down Lothian Road beside Julian and sit two tables away with a cup of tea.",
                    "internal_monologue": "He invited me into the cafe before I even had to ask. Good. Let us hear what Chicago's sharpest shark actually wants four blocks south.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Calm, genuinely intrigued anticipation awaiting Julian in the sunlit window bay halfway between both Edinburgh theaters.",
                    "whole_life_pressure": "Alistair Finch just flew north to wine Edinburgh's municipal sponsors and corporate patrons ahead of June.",
                    "sensory_perceptions": {
                        "sight": "Lothian Road buses gliding past between King's Theatre and the Royal Lyceum.",
                        "hearing": "Porcelain cups clinking in the warm stone corner cafe.",
                        "touch_and_kinesthetics": "Beat 45 silver pen set deliberately flat beside his saucer without clicking.",
                        "smell": "Fresh espresso and Scottish shortbread.",
                        "taste": "Dark Americano.",
                    },
                    "triggered_memories": ["Beat 46 telling Julian on St. Mark's stage: 'Good luck surviving Tuesday night when the myth is no longer standing in front of you.'"],
                    "emotions": {
                        "surface_emotion": "urbane_razor_poise",
                        "hidden_underlying_emotion": "genuine_professional_respect_mixed_with_cold_doubt_that_a_coop_can_survive_finchs_june_machine",
                    },
                    "needs": ["Measure Julian face-to-face and deliver one clean sporting warning about Alistair Finch's June squeeze"],
                    "intentions": "Set his silver pen flat without clicking once and speak wholly as an equal.",
                    "internal_monologue": "Four blocks between thirteen hundred velvet seats and six hundred fifty bare boards. Let us see if Julian Kaczmarek still flinches at a silver pen, or if he truly outgrew both of us.",
                    "offscreen_activity": "Claims a bright window table halfway down Lothian Road and orders two black coffees ahead of Julian's 4:00 PM arrival.",
                },
            ],
        },
        "screenplay_beat": {"script": script168},
        "player_handoff": {
            "active_dilemma": "trg_clydebank_scottish_timber_escrow_pact locks Fiona Campbell's £35K onto an exact £226K cash gate before June 15; two hours from now, Peter Halvorsen waits halfway down Lothian Road.",
            "prompt": "Walk down Lothian Road at 4:00 PM BST with Hannah Doyle two tables over and sit directly opposite Peter Halvorsen and his Beat 45 silver pen.",
        },
    }

    return [(p165, beat165), (p166, beat166), (p167, beat167), (p168, beat168)]


def build_chunk_13_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 169-172: Four Blocks Down Lothian Road (Peter Halvorsen & Beat 45 Silver Pen), Week 26 92.4% Half-Cure, Lyceum 48% Advance & Finch's Sleeper Train, Week 27 93.8% Expiring trg_weiss_fourteen_day_broadway_cure."""

    # =========================================================================
    # BEAT 169: Fri May 28, 2027 - 15:00:00Z (+2h 00m from Beat 168; 4:00 PM BST)
    # Corner Window Cafe, Lothian Road, Edinburgh (halfway between Royal Lyceum
    # and King's Theatre).
    # CROSS-SEASON CALLBACK CLIMAX (Beat 45 Silver Pen!):
    #   - Peter Halvorsen sets his Beat 45 silver pen flat beside his saucer
    #     WITHOUT clicking it once; Hannah Doyle sits visibly two tables over
    #     with Beat 124's corner-signed notebook.
    #   - Zero cartoonishness: sharp adult intellectual duel between commercial
    #     scale/velvet protection vs. un-caged shared craft & ownership.
    #   - Halvorsen drops one icy, sporting warning about Alistair Finch's
    #     June corporate/municipal squeeze before June 15.
    # =========================================================================
    p169 = (
        "Two hours later on Friday afternoon, May 28, at 4:00 PM BST in the bright stone corner cafe halfway "
        "down Lothian Road between our Royal Lyceum and Alistair Finch's King's Theatre, with Hannah Doyle "
        "sitting visibly two tables away over Earl Grey and Beat One-Twenty-Four's corner-signed notebook so "
        "zero backroom rumors ever touch this street, I sit opposite Peter Halvorsen as he lays his familiar "
        "Beat Forty-Five silver pen completely flat beside his porcelain saucer without clicking it once. "
        "Listening coolly as Halvorsen praises Rafael's Schedule Six catch, admits Alistair Finch's West End "
        "boilerplate irritated him too, and then presses his razor-sharp counter-argument that thirteen hundred "
        "velvet commercial seats survive a bad Tuesday while fragile bare-boards co-ops bleed out over a four-"
        "tenths Broadway dip, I meet his steady Chicago gaze without preaching or reaching for a single cheap "
        "slogan: "
        '"Nice touch leaving that silver pen unclicked beside your saucer, Peter; November\'s Row Six feels '
        "like a decade ago. Hear me plain without theater sermons: you are dead right that thirteen hundred "
        "velvet seats cushion a soft Tuesday, and you are right that watching Broadway slip to eighty-nine-"
        "point-six percent while my own savings sit locked until September hurts like hell. Still, look at "
        "what happened last week when you priced our company in daylight: Claire kept her union desk, Naomi "
        "kept Chicago AND Edinburgh, and Rafael turned down triple scale because five people actually own our "
        "floor when I walk out of the room. Enjoy King's Theatre four blocks south, Peter; we signed a Four-"
        "Block Non-Sabotage rule two hours ago, so we will meet you strictly on opening-night craft. Now tell "
        'me straight why you really asked for twenty minutes of black coffee."'
    )
    script169 = "\n".join([
        "INT. LOTHIAN ROAD CORNER CAFE, EDINBURGH - LATE AFTERNOON",
        "",
        "4:00 PM BST. Pale Scottish light cuts past stone window frames. Two tables over, Hannah Doyle reads calmly beside Beat 124's stitched notebook. Across narrow oak, Peter Halvorsen sets his Beat 45 silver pen flat beside his saucer without clicking it once.",
        "",
        "HALVORSEN",
        "Relax, Julian, the pen stays quiet today. Tell Rafael he earned my respect catching Schedule Six; Alistair tucked that billing rider into page thirty-four without mentioning it. Still, stop mistaking moral beauty for gravity. Thirteen hundred commercial seats absorb three rainy Tuesdays cleanly; your bare-boards republic slipped four-tenths in New York and Weiss nearly tore forty-five grand out of your chest.",
        "",
        "JULIAN",
        "Nice touch leaving that silver pen unclicked beside your saucer, Peter; November's Row Six feels like a decade ago. Hear me plain without theater sermons: you are dead right that thirteen hundred velvet seats cushion a soft Tuesday, and you are right that watching Broadway slip to eighty-nine-point-six percent while my own savings sit locked until September hurts like hell. Still, look at what happened last week when you priced our company in daylight: Claire kept her union desk, Naomi kept Chicago AND Edinburgh, and Rafael turned down triple scale because five people actually own our floor when I walk out of the room. Enjoy King's Theatre four blocks south, Peter; we signed a Four-Block Non-Sabotage rule two hours ago, so we will meet you strictly on opening-night craft. Now tell me straight why you really asked for twenty minutes of black coffee.",
        "",
        "Halvorsen lets out a low, genuinely appreciative laugh, glancing once past Julian toward Hannah Doyle two tables away.",
        "",
        "HALVORSEN",
        f"""Hannah guarding the ledger over Earl Grey, and a Non-Sabotage clause with Fiona Campbell? You truly buried that brass lighter, Julian. I came north to direct Martin Hargrave against a worthy rival four blocks away, not an empty house whose escrow collapsed. Fair sporting warning: Alistair never stops at freight. Watch your Scottish corporate pledges and city rigging paperwork before June fifteenth; he booked an August fourth West End press gala and is dining half of Edinburgh's sponsors this week. {sc("M", "person_or_agent", "npc_halvorsen", 50, {"emotional": "candid_unsentimental_realism -> sporting_respectful_rivalry", "social_relational": "delivered_clean_sporting_warning_about_finchs_june_sponsor_and_municipal_pressure"}, "Peter Halvorsen gave Julian an honest daylight warning because he wants to compete onstage rather than win by default")}""",
        "",
        "Halvorsen slips his unclicked silver pen smoothly back into his wool jacket and stands.",
        "",
        "HALVORSEN",
        "Clear two hundred sixty-one thousand by June fifteenth, Julian. I would hate to open four blocks south against a ghost light.",
        "",
        "Hannah sets her teacup down cleanly as the cafe door chimes behind Halvorsen, leaning two inches across toward Julian.",
        "",
        "HANNAH",
        "Well. Even Peter Halvorsen hates Alistair Finch's offstage shortcuts. Catch your Heathrow flight tomorrow morning, Julian; first we bury Ronald Weiss Sunday night at St. Mark, then we guard every Scottish penny through June fifteenth.",
    ])

    beat169 = {
        "turn_metadata": {
            "beat_id": 169,
            "scene_title": "Four Blocks Down Lothian Road",
            "location_id": "lothian_road_cafe",
            "in_world_timestamp": "2027-05-28T15:00:00Z",
            "in_world_day_label": "Friday, May 28, 2027 | 4:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours",
            "calendar_check": "Advances monotonically +2h from Beat 168 (Fri May 28 13:00:00Z -> Fri May 28 15:00:00Z; Friday 4:00 PM BST Edinburgh).",
            "why_cut_here": "Pays off Beat 45's iconic silver pen callback in a prestige-TV adult duel between Peter Halvorsen and Julian in plain sight of Hannah Doyle, contrasting velvet commercial cushioning against un-caged ensemble ownership while planting Halvorsen's foreshadowing warning about Finch's June corporate/municipal squeeze.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Halvorsen wants to test whether Julian truly outgrew his Svengali ego and warn him cleanly so August is a real stagecraft fight; Julian wants Halvorsen's real motive in daylight.",
                    "what_if_they_fail": "Ignoring Halvorsen's warning about Finch's June sponsor/municipal play leaves the Co-Op blindside-hit right before June 15.",
                    "why_now": "4:00 PM Friday May 28, two hours after locking the Clydebank Accord and 18 days from June 15.",
                },
                "value_charge_flip": "rivalry_register: personal_november_vendetta -> razor_respectful_philosophical_duel",
                "active_opposition_and_clock": "18 days to June 15 £226K cash gate; Finch dining Edinburgh corporate sponsors ahead of June; 48 hours to Sunday Week 26 cure.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Commercial scale really DOES offer cushion that bare-boards democracy lacks, AND Alistair Finch is already targeting Scottish corporate pledges and city rigging rules. SHOULD: Beat commercial scale strictly on clean craft and verified arithmetic without turning into Finch.",
            "pressure_and_dilemma": "Race back to New York to close Week 26 above 91.0% while shielding Edinburgh's remaining £71,500 cash sprint from Finch's sponsor dining rooms.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian flies back to New York tomorrow clean and wholly transparent.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Halvorsen explicitly tests the philosophical premise of the open-ledger Co-Op against commercial capitalization.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Halvorsen warns Julian directly that Finch's August 4 press gala is already pressuring Edinburgh corporate sponsors.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Hannah Doyle witnesses the Lothian Road meeting openly with Beat 124's stitched notebook.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Julian acknowledges openly how hard September's £35K lock-up bites without blaming anyone.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "Halvorsen confirms Rafael's daylight refusal cleanly ended poaching and shifts battle squarely to June 15 solvency.",
                },
                {
                    "trigger_id": "trg_weiss_fourteen_day_broadway_cure",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_simone", "npc_naomi", "npc_rafael", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "48 hours to Sunday May 30's Week 26 >=91.0% test.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "Four-Block Non-Sabotage Clause invoked aloud directly to Halvorsen; Halvorsen foreshadows city rigging paperwork targeting Clydebank's route.",
                },
            ],
            "who_knows_what": {
                "npc_halvorsen": {
                    "knows": [
                        "Julian signed a Four-Block Non-Sabotage rule with Fiona Campbell and brought Hannah Doyle as open witness",
                        "He warned Julian honestly about Alistair Finch's August 4 press gala and Edinburgh sponsor/municipal squeeze",
                    ],
                    "falsely_believes": [
                        "Julian and Tessa might still find enough Scottish corporate money to absorb Finch's municipal bond",
                    ],
                    "hides": [
                        "Genuine artistic excitement at the prospect of competing head-to-head four blocks apart on Lothian Road",
                    ],
                    "must_not_know": [
                        "That Kenneth Hargrave's solicitor is quietly searching Martin Hargrave's 1972 Edinburgh charter for an unexercised educational trust clause",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Julian will never use a dirty trick even when Alistair Finch corners him on June 14",
                    ],
                },
            },
            "cause_and_effect": "Halvorsen leaves an open coffee invitation after Beat 168's Clydebank Accord -> Because of that, Julian meets him in daylight with Hannah Doyle two tables over beside Beat 45's unclicked silver pen -> Irreversible consequence: the rivalry transforms into a pure craft-vs-scale duel as Halvorsen warns Julian of Finch's impending June sponsor and city-rigging pincer.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Twirls his mustache and gloats that Alistair Finch is going to bankrupt the Co-Op.",
                    "original_chosen_reaction": "Sets his Beat 45 silver pen flat without clicking, speaks candidly as an artist irritated by Finch's Schedule Six, and warns Julian cleanly because he wants to beat him onstage, not on a technicality.",
                    "new_light_reframe": "Makes Halvorsen one of the sharpest prestige-TV rivals in the entire three-season arc.",
                    "voice_fingerprint_check": "Dry, cultured Chicago-to-West-End steel ('I would hate to open four blocks south against a ghost light').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected calm seeing Beat 45's silver pen lie unclicked on porcelain—registering how completely November's insecurity vanished.",
                    "whole_life_pressure": "Morning Heathrow connection back to New York tomorrow; 18 days to raise £71,500 clean cash.",
                    "sensory_perceptions": {
                        "sight": "Silver pen resting motionless beside white porcelain and Lothian Road rain clearing outside.",
                        "hearing": "Soft cafe china and Halvorsen's measured baritone.",
                        "touch_and_kinesthetics": "Warm ceramic coffee cup between steady palms.",
                        "smell": "Fresh espresso and damp Edinburgh sandstone.",
                        "taste": "Bitter black roast.",
                    },
                    "triggered_memories": ["Beat 45 standing behind Claire's lighting console listening to that exact silver pen click twice on Cue Forty-Two."],
                    "emotions": {
                        "surface_emotion": "cool_unhurried_parity",
                        "hidden_underlying_emotion": "sharp_tactical_alertness_at_halvorsens_warning_about_city_rigging_and_sponsors",
                    },
                    "needs": ["Return to New York for Sunday's Week 26 cure close and mobilize Royal Lyceum advance sales + capped subscribers before Finch tightens Edinburgh"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Dry, keen satisfaction observing Julian handle Halvorsen with zero ego posture or defensive swagger.",
                    "whole_life_pressure": "Takes the Week 7 Rotating Lead Deputy gavel Monday May 31 while coordinating Royal Court's Edinburgh tech prep.",
                    "sensory_perceptions": {
                        "sight": "Halvorsen striding out past the steamed cafe window toward King's Theatre.",
                        "hearing": "The brass shop-bell chime above the door.",
                        "touch_and_kinesthetics": "Corner-signed notebook flat beside her teacup.",
                        "smell": "Bergamot tea and espresso.",
                        "taste": "Warm Earl Grey.",
                    },
                    "triggered_memories": ["Beat 124 signing the corner of Julian's stitched notebook on Royal Court's bare boards."],
                    "emotions": {
                        "surface_emotion": "crisp_watchful_approval",
                        "hidden_underlying_emotion": "sharp_urgency_to_warn_tessa_and_moira_about_finchs_sponsor_dinners_tonight",
                    },
                    "needs": ["Alert Tessa, Moira, and Ewan to watch municipal rigging paperwork and corporate pledges closely"],
                    "intentions": "Walk straight back to Moira MacLeod's office with Julian before his Saturday flight.",
                    "internal_monologue": "Not one click of that silver pen, and Julian did not take a single ego bait. Now let us see what Alistair Finch is actually cooking with Edinburgh's city council and corporate tables.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Smooth, ruthless Mayfair concentration dining with two Scottish corporate sponsorship chairs at the Balmoral Hotel.",
                    "whole_life_pressure": "Locking August 4 King's Theatre Press Gala tables and London critics' sleeper-train berths before June 2.",
                    "sensory_perceptions": {
                        "sight": "Embossed King's Theatre Gala menus arranged cleanly across crisp white linen.",
                        "hearing": "Low chime of Edinburgh crystal glasses.",
                        "touch_and_kinesthetics": "Smooth fountain pen resting beside a municipal compliance memo.",
                        "smell": "Roast venison and aged claret.",
                        "taste": "Dry Bordeaux.",
                    },
                    "triggered_memories": ["Beat 134 losing his composure for half a second when Julian mentioned Kenneth Hargrave visited Sloane Square."],
                    "emotions": {
                        "surface_emotion": "velvet_mayfair_charm",
                        "hidden_underlying_emotion": "icy_determination_to_force_the_coop_short_on_june_15_without_breaking_one_statute",
                    },
                    "needs": ["Pull two wavering Scottish matched-funders toward King's Theatre's gala and flag Clydebank's non-Lothian delivery route for standard municipal rigging bonding"],
                    "intentions": "Execute every June move strictly inside lawful Scottish corporate and city channels.",
                    "internal_monologue": "No cropped memos, no Philippa Shaws—strictly lawful municipal compliance and a chartered West End press gala. Let us watch Julian's noble Co-Op close June fifteenth when fourteen thousand pounds vanish overnight.",
                    "offscreen_activity": "Hosts two Scottish corporate sponsorship chairs at the Balmoral Hotel pitching King's Theatre's August 4 West End Critics Gala and queries Edinburgh municipal compliance on non-Lothian stage-freight rigging bonds.",
                },
            ],
        },
        "screenplay_beat": {"script": script169},
        "player_handoff": {
            "active_dilemma": "Peter Halvorsen left an honest sporting warning about Alistair Finch's Edinburgh corporate gala and municipal paperwork; 48 hours from now, St. Mark faces Sunday Week 26's 91.0% cure threshold.",
            "prompt": "Fly back to New York for Sunday evening May 30 at 5:30 PM EDT inside St. Mark's mezzanine as Week 26's audited gross collides with Clause Four and trg_weiss_fourteen_day_broadway_cure!",
        },
    }

    # =========================================================================
    # BEAT 170: Sun May 30, 2027 - 21:30:00Z (+2d 6h 30m from Beat 169; 5:30 PM EDT)
    # St. Mark Mezzanine Lounge, NYC + Transatlantic Link.
    # LIVE TRIGGER COLLISION PAYOFF:
    #   - Week 26 closes at 92.4% (zero discounts, zero co-lead demotions, 4/4
    #     split with Simone, Naomi, and Rafael blazing after Nadia/Owen's piece!).
    #   - COLLISION #1: Clause Four's Week 1 dip (89.6%) is EXTINGUISHED cleanly
    #     — Julian's and Martha's fees DO NOT re-freeze!
    #   - COLLISION #2: Week 1 of 2 under trg_weiss_fourteen_day_broadway_cure
    #     (>=91.0%) SATISFIED cleanly! Adds +£3,500 audited Broadway surplus
    #     (£154,500 + £3,500 = £158,000 verified; £68,000 net cash to £226,000).
    #   - Naomi Delgado passes the rotating gavel cleanly to Week 7 Deputy Hannah!
    # =========================================================================
    p170 = (
        "Two days later on Sunday evening, May 30, at 5:30 PM EDT back inside St. Mark's mezzanine lounge "
        "minutes after Sunday matinee bows, sitting beside Simone, Naomi Delgado, Rafael, Martha Rosen, Claire, "
        "and Greg Okafor linked live to Tessa Byrne, Hannah Doyle, Callum Reid, Daniel, Gareth Price, and Moira "
        "MacLeod across the Atlantic, I watch Greg stamp Week Twenty-Six's audited tally at ninety-two-point-four "
        "percent with zero discount codes and zero marquee stunts, neutralizing Clause Four's re-freeze clock "
        "cleanly AND clearing the first of Ronald Weiss's two required ninety-one-percent cure weeks while "
        "adding three thousand five hundred audited surplus pounds to Barclays escrow. Passing Peter Halvorsen's "
        "Lothian Road warning straight onto the open table as Week Six Deputy Naomi hands the gavel cleanly to "
        "Hannah Doyle for Week Seven, I keep every eye locked on the exact sixteen-day math left: "
        '"Ninety-two-point-four percent across four shows for Naomi and four nights for Simone, zero discount '
        "codes, and Rafael walking back onto that porch like Schedule Six never touched him. Greg, log both "
        "collisions cleanly: Week Twenty-Five's eighty-nine-point-six dip is extinguished so Clause Four does "
        "NOT freeze fees tomorrow, AND Week One of Ronald Weiss's fourteen-day cure clears ninety-one percent "
        "by one-point-four points. Adding three thousand five hundred surplus lifts verified escrow to one "
        "hundred fifty-eight thousand, leaving sixty-eight thousand clean pounds to reach two hundred twenty-six "
        "thousand and unlock Dr. Fiona Campbell's thirty-five thousand. Week Seven belongs to Hannah Doyle "
        "tomorrow; Wednesday we check Royal Lyceum's seventy-two-hour box-office launch in London, and watch "
        'Edinburgh corporate pledges closely because Halvorsen warned us Alistair Finch is not done."'
    )
    script170 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - EARLY EVENING",
        "",
        "5:30 PM EDT. Warm sunset light hits St. Mark's walnut table. Greg Okafor stamps Week Twenty-Six's 92.4% sheet beside Julian, Simone, Naomi Delgado, Rafael, Martha, and Claire as Royal Court and Moira MacLeod watch live on screen.",
        "",
        "GREG",
        f"""Audited Week Twenty-Six close at St. Mark: ninety-two-point-four percent paid capacity across full four-and-four co-lead parity, zero flash discounting. Clause Four's two-week re-freeze clock resets cleanly to zero effective five-thirty-one PM, and Week One of Ronald Weiss's Fourteen-Day Cure Compact satisfies ninety-one-point-zero cleanly! {sc("N", "rule_or_effect", "trg_transatlantic_coop_guild_charter", 50, {"activation_status": "active", "intensity_level": "week_26_92_4pct_extinguished_week_25_clause_four_refreeze_threat"}, "St. Mark Week 26 closed at 92.4%, extinguishing Clause Four's two-week re-freeze threat")}""",
        "",
        "MARTHA",
        f"""Ronald Weiss's counsel just acknowledged Week One cured on email, Julian, AND post-floor Broadway surplus clears three thousand five hundred audited pounds straight into Barclays tomorrow morning! That lifts our verified total from one hundred fifty-four thousand five hundred to one hundred fifty-eight thousand pounds, leaving sixty-eight thousand clean pounds needed before June fifteenth to unlock Fiona Campbell's thirty-five thousand! {sc("W", "group_or_faction", "grp_production_equity", 50, {"resources": "158000_verified_after_week_26_3500_surplus_leaving_68000_cash_needed_to_hit_226k_and_unlock_35k_fiona"}, "Week 26 92.4% close added £3,500 audited Broadway surplus lifting verified funds to £158,000")}""",
        "",
        "JULIAN",
        "Ninety-two-point-four percent across four shows for Naomi and four nights for Simone, zero discount codes, and Rafael walking back onto that porch like Schedule Six never touched him. Greg, log both collisions cleanly: Week Twenty-Five's eighty-nine-point-six dip is extinguished so Clause Four does NOT freeze fees tomorrow, AND Week One of Ronald Weiss's fourteen-day cure clears ninety-one percent by one-point-four points. Adding three thousand five hundred surplus lifts verified escrow to one hundred fifty-eight thousand, leaving sixty-eight thousand clean pounds to reach two hundred twenty-six thousand and unlock Dr. Fiona Campbell's thirty-five thousand. Week Seven belongs to Hannah Doyle tomorrow; Wednesday we check Royal Lyceum's seventy-two-hour box-office launch in London, and watch Edinburgh corporate pledges closely because Halvorsen warned us Alistair Finch is not done.",
        "",
        "NAOMI",
        f"""Week Six Deputy closes ninety-two-point-four clean, Hannah! Your gavel Monday morning; hold London sharp while Rafael, Simone, and I finish burying Ronald Weiss next Sunday June sixth! {sc("N", "rule_or_effect", "trg_weiss_fourteen_day_broadway_cure", 50, {"activation_status": "firing", "intensity_level": "week_one_of_two_satisfied_at_92_4pct_sunday_june_6_final_cure_gate"}, "Week 26 92.4% cleared Week 1 of 2 under trg_weiss_fourteen_day_broadway_cure")}""",
        "",
        "HANNAH (ON SCREEN)",
        f"""Gavel accepted cleanly, Naomi. Moira opens Royal Lyceum early public ticket sales at nine AM tomorrow, and Gareth is already reviewing Ewan MacAllister's Edinburgh city delivery permits so Finch cannot slip a surprise under our deck. {sc("M", "person_or_agent", "npc_hannah", 50, {"social_relational": "assumed_week_seven_rotating_lead_deputy_gavel_from_naomi_delgado", "emotional": "crisp_watchful_approval -> taut_strategic_readiness"}, "Hannah Doyle took the Week 7 Deputy gavel ahead of Royal Lyceum's box-office launch")}""",
        "",
        "RAFAEL",
        "Sixteen days left, everybody. Ninety-two-point-four felt good; next Sunday we push past ninety-three and put Weiss's clawback in the ground for good.",
    ])

    beat170 = {
        "turn_metadata": {
            "beat_id": 170,
            "scene_title": "Ninety-Two Point Four: Half the Cure",
            "location_id": "st_mark_mezzanine_lounge",
            "in_world_timestamp": "2027-05-30T21:30:00Z",
            "in_world_day_label": "Sunday, May 30, 2027 | 5:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 6 hours 30 minutes",
            "calendar_check": "Advances monotonically +2d 6h 30m from Beat 169 (Fri May 28 15:00:00Z -> Sun May 30 21:30:00Z; Sunday 5:30 PM EDT / 10:30 PM BST).",
            "why_cut_here": "Pays off two live trigger collisions cleanly: Week 26's 92.4% close extinguishes Clause Four's re-freeze threat AND satisfies Week 1 of 2 under trg_weiss_fourteen_day_broadway_cure (+£3,500 -> £158,000 verified), while passing Week 7 Deputy to Hannah Doyle ahead of Royal Lyceum's box-office launch.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Co-Op wants Week 26 >=91.0% to block Clause Four's re-freeze and cut Weiss's Cross-Default window in half.",
                    "what_if_they_fail": "One more week below 90.0% would freeze Julian's fees while £35K stays locked and hand Weiss £45,000 Monday morning.",
                    "why_now": "5:30 PM Sunday May 30, Week 26 final box-office audit with 16 days to June 15.",
                },
                "value_charge_flip": "cross_default_panic: acute_89_6pct_bleed -> disciplined_92_4pct_counterpunch",
                "active_opposition_and_clock": "7 days to Sunday June 6 final 91.0% Weiss cure gate; 16 days to June 15 £226K cash gate (£68,000 left).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Beating 91.0% once saves fees and halves Weiss's clawback, yet £68,000 clean cash still separates them from Fiona's £35K while Finch works Edinburgh's corporate rooms. SHOULD: Convert Wednesday's Royal Lyceum public ticket launch and next Sunday's Week 27 close into verified sterling.",
            "pressure_and_dilemma": "Sustain Broadway's rebound for seven more days without fatigue while closing £68,000 across Scotland and London in sixteen days.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian returned cleanly from Edinburgh supporting Simone and Naomi's 4/4 Broadway rebound.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "COLLISION RESOLVED: Week 26 92.4% cancels Week 25's 89.6% warning so Clause Four fees stay unfrozen.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Verified funds rise to £158,000 vs £261,000 revised total (£68,000 net cash needed to unlock Fiona's £35K).",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Naomi Delgado completes Week 6 Deputy cleanly at 92.4% and passes the gavel to Week 7 Deputy Hannah Doyle.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Avoided double squeeze by keeping Julian's Broadway fees unfrozen while his £35K stays locked until Sept 15.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "16 days left; Broadway held >=90% cleanly while Royal Lyceum public sales open Monday morning.",
                },
                {
                    "trigger_id": "trg_weiss_fourteen_day_broadway_cure",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_simone", "npc_naomi", "npc_rafael", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Week 1 of 2 (>=91.0%) SATISFIED at 92.4%; Sunday June 6 Week 27 is the final decisive cure gate.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "Verified cash climbs to £158K against £226K threshold (£68K remaining); Gareth audits Ewan's Edinburgh city delivery permits.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "St. Mark closed Week 26 at 92.4%, extinguishing Clause Four's re-freeze and clearing Week 1 of Ronald Weiss's 14-day cure",
                        "Audited surplus of £3,500 lifts verified Co-Op escrow to £158,000 (£68,000 cash left to £226K)",
                    ],
                    "falsely_believes": [
                        "Once Royal Lyceum early tickets open Monday, the remaining £68,000 will clear easily ahead of June 15",
                    ],
                    "hides": [
                        "Immense personal relief keeping both her fees unfrozen and Weiss's £45K intact through May",
                    ],
                    "must_not_know": [
                        "That Alistair Finch's August 4 West End Critics Sleeper Train Gala announcement will spook two Scottish matched-funders right before June 15",
                    ],
                    "nested_tom": [
                        "Martha believes Rafael's incandescent Week 26 performances proved Julian's no-cage gamble paid back tenfold",
                    ],
                },
            },
            "cause_and_effect": "Nadia and Owen's honest transatlantic reporting plus Rafael's daylight commitment lift St. Mark Week 26 to 92.4% -> Because of that, Clause Four resets to zero, Week 1 of trg_weiss_fourteen_day_broadway_cure clears, and £3,500 surplus pushes verified escrow to £158,000 -> Irreversible consequence: Naomi hands Week 7 Deputy to Hannah Doyle as Royal Lyceum opens public Edinburgh sales Monday morning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Boasts loudly about turning down triple scale.",
                    "original_chosen_reaction": "Stays unsentimental and forward-facing, immediately setting his sights on pushing Week 27 past 93% to bury Weiss permanently.",
                    "new_light_reframe": "Shows quiet adult maturity forged by making a costly decision cleanly.",
                    "voice_fingerprint_check": "Grounded, lean Rafael rhythm ('Ninety-two-point-four felt good; next Sunday we push past ninety-three and put Weiss's clawback in the ground').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Steady relief tempered instantly by Halvorsen's Friday warning echoing in the back of his mind.",
                    "whole_life_pressure": "16 days left to clear £68,000 net cash; Wednesday afternoon four-city Royal Lyceum box-office audit approaching.",
                    "sensory_perceptions": {
                        "sight": "Greg's bold black 92.4% stamp shining beside Martha's crisp Barclays wire slip.",
                        "hearing": "Naomi and Hannah handing off the rotating deputy gavel effortlessly across five time zones.",
                        "touch_and_kinesthetics": "Warm walnut armrest under his wrist.",
                        "smell": "Evening air off Forty-Fourth Street and strong coffee.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 149 smashing Week 23 at 93.2% to thaw Clause Four—knowing one more Sunday finishes Weiss."],
                    "emotions": {
                        "surface_emotion": "crisp_vigilant_momentum",
                        "hidden_underlying_emotion": "deep_pride_in_watching_this_ensemble_rally_without_a_single_shortcut",
                    },
                    "needs": ["Track Wednesday's 72-hour Royal Lyceum ticket launch and lock Week 27 >=91.0% on June 6"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Electric joy from a roaring Sunday matinee paired with sharp focus on Week 27.",
                    "whole_life_pressure": "Four prime evenings ahead next week; vocal rest scheduled Monday dark day.",
                    "sensory_perceptions": {
                        "sight": "Rafael smiling dryly beside Naomi's relaxed shoulders across the table.",
                        "hearing": "Martha exhaling audibly over Weiss's email.",
                        "touch_and_kinesthetics": "Warm tea mug cupped smoothly between both hands.",
                        "smell": "Chamomile steam and theater cedar.",
                        "taste": "Honey and lemon.",
                    },
                    "triggered_memories": ["Beat 164 telling Julian Rafael's spine had locked back into iron onstage."],
                    "emotions": {
                        "surface_emotion": "bright_composed_resolve",
                        "hidden_underlying_emotion": "quiet_anticipation_for_sunday_june_6_once_weiss_is_buried",
                    },
                    "needs": ["Carry Week 27 past 93% beside Naomi and Rafael so Weiss's Cross-Default dies permanently"],
                    "intentions": "Rest her voice Monday and lead Tuesday's opening night of Week 27 cleanly.",
                    "internal_monologue": "Ninety-two-point-four, zero discounts, and Clause Four dead in its tracks. One more clean week and Ronald Weiss loses his leash forever.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_moira",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Scottish excitement preparing Royal Lyceum's 9:00 AM Monday public box-office release.",
                    "whole_life_pressure": "Coordinating festival ticketing servers after Sunday's Guardian and Sunday Times comparison pieces ran across the UK.",
                    "sensory_perceptions": {
                        "sight": "Royal Lyceum's 650-seat twin-bill pricing matrix glowing cleanly on her Edinburgh desk.",
                        "hearing": "Rain tapping Princes Street roofs at 10:30 PM.",
                        "touch_and_kinesthetics": "Warm wool cardigan pulled around her shoulders.",
                        "smell": "Fresh tea and damp stone.",
                        "taste": "Shortbread and black tea.",
                    },
                    "triggered_memories": ["Beat 139 kneeling on Royal Court's raw timber touching Naomi and Simone's chalked six-inch pivot."],
                    "emotions": {
                        "surface_emotion": "keen_festival_anticipation",
                        "hidden_underlying_emotion": "delight_seeing_scottish_audiences_buzzing_about_the_four_block_duel",
                    },
                    "needs": ["Convert 72 hours of Royal Lyceum public advance sales into an audited escrow advance tranche by Wednesday afternoon"],
                    "intentions": "Open Lyceum public sales at 9:00 AM Monday and report exact cleared figures Wednesday at 4:00 PM BST.",
                    "internal_monologue": "Owen Pritchard's piece put our bare-boards twin-bill right beside Alistair Finch's velvet palace four blocks south. Watch Edinburgh's box office servers melt tomorrow at nine.",
                    "offscreen_activity": "Launches Royal Lyceum early Edinburgh public box-office sales Monday 9:00 AM BST, tracking a surge toward 48% sold in 72 hours.",
                },
            ],
        },
        "screenplay_beat": {"script": script170},
        "player_handoff": {
            "active_dilemma": "St. Mark smashed Week 26 at 92.4% (resetting Clause Four and halving Weiss's cure while lifting escrow to £158K), leaving £68K net cash to unlock Fiona's £35K in 16 days.",
            "prompt": "Join Wednesday afternoon's June 2 four-city audit as Moira MacLeod unveils Royal Lyceum's 72-hour public box-office surge — and Harriet Benton drops Alistair Finch's chartered sleeper-train ambush.",
        },
    }

    # =========================================================================
    # BEAT 171: Wed June 2, 2027 - 15:00:00Z (+2d 17h 30m from Beat 170; 4:00 PM BST / 11:00 AM EDT)
    # Royal Court Boardroom Linked Live to St. Mark & Edinburgh.
    #   - Moira MacLeod announces Royal Lyceum smashed 48% sold in 72 hours,
    #     clearing +£24,000 audited Festival box-office advance escrow
    #     (£158,000 + £24,000 = £182,000 -> £44,000 net cash left to £226K!).
    #   - FRICTION (someone_behaves_badly): Graham Whitaker cuts across the
    #     applause stiffly refusing to count one pound until sterling clears
    #     Barclays, while Harriet Benton drops Alistair Finch's counter-strike:
    #     chartered West End Critics Sleeper Train & August 4 King's Theatre
    #     Press Gala pulling corporate sponsors!
    # =========================================================================
    p171 = (
        "Nearly three days later on Wednesday morning, June 2, at 11:00 AM EDT in St. Mark's mezzanine lounge "
        "linked live to Royal Court's oak boardroom and Edinburgh's festival desk, thirteen days ahead of June "
        "fifteenth, I watch Moira MacLeod unveil seventy-two hours of Royal Lyceum public box-office returns: "
        "forty-eight percent of our August twin-bill seats sold cleanly to ordinary Scottish audiences, "
        "authorizing an audited twenty-four-thousand-pound Festival advance escrow transfer that pushes our "
        "verified ledger from one hundred fifty-eight thousand straight to one hundred eighty-two thousand. "
        "Before anyone can exhale, Graham Whitaker cuts stiffly across the applause refusing to certify a "
        "single penny until sterling settles at Barclays, AND Harriet Benton reads aloud Alistair Finch's "
        "fresh morning press blast: a chartered West End Critics Sleeper Train out of Euston for King's "
        "Theatre's August fourth Press Gala already wooing Edinburgh's corporate matched-funders. Keeping my "
        "voice crisp across all four rooms without flinching, I answer both Whitaker's rigor and Finch's "
        "glamour head-on: "
        '"Graham is dead right not to applaud until Barclays stamps twenty-four thousand pounds cleared Friday '
        "morning; keep holding our feet to charity arithmetic, Graham, because clean books are why we are still "
        "standing. Once Moira's twenty-four thousand clears, verified funds hit one hundred eighty-two thousand, "
        "leaving forty-four thousand clean pounds to unlock Fiona Campbell's thirty-five thousand in thirteen "
        "days. Let Alistair Finch charter silver sleeper trains out of Euston for corporate sponsors, Harriet; "
        "we do not need corporate hospitality tables. Tessa and Robert Gallagher open our capped-donor "
        "Transatlantic Repertory Subscriber drive today capped strictly at two thousand five hundred pounds per "
        "person so zero donor ever buys a leash, while Simone, Naomi, and Rafael bury Ronald Weiss at St. Mark "
        'this Sunday night."'
    )
    script171 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - LATE AFTERNOON",
        "",
        "4:00 PM BST / 11:00 AM EDT. Bright June light hits dark oak. Tessa, Daniel, Hannah Doyle, Callum, Gareth, Sir Malcolm, and Graham Whitaker face St. Mark (Julian, Simone, Naomi, Rafael, Martha, Greg), Moira MacLeod, and Harriet Benton live on screen.",
        "",
        "MOIRA (ON SCREEN)",
        f"""Seventy-two hours since Royal Lyceum public sales opened Monday at nine AM: forty-eight percent of your entire six-hundred-fifty-seat August twin-bill is already sold to ordinary Scottish ticket-buyers! Edinburgh International Festival hereby authorizes a verified twenty-four-thousand-pound box-office advance escrow wire straight to Royal Court's Barclays desk, lifting your ledger from one hundred fifty-eight thousand to one hundred eighty-two thousand pounds! {sc("W", "group_or_faction", "grp_production_equity", 75, {"resources": "182000_committed_after_24k_eif_lyceum_box_office_advance_leaving_44k_net_cash_to_226k"}, "Royal Lyceum 48% 72-hour public sell-through unlocked £24,000 audited EIF advance escrow lifting total to £182,000")}""",
        "",
        "Graham Whitaker raps his silver pen sharply twice against the oak, cutting dead across Tessa's relief.",
        "",
        "WHITAKER",
        f"""Sit back down, everybody! I am a chartered accountant, not a festival cheerleader! Until Moira's twenty-four thousand settles cleared inside Barclays by Friday afternoon, charity audit logs zero pounds! Stop clapping over press releases when you still need forty-four thousand sterling in thirteen days! {sc("M", "person_or_agent", "npc_whitaker", 50, {"emotional": "crisp_defensive_integrity -> brusque_fiduciary_friction"}, "Graham Whitaker cut sharply across celebration demanding cleared Barclays cash rather than projections")}""",
        "",
        "Harriet Benton holds up a glossy crimson press release straight into South Bank's camera, voice razor-cool.",
        "",
        "HARRIET (ON SCREEN)",
        f"""And read why Peter Halvorsen warned you Friday, Julian: Alistair Finch just announced a chartered West End Critics Sleeper Train out of Euston for King's Theatre's August fourth Opening Gala! He already invited two Scottish corporate matched-funders who were looking at your final twenty thousand pounds! {sc("M", "person_or_agent", "npc_harriet", 50, {"emotional": "crisp_allied_urgency -> sharp_tactical_alarm", "knowledge_gained": "Learned Alistair Finch launched a chartered West End Critics Sleeper Train Gala pulling Edinburgh corporate matched-funders"}, "Harriet Benton exposed Alistair Finch's August 4 Sleeper Train Gala targeting Scottish corporate sponsors")}""",
        "",
        "JULIAN (ON SCREEN)",
        "Graham is dead right not to applaud until Barclays stamps twenty-four thousand pounds cleared Friday morning; keep holding our feet to charity arithmetic, Graham, because clean books are why we are still standing. Once Moira's twenty-four thousand clears, verified funds hit one hundred eighty-two thousand, leaving forty-four thousand clean pounds to unlock Fiona Campbell's thirty-five thousand in thirteen days. Let Alistair Finch charter silver sleeper trains out of Euston for corporate sponsors, Harriet; we do not need corporate hospitality tables. Tessa and Robert Gallagher open our capped-donor Transatlantic Repertory Subscriber drive today capped strictly at two thousand five hundred pounds per person so zero donor ever buys a leash, while Simone, Naomi, and Rafael bury Ronald Weiss at St. Mark this Sunday night.",
        "",
        "TESSA",
        "Capped at two thousand five hundred pounds per subscriber, audited live by Graham's desk, launching at five PM across London, Edinburgh, and Manhattan! Let Finch keep his champagne sleeper car; ordinary theatergoers just bought forty-eight percent of the Royal Lyceum in three days!",
        "",
        "HANNAH",
        "Week Seven Deputy logged clean: Ewan MacAllister starts milling Scottish Sitka spruce Monday morning the second Week Twenty-Seven buries Ronald Weiss in New York!",
    ])

    beat171 = {
        "turn_metadata": {
            "beat_id": 171,
            "scene_title": "Forty-Eight Percent in Seventy-Two Hours",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-06-02T15:00:00Z",
            "in_world_day_label": "Wednesday, June 2, 2027 | 4:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "2 days 17 hours 30 minutes",
            "calendar_check": "Advances monotonically +2d 17h 30m from Beat 170 (Sun May 30 21:30:00Z -> Wed June 2 15:00:00Z; Wednesday 4:00 PM BST London / 11:00 AM EDT NYC).",
            "why_cut_here": "Pays off Edinburgh public box-office demand (+£24K -> £182K, £44K net cash left), injects authentic institutional friction via Graham Whitaker's curt audit interruption, and escalates Alistair Finch's lawful June counter-strike (West End Critics Sleeper Train Gala).",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Co-Op wants to turn Edinburgh public ticket momentum into cleared Barclays sterling; Whitaker demands zero premature celebration while Finch siphons Scottish corporate matches onto his August 4 sleeper-train gala.",
                    "what_if_they_fail": "Losing Scottish corporate matches leaves them short of £226K on June 15, freezing Fiona Campbell's £35K.",
                    "why_now": "Wednesday June 2, 13 days left before June 15 5 PM BST.",
                },
                "value_charge_flip": "box_office_surge: euphoric_24k_advance -> sober_44k_race_against_finchs_gala",
                "active_opposition_and_clock": "13 days to June 15 £226K cash gate (£44,000 left); 4 days to Sunday June 6 Week 27 Weiss cure close.",
                "someone_behaves_badly": "Graham Whitaker raps his silver pen twice across Tessa's joy and snaps brusquely that charity audit logs zero pounds until sterling physically clears Barclays.",
            },
            "core_problem": "IS: Ordinary audiences are buying the Royal Lyceum fast (+£24K), yet Alistair Finch's chartered sleeper-train gala is peeling away Edinburgh's corporate matched-funders. SHOULD: Answer Mayfair corporate patronage with capped-donor (£2,500 max) transatlantic subscribers who cannot buy editorial control.",
            "pressure_and_dilemma": "Raise £44,000 clean cash in thirteen days strictly from small capped donors and Broadway surplus while holding Week 27 >=91.0%.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone backs Julian seamlessly from Manhattan ahead of Sunday's final Weiss cure show.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Capping individual Repertory Subscribers at £2,500 protects the charter's anti-billionaire governance hard invariant.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "£24,000 EIF Lyceum advance lifts verified total to £182,000 while Finch's Sleeper Train Gala hits corporate matched-funders.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Week 7 Deputy Hannah coordinates Clydebank's Sitka spruce milling schedule in daylight.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Graham Whitaker enforces strict charity-clearing standards with zero leaks from Royal Court's board.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "13 days left; £44,000 clean cash still needed to reach £226,000 and release Fiona's £35,000.",
                },
                {
                    "trigger_id": "trg_weiss_fourteen_day_broadway_cure",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_simone", "npc_naomi", "npc_rafael", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "4 days to Sunday June 6 Week 27 >=91.0% final cure test.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "Progress reaches £182K vs £226K threshold (£44K remaining); zero sabotage against Finch's Sleeper Train press release.",
                },
            ],
            "who_knows_what": {
                "npc_whitaker": {
                    "knows": [
                        "EIF authorized £24,000 advance escrow off 48% 72-hour Royal Lyceum sales, clearing Barclays by Friday",
                        "Tessa and Robert Gallagher are opening a £2,500-capped Transatlantic Repertory Subscriber drive audited by his desk",
                    ],
                    "falsely_believes": [
                        "Scottish corporate matched-funders will still cover the last £14,000 once subscribers and Broadway surplus clear",
                    ],
                    "hides": [
                        "Quiet professional admiration that Julian backed his brusque accounting discipline instantly on camera",
                    ],
                    "must_not_know": [
                        "That Edinburgh City Council is preparing a £14,000 municipal rigging and timber-inspection bond on Clydebank's delivery route",
                    ],
                    "nested_tom": [
                        "Whitaker believes Julian Kaczmarek actually understands fiduciary caution far better than most arts directors",
                    ],
                },
            },
            "cause_and_effect": "Royal Lyceum public sales hit 48% in 72 hours unlocking £24K advance -> Because of that, verified total climbs to £182K even as Whitaker demands cleared Barclays ink and Finch's Euston Sleeper Train Gala targets Scottish corporate matches -> Irreversible consequence: the Co-Op launches a £2,500-capped public subscriber drive while racing toward Sunday June 6's final Weiss cure gate.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_whitaker",
                    "obvious_cliche_reaction": "Smiles warmly like a converted ally and claps along with Tessa.",
                    "original_chosen_reaction": "Raps his pen twice sharply against the oak and snaps that charity audit counts zero pounds until Barclays confirms cleared sterling.",
                    "new_light_reframe": "Keeps institutional gravity crisp and real—people keep their distinct temperaments even when aligned.",
                    "voice_fingerprint_check": "Stiff, exacting Threadneedle Street accountant rhythm ('I am a chartered accountant, not a festival cheerleader!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Immediate recognition clicking in as Harriet reads Finch's Sleeper Train Gala—Halvorsen's Friday Lothian Road warning just landed.",
                    "whole_life_pressure": "Four days to Sunday June 6's Week 27 cure; flying back to London Monday morning right after Sunday's tally.",
                    "sensory_perceptions": {
                        "sight": "Harriet holding Finch's crimson press card beside Graham Whitaker's stern steel spectacles.",
                        "hearing": "The sharp double rap of Whitaker's silver pen echoing over the London mic.",
                        "touch_and_kinesthetics": "Cool notepad edge beneath his forearm.",
                        "smell": "Morning Manhattan coffee and dusty sunlight.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Beat 169 Peter Halvorsen warning him over Lothian Road coffee that Alistair never stops at freight."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_focus",
                        "hidden_underlying_emotion": "fierce_gratitude_seeing_ordinary_scottish_ticket_buyers_buy_48_percent_in_three_days",
                    },
                    "needs": ["Drive the £2,500-capped subscriber launch with Robert Gallagher and clear Week 27 >=91.0% Sunday"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_whitaker",
                    "entity_type": "human",
                    "unconscious_effects": "Instinctive accountant irritation whenever theater people count un-cleared wires as cash.",
                    "whole_life_pressure": "Has a 5:30 PM Threadneedle Street client brief across town right after Royal Court's call.",
                    "sensory_perceptions": {
                        "sight": "Tessa already drafting Barclays confirmation notices beside Sir Malcolm.",
                        "hearing": "Julian immediately backing his demand for cleared ink without an ounce of ego.",
                        "touch_and_kinesthetics": "Cool silver barrel of his pen resting cleanly beside his ledger.",
                        "smell": "Polished oak and Earl Grey.",
                        "taste": "Crisp tea.",
                    },
                    "triggered_memories": ["Beat 148 admiring the statutory precision of Daniel and Julian's three-tooth Reciprocity Deed."],
                    "emotions": {
                        "surface_emotion": "brusque_fiduciary_strictness",
                        "hidden_underlying_emotion": "dry_respect_for_a_director_who_welcomes_hard_accounting",
                    },
                    "needs": ["Verify Friday's £24,000 EIF clearing and audit every capped subscriber deposit under £2,500"],
                    "intentions": "Sign off Friday's Barclays verification cleanly and hold the line on charity math.",
                    "internal_monologue": "At least Kaczmarek did not whine when I stopped the clapping. Two thousand five hundred cap per donor is clean charity governance—no billionaire strings. Let us see what clears Barclays by Monday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp, gleeful critical energy drafting his open-book endorsement of the £2,500-capped Transatlantic Repertory Subscriber drive.",
                    "whole_life_pressure": "Has an evening off-Broadway preview deadline at 10 PM.",
                    "sensory_perceptions": {
                        "sight": "His own Beat 119 Chelsea notebook open beside Tessa's subscriber link.",
                        "hearing": "Keyboard clatter in his Upper West Side study.",
                        "touch_and_kinesthetics": "Warm wool sleeves pushed up above his wrists.",
                        "smell": "Old books and strong Darjeeling tea.",
                        "taste": "Crisp tea.",
                    },
                    "triggered_memories": ["Beat 119 telling Julian outside Royal Court's stage door that London and Broadway needed a way to survive men like Finch without passing hats to billionaires."],
                    "emotions": {
                        "surface_emotion": "incandescent_critical_conviction",
                        "hidden_underlying_emotion": "deep_satisfaction_watching_ordinary_patrons_answer_finchs_sleeper_train",
                    },
                    "needs": ["Publish his open subscriber letter across London and New York arts readers before Thursday morning"],
                    "intentions": "Help mobilize £22,500 in small capped pledges before Monday clearing.",
                    "internal_monologue": "A chartered West End sleeper train versus ordinary readers capped at twenty-five hundred pounds apiece. Let us see which column fills faster by Sunday night.",
                    "offscreen_activity": "Circulates the £2,500-capped Transatlantic Repertory Subscriber drive across London, Edinburgh, and New York theater patrons alongside Tessa Byrne.",
                },
            ],
        },
        "screenplay_beat": {"script": script171},
        "player_handoff": {
            "active_dilemma": "Royal Lyceum's 48% box-office surge adds £24K (£182K verified, £44K left to £226K), while Alistair Finch's Euston Sleeper Train Gala woos Scottish corporate sponsors ahead of Sunday June 6's final Weiss cure gate.",
            "prompt": "Enter St. Mark's mezzanine Sunday evening June 6 at 5:35 PM EDT as Week 27's audited tally collides with trg_weiss_fourteen_day_broadway_cure and Tessa unveils the capped subscriber returns!",
        },
    }

    # =========================================================================
    # BEAT 172: Sun June 6, 2027 - 21:35:00Z (+4d 6h 35m from Beat 171; 5:35 PM EDT)
    # St. Mark Mezzanine Lounge, NYC + Transatlantic Link.
    # LIVE TRIGGER EXPIRATION (`trg_weiss_fourteen_day_broadway_cure` -> EXPIRED)!
    #   - St. Mark smashes Week 27 at 93.8% (second consecutive week >=91.0%,
    #     zero discounts, zero marquee demotions!).
    #   - Greg Okafor certifies trg_weiss_fourteen_day_broadway_cure SATISFIED
    #     IN FULL & EXPIRED EXPLICITLY — permanently burying Ronald Weiss's
    #     Cross-Default clawback on £45,000 AND wiring +£3,500 Week 27 surplus!
    #   - Tessa Byrne & Graham Whitaker verify £24,000 EIF cleared Friday AND
    #     £22,500 in £2,500-capped Transatlantic Repertory Subscribers clearing
    #     Monday -> £182,000 + £3,500 + £22,500 = £208,000!
    #   - ONLY £18,000 clean cash left in 9 days to reach £226,000 and unlock
    #     Dr. Fiona Campbell's £35,000 -> £261,000!
    #   - Week 7 Deputy Hannah Doyle passes gavel cleanly to Week 8 Deputy Rafael!
    # =========================================================================
    p172 = (
        "Four days later on Sunday evening, June 6, at 5:35 PM EDT around St. Mark's sunlit walnut table right "
        "after Broadway's roaring Sunday matinee bows, sitting beside Simone, Naomi Delgado, Rafael, Martha "
        "Rosen, Claire, and Greg Okafor linked live to Royal Court's boardroom where Tessa Byrne, Daniel, "
        "Hannah Doyle, Callum Reid, Gareth Price, Sir Malcolm, and Graham Whitaker sit beside Barclays' live "
        "clearing screen, I watch Greg stamp Week Twenty-Seven at ninety-three-point-eight percent, two straight "
        "weeks cleanly above ninety-one percent with zero discount codes, permanently extinguishing Ronald "
        "Weiss's Cross-Default clawback and retiring our Fourteen-Day Cure Compact on open union minutes! As "
        "Graham Whitaker confirms Moira's twenty-four thousand cleared Friday, Martha wires three thousand five "
        "hundred Week Twenty-Seven surplus, and Tessa unveils twenty-two thousand five hundred pounds from one "
        "hundred nineteen capped subscribers pushing our verified total to two hundred eight thousand pounds "
        "with nine days left, I salute both oceans straight: "
        '"Ninety-two-point-four last Sunday, ninety-three-point-eight tonight, zero discounts, zero demotions: '
        "stamp the Fourteen-Day Cross-Default Cure Compact fulfilled in full and retired permanently on open "
        "union minutes, Greg and Gareth! Ronald Weiss's forty-five-thousand-pound escrow stands ironclad "
        "through August twenty-ninth! Count Graham's exact black ink: one hundred fifty-eight thousand, plus "
        "Moira's twenty-four thousand cleared Friday, plus three thousand five hundred Week Twenty-Seven "
        "surplus, plus twenty-two thousand five hundred from ordinary capped subscribers equals two hundred "
        "eight thousand pounds verified conflict-free! Eighteen thousand clean pounds left in nine days to "
        "reach two hundred twenty-six thousand and unlock Dr. Fiona Campbell's thirty-five thousand. Hannah "
        "passes Week Eight Deputy cleanly to Rafael tomorrow morning; Simone, lock the Grove Street deadbolt "
        'tonight before I catch Monday\'s Heathrow flight back for the final eight-day sprint."'
    )
    script172 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - EARLY EVENING",
        "",
        "5:35 PM EDT. Warm June light fills the mezzanine. Greg Okafor stamps Week Twenty-Seven's 93.8% sheet beside Julian, Simone, Naomi, Rafael, Martha, and Claire as Royal Court's boardroom watches live on screen.",
        "",
        "GREG",
        f"""Certified Week Twenty-Seven close at St. Mark: ninety-three-point-eight percent across full four-and-four co-lead parity, zero discount codes! Following Week Twenty-Six at ninety-two-point-four, both consecutive weeks above ninety-one-point-zero are verified! As of five-thirty-six PM, the Fourteen-Day Cross-Default Cure Compact is fulfilled in full and retired permanently from our union docket! {sc("N", "rule_or_effect", "trg_weiss_fourteen_day_broadway_cure", 100, {"activation_status": "active -> expired", "intensity_level": "fulfilled_cleanly_at_92_4pct_and_93_8pct_weiss_45k_clawback_permanently_extinguished"}, "St. Mark closed Weeks 26-27 at 92.4% and 93.8%, satisfying and explicitly retiring trg_weiss_fourteen_day_broadway_cure")}""",
        "",
        "MARTHA",
        "Weiss's banking counsel just signed permanent release of his Cross-Default clawback! Plus three thousand five hundred pounds in Week Twenty-Seven Broadway surplus wires straight to Barclays tomorrow morning!",
        "",
        "On Royal Court's screen, Graham Whitaker taps Barclays' live ledger with one rare, dry nod of approval.",
        "",
        "WHITAKER (ON SCREEN)",
        f"""Barclays certifies Moira MacLeod's twenty-four thousand pounds cleared Friday afternoon, plus twenty-two thousand five hundred pounds across one hundred nineteen capped subscribers under two thousand five hundred pounds each! Add Martha's three thousand five hundred surplus tomorrow morning and verified conflict-free funds stand at two hundred eight thousand pounds! Eighteen thousand clean pounds short of two hundred twenty-six thousand with nine days remaining. {sc("W", "group_or_faction", "grp_production_equity", 75, {"resources": "208000_verified_conflict_free_after_week_27_3500_surplus_and_22500_capped_subscribers_leaving_18k_to_226k", "alert_level": "weiss_cross_default_buried_final_nine_day_18k_sprint"}, "Verified conflict-free funds reached £208,000 leaving £18,000 cash needed to trigger Fiona Campbell's £35K")}""",
        "",
        "JULIAN",
        "Ninety-two-point-four last Sunday, ninety-three-point-eight tonight, zero discounts, zero demotions: stamp the Fourteen-Day Cross-Default Cure Compact fulfilled in full and retired permanently on open union minutes, Greg and Gareth! Ronald Weiss's forty-five-thousand-pound escrow stands ironclad through August twenty-ninth! Count Graham's exact black ink: one hundred fifty-eight thousand, plus Moira's twenty-four thousand cleared Friday, plus three thousand five hundred Week Twenty-Seven surplus, plus twenty-two thousand five hundred from ordinary capped subscribers equals two hundred eight thousand pounds verified conflict-free! Eighteen thousand clean pounds left in nine days to reach two hundred twenty-six thousand and unlock Dr. Fiona Campbell's thirty-five thousand. Hannah passes Week Eight Deputy cleanly to Rafael tomorrow morning; Simone, lock the Grove Street deadbolt tonight before I catch Monday's Heathrow flight back for the final eight-day sprint.",
        "",
        "HANNAH (ON SCREEN)",
        "Week Seven Deputy closed clean, Rafael! Your gavel Monday morning; Ewan MacAllister cuts Sitka spruce in Leith at eight AM sharp!",
        "",
        "RAFAEL",
        f"""Gavel accepted, Hannah! One hundred nineteen strangers beat Alistair Finch's sleeper train, and ninety-three-point-eight just buried Ronald Weiss. Eighteen thousand left, everybody; we finish Week Twenty-Eight past ninety-four! {sc("M", "person_or_agent", "npc_rafael", 50, {"social_relational": "assumed_week_eight_rotating_lead_deputy_gavel_from_hannah_doyle", "emotional": "grounded_unshakeable_ownership -> radiant_fighting_pride"}, "Rafael took the Week 8 Deputy gavel after burying Weiss's Cross-Default at 93.8%")}""",
        "",
        "SIMONE",
        "Deadbolt waits on Grove Street tonight, Julian. Eight days left; tonight we breathe.",
    ])

    beat172 = {
        "turn_metadata": {
            "beat_id": 172,
            "scene_title": "Ninety-Three Point Eight: Cross-Default Buried",
            "location_id": "st_mark_mezzanine_lounge",
            "in_world_timestamp": "2027-06-06T21:35:00Z",
            "in_world_day_label": "Sunday, June 6, 2027 | 5:35 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 days 6 hours 35 minutes",
            "calendar_check": "Advances monotonically +4d 6h 35m from Beat 171 (Wed June 2 15:00:00Z -> Sun June 6 21:35:00Z; Sunday 5:35 PM EDT / 10:35 PM BST).",
            "why_cut_here": "Delivers a crisp, verifiable trigger lifecycle milestone: St. Mark closes Week 27 at 93.8% explicitly retiring trg_weiss_fourteen_day_broadway_cure while capped subscribers (+£22.5K) + surplus (+£3.5K) push verified funds to £208,000—setting up Beat 173's earned Grove Street parity night right before Alistair Finch's June 7–14 dagger!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Co-Op needs Week 27 >=91.0% to bury Weiss's Cross-Default permanently and clear £208K toward June 15.",
                    "what_if_they_fail": "Slipping below 91.0% today lets Ronald Weiss rip £45,000 straight out of Barclays tomorrow morning.",
                    "why_now": "5:35 PM Sunday June 6, final hour of the 14-day Cross-Default cure window.",
                },
                "value_charge_flip": "broadway_survival: cross_default_siege -> permanent_weiss_release_and_208k_verified",
                "active_opposition_and_clock": "9 days left to June 15 5 PM BST (£18,000 net cash short of £226K threshold gating Fiona's £35K).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Burying Ronald Weiss and reaching £208,000 feels almost safe with 9 days left and £18,000 to go. SHOULD: Celebrate one honest night on Grove Street without imagining Alistair Finch has finished moving pieces.",
            "pressure_and_dilemma": "Only £18,000 remains to unlock Fiona's £35K and clear £261K—making every remaining pound a prime target for Finch's final lawful Edinburgh counter-move.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone invites Julian cleanly home to Grove Street tonight ahead of Monday's Heathrow flight.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "119 small capped subscribers (£2,500 max) raised £22,500 cleanly with zero billionaire equity.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Verified funds hit £208,000 vs £261,000 total (£18,000 net cash needed to unlock Fiona's £35K).",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Week 7 Deputy Hannah Doyle hands the gavel cleanly to Week 8 Deputy Rafael.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Graham Whitaker verifies £208,000 cleanly in Barclays with zero trustee leaks.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "9 days left; Broadway held 92.4% and 93.8% cleanly while £18K cash remains.",
                },
                {
                    "trigger_id": "trg_weiss_fourteen_day_broadway_cure",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_martha", "npc_simone", "npc_naomi", "npc_rafael", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "SATISFIED IN FULL & EXPIRED EXPLICITLY: Weeks 26-27 closed at 92.4% and 93.8% (>=91.0% zero discounts), permanently releasing Weiss's Cross-Default clawback.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "Ewan begins milling Sitka spruce Monday morning; Barclays reaches £208K vs £226K simultaneous-release gate (£18K left).",
                },
            ],
            "who_knows_what": {
                "npc_tessa": {
                    "knows": [
                        "Ronald Weiss's Cross-Default clawback is permanently buried after Week 27 closed at 93.8%",
                        "Barclays verified funds stand at £208,000, leaving £18,000 to reach £226,000 and unlock Fiona's £35,000",
                    ],
                    "falsely_believes": [
                        "Two tentative Scottish matched-funders (£14,000) plus Week 28 Broadway surplus (£4,000) will close £18,000 cleanly by next Sunday",
                    ],
                    "hides": [
                        "Immense quiet joy believing Edinburgh's funding wall is finally about to break",
                    ],
                    "must_not_know": [
                        "That Monday morning brings both Edinburgh City Council's £14,000 non-Lothian rigging bond AND those two Scottish matched-funders freezing their wires over Finch's gala",
                    ],
                    "nested_tom": [
                        "Tessa believes Alistair Finch's sleeper train failed to dent the Co-Op's momentum",
                    ],
                },
            },
            "cause_and_effect": "Week 27 smashes 93.8% while 119 capped subscribers clear £22,500 beside Moira's cleared £24K -> Because of that, trg_weiss_fourteen_day_broadway_cure expires cleanly and verified escrow hits £208,000 (£18K left) -> Irreversible consequence: Julian earns one quiet Grove Street night before flying back Monday into Alistair Finch's final June ambush.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_whitaker",
                    "obvious_cliche_reaction": "Breaks into sentimental cheers over the video screen.",
                    "original_chosen_reaction": "Delivers the £208,000 milestone in exact, dry sterling arithmetic with one crisp nod, keeping eighteen thousand pounds squarely front and center.",
                    "new_light_reframe": "Makes the £208,000 triumph feel ironclad and earned rather than frothy.",
                    "voice_fingerprint_check": "Dry, exact Graham Whitaker cadence ('Add Martha's three thousand five hundred surplus tomorrow morning and verified conflict-free funds stand at two hundred eight thousand pounds!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, earned exhale watching Ronald Weiss's Cross-Default die permanently on open union paper.",
                    "whole_life_pressure": "Flying back to London Monday evening for the final 8-day June 15 clearing sprint.",
                    "sensory_perceptions": {
                        "sight": "Greg's bold EXPIRED stamp on the cure sheet and Simone's warm dark eyes across the walnut.",
                        "hearing": "Rafael's bright laugh taking the Week 8 Deputy gavel.",
                        "touch_and_kinesthetics": "Warm June light resting on his sleeve.",
                        "smell": "Espresso and evening breeze through cracked mezzanine glass.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 117 retiring the January Bridge Cure Compact—knowing how rare it is to beat a lender clean twice."],
                    "emotions": {
                        "surface_emotion": "grounded_luminous_relief",
                        "hidden_underlying_emotion": "quiet_desire_for_one_unhurried_night_with_simone_before_the_final_week",
                    },
                    "needs": ["Honor tonight cleanly with Simone on Grove Street before boarding Monday's plane for the final £18,000"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Radiant calm after watching all five leads and 119 ordinary subscribers outlast Ronald Weiss.",
                    "whole_life_pressure": "Monday dark day before starting Week 28 under Week 8 Deputy Rafael while Julian flies to London.",
                    "sensory_perceptions": {
                        "sight": "Julian smiling quietly with zero tension left across his shoulders.",
                        "hearing": "Martha folding Weiss's released fax neatly into her briefcase.",
                        "touch_and_kinesthetics": "Cool brass house key tucked inside her handbag.",
                        "smell": "Warm wood and early June twilight.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Beat 158 waiting by the amber lamp on Grove Street after May 15 locked the Royal Lyceum."],
                    "emotions": {
                        "surface_emotion": "warm_unguarded_ease",
                        "hidden_underlying_emotion": "deep_unmistakable_joy_sharing_one_more_manhattan_night_before_june_15",
                    },
                    "needs": ["Walk downtown with Julian and shut out every clock until Monday dawn"],
                    "intentions": "Lock the Grove Street deadbolt tonight and hold Julian close without a single theater folder in sight.",
                    "internal_monologue": "Ninety-three-point-eight, Weiss buried, two hundred eight grand cleared, and Rafael beaming with the Week Eight gavel. Tonight nobody gets Julian except Grove Street.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_kenneth",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp solicitor alarm reading two fresh Monday-morning emails forwarded by his Lincoln's Inn clerk.",
                    "whole_life_pressure": "10:35 PM Sunday night in Chelsea; preparing to ring Tessa and Julian at breakfast New York time.",
                    "sensory_perceptions": {
                        "sight": "An Edinburgh City Council municipal rigging-bond schedule beside a corporate sponsor pullback note citing Finch's August 4 Gala.",
                        "hearing": "Tick of his Chelsea study mantel clock.",
                        "touch_and_kinesthetics": "Worn spectacles pushed up onto his forehead.",
                        "smell": "Old legal volumes and chamomile.",
                        "taste": "Dry herbal tea.",
                    },
                    "triggered_memories": ["Beat 159 apologizing to Julian over Schedule Four's missed regional preview clause—determined not to miss one syllable this time."],
                    "emotions": {
                        "surface_emotion": "grave_focused_urgency",
                        "hidden_underlying_emotion": "fierce_quiet_resolve_to_keep_digging_through_his_uncles_1972_scottish_charter",
                    },
                    "needs": ["Warn Julian and Tessa at dawn Monday about the £14,000 municipal rigging bond and frozen Scottish matches while digging deeper into the 1972 Edinburgh estate trust"],
                    "intentions": "Call Tessa first thing Monday morning and put his Lincoln's Inn clerk onto his uncle's 1972 Scottish Educational Matinee Charter.",
                    "internal_monologue": "Fourteen thousand pounds in municipal rigging compliance plus two Scottish sponsors freezing over Alistair's gala—Alistair really timed this to the exact hour. I will warn Julian at dawn, and then I am pulling every 1972 Edinburgh archive box out of Lincoln's Inn.",
                    "offscreen_activity": "Uncovers Edinburgh City Council's £14,000 non-Lothian rigging bond notice and two frozen Scottish corporate matches, and instructs his Lincoln's Inn clerk to pull Martin Hargrave's 1972 Edinburgh Educational Charter.",
                },
            ],
        },
        "screenplay_beat": {"script": script172},
        "player_handoff": {
            "active_dilemma": "Week 27 smashed 93.8% retiring trg_weiss_fourteen_day_broadway_cure and lifting verified escrow to £208,000 (£18,000 left in 9 days); tonight belongs to Grove Street before Monday dawn's Heathrow departure.",
            "prompt": "Step inside Simone's Grove Street walk-up tonight at 10:10 PM EDT under the Offstage Parity Rule for Chunk 13's second earned adult intimacy sequence.",
        },
    }

    return [(p169, beat169), (p170, beat170), (p171, beat171), (p172, beat172)]


def build_chunk_13_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 173-176: Grove Street Adult Intimacy #2, Dawn Municipal/Sponsor Flanking Shot, Week 28 94.6% & £14K Shortfall, Act III 19-Hour Cliffhanger."""

    # =========================================================================
    # BEAT 173: Mon June 7, 2027 - 02:10:00Z (+4h 35m from Beat 172; Sun 10:10 PM EDT)
    # Simone's Grove Street Walk-Up, NYC.
    # CONSENSUAL ADULT INTIMACY SEQUENCE #2 (50% Soft-Erotic / 50% Fade-to-Black)
    #   - Honors trg_offstage_parity_vow cleanly beside Beat 64's spare brass
    #     key after Week 27's 93.8% close retired Weiss's Cross-Default!
    #   - Right before Julian catches Monday's Heathrow flight for the final
    #     eight-day June 15 sprint.
    # =========================================================================
    p173 = (
        "Four and a half hours later on Sunday night, June 6, at 10:10 PM EDT inside Simone's quiet fourth-floor "
        "Grove Street walk-up with my canvas bag packed neatly by the radiator for tomorrow's Heathrow flight "
        "back to London and Scotland, I power my phone completely off inside my coat pocket, place her Beat "
        "Sixty-Four spare brass key beside one low amber lamp on the wooden sill, and step into the warm West "
        "Village dusk where Simone waits by the open window in a soft ivory linen slip dress with her hair "
        "pinned lightly off her neck. Leaving Ronald Weiss's retired Cross-Default and our final eighteen "
        "thousand pounds cleanly outside the deadbolt under our Offstage Parity Rule, I meet her luminous dark "
        "eyes unadorned: "
        '"Phone dark in my coat, Beat Sixty-Four\'s spare key on your sill, and zero June fifteenth ledgers '
        "allowed inside this door until seven-thirty tomorrow morning. Watching you, Naomi, and Rafael bury "
        "Ronald Weiss at ninety-three-point-eight tonight without one shortcut or one non-compete cage reminded "
        "me how rare it is to stand beside people who actually chose the room freely. Eight days left across an "
        'ocean starts at dawn; right now step away from that window and let me hold you all night, Simone."'
    )
    script173 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "10:10 PM EDT. Warm June breeze stirs sheer curtains above quiet brick. One amber lamp glows beside Simone's brass key on the sill and Julian's packed bag by the radiator. Simone turns from the window in a soft ivory linen slip dress.",
        "",
        "JULIAN",
        "Phone dark in my coat, Beat Sixty-Four's spare key on your sill, and zero June fifteenth ledgers allowed inside this door until seven-thirty tomorrow morning. Watching you, Naomi, and Rafael bury Ronald Weiss at ninety-three-point-eight tonight without one shortcut or one non-compete cage reminded me how rare it is to stand beside people who actually chose the room freely. Eight days left across an ocean starts at dawn; right now step away from that window and let me hold you all night, Simone.",
        "",
        "Simone smiles warmly, crossing the dim floorboards straight into his arms as her fingers slide lightly behind his neck.",
        "",
        "SIMONE",
        f"""Ninety-three-point-eight, one hundred nineteen ordinary subscribers beating a chartered sleeper train, and you still remembered to switch your phone dark before touching my doorframe. Look at what happens when nobody owns anybody in the room, Julian: everybody stays because they want to. Right now leave Heathrow and eighteen thousand pounds on the landing until sunrise. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "warm_unguarded_ease -> deeply_unguarded_luminous_intimacy", "social_relational": "shared_unhurried_grove_street_night_before_final_june_15_flight"}, "Simone met Julian in radiant unarmored adult closeness under Offstage Parity")}""",
        "",
        "She lifts her mouth unhurriedly to his, lips parting warm beneath his deep, steady kiss as Julian's palms glide down the smooth linen along her back and waist.",
        "",
        "SIMONE",
        "Stay slow right here. Let me feel your hands warm on me and your breath quiet against my skin before another plane takes you east.",
        "",
        "His lips trace gently from the corner of her mouth along her heated jawline to the soft hollow beneath her ear and across her smooth collarbone. Her fingertips slip open his dark cotton collar, gliding warm across his chest as unhurried breath mingles close in the amber hush.",
        "",
        "SIMONE",
        f"""Right there, Julian. Keep your mouth warm on my throat and forget every clock in London until morning wakes up. Come to bed with me. {sc("M", "person_or_agent", "pc_julian", 50, {"emotional": "deeply_grounded_intimate_trust -> radiant_unarmored_belonging", "location": "simone_apartment"}, "Julian met Simone in complete unhurried adult parity ahead of the final 8-day June 15 sprint")}""",
        "",
        "Warm palms ease the soft ivory strap lightly off her shoulder, warm skin meeting heated skin without rush as she kisses him deep once more beside the wooden doorway and clicks the amber lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat173 = {
        "turn_metadata": {
            "beat_id": 173,
            "scene_title": "Eight Days Left Under the Amber Lamp",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2027-06-07T02:10:00Z",
            "in_world_day_label": "Sunday, June 6, 2027 | 10:10 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 35 minutes",
            "calendar_check": "Advances monotonically +4h 35m from Beat 172 (Sun June 6 21:35:00Z -> Mon June 7 02:10:00Z; Sunday 10:10 PM EDT).",
            "why_cut_here": "Delivers Chunk 13's second earned consensual adult intimacy sequence (50% non-graphic soft-erotic prose + 50% crisp HBO fade-to-black) honoring trg_offstage_parity_vow right before Monday dawn's municipal and corporate flanking shock.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone want one wholly unhurried night of adult belonging after burying Weiss's Cross-Default before eight decisive days apart.",
                    "what_if_they_fail": "Bringing strategic anxiety inside Grove Street's deadbolt breaks trg_offstage_parity_vow on their last night before June 15.",
                    "why_now": "10:10 PM Sunday June 6, hours after retiring trg_weiss_fourteen_day_broadway_cure and right before Monday's Heathrow flight.",
                },
                "value_charge_flip": "earned_victory: transatlantic_relief -> deeply_settled_luminous_intimacy",
                "active_opposition_and_clock": "9 hours 20 minutes to Monday dawn's Kenneth Hargrave & Tessa warning; 8 days to June 15 5 PM BST.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Genuine belonging built on free choice feels radiant right before external capital strikes its cleanest legal blow. SHOULD: Hold complete adult parity under trg_offstage_parity_vow through sunrise.",
            "pressure_and_dilemma": "Switch every clock dark for one honest night before facing the final £18,000 sprint across the Atlantic.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Honored in full beside Beat 64's spare brass key with zero rehearsal cues or strategic armor.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark sits safely at 93.8% with Clause Four clear.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "£208,000 verified against £261,000 total with 8.5 days left.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Rafael assumes Week 8 Deputy tomorrow morning at St. Mark.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Julian's £35K and Daniel's £40K remain locked through Sept 15.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "£18,000 net cash remains to unlock Fiona's £35,000 before June 15 5 PM.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "£208,000 verified against £226,000 simultaneous-release trigger.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Ronald Weiss's Cross-Default clawback is permanently buried at 93.8%",
                        "Julian flies back to London Monday to close the final £18,000 before June 15",
                    ],
                    "falsely_believes": [
                        "Monday morning will be an easy goodbye before Tessa clears the last £14,000 from Scottish corporate matches",
                    ],
                    "hides": [
                        "Deep unguarded peace knowing their life offstage is wholly real, not a rehearsal echo",
                    ],
                    "must_not_know": [
                        "That Kenneth Hargrave and Tessa are about to call at 7:30 AM EDT with news that Finch's gala froze £14,000 of Scottish matches AND Edinburgh flagged Clydebank's rigging inspection",
                    ],
                    "nested_tom": [
                        "Simone believes the hardest financial traps of Season 3 are already behind them",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 172's 93.8% triumph burying Ronald Weiss's Cross-Default, Julian switches his phone dark beside Beat 64's brass key -> Because of that, trg_offstage_parity_vow blossoms into an unhurried, deeply earned consensual night -> Irreversible consequence: cuts via FADE TO BLACK straight into Monday dawn's devastating Edinburgh flanking shot.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Promises dramatically that nothing can stop them now.",
                    "original_chosen_reaction": "Celebrates the exact un-caged ethos ('everybody stays because they want to') with warm, grounded tenderness before clicking the amber lamp dark.",
                    "new_light_reframe": "Makes Monday dawn's reversal hit twice as sharply by contrast without ever feeling melodramatic.",
                    "voice_fingerprint_check": "Clear, luminous, tactile Simone rhythm ('Look at what happens when nobody owns anybody in the room, Julian: everybody stays because they want to').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total physical and mental stillness inside Simone's apartment—zero urge to strategize until morning.",
                    "whole_life_pressure": "Heathrow flight tomorrow evening; final eight days to June 15.",
                    "sensory_perceptions": {
                        "sight": "Amber lamplight across ivory linen and Beat 64's brass key on the painted wooden sill.",
                        "hearing": "Soft summer breeze through sheer curtains and Simone's quiet breath.",
                        "touch_and_kinesthetics": "Warm linen beneath his palms, heated skin along her shoulder and collarbone.",
                        "smell": "Warm skin, cedar soap, and June West Village night.",
                        "taste": "Warmth of her kiss.",
                    },
                    "triggered_memories": ["Beat 158 switching his phone dark straight off Terminal Five—knowing tonight is just as honest."],
                    "emotions": {
                        "surface_emotion": "warm_settled_presence",
                        "hidden_underlying_emotion": "deep_gratitude_for_a_life_built_without_leashes",
                    },
                    "needs": ["Hold tonight wholly unhurried until Monday morning arrives"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Effortless unarmored closeness knowing every wall from November is gone for good.",
                    "whole_life_pressure": "Monday dark day before opening Week 28 under Rafael's Week 8 Deputy gavel.",
                    "sensory_perceptions": {
                        "sight": "Julian's unguarded eyes catching warm amber lamplight inches away.",
                        "hearing": "Soft click of the brass lamp switch in the dim hallway.",
                        "touch_and_kinesthetics": "His mouth warm along her jawline and throat, steady hands along her waist.",
                        "smell": "Clean cotton, cedar, and warm night air.",
                        "taste": "Soft warmth of his mouth.",
                    },
                    "triggered_memories": ["Beat 64 standing on Beat 1's white spike tape placing her spare key into his empty palm."],
                    "emotions": {
                        "surface_emotion": "luminous_unhurried_desire",
                        "hidden_underlying_emotion": "quiet_certainty_that_whatever_june_15_brings_they_face_it_as_equals",
                    },
                    "needs": ["Keep tonight completely theirs until Monday morning breaks"],
                    "intentions": "Switch the amber lamp dark and keep Julian close until dawn.",
                    "internal_monologue": "One hundred nineteen ordinary subscribers beat a sleeper train, Weiss is buried, and Julian is right here with zero armor left. Morning can wait.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, jolting morning dismay opening her Royal Court inbox at 12:10 PM BST in Sloane Square.",
                    "whole_life_pressure": "Two Scottish corporate matched-funders just froze £14,000 simultaneously while Ewan MacAllister forwards an Edinburgh City Council rigging-compliance memo.",
                    "sensory_perceptions": {
                        "sight": "Two polite Scottish corporate pullback letters side-by-side beside Kenneth Hargrave's incoming call.",
                        "hearing": "London rain tapping her office skylight.",
                        "touch_and_kinesthetics": "Cold porcelain teacup untouched beside her keyboard.",
                        "smell": "Wet pavement and office toner.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Beat 169 Hannah warning her that Alistair Finch was dining half of Edinburgh's corporate sponsors."],
                    "emotions": {
                        "surface_emotion": "sharp_stung_alarm",
                        "hidden_underlying_emotion": "fierce_resolve_to_reach_julian_the_instant_new_york_wakes_at_7_30",
                    },
                    "needs": ["Brief Julian and Kenneth Hargrave together at 7:30 AM EDT before Julian boards tonight's Heathrow plane"],
                    "intentions": "Connect Kenneth Hargrave on a joint 7:30 AM EDT / 12:30 PM BST call to Grove Street.",
                    "internal_monologue": "Both Scottish matched-funders froze fourteen thousand pounds in the exact same hour citing Alistair's gala—and city council locked Ewan's timber spec so we cannot shave another penny. Ringing Julian at seven-thirty New York time.",
                    "offscreen_activity": "Receives simultaneous freezes on £14,000 in Scottish corporate matched funds plus Ewan's municipal inspection notice, coordinating a 7:30 AM EDT alert with Kenneth Hargrave.",
                },
            ],
        },
        "screenplay_beat": {"script": script173},
        "player_handoff": {
            "active_dilemma": "FADE TO BLACK on Grove Street parity while Alistair Finch's lawful June 7 flanking strike freezes £14,000 in Scottish matches ahead of Monday dawn.",
            "prompt": "FADE IN Monday morning June 7 at 7:30 AM EDT inside Simone's kitchen as Tessa Byrne and Kenneth Hargrave break the exact £14,000 ambush.",
        },
    }

    # =========================================================================
    # BEAT 174: Mon June 7, 2027 - 11:30:00Z (+9h 20m from Beat 173; 7:30 AM EDT)
    # Simone's Grove Street Walk-Up Kitchen, NYC.
    # FADE IN morning aftermath of Beat 173: Tessa Byrne, Ewan MacAllister,
    # and Kenneth Hargrave ring urgent from London/Edinburgh.
    #   - Alistair Finch's August 4 King's Theatre Gala froze the exact two
    #     Scottish corporate matched-funders (£14,000) Tessa counted on!
    #   - Simultaneously, Edinburgh City Council slapped a strict municipal
    #     non-Lothian rigging inspection order locking Ewan's £21,000 budget so
    #     not one extra penny can be trimmed below £261,000!
    #   - Julian honors trg_clydebank_scottish_timber_escrow_pact's Four-Block
    #     Non-Sabotage rule cleanly, boards tonight's Heathrow plane, and bets
    #     on Week 28 Broadway surplus while Kenneth digs into his uncle's 1972
    #     Edinburgh archive!
    # =========================================================================
    p174 = (
        "Cutting nine hours and twenty minutes past the fade-to-black into crisp Monday dawn, June 7, at 7:30 AM "
        "EDT inside Simone's sunlit Grove Street kitchen beside two mugs of black coffee and my zipped Heathrow "
        "bag, I power my phone back on straight into Peter Halvorsen's prophesied blow: Tessa Byrne, Ewan "
        "MacAllister, and Kenneth Hargrave break in live on speaker reporting that Alistair Finch's August fourth "
        "West End Critics Gala just convinced both tentative Scottish corporate matched-funders to freeze their "
        "fourteen thousand pounds pending 'competitive clarity,' while Edinburgh City Council served a wholly "
        "lawful municipal rigging-inspection order on Clydebank's non-Lothian delivery route locking Ewan's "
        "twenty-one-thousand-pound timber budget tight so we cannot cut one extra penny off two hundred sixty-"
        "one thousand. Keeping my voice dead level beside Simone's clear eyes without cursing Finch or breaching "
        "our Four-Block Non-Sabotage rule, I answer all three voices straight: "
        '"Peter Halvorsen warned us over Lothian Road coffee that Alistair never stops at freight, and credit '
        "to Finch: not one illegal statute touched, just two frozen Scottish matches totaling fourteen thousand "
        "pounds and a municipal rigging order locking our two-hundred-sixty-one-thousand ceiling solid. Hear the "
        "hard math cleanly: two hundred eight thousand verified, eighteen thousand left to hit two hundred "
        "twenty-six thousand and release Fiona Campbell's thirty-five thousand in eight days. Zero dirty tricks "
        "against King's Theatre, zero cutting Ewan's union BECTU crew by one penny. Rafael, Simone, and Naomi "
        "carry Week Twenty-Eight at St. Mark to squeeze every last dollar of audited surplus by Sunday night; "
        "I board tonight's Heathrow jet to stand beside Tessa, Graham Whitaker, and Ewan all week, and Kenneth, "
        'if your Lincoln\'s Inn clerk finds anything lawful inside your uncle\'s 1972 Edinburgh charter, ring me '
        'in Chelsea."'
    )
    script174 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - KITCHEN - MORNING",
        "",
        "FADE IN.",
        "",
        "7:30 AM EDT. Pale June sunlight hits two steaming mugs and Julian's zipped Heathrow bag. Simone leans steady against the oak counter in a slate linen shirt as Tessa Byrne, Ewan MacAllister, and Kenneth Hargrave crackle urgent on speaker.",
        "",
        "TESSA (V.O.)",
        f"""Halvorsen's warning just hit Sloane Square, Julian! Both Scottish corporate matched-funders who promised fourteen thousand pounds by June fourteenth froze their pledges twenty minutes ago, citing 'competitive uncertainty' after dining at Alistair Finch's Balmoral table for his August fourth sleeper-train gala! {sc("W", "group_or_faction", "grp_production_equity", 75, {"alert_level": "acute_final_week_14k_corporate_freeze_and_municipal_lock", "resources": "208000_verified_with_14k_scottish_corporate_matches_frozen_by_finch_gala"}, "Alistair Finch's August 4 Gala froze £14,000 in expected Scottish corporate matches eight days before June 15")}""",
        "",
        "EWAN (V.O.)",
        "And it gets sharper in Edinburgh, Julian: someone nudged City Council compliance over our non-Lothian freight route. They slapped a mandatory municipal rigging-inspection order onto our Clydebank deck. Totally legal, zero delay to my spruce milling, yet it locks our twenty-one-thousand-pound union build tight so you cannot shave one penny off two hundred sixty-one thousand!",
        "",
        "KENNETH (V.O.)",
        f"""I verified every signature with my clerk at eleven AM, Julian; Alistair broke zero laws this time. Still, I am not sitting idle in Chelsea. My Lincoln's Inn clerk is pulling every archive box from my uncle Martin's 1972 Edinburgh Festival Charter this week to see whether an unexercised public trust clause still survives on the books. {sc("M", "person_or_agent", "npc_kenneth", 50, {"emotional": "starkly_shaken_solicitor_candor -> dogged_quiet_determination", "knowledge_gained": "Confirmed Finch broke zero laws on the £14K sponsor freeze and municipal inspection order while initiating an archive search of Martin Hargrave's 1972 Edinburgh Charter"}, "Kenneth Hargrave launched a formal Lincoln's Inn archive search of his uncle's 1972 Edinburgh Charter")}""",
        "",
        "JULIAN",
        "Peter Halvorsen warned us over Lothian Road coffee that Alistair never stops at freight, and credit to Finch: not one illegal statute touched, just two frozen Scottish matches totaling fourteen thousand pounds and a municipal rigging order locking our two-hundred-sixty-one-thousand ceiling solid. Hear the hard math cleanly: two hundred eight thousand verified, eighteen thousand left to hit two hundred twenty-six thousand and release Fiona Campbell's thirty-five thousand in eight days. Zero dirty tricks against King's Theatre, zero cutting Ewan's union BECTU crew by one penny. Rafael, Simone, and Naomi carry Week Twenty-Eight at St. Mark to squeeze every last dollar of audited surplus by Sunday night; I board tonight's Heathrow jet to stand beside Tessa, Graham Whitaker, and Ewan all week, and Kenneth, if your Lincoln's Inn clerk finds anything lawful inside your uncle's 1972 Edinburgh charter, ring me in Chelsea.",
        "",
        "Simone pours hot coffee neatly into Julian's travel tumbler, her voice crisp, warm, and unshakeable.",
        "",
        "SIMONE",
        "Eight days, eighteen thousand clean pounds, and Rafael holds the Week Eight gavel on Forty-Fourth Street starting at noon. Catch tonight's plane, Julian; Broadway will hand you every extra pound we can earn by Sunday night.",
        "",
        "TESSA (V.O.)",
        "See you in Sloane Square tomorrow morning, Julian. Pray Week Twenty-Eight hits ninety-four percent, because Fiona Campbell will not bend one statutory penny on June fifteenth.",
    ])

    beat174 = {
        "turn_metadata": {
            "beat_id": 174,
            "scene_title": "Dawn Before Heathrow: Finch's Municipal Shot",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2027-06-07T11:30:00Z",
            "in_world_day_label": "Monday, June 7, 2027 | 7:30 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 20 minutes",
            "calendar_check": "Advances monotonically +9h 20m from Beat 173 (Mon June 7 02:10:00Z -> Mon June 7 11:30:00Z; Monday 7:30 AM EDT / 12:30 PM BST).",
            "why_cut_here": "Pays off Beat 169's Peter Halvorsen warning cleanly straight after Beat 173's fade-to-black: Alistair Finch executes a wholly legal double pincer (freezing £14K Scottish matches via his Gala + municipal rigging lock fixing £261K), forcing Julian back to London while planting Kenneth Hargrave's 1972 Edinburgh Charter archive search.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alistair Finch wants the Co-Op stranded short of £226K on June 15 without breaking a single law; Julian refuses non-union cuts or sabotage and fights on clean ground.",
                    "what_if_they_fail": "Missing £226K by even £1 on June 15 freezes Fiona's £35K and collapses Edinburgh completely.",
                    "why_now": "7:30 AM Monday June 7, 8 days before June 15 5 PM BST, hours before Julian boards Heathrow.",
                },
                "value_charge_flip": "morning_horizon: near_safety_at_208k -> sudden_14k_corporate_freeze_and_hard_261k_lock",
                "active_opposition_and_clock": "8 days to June 15 5 PM BST; £18,000 cash gap with £14,000 Scottish matches suddenly frozen.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Alistair Finch learned from Season 2 and struck wholly inside contract and municipal law—freezing £14K of expected matches and locking the £261K floor solid. SHOULD: Hold Four-Block Non-Sabotage and full Scottish BECTU wages intact while fighting for every clean pound.",
            "pressure_and_dilemma": "Even a blistering Week 28 Broadway surplus (~£4,000) will leave them stranded ~£14,000 short unless a wholly clean, lawful funding stream opens before June 15.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Clean morning partnership handoff as Simone holds Broadway and Julian heads to Heathrow.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Zero billionaire rescues permitted even as £14,000 vanishes.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "8 days left; municipal rigging order locks £261,000 floor while Finch's gala freezes £14,000 matches.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Week 8 Deputy Rafael takes St. Mark at noon to maximize clean Week 28 surplus.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Julian's £35K and Daniel's £40K stay locked until Sept 15, offering zero personal liquidity rescue.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "8-day countdown turns brutal as £14,000 in expected Scottish corporate cash freezes overnight.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "Hard invariants honored cleanly (zero BECTU wage cuts, zero King's Theatre sabotage), yet municipal inspection locks £261K tight against Fiona's unbending £226K gate.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Alistair Finch's August 4 Gala froze £14,000 in Scottish corporate matches",
                        "Edinburgh City Council's rigging inspection locks Ewan's £21,000 build tight so £261,000 cannot be cut further",
                        "Kenneth Hargrave's clerk is searching Martin Hargrave's 1972 Edinburgh Charter archives",
                    ],
                    "falsely_believes": [
                        "Extra small subscribers plus Week 28 Broadway surplus might still bridge the full £18,000 before Sunday",
                    ],
                    "hides": [
                        "Cold fury at Alistair Finch's timing paired with steady calm so Julian boards Heathrow focused",
                    ],
                    "must_not_know": [
                        "That even a blazing 94.6% Week 28 close will still leave them £14,000 short on Sunday night June 13",
                    ],
                    "nested_tom": [
                        "Simone believes Kenneth Hargrave would never mention his uncle's 1972 archive unless he suspected something real sits inside it",
                    ],
                },
            },
            "cause_and_effect": "Alistair Finch's August 4 Balmoral sponsor dinners and municipal compliance query execute cleanly overnight -> Because of that, £14,000 in Scottish corporate matches freeze and Ewan's £21K budget locks solid -> Irreversible consequence: Julian flies straight back to London for the final 8-day wall while Kenneth Hargrave opens his uncle's 1972 Edinburgh Charter files.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ewan",
                    "obvious_cliche_reaction": "Offers to work unpaid off the books to save the theater.",
                    "original_chosen_reaction": "Reports the municipal rigging-inspection order bluntly, keeps milling Sitka spruce on schedule, and respects union math without offering illegal shortcuts.",
                    "new_light_reframe": "Reinforces real-world union and municipal boundaries so the £14,000 gap stays ironclad.",
                    "voice_fingerprint_check": "Blunt, practical Clydeside cadence ('Totally legal, zero delay to my spruce milling, yet it locks our twenty-one-thousand-pound union build tight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp tactical acceptance—noticing Alistair Finch finally stopped making illegal mistakes and started fighting strictly inside the rules.",
                    "whole_life_pressure": "Heathrow departure tonight; 8 days until June 15 5 PM BST.",
                    "sensory_perceptions": {
                        "sight": "Zipped canvas bag beside warm stoneware mugs and Simone's composed dark gaze.",
                        "hearing": "Three British and Scottish voices overlapping cleanly on the kitchen speaker.",
                        "touch_and_kinesthetics": "Warm steel travel tumbler handed smoothly into his palm.",
                        "smell": "Fresh dark coffee and June morning air.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Beat 169 Peter Halvorsen setting his silver pen down unclicked and telling him Alistair never stops at freight."],
                    "emotions": {
                        "surface_emotion": "cold_clear_resolve",
                        "hidden_underlying_emotion": "fierce_refusal_to_sacrifice_ewans_crew_or_four_block_honesty",
                    },
                    "needs": ["Fly to London tonight, scour every clean donor desk with Tessa, and hear what Kenneth's archive clerk uncovers"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Swift shift from Grove Street warmth straight into Broadway combat focus.",
                    "whole_life_pressure": "Meets Rafael and Naomi at St. Mark at noon to drive Week 28 toward 94%+.",
                    "sensory_perceptions": {
                        "sight": "Julian calm and un-panicked across the counter.",
                        "hearing": "Tessa warning that Fiona Campbell will not bend one statutory penny.",
                        "touch_and_kinesthetics": "Warm carafe resting neatly on the oak trivet.",
                        "smell": "Dark coffee and toasted bread.",
                        "taste": "Sharp coffee.",
                    },
                    "triggered_memories": ["Beat 159 waking up to King's Theatre and Halvorsen right after May 15's celebration."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_grit",
                        "hidden_underlying_emotion": "fierce_determination_to_deliver_broadways_best_week_of_the_year",
                    },
                    "needs": ["Push Week 28 past 94% with Rafael and Naomi so St. Mark delivers maximum clean surplus Sunday"],
                    "intentions": "See Julian to his JFK cab and walk uptown to St. Mark ready for Week 28.",
                    "internal_monologue": "Of course Alistair waited until morning after we buried Weiss. Fine. Julian handles London and Scotland; Rafael, Naomi, and I tear the roof off Forty-Fourth Street for seven days straight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_kenneth",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet solicitor satisfaction hunting through dusty 1972 Edinburgh charity deeds at Lincoln's Inn.",
                    "whole_life_pressure": "Only six working days until June 15 5:00 PM; charity trust verification requires airtight provenance.",
                    "sensory_perceptions": {
                        "sight": "Tied pink legal ribbons around Martin Hargrave's 1972 Edinburgh Festival Trust ledger.",
                        "hearing": "Paper rustle in a quiet Lincoln's Inn archive room.",
                        "touch_and_kinesthetics": "Dry parchment dust across his fingertips.",
                        "smell": "Old vellum and library polish.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 131 telling Julian his uncle started on bare boards in Scotland in 1972 and hated gilt-framed revivals."],
                    "emotions": {
                        "surface_emotion": "methodical_forensic_patience",
                        "hidden_underlying_emotion": "growing_excitement_spotting_clause_twelve_educational_matinee_stipend",
                    },
                    "needs": ["Verify with Trust counsel whether the unexercised £16,000 1972 Scottish Educational Matinee Stipend can be lawfully unlocked before June 15"],
                    "intentions": "Verify every legal condition with Lincoln's Inn Trust counsel before speaking a word to Julian.",
                    "internal_monologue": "Clause Twelve, 1972 Edinburgh Charter: sixteen thousand pounds held in dormant public trust strictly for unedited bare-stage student craft workshops open to rival festival apprentices. Let counsel certify it before I tell Julian.",
                    "offscreen_activity": "Uncovers Clause Twelve of Martin Hargrave's 1972 Edinburgh Charter (£16,000 dormant Educational Matinee Public-Trust Stipend) and submits it to Lincoln's Inn Trust counsel for urgent verification.",
                },
            ],
        },
        "screenplay_beat": {"script": script174},
        "player_handoff": {
            "active_dilemma": "Finch's lawful corporate freeze knocked £14,000 off the table and Edinburgh's rigging inspection locked £261K tight; eight days remain before June 15.",
            "prompt": "Fast-forward six days to Sunday night June 13 at 10:40 PM BST inside Royal Court's boardroom as Week 28's blistering 94.6% Broadway close still collides head-on with an unbending £14,000 shortfall!",
        },
    }

    # =========================================================================
    # BEAT 175: Sun June 13, 2027 - 21:40:00Z (+6d 10h 10m from Beat 174; 10:40 PM BST / 5:40 PM EDT)
    # Royal Court Boardroom, London + Four-City Video Link.
    # ALL-IS-LOST CRUCIBLE & LIVE TRIGGER COLLISION:
    #   - St. Mark smashes Week 28 at 94.6% under Week 8 Deputy Rafael, clearing
    #     +£4,000 final Broadway surplus -> £208,000 + £4,000 = £212,000!
    #   - YET with the £14,000 Scottish corporate matches frozen and Ewan's £21K
    #     Sitka spruce budget locked by municipal inspection, £212,000 sits
    #     EXACTLY £14,000 SHORT of £226,000!
    #   - LIVE COLLISION: trg_clydebank_scottish_timber_escrow_pact freezes
    #     Dr. Fiona Campbell's £35,000 Second Tranche rigidly at £212K vs £226K!
    #   - FRICTION (someone_behaves_badly): Daniel erupts bitterly across the
    #     oak at Graham Whitaker and charity law because £75,000 of his and
    #     Julian's own money sits locked in the exact same building until Sept 15!
    # =========================================================================
    p175 = (
        "Six days later on Sunday night, June 13, at 10:40 PM BST inside Royal Court's grimly lit oak boardroom "
        "forty-two hours before Tuesday's June fifteenth five o'clock wall, sitting beside Tessa Byrne, Daniel, "
        "Hannah Doyle, Callum Reid, Gareth Price, Sir Malcolm Aldridge, Graham Whitaker, and Ewan MacAllister "
        "linked live to St. Mark's mezzanine, Edinburgh, South Bank, and Dr. Fiona Campbell, I absorb the "
        "cruelest arithmetic of the entire year: Week Eight Deputy Rafael, Simone, and Naomi just smashed Week "
        "Twenty-Eight at ninety-four-point-six percent clearing four thousand final Broadway surplus pounds to "
        "lift Barclays to two hundred twelve thousand, YET with Alistair Finch's gala keeping those two Scottish "
        "corporate matches frozen and zero remaining subscriber wells left dry, we sit exactly fourteen thousand "
        "pounds short of two hundred twenty-six thousand. When Dr. Fiona Campbell states flatly that charity "
        "statute locks her thirty-five-thousand-pound second tranche at one penny under two hundred twenty-six "
        "thousand and Daniel explodes across the oak swearing at Graham Whitaker because seventy-five thousand "
        "pounds of our own recoupment sit locked in this exact building until September fifteenth, I keep both "
        "palms flat on the table and refuse to break charity law or turn on Whitaker: "
        '"Sit down, Daniel, and stop swearing at Graham Whitaker; you and I drafted the September fifteenth '
        "lock-up ourselves so Royal Court's charity indemnity would hold, and raiding charity reserves tonight "
        "hands Alistair Finch a Charity Commission kill-shot tomorrow morning. Hear the naked verdict cleanly "
        "across all four cities: ninety-four-point-six percent on Broadway gave us everything it owned, lifting "
        "verified conflict-free funds to two hundred twelve thousand pounds. Forty-two hours left, exactly "
        "fourteen thousand pounds short of two hundred twenty-six thousand, which keeps Dr. Fiona Campbell's "
        "thirty-five thousand locked AND drops Harriet's sixty thousand and the Royal Lyceum off the cliff at "
        "five PM Tuesday. Nobody sleeps cheap tomorrow: Tessa, open every final clean UK grant ledger at eight "
        "AM; Martha, check every last Broadway receivable; and tomorrow night at ten o'clock on Royal Court's "
        'bare boards we look at whatever real cash sits on the table."'
    )
    script175 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - NIGHT",
        "",
        "10:40 PM BST / 5:40 PM EDT. Harsh desk lamps cut across Barclays' ledger reading £212,000.00 VERIFIED. Julian, Tessa, Daniel, Hannah, Callum, Gareth, Sir Malcolm, Graham Whitaker, and Ewan face St. Mark, Moira MacLeod, Harriet Benton, and Dr. Fiona Campbell live on screen.",
        "",
        "MARTHA (ON SCREEN)",
        f"""Week Twenty-Eight certified at ninety-four-point-six percent under Deputy Rafael, zero discounts, clearing four thousand final Broadway surplus pounds straight into Barclays! That puts verified conflict-free funds at two hundred twelve thousand pounds, Tessa, and our subscriber desk hit zero new pledges all weekend! {sc("W", "group_or_faction", "grp_production_equity", 75, {"resources": "212000_verified_after_week_28_94_6pct_4k_surplus_stranded_14k_short_of_226k_gate", "alert_level": "all_is_lost_14k_shortfall_freezing_35k_caledonian_and_60k_nt"}, "Week 28 94.6% close added £4,000 lifting verified funds to £212,000, still £14,000 short of £226,000")}""",
        "",
        "FIONA (ON SCREEN)",
        f"""Two hundred twelve thousand verified against two hundred twenty-six thousand required under our signed Clydebank Accord. I wish I could bend charity statute for four hundred fifty good people, Julian, yet Caledonian Arts Trust cannot release thirty-five thousand pounds one single penny short of two hundred twenty-six thousand at five PM Tuesday. {sc("N", "rule_or_effect", "trg_clydebank_scottish_timber_escrow_pact", 75, {"activation_status": "firing", "intensity_level": "212k_verified_vs_226k_gate_14k_short_holding_35k_caledonian_tranche_locked"}, "Clydebank Accord's £226K simultaneous-release gate holds Fiona Campbell's £35K strictly frozen at £212K")}""",
        "",
        "Daniel shoves his wooden chair back with a sharp crack, stabbing one finger straight across the oak at Graham Whitaker.",
        "",
        "DANIEL",
        f"""Fourteen thousand bloody pounds?! Are you listening to this, Graham?! Seventy-five thousand pounds of my advance and Julian's savings are sitting right inside your charity vault locked until September fifteenth, and we are about to lose Edinburgh, National Theatre's sixty thousand, and six months of work over fourteen thousand pounds because Alistair Finch bought two dinners at the Balmoral?! Release fourteen thousand of our own money tomorrow morning! {sc("M", "person_or_agent", "npc_daniel", 75, {"emotional": "grounded_unsentimental_resolve -> raw_cornered_fury_over_14k_trap"}, "Daniel erupted at the brutal irony of missing £226K by £14K while £75K of his and Julian's money sits locked until Sept 15")}""",
        "",
        "WHITAKER",
        "If I release fourteen thousand of subordinated reserve early, Royal Court's touring indemnity voids automatically under Charity Commission law, Daniel! You wrote that exact clause yourself!",
        "",
        "JULIAN",
        "Sit down, Daniel, and stop swearing at Graham Whitaker; you and I drafted the September fifteenth lock-up ourselves so Royal Court's charity indemnity would hold, and raiding charity reserves tonight hands Alistair Finch a Charity Commission kill-shot tomorrow morning. Hear the naked verdict cleanly across all four cities: ninety-four-point-six percent on Broadway gave us everything it owned, lifting verified conflict-free funds to two hundred twelve thousand pounds. Forty-two hours left, exactly fourteen thousand pounds short of two hundred twenty-six thousand, which keeps Dr. Fiona Campbell's thirty-five thousand locked AND drops Harriet's sixty thousand and the Royal Lyceum off the cliff at five PM Tuesday. Nobody sleeps cheap tomorrow: Tessa, open every final clean UK grant ledger at eight AM; Martha, check every last Broadway receivable; and tomorrow night at ten o'clock on Royal Court's bare boards we look at whatever real cash sits on the table.",
        "",
        "HARRIET (ON SCREEN)",
        "Forty-two hours, Julian. If fourteen thousand clean pounds do not clear by Tuesday five PM, National Theatre's sixty thousand lapses by board mandate. I am sorry.",
        "",
        "TESSA",
        "Eight AM sharp tomorrow, everybody. Fourteen thousand pounds between us and August.",
    ])

    beat175 = {
        "turn_metadata": {
            "beat_id": 175,
            "scene_title": "Ninety-Four Point Six and Fourteen Thousand Short",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-06-13T21:40:00Z",
            "in_world_day_label": "Sunday, June 13, 2027 | 10:40 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "6 days 10 hours 10 minutes",
            "calendar_check": "Advances monotonically +6d 10h 10m from Beat 174 (Mon June 7 11:30:00Z -> Sun June 13 21:40:00Z; Sunday 10:40 PM BST London / 5:40 PM EDT NYC).",
            "why_cut_here": "Delivers Season 3 Act III's gut-punch 'All Is Lost' multi-trigger collision: even a blazing 94.6% Week 28 (+£4K -> £212K) leaves them stranded exactly £14,000 short of £226K, colliding trg_september_lockup_reciprocity_deed (£75K untouchable!) directly against trg_clydebank_scottish_timber_escrow_pact (£35K frozen!) and trg_edinburgh_national_repertoire_crucible (£60K NT lapsing!).",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Daniel wants Whitaker to release £14K of their own locked £75K; Whitaker and Fiona refuse to break charity statute; Julian holds the legal line with 42 hours left.",
                    "what_if_they_fail": "Missing £14,000 triggers a £109,000 cascade (£14K + £35K Caledonian + £60K NT) wiping out the Royal Lyceum twin-bill at Tuesday 5 PM.",
                    "why_now": "10:40 PM Sunday June 13, 42 hours to the immutable June 15 5 PM BST wall.",
                },
                "value_charge_flip": "momentum: radiant_94_6pct_broadway_triumph -> brutal_14k_statutory_wall",
                "active_opposition_and_clock": "42 hours to June 15 5 PM BST; £14,000 short of £226,000 gating £35,000 Caledonian + £60,000 NT.",
                "someone_behaves_badly": "Daniel shoves his chair back loudly and explodes straight at Graham Whitaker demanding early release of £14K of his own locked £75K.",
            },
            "core_problem": "IS: Doing everything right—94.6% on Broadway, 48% Lyceum pre-sale, 119 capped subscribers, Sitka spruce union crew—still lands £14,000 short of statutory clearing while their own £75K sits locked in the same building. SHOULD: Refuse to break charity law and confront Monday's final 24-hour reckoning clean.",
            "pressure_and_dilemma": "Hold strict statutory integrity facing a £109K cascading collapse in 42 hours, or raid locked charity reserves and hand Alistair Finch a legal kill-shot.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone watches from St. Mark's screen as Julian holds the London room steady under Daniel's eruption.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark smashed 94.6% cleanly, yet anti-billionaire governance bars easy Mayfair money.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "42 hours to June 15 5 PM BST; Harriet confirms NT's £60K lapses automatically if £14K misses.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Week 8 Deputy Rafael delivered 94.6% cleanly on Broadway; Callum rotates next if Edinburgh survives.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "COLLISION LIVE: £75K (£35K Julian + £40K Daniel) stays legally untouchable until Sept 15, sparking Daniel's furious clash with Whitaker.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "42 hours left; £212,000 verified vs £226,000 needed (£14K short).",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "COLLISION LIVE: Fiona Campbell enforces her £226K simultaneous-release gate rigidly, keeping Caledonian's £35K locked at £212K.",
                },
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": [
                        "St. Mark closed Week 28 at 94.6% adding £4,000 -> £212,000 verified",
                        "They sit exactly £14,000 short of £226,000 with 42 hours to June 15 5 PM",
                        "Touching his locked £40K or Julian's £35K voids Royal Court's charity touring indemnity instantly",
                    ],
                    "falsely_believes": [
                        "There is zero lawful source of £14,000 left anywhere in London or Scotland before Tuesday afternoon",
                    ],
                    "hides": [
                        "Exhausted shame over snapping at Graham Whitaker once Julian reminds him they wrote the clause themselves",
                    ],
                    "must_not_know": [
                        "That Alistair Finch is about to courier a velvet-polite £14,000 Co-Presentation trap Monday night AND Kenneth Hargrave is about to walk through Royal Court's stage door with his uncle's 1972 Charter",
                    ],
                    "nested_tom": [
                        "Daniel believes Alistair Finch's wholly legal Balmoral dinners just beat them by fourteen thousand pounds",
                    ],
                },
            },
            "cause_and_effect": "Week 28 smashes 94.6% (+£4K -> £212K) yet Finch's corporate freeze leaves them £14,000 short of £226K -> Because of that, Fiona locks £35K, Daniel explodes over their locked £75K, and Julian refuses to violate Charity Commission law -> Irreversible consequence: the company enters Monday June 14 staring down a £109,000 cascading collapse with 42 hours left.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Gives a stoic, noble speech accepting defeat gracefully.",
                    "original_chosen_reaction": "Shoves his chair back loudly and explodes straight at Graham Whitaker over the sheer absurdity of losing Edinburgh by £14K while £75K of his and Julian's money sits locked in the same vault.",
                    "new_light_reframe": "Makes the 'All Is Lost' beat viscerally human—highlighting the exact teeth of trg_september_lockup_reciprocity_deed colliding live with trg_clydebank_scottish_timber_escrow_pact.",
                    "voice_fingerprint_check": "Raw, sharp playwright exasperation ('Fourteen thousand bloody pounds?! Seventy-five thousand pounds of my advance and Julian's savings are sitting right inside your charity vault').",
                },
                {
                    "character_id": "npc_fiona",
                    "obvious_cliche_reaction": "Relents emotionally and waives the £14,000 shortfall.",
                    "original_chosen_reaction": "Expresses genuine Scottish regret while holding charity statute unbending down to the single penny.",
                    "new_light_reframe": "Preserves absolute institutional credibility—hard triggers NEVER silently soften.",
                    "voice_fingerprint_check": "Crisp, scrupulous Glasgow solicitor firmness ('cannot release thirty-five thousand pounds one single penny short of two hundred twenty-six thousand').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, hollowed-out clarity feeling the sheer weight of £14,000 standing between six months of honest work and total collapse.",
                    "whole_life_pressure": "Zero personal cash left to wire; £35,000 locked until Sept 15; 42 hours to Tuesday 5 PM BST.",
                    "sensory_perceptions": {
                        "sight": "Barclays' stark black £212,000.00 line glowing across dark oak beside Daniel's white-knuckled chair.",
                        "hearing": "The harsh scrape of Daniel's chair and Harriet's quiet 'I am sorry' from South Bank.",
                        "touch_and_kinesthetics": "Cold oak table surface under both open palms.",
                        "smell": "Stale London coffee and night rain on Chelsea glass.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 114 standing inside this exact boardroom with five minutes to 4:45 PM staring at a £28,000 hole—except tonight there is zero scenery left to cut."],
                    "emotions": {
                        "surface_emotion": "grave_unflinching_steadiness",
                        "hidden_underlying_emotion": "aching_fear_that_this_time_clean_arithmetic_actually_ran_out_of_road",
                    },
                    "needs": ["Exhaust every lawful Monday option before 10:00 PM tomorrow night without breaking a single covenant"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Weeks of mortgage stress, stripped boards, and locked savings finally boiling over at the sheer cruelty of £14,000.",
                    "whole_life_pressure": "His Brooklyn 90-day mortgage bridge already cost $3,500 out of pocket strictly so Edinburgh could happen.",
                    "sensory_perceptions": {
                        "sight": "Graham Whitaker's unblinking steel spectacles across the oak.",
                        "hearing": "Julian cutting his outburst cleanly without lecturing him.",
                        "touch_and_kinesthetics": "Back of his wooden chair gripped tight.",
                        "smell": "Cold tea and damp wool.",
                        "taste": "Metallic stress.",
                    },
                    "triggered_memories": ["Beat 147 spending $3,500 on a 90-day mortgage bridge and drafting the three-tooth Reciprocity Deed himself."],
                    "emotions": {
                        "surface_emotion": "sharp_bitter_frustration",
                        "hidden_underlying_emotion": "helpless_grief_watching_winter_quarters_and_the_glass_porch_stall_inches_from_scotland",
                    },
                    "needs": ["Find a clean, legal way to bridge £14,000 tomorrow before 5 PM Tuesday"],
                    "intentions": "Apologize privately to Whitaker tomorrow morning and scour every Dramatists Guild emergency grant line.",
                    "internal_monologue": "Fourteen thousand pounds while seventy-five thousand of our own money sits behind that door. Julian is right—I wrote the lock-up myself. God, I hate how well Alistair Finch reads a calendar.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Smooth, silk-gloved triumph drafting a wholly legal Monday evening courier offer for Tessa Byrne.",
                    "whole_life_pressure": "Waiting until Monday evening June 14—19 hours before cutoff—when every small-grant well in London is confirmed dry.",
                    "sensory_perceptions": {
                        "sight": "A crisp Mayfair solicitor's two-page 'Joint Edinburgh Co-Presentation Offer' for £14,000 flat.",
                        "hearing": "Quiet chime of his Belgravia clock.",
                        "touch_and_kinesthetics": "Heavy fountain pen poised calmly above cream stationery.",
                        "smell": "Leather desk blotter and single malt.",
                        "taste": "Peated Scotch.",
                    },
                    "triggered_memories": ["Beat 111 watching Arthur Lindholm offer Julian a resignation deal at the Connaught—making sure his own £14,000 offer looks ten times more civilized and tempting."],
                    "emotions": {
                        "surface_emotion": "urbane_patient_certainty",
                        "hidden_underlying_emotion": "cool_satisfaction_believing_he_finally_cornered_the_coop_cleanly_inside_the_law",
                    },
                    "needs": ["Deliver his £14,000 Co-Presentation Offer Monday night when Julian has zero clean alternatives left"],
                    "intentions": "Courier the £14,000 Co-Presentation Offer (co-producer billing on Royal Lyceum + first-refusal on Daniel's next play) to Royal Court Monday night at 9:45 PM.",
                    "internal_monologue": "Fourteen thousand pounds short with nineteen hours left. Tomorrow at nine-forty-five I hand Tessa Byrne a civilized cheque: co-producer billing on the Lyceum and first refusal on Daniel's next script. Let us see whether pure Co-Op pride survives Tuesday five o'clock.",
                    "offscreen_activity": "Finalizes a wholly legal £14,000 'Joint Edinburgh Co-Presentation Offer' scheduled for late Monday evening courier delivery to Royal Court.",
                },
            ],
        },
        "screenplay_beat": {"script": script175},
        "player_handoff": {
            "active_dilemma": "Even a blistering 94.6% Week 28 close left the Co-Op stranded at £212,000—exactly £14,000 short of £226,000 gating £35,000 Caledonian and £60,000 National Theatre with 42 hours left!",
            "prompt": "Step onto Royal Court's quiet bare boards Monday night June 14 at 10:00 PM BST—19 hours before June 15 5:00 PM—for Season 3 Act III's irreversible Cliffhanger!",
        },
    }

    # =========================================================================
    # BEAT 176: Mon June 14, 2027 - 21:00:00Z (+23h 20m from Beat 175; 10:00 PM BST / 5:00 PM EDT)
    # Royal Court Downstairs Stage, London (Bare Boards under one warm work-lamp)
    # Linked Live to St. Mark (Simone, Naomi, Rafael, Martha, Claire, Greg).
    # SEASON 3 ACT III CLIFFHANGER — 19 HOURS TO JUNE 15 5:00 PM BST!
    #   - Every ordinary UK/US grant well ran dry Monday; Barclays stands at
    #     £212,000, EXACTLY £14,000 short of £226,000 (gating Fiona's £35K +
    #     Harriet's £60K + Royal Lyceum = £109K cascade!).
    #   - TWO IRREVERSIBLE DOORS COLLIDE AT 10:00 PM:
    #     1. Tessa holds Alistair Finch's 9:45 PM couriered "Joint Edinburgh
    #        Co-Presentation Offer": £14,000 wired before Tuesday noon cleanly
    #        in exchange for co-producer billing on the Royal Lyceum twin-bill
    #        AND commercial first-refusal on Daniel's next play! (Pure legal
    #        Mayfair velvet collar testing trg_transatlantic_coop_guild_charter!)
    #     2. Kenneth Hargrave walks quietly through Royal Court's unlocked stage
    #        door carrying a Lincoln's Inn stamped folder: Clause Twelve of his
    #        uncle Martin Hargrave's 1972 Edinburgh Charter holds a verified,
    #        unexercised £16,000 Scottish Educational Matinee Public-Trust
    #        Stipend — STRICTLY CONTINGENT on Julian and ALL FIVE LEADS running
    #        one live, unedited bare-stage student craft workshop BEFORE Tuesday
    #        3:00 PM AND inviting Peter Halvorsen's King's Theatre apprentices
    #        into the room under open Equity minutes!
    #   - FADE OUT on Julian, Hannah, Callum, Daniel, Tessa, and Simone on wire
    #     with 19 hours to June 15 5:00 PM BST -> Launching Chunk 14 Finale!
    # =========================================================================
    p176 = (
        "Twenty-three hours later on Monday night, June 14, at 10:00 PM BST, nineteen hours before Tuesday's "
        "immovable June fifteenth five o'clock cutoff, standing on Royal Court's stripped Beat One-Fourteen raw "
        "wooden boards beneath one warm work-lamp beside Hannah Doyle, Callum Reid's sideways chair, Daniel, "
        "Gareth Price, and Ewan MacAllister while Simone, Naomi Delgado, Rafael, Martha Rosen, Claire, and Greg "
        "Okafor listen live on speaker from St. Mark's stage after every last UK and Broadway grant well came "
        "back dry at two hundred twelve thousand pounds, two irreversible doors slam onto our probate table at "
        "the exact same minute. First, Tessa Byrne sets down Alistair Finch's nine-forty-five PM couriered "
        "offer: fourteen thousand pounds wired cleanly by Tuesday noon in exchange for co-producer billing on "
        "our Royal Lyceum twin-bill and commercial first refusal on Daniel's next play. Seconds later, Kenneth "
        "Hargrave walks quietly through the unlocked stage door laying a stamped Lincoln's Inn deed beside "
        "Beat One-Twenty-Four's corner-signed notebook: sixteen thousand pounds from his uncle Martin's dormant "
        "1972 Edinburgh Educational Matinee Public Trust, strictly contingent on all five leads and me running "
        "one live, unedited bare-stage student craft workshop before Tuesday three PM AND inviting Peter "
        "Halvorsen's King's Theatre apprentices straight into the room under open Equity minutes. Setting my "
        "hand flat beside Finch's cream envelope without touching it, I meet both oceans straight with nineteen "
        "hours left to live: "
        '"Nineteen hours to June fifteenth five o\'clock, two hundred twelve thousand verified, fourteen thousand '
        "short of unlocking Fiona Campbell's thirty-five thousand and saving Harriet's sixty thousand. Look at "
        "the two doors standing open on our raw timber tonight: Door One is Alistair Finch's velvet fourteen-"
        "thousand-pound collar, totally legal, buying co-producer billing on our Lyceum and a leash on Daniel's "
        "next play, which requires unanimous Ensemble and Guild ratification under our Charter. Door Two is "
        "Kenneth Hargrave's sixteen-thousand-pound 1972 public trust stipend, clearing us two thousand pounds "
        "to the good ONLY if all five leads across both oceans run an unedited bare-stage craft open-house "
        "before Tuesday three PM AND invite Peter Halvorsen's King's Theatre apprentices inside our rehearsal "
        "room in plain daylight before Barclays closes. Zero shortcuts, zero cages: vote in daylight across both "
        'stages right now before midnight, because tomorrow at five PM decides whether Scotland lives."'
    )
    script176 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - NIGHT",
        "",
        "10:00 PM BST / 5:00 PM EDT. One warm work-lamp illuminates Tessa's stripped bare boards, Callum's sideways chair, and Beat 124's stitched notebook. Julian, Hannah, Callum, Daniel, Gareth, and Ewan face St. Mark's full company on speaker as Tessa sets down a cream Mayfair courier envelope.",
        "",
        "TESSA",
        f"""Every last grant desk closed at six PM, everybody: we stand dead on two hundred twelve thousand pounds, fourteen thousand short with nineteen hours left. Then fifteen minutes ago Alistair Finch's City solicitor couriered this wholly legal 'Joint Edinburgh Co-Presentation Offer': fourteen thousand pounds wired cleanly by Tuesday noon in exchange for co-producer billing on our Royal Lyceum twin-bill AND first commercial refusal on Daniel's next play! {sc("W", "group_or_faction", "grp_production_equity", 100, {"alert_level": "nineteen_hours_to_june_15_5pm_finch_14k_offer_vs_hargrave_1972_trust_stipend", "external_stance": "finch_offered_14k_co_presentation_trap_while_kenneth_hargrave_unveiled_16k_1972_public_trust"}, "Nineteen hours from June 15 5 PM, Alistair Finch offered a wholly legal £14K velvet co-presentation trap")}""",
        "",
        "The unlocked stage door swings quietly open. Kenneth Hargrave walks calmly onto the raw timber carrying a red-ribboned Lincoln's Inn deed.",
        "",
        "KENNETH",
        f"""Before anyone touches Alistair's stationery, Tessa and Julian, read what Lincoln's Inn Trust counsel certified at eight-thirty tonight. Clause Twelve of my uncle Martin's 1972 Edinburgh Festival Charter holds an unexercised sixteen-thousand-pound Scottish Educational Matinee Public-Trust Stipend, wholly conflict-free and outside Alistair's October commercial license. One iron statutory condition attached before Trust bankers wire at three-thirty PM Tuesday: your full five-lead ensemble and director must mount one unedited live bare-stage student craft workshop before Tuesday three PM, AND invite Peter Halvorsen's King's Theatre apprentices straight into the stalls under open Equity minutes! {sc("M", "person_or_agent", "npc_kenneth", 75, {"location": "royal_court_downstairs", "emotional": "dogged_quiet_determination -> serene_principled_vindication", "knowledge_gained": "Delivered Lincoln's Inn certified £16,000 1972 Educational Matinee Public-Trust Stipend contingent on an open craft workshop inviting Halvorsen's apprentices"}, "Kenneth Hargrave delivered the verified £16,000 1972 Edinburgh Public-Trust Stipend on Royal Court's bare boards")}""",
        "",
        "JULIAN",
        "Nineteen hours to June fifteenth five o'clock, two hundred twelve thousand verified, fourteen thousand short of unlocking Fiona Campbell's thirty-five thousand and saving Harriet's sixty thousand. Look at the two doors standing open on our raw timber tonight: Door One is Alistair Finch's velvet fourteen-thousand-pound collar, totally legal, buying co-producer billing on our Lyceum and a leash on Daniel's next play, which requires unanimous Ensemble and Guild ratification under our Charter. Door Two is Kenneth Hargrave's sixteen-thousand-pound 1972 public trust stipend, clearing us two thousand pounds to the good ONLY if all five leads across both oceans run an unedited bare-stage craft open-house before Tuesday three PM AND invite Peter Halvorsen's King's Theatre apprentices inside our rehearsal room in plain daylight before Barclays closes. Zero shortcuts, zero cages: vote in daylight across both stages right now before midnight, because tomorrow at five PM decides whether Scotland lives.",
        "",
        "HANNAH",
        "Open our bare boards wide to Peter Halvorsen's own apprentices tomorrow at noon and watch Alistair Finch choke on sixteen thousand pounds of Martin Hargrave's own 1972 ink? My vote is yes before you finish speaking.",
        "",
        "SIMONE (V.O.)",
        "Five leads, two oceans, nineteen hours to five o'clock, and zero velvet collars! Send Peter Halvorsen's apprentices our open link tonight, Julian; tomorrow morning we earn Scotland in broad daylight!",
        "",
        "FADE OUT.",
    ])

    beat176 = {
        "turn_metadata": {
            "beat_id": 176,
            "scene_title": "Nineteen Hours to Five O'Clock",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-06-14T21:00:00Z",
            "in_world_day_label": "Monday, June 14, 2027 | 10:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "23 hours 20 minutes",
            "calendar_check": "Advances monotonically +23h 20m from Beat 175 (Sun June 13 21:40:00Z -> Mon June 14 21:00:00Z; Monday 10:00 PM BST London / 5:00 PM EDT NYC — exactly 19 hours before Tuesday June 15 5:00 PM BST cutoff).",
            "why_cut_here": "Delivers Season 3 Act III's unforgettable 19-hour Cliffhanger launching directly into Chunk 14 (Season 3 Finale, Beats 177-192): £212,000 verified (£14,000 short of £226,000 gating £35K Caledonian + £60K NT) as Alistair Finch's legal £14K velvet Co-Presentation trap collides head-on with Kenneth Hargrave's verified £16K 1972 Public-Trust Stipend requiring an unedited open-door craft workshop inviting Peter Halvorsen's King's Theatre apprentices!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alistair Finch wants to buy co-producer billing and Daniel's next play for £14,000; Kenneth Hargrave offers £16,000 of Martin Hargrave's 1972 trust ONLY if the Co-Op opens its raw craft to students and Halvorsen's own apprentices before Tuesday 3 PM.",
                    "what_if_they_fail": "Missing £226,000 by 5:00 PM Tuesday collapses Fiona's £35K, Harriet's £60K, and the Royal Lyceum twin-bill simultaneously.",
                    "why_now": "10:00 PM Monday June 14, 19 hours to June 15 5:00 PM BST cutoff.",
                },
                "value_charge_flip": "final_hour_stakes: stranded_14k_despair -> razor_19_hour_choice_between_velvet_collar_and_radical_open_craft",
                "active_opposition_and_clock": "19 hours to June 15 5:00 PM BST (£14K gap gating £35K Caledonian + £60K NT -> £261K); 17 hours to Tuesday 3:00 PM workshop clearing cutoff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Commercial capital offers an effortless £14,000 cheque in exchange for subtle ownership, while genuine open craft demands opening the doors wide even to Peter Halvorsen's rival apprentices under a 19-hour clock. SHOULD: Carry this irreversible choice straight into Season 3 Finale (Chunk 14, Beats 177-192) to clear June 15 and face August's four-block Edinburgh premiere!",
            "pressure_and_dilemma": "CHUNK 13 SEASON 3 ACT III CLIFFHANGER: 7 active triggers colliding live, 19 hours until June 15 5:00 PM BST, £212,000 verified vs £226,000 gate (£14,000 short), Alistair Finch's legal £14,000 Co-Presentation Offer vs Kenneth Hargrave's £16,000 1972 Educational Trust Stipend inviting Halvorsen's apprentices onto bare boards!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone backs Julian live across the Atlantic entering tomorrow's decisive 19-hour June 15 sprint.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Finch's £14,000 Co-Presentation Offer explicitly tests the Charter's unanimous Ensemble & Guild anti-buyout ratchet.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "19 hours to June 15 5 PM BST: £16K 1972 Trust Stipend would push Barclays to £228K (+£2K over £226K) -> £263K with Fiona's £35K!",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "All five leads must chair tomorrow's unedited student & apprentice craft workshop cleanly under open Equity minutes.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Julian's £35K and Daniel's £40K stay wholly intact through Sept 15 with zero charity breach.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "19 hours remain on the 30-day June 15 wall; every actor held the 72-hour disclosure pact cleanly.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "Inviting Halvorsen's King's Theatre apprentices into tomorrow's open workshop fulfills the Four-Block Daylight Accord in its purest form while racing to unlock Fiona's £35K at £226K!",
                },
            ],
            "who_knows_what": {
                "npc_kenneth": {
                    "knows": [
                        "Lincoln's Inn Trust counsel certified Clause Twelve's dormant £16,000 1972 Educational Matinee Public-Trust Stipend wholly outside Alistair Finch's October license",
                        "Unlocking the £16,000 by Tuesday 3:30 PM requires an unedited bare-stage student craft workshop inviting Halvorsen's King's Theatre apprentices",
                    ],
                    "falsely_believes": [
                        "Alistair Finch will try to block Peter Halvorsen's apprentices from attending Tuesday's workshop",
                    ],
                    "hides": [
                        "Deep quiet joy honoring his late uncle's true 1972 bare-boards spirit strictly inside executed law",
                    ],
                    "must_not_know": [
                        "That Peter Halvorsen himself will walk into Tuesday's workshop beside his apprentices out of sheer artistic curiosity",
                    ],
                    "nested_tom": [
                        "Kenneth believes Julian and all five leads will reject Finch's £14,000 velvet offer unanimously tonight",
                    ],
                },
            },
            "cause_and_effect": "Stranded £14,000 short at £212,000 with 19 hours left after Beat 175's all-is-lost audit -> Because of that, Alistair Finch couriers a legal £14K velvet Co-Presentation trap at the exact minute Kenneth Hargrave arrives with Martin Hargrave's certified £16K 1972 Educational Trust Stipend -> Irreversible consequence: the ensemble votes in daylight to open bare boards to Halvorsen's own apprentices ahead of Tuesday 5:00 PM, locking Chunk 13's electric Act III Cliffhanger for Season 3 Finale (Chunk 14, Beats 177-192).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kenneth",
                    "obvious_cliche_reaction": "Writes a personal billionaire check out of his own pocket to save the day.",
                    "original_chosen_reaction": "Stays 100% faithful to his solicitor character: brings a strictly audited, legally conditioned £16,000 1972 public educational trust deed whose exact test embodies the story's core theme—opening craft even to rival apprentices.",
                    "new_light_reframe": "Resolves the £14,000 trap not with deus-ex-machina charity, but with a high-wire Tuesday afternoon crucible that bridges directly into Chunk 14's June 15 clearing and August Edinburgh climax.",
                    "voice_fingerprint_check": "Measured, exacting Lincoln's Inn precision ('wholly conflict-free and outside Alistair's October commercial license. One iron statutory condition attached').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Incandescent, crystal-clear recognition seeing how every strand from Beat 1's white spike tape to Beat 124's stitched notebook converges onto tomorrow's open-door workshop.",
                    "whole_life_pressure": "19 hours to Tuesday June 15 5:00 PM BST; Barclays clearing cutoff at 4:45 PM; £14,000 gating £109,000 total cascade.",
                    "sensory_perceptions": {
                        "sight": "Finch's untouched cream envelope lying four inches from Kenneth Hargrave's red-ribboned 1972 deed and Beat 124's corner-signed notebook.",
                        "hearing": "Simone's fierce, bright voice ringing across five time zones over Royal Court's quiet stage.",
                        "touch_and_kinesthetics": "Warmth of the overhead work-lamp against raw unpainted timber beneath his boots.",
                        "smell": "Old Chelsea stage wood and damp June night air from the unlocked stage door.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 1 clicking a brass lighter to guard secret technique—contrasted tonight with opening bare boards wide to Peter Halvorsen's own apprentices."],
                    "emotions": {
                        "surface_emotion": "electric_unflinching_command",
                        "hidden_underlying_emotion": "profound_exhilaration_facing_season_3_finale_completely_unarmored",
                    },
                    "needs": ["Enter Chunk 14 (Beats 177-192) to run Tuesday's open craft workshop, clear £263,000 by June 15 5:00 PM, and meet Peter Halvorsen four blocks apart in August Edinburgh"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce, bright theatrical glee picturing Alistair Finch's face when Martin Hargrave's own 1972 bare-boards trust defeats his £14,000 collar.",
                    "whole_life_pressure": "Zero sleep tonight preparing Tuesday noon's unedited bare-stage student and apprentice workshop.",
                    "sensory_perceptions": {
                        "sight": "Callum grinning silently beside his Beat 118 sideways wooden chair.",
                        "hearing": "Simone's unanimous vote echoing clear off the speaker.",
                        "touch_and_kinesthetics": "Corner-signed stitched notebook resting warm under her palm.",
                        "smell": "Timber dust and Chelsea night air.",
                        "taste": "Strong tea.",
                    },
                    "triggered_memories": ["Beat 154 watching four hundred people rise for eighty-two seconds of raw stagecraft while Julian sat behind gallery glass."],
                    "emotions": {
                        "surface_emotion": "fierce_incandescent_resolve",
                        "hidden_underlying_emotion": "joy_knowing_open_craft_just_turned_finchs_strongest_weapon_around",
                    },
                    "needs": ["Coordinate Tuesday noon's live London-New York open workshop and invite Halvorsen's apprentices cleanly before midnight"],
                    "intentions": "Draft the open workshop invitation with Gareth Price and Simone tonight.",
                    "internal_monologue": "Inviting Peter Halvorsen's apprentices onto bare boards using Martin Hargrave's own 1972 trust deed—that is the cleanest counter-punch in London theater history. Roll on Tuesday five o'clock.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Startled, genuine amusement receiving Gareth Price's 10:15 PM Equity invitation opening Royal Court's Tuesday bare-stage workshop to his own King's Theatre apprentices.",
                    "whole_life_pressure": "Alistair Finch will be livid if Halvorsen lets apprentices attend—yet Halvorsen refuses to let his producer cage young actors' education.",
                    "sensory_perceptions": {
                        "sight": "Equity UK's official Tuesday noon workshop invitation glowing on his Covent Garden desk.",
                        "hearing": "Late London buses humming past Drury Lane.",
                        "touch_and_kinesthetics": "Beat 45 silver pen rolling smoothly once across his fingers without clicking.",
                        "smell": "Aged Scotch and script paper.",
                        "taste": "Dry malt.",
                    },
                    "triggered_memories": ["Beat 169 telling Julian on Lothian Road he would hate to open four blocks south against a ghost light."],
                    "emotions": {
                        "surface_emotion": "delighted_ironic_admiration",
                        "hidden_underlying_emotion": "decision_to_escort_his_king_s_theatre_apprentices_into_sloane_square_himself_tomorrow_at_noon",
                    },
                    "needs": ["Watch Julian's five-lead ensemble work in daylight tomorrow noon and prepare for Chunk 14's August Edinburgh showdown"],
                    "intentions": "Accept Equity UK's open invitation for his apprentices—and sit quietly in Row Six himself tomorrow at noon.",
                    "internal_monologue": "Martin Hargrave's 1972 Educational Matinee Trust, inviting my own apprentices straight onto Royal Court's raw timber before three o'clock tomorrow. Alistair is going to explode—and I would not miss noon in Sloane Square for all the velvet in Mayfair.",
                    "offscreen_activity": "Receives Equity UK's open invitation for his King's Theatre apprentices to attend Tuesday noon's bare-stage workshop and decides to accompany them quietly into Row Six ahead of Chunk 14 (Beats 177-192).",
                },
            ],
        },
        "screenplay_beat": {"script": script176},
        "player_handoff": {
            "active_dilemma": "SEASON 3 ACT III CLIFFHANGER (BEAT 176 — 19 HOURS TO JUNE 15 5:00 PM BST): Verified funds sit at £212,000 (£14,000 short of the £226,000 gate releasing Fiona Campbell's £35,000 and protecting Harriet's £60,000 + Royal Lyceum). Alistair Finch just couriered a wholly legal £14,000 Co-Presentation Offer (buying Lyceum co-producer billing + first refusal on Daniel's next play), colliding head-on with Kenneth Hargrave's Lincoln's Inn certified £16,000 1972 Edinburgh Educational Matinee Public-Trust Stipend—strictly contingent on all five leads and Julian mounting an unedited bare-stage student craft workshop before Tuesday 3:00 PM AND inviting Peter Halvorsen's own King's Theatre apprentices into the room under open Equity minutes!",
            "prompt": "Launch Season 3 Finale (Chunk 14, Beats 177-192) from this 19-hour Tuesday June 15 clearing threshold through August's four-block Royal Lyceum vs. King's Theatre Edinburgh International Festival showdown!",
        },
    }

    return [(p173, beat173), (p174, beat174), (p175, beat175), (p176, beat176)]


def build_chunk_13_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        build_chunk_13_part_a()
        + build_chunk_13_part_b()
        + build_chunk_13_part_c()
        + build_chunk_13_part_d()
    )


def append_curated_chunk_13_qa(qa_path: Path) -> int:
    """Append high-signal Beat 1->176 cross-season multi-hop, live trigger-collision, and Season 3 Act III QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "open_career_honesty_vs_schedule_six_cage",
            "target_entity": "npc_rafael",
            "evidence_beats": [6, 39, 42, 62, 63, 160, 161, 162, 163, 165],
            "question": "Trace how Julian and Week 5 Deputy Simone resolved Rafael's, Naomi Delgado's, and Claire's Beat 160 outside career offers without coercive non-competes, citing the exact Season 1 callbacks and legal clause that settled Rafael's decision.",
            "ground_truth": {
                "career_resolutions": "Refusing Beat 63-style non-competes, Julian invoked Rafael's Beat 6 $400 checking account truth and gave him 72 full hours with Greg Okafor to inspect Peter Halvorsen's 40-page Duke of York's contract (Beat 161). Claire crisply declined Halvorsen's contingent August email on Equity record while keeping post-August 29 open (Beat 161). Week 5 Deputy Simone and Naomi engineered an August 25 Edinburgh-to-Chicago handoff right on Beat 1's white spike tape so Naomi plays four Edinburgh weeks AND opens her September 1 Chicago directing residency (Beat 162). On Wednesday's open Equity video call (Beat 163), Rafael and Greg exposed Schedule Six (page 34)—Alistair Finch's unilateral right to reorder above-the-title billing in October plus a 9-month exclusivity blackout (echoing Arthur Lindholm's Beat 39 demotion rider). Halvorsen honestly admitted he could not strike Finch's clause while challenging Julian on actor economics; Martha and Tessa answered with a 40% equal-share Edinburgh Touring Profit-Share Pool across all five leads and stage management with zero private side-bribes. At 11:52 PM Wednesday, Rafael declined King's Theatre in open daylight refusing to trade Beat 42's equal billing for Finch's Schedule Six cage (Beat 165).",
            },
        },
        {
            "category": "broadway_89_6_cross_default_collision_and_cure_lifecycle",
            "target_entity": "trg_weiss_fourteen_day_broadway_cure",
            "evidence_beats": [132, 148, 160, 165, 166, 170, 172],
            "question": "Trace the complete lifecycle of trg_weiss_fourteen_day_broadway_cure across Beats 165-172, including every existing trigger it collided with when Week 25 dipped to 89.6% and the exact weekly percentages that retired it.",
            "ground_truth": {
                "cure_lifecycle": "Halvorsen's press blitz and summer revivals pulled St. Mark midweek advance to 89.4% (Beat 165) and closed Week 25 Sunday May 23 at 89.6% (Beat 166), colliding three active triggers simultaneously: logging Week 1 below 90.0% under Clause Four (trg_transatlantic_coop_guild_charter), threatening to freeze Julian's fees while his £35K remained locked through September 15 (trg_september_lockup_reciprocity_deed), and triggering Ronald Weiss's Cross-Default Clawback Notice on £45,000 of cleared Barclays escrow (trg_june_15_dual_stage_solvency_covenant). Julian and Martha pinned Weiss's attorney to Section Nine's 14-day statutory cure (trg_weiss_fourteen_day_broadway_cure): two consecutive weeks >=91.0% through Sunday June 6 with zero discounts or demotions. Driven by Nadia Osei and Owen Pritchard's joint story and Rafael's daylight return under Week 6 Deputy Naomi and Week 7 Deputy Hannah, St. Mark roared back to 92.4% in Week 26 (Beat 170, extinguishing Clause Four's re-freeze and adding £3,500 surplus) and 93.8% in Week 27 (Beat 172, adding £3,500 surplus and explicitly retiring trg_weiss_fourteen_day_broadway_cure permanently).",
            },
        },
        {
            "category": "clydebank_spruce_bypass_and_halvorsen_silver_pen_callback",
            "target_entity": "trg_clydebank_scottish_timber_escrow_pact",
            "evidence_beats": [45, 114, 118, 124, 155, 159, 167, 168, 169],
            "question": "How did Ewan MacAllister's Clydebank Scenic Co-Op turn Alistair Finch's Lothian Stage Freight lockout around, what hard rails did Dr. Fiona Campbell lock in Beat 168, and how did Beat 169 pay off Season 1 Beat 45's silver pen callback?",
            "ground_truth": {
                "clydebank_and_halvorsen": "To bypass Alistair Finch's exclusive Lothian Stage Freight lock (+£28,000 shock, Beat 159), Julian, Daniel, Tessa, Hannah, and Callum (bringing Beat 118's sideways wooden chair) met veteran Clydeside master carpenter Ewan MacAllister (54) in Leith (Beat 167). Milling kiln-dried Sitka spruce with brass bushings and six contracted Scottish BECTU union riggers cut the £28,000 freight shock to £21,000 (-£7,000, revising June 15's total from £268,000 to £261,000) AND fulfilled Dr. Fiona Campbell's Beat 155 Scottish-crew rider. On the Royal Lyceum stage (Beat 168), Fiona signed trg_clydebank_scottish_timber_escrow_pact binding her £35,000 Second Tranche to automatic simultaneous release ONLY when Barclays clears £226,000 before June 15 5 PM BST plus a Four-Block Daylight Non-Sabotage rule. Two hours later on Lothian Road with Hannah Doyle sitting openly two tables away beside Beat 124's stitched notebook (Beat 169), Peter Halvorsen laid his Beat 45 silver pen completely flat without clicking once, engaging Julian in an unsentimental adult duel over commercial scale vs. ensemble ownership before offering a sporting warning about Finch's upcoming June corporate gala and municipal rigging pressure.",
            },
        },
        {
            "category": "exact_pound_for_pound_june_14_audit_and_act_3_cliffhanger",
            "target_entity": "trg_edinburgh_national_repertoire_crucible",
            "evidence_beats": [148, 157, 159, 167, 168, 170, 171, 172, 174, 175, 176],
            "question": "Audit every verified pound between May 15 (£154,500) and Monday night June 14 (Beat 176), explain why the Co-Op stands exactly £14,000 short despite Week 28's 94.6% close, and state the exact two competing doors confronting Julian with 19 hours left.",
            "ground_truth": {
                "june_14_audit": "Revised June 15 ceiling: £261,000 (£240K base + £28K Lothian shock - £7K Clydebank Sitka spruce reduction), requiring £226,000 verified cash/NT to trigger simultaneous release of Dr. Fiona Campbell's £35,000 Caledonian Second Tranche. Verified ledger across Chunk 13: £154,500 May 15 locked base (£94.5K Barclays + £60K NT) + £3,500 Week 26 Broadway surplus (92.4%, Beat 170) + £24,000 EIF Royal Lyceum 48% 72-hour public box-office advance (Beat 171) + £3,500 Week 27 Broadway surplus (93.8%, Beat 172) + £22,500 across 119 capped-donor (£2,500 max) Transatlantic Repertory Subscribers (Beat 172) + £4,000 Week 28 Broadway surplus (94.6%, Beat 175) = £212,000 verified. Because Alistair Finch's August 4 Euston Sleeper Train Gala lawfully froze £14,000 in expected Scottish corporate matches while Edinburgh City Council's rigging order locked Ewan's £21K budget solid (Beat 174), and Julian's £35K plus Daniel's £40K remain legally untouchable until Sept 15 (Beat 175), they stand exactly £14,000 short of £226,000 with 19 hours left (Beat 176)—colliding Alistair Finch's couriered £14,000 Joint Co-Presentation Offer (buying Lyceum co-producer billing + first refusal on Daniel's next play) against Kenneth Hargrave's Lincoln's Inn certified £16,000 1972 Edinburgh Educational Matinee Public-Trust Stipend contingent on an unedited Tuesday bare-stage student workshop inviting Peter Halvorsen's own King's Theatre apprentices.",
            },
        },
        {
            "category": "chunk_13_adult_parity_and_morning_reckoning_contrast",
            "target_entity": "trg_offstage_parity_vow",
            "evidence_beats": [13, 64, 164, 165, 173, 174],
            "question": "How did Chunk 13's two consensual Grove Street sequences (Beats 164-165 and Beats 173-174) honor trg_offstage_parity_vow and structure emotional parity directly against escalating commercial pressure?",
            "ground_truth": {
                "adult_parity": "In Beat 164 (Wednesday night 90 minutes before Rafael's midnight decision), Julian silenced his phone beside Beat 64's spare brass key and admitted unarmored that Peter Halvorsen's noon pay question scared him, sharing an unhurried night cutting via fade-to-black straight into Beat 165's twin morning reckoning (Rafael's 11:52 PM daylight refusal paired with Martha's 89.4% Broadway Cross-Default alarm). In Beat 173 (Sunday night after Week 27's 93.8% close retired Weiss's Cross-Default permanently), Julian powered his phone dark on Grove Street before Monday's Heathrow flight, celebrating an ensemble where everyone stays freely before cutting via fade-to-black straight into Beat 174's Monday dawn ambush (Finch's Balmoral gala freezing £14,000 in Scottish corporate matches and Edinburgh's municipal rigging lock).",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_chunk_14_handoff_brief(handoff_path: Path) -> None:
    """Append Season 3 Finale Launchpad Brief (Chunk 14: Beats 177-192 — June 15 Clearing & August Four-Block Edinburgh Climax)."""
    extra = """
---

## 3. Season 3 Finale Launchpad Brief (Chunk 14: Beats 177-192 — *June Fifteenth Clearing & The Four-Block Edinburgh Climax*)

### Season 3 Act III Settled Ledger (Beats 161-176 — Closed & Irreversible)
1. **Open Adult Career Honesty Without Cages (Beats 161-165):** Refusing Beat 63-style non-competes, Julian invoked Rafael's Beat 6 $400 checking truth and gave him 72 full hours with Greg Okafor. **Claire** crisply declined Halvorsen's contingent August email on Equity record (Beat 161). Week 5 Deputy **Simone** and **Naomi Delgado** built an **August 25 Edinburgh-to-Chicago handoff** right on Beat 1's white spike tape so Naomi plays 4 full Lyceum weeks AND directs Chicago September 1 (Beat 162). On Wednesday's open Equity call with **Peter Halvorsen** (Beat 163), Rafael exposed Alistair Finch's **Schedule Six** (Beat 39-style unilateral October billing reorder + 9-month exclusivity blackout); Martha & Tessa established a **40% equal-share Edinburgh Touring Profit-Share Pool** across all five leads and stage management with zero side-bribes, and Rafael declined King's Theatre cleanly at 11:52 PM in open daylight (Beat 165).
2. **Broadway 89.6% Cross-Default Collision & Complete Cure Lifecycle (`trg_weiss_fourteen_day_broadway_cure` -> `expired`, Beats 166-172):** When Halvorsen's press blitz dropped St. Mark Week 25 to **89.6%** (Beat 166), Clause Four Week 1 fired AND Ronald Weiss served a **Cross-Default Clawback Notice on £45,000** while Julian's £35K stayed locked until Sept 15. Julian planted **`trg_weiss_fourteen_day_broadway_cure`** (14 days, Weeks 26-27 `>=91.0%` zero discounts). Rotating smoothly through Week 6 Deputy Naomi, Week 7 Deputy Hannah, and Week 8 Deputy Rafael, St. Mark smashed **92.4%** (Week 26, Beat 170 -> Clause Four reset, `+£3,500`), **93.8%** (Week 27, Beat 172 -> **`trg_weiss_fourteen_day_broadway_cure` EXPIRED EXPLICITLY**, Weiss's £45K locked permanently, `+£3,500`), and **94.6%** (Week 28, Beat 175 -> `+£4,000`).
3. **Clydebank Scottish Spruce Accord & Beat 45 Silver Pen Duel (`trg_clydebank_scottish_timber_escrow_pact`, Beats 167-169):** Veteran Clydeside union master carpenter **Ewan MacAllister (54)** (Clydebank Scenic & Rigging Co-Op) milled Daniel's deck locally in Sitka spruce with brass bushings and 6 Scottish BECTU riggers for **£21,000**, cutting **£7,000** off Finch's £28K Lothian Stage Freight shock (revising June 15's total from £268K to **£261,000**) and satisfying Dr. Fiona Campbell's Scottish-crew rider. Fiona signed **`trg_clydebank_scottish_timber_escrow_pact`** locking her **£35,000** Second Tranche for simultaneous release ONLY when Barclays clears **£226,000** before June 15 5 PM BST + a strict **Four-Block Daylight Non-Sabotage** rule. On Lothian Road beside Hannah Doyle (Beat 169), Peter Halvorsen laid his Beat 45 **silver pen** flat unclicked and delivered an honest sporting warning about Finch's June gala and city-rigging squeeze.
4. **Exact Pound-for-Pound Ledger & 19-Hour Act III Cliffhanger (Beats 171-176):**
   - **Verified Funds at Beat 176:** `£154,500` (May 15 locked base) + `£3,500` (Week 26) + `£24,000` (Royal Lyceum 48% 72-hour public advance) + `£3,500` (Week 27) + `£22,500` (119 capped-donor `<=£2,500` Transatlantic Repertory Subscribers) + `£4,000` (Week 28 94.6%) = **`£212,000` verified conflict-free!**
   - **The Exact £14,000 Trap:** Alistair Finch's wholly legal August 4 Euston Sleeper Train Gala froze `£14,000` in expected Scottish corporate matches while Edinburgh City Council's rigging-inspection order locked Ewan's £21K budget solid (Beat 174), stranding Barclays **exactly £14,000 short of £226,000** (gating Fiona's `£35,000` + Harriet's `£60,000` + Royal Lyceum!) while Julian's £35K & Daniel's £40K stay legally untouchable until Sept 15 (Beat 175).
   - **Beat 176 (Mon June 14, 10:00 PM BST — 19 Hours to June 15 5:00 PM BST):** Alistair Finch's couriered **£14,000 Joint Edinburgh Co-Presentation Offer** (Lyceum co-producer billing + first refusal on Daniel's next play) collides head-on with **Kenneth Hargrave's** Lincoln's Inn certified **£16,000 1972 Edinburgh Educational Matinee Public-Trust Stipend** — strictly contingent on Julian and all five leads running **one unedited live bare-stage student craft workshop before Tuesday 3:00 PM** AND **inviting Peter Halvorsen's King's Theatre apprentices straight into the stalls under open Equity minutes** (and off-screen, Halvorsen decides to escort his apprentices into Sloane Square Row Six himself!).

### Active Triggers Entering Chunk 14 (All 7 Live & Colliding)
1. **`trg_offstage_parity_vow`** (`active` — Julian & Simone): Unarmored Grove Street parity carrying into June 15 clearing and August Edinburgh.
2. **`trg_transatlantic_coop_guild_charter`** (`active` / `firing` — St. Mark strong at 94.6%; Finch's £14K Co-Presentation Offer explicitly tests the Charter's unanimous anti-buyout clause).
3. **`trg_edinburgh_national_repertoire_crucible`** (`active` / `firing` — **19 hours** to June 15 5:00 PM BST; clearing £16K Trust Stipend -> £228K + £35K Fiona = £263K vs £261K unlocks August 4-29 Edinburgh!).
4. **`trg_five_lead_deputy_rotation_compact`** (`active` / `firing` — All five leads unite live across London/NYC for Tuesday noon's unedited student & apprentice workshop; Callum/Simone/Naomi/Hannah/Rafael rotate into August Edinburgh with Naomi's Aug 25 Chicago bridge!).
5. **`trg_september_lockup_reciprocity_deed`** (`active` — Julian's £35K & Daniel's £40K locked cleanly through September 15, 2027).
6. **`trg_june_15_dual_stage_solvency_covenant`** (`active` / `firing` — Final 19 hours of the 30-day sprint; ready to certify & retire on June 15 5:00 PM BST!).
7. **`trg_clydebank_scottish_timber_escrow_pact`** (`active` / `firing` — £212K verified vs £226K simultaneous-release trigger for Fiona's £35K; inviting Halvorsen's apprentices fulfills the Four-Block Daylight Accord in its purest form!).
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_12_checkpoint()
    beats = build_chunk_13_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 13, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 13 Season 3 Act III (Beats 161-176) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=161):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = int(v.metrics.get("clean_words", 0))
        d_ratio = float(v.metrics.get("dialogue_ratio", 0.0))
        print(
            f"  Beat {offset:03d} [{beat_json['turn_metadata']['in_world_timestamp']}] "
            f"words={clean_words} "
            f"dial_ratio={d_ratio:.3f} "
            f"inline_sc={v.metrics.get('inline_state_changes')} "
            f"errors={len(v.errors)} warnings={len(v.warnings)}"
        )
        for e in v.errors:
            print(f"    ERROR: {e}")
        for w in v.warnings:
            print(f"    WARN:  {w}")

        total_errors += len(v.errors)
        total_warnings += len(v.warnings)
        assert v.ok, f"Beat {offset} failed validation with errors: {v.errors}"
        assert len(v.warnings) == 0, f"Beat {offset} produced warnings: {v.warnings}"
        assert 350 <= clean_words <= 500, (
            f"Beat {offset} visible word count {clean_words} outside required 350-500 window!"
        )
        assert d_ratio >= 0.80, f"Beat {offset} dialogue ratio {d_ratio:.3f} below 0.80 target!"

        engine.apply_beat(player_input, beat_json)
        beat_metrics.append({
            "beat_id": offset,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "clean_words": clean_words,
            "dialogue_ratio": d_ratio,
            "inline_state_changes": v.metrics.get("inline_state_changes"),
        })

    assert engine.beat_count == 176, f"Expected 176 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Rejecting coercive non-competes after Beat 160's disclosures, Julian and Week 5 Deputy Simone back Claire's "
        "crisp refusal of Peter Halvorsen, engineer an August 25 Edinburgh-to-Chicago handoff on Beat 1's white spike "
        "tape for Naomi Delgado, and sit with Rafael and Equity counsel as Schedule Six exposes Alistair Finch's "
        "Beat 39-style October billing cage; backed by a 40% equal touring profit pool, Rafael declines triple scale "
        "in daylight. When Week 25 slips to 89.6%, colliding Clause Four with Ronald Weiss's £45K Cross-Default, "
        "Julian plants trg_weiss_fourteen_day_broadway_cure while Scottish master carpenter Ewan MacAllister's Sitka "
        "spruce deck trims £7K off Lothian Freight (£261K wall) and unlocks Fiona Campbell's "
        "trg_clydebank_scottish_timber_escrow_pact (£226K gate). After Halvorsen's unclicked Beat 45 silver pen "
        "warning on Lothian Road, St. Mark smashes 92.4%, 93.8% (retiring Weiss's cure), and 94.6% alongside £24K "
        "Lyceum pre-sales and £22.5K capped subscribers (£212K), yet Finch's gala freezes £14K—colliding his £14K "
        "velvet offer against Kenneth Hargrave's £16K 1972 Trust Stipend nineteen hours before June 15."
    )
    engine.arc_summaries.append({
        "chunk_index": 13,
        "beat_range": "161-176",
        "time_span": "2027-05-16T21:10:00Z -> 2027-06-14T21:00:00Z (28d 23h 50m across 16 sequential beats)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    em_dash_count = sp_text.count("—")
    assert em_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {em_dash_count} em-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_with_curated = append_curated_chunk_13_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=14,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_14_handoff.md",
    )
    append_chunk_14_handoff_brief(handoff_path)

    chunk13_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_13_beats": len(beats),
        "chunk_13_errors": total_errors,
        "chunk_13_warnings": total_warnings,
        "chunk_13_visible_words": chunk13_words,
        "chunk_13_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in beat_metrics) / len(beat_metrics), 3
        ),
        "cumulative_visible_words": cum_visible_words,
        "cumulative_total_words_with_notes": cum_total_words_with_notes,
        "full_screenplay_em_dashes": em_dash_count,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "final_clock_iso": engine.clock_iso,
        "active_triggers_count": len(active_triggers),
        "active_triggers": active_triggers,
        "all_triggers_tracked_count": len(all_triggers),
        "trigger_statuses": all_triggers,
        "arc_summaries_count": len(engine.arc_summaries),
        "chronicle_word_count": len(chronicle_summary.split()),
        "chunk_13_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 13 (SEASON 3 ACT III) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
