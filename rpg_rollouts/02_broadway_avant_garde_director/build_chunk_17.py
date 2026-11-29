#!/usr/bin/env python3
"""Build Chunk 17 (Beats 225-240, Season 4 Act III: Twin Curtains Across the Thames & The Chancery Reckoning)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 16 checkpoint (beat_count == 224,
running build_chunk_16.py first if needed), advances 16 sequential HBO-grade beats
(Beats 225-240) with monotonic ISO timestamps (2027-10-14T20:55:00Z ->
2027-10-29T16:15:00Z), validates every beat via validate_beat() asserting 0 errors,
0 warnings, 350-500 visible words, >=80% dialogue discipline, zero em-dashes, and
zero en-dashes, folds all inline W/M/N state changes, pays off Opening Night's
sacred unrecorded curtain on Ewan MacAllister's Sitka spruce and the 10:15 PM
unsealing of Thames Broadcast's High Court antitrust writ, drives through morning
reviews (Lyttelton clearing NT Finance's 94.0% floor at 94.6% -> 95.1%), Alistair
Finch's realistic commercial calculus, Clive Henshaw's subpoenaed Sept 29 vent
email, Monday's London High Court Chancery confrontation under UK TULRCA/Albany
labor immunity, Justice Henderson's Ring-Fence Undertaking (retiring
trg_live_capture_broadcast_rights_dilemma cleanly and planting
trg_chancery_ringfence_capture_audit), Thames Broadcast's permanent £90K NT
youth-education grant cancellation (planting trg_south_bank_youth_endowment_pledge),
St. Mark Broadway's Week 41 (91.2%) and Week 42 (91.6%) Clause Four thaw,
Duke of York's Oct 28 first-mover Clean-Glass broadcast across 412 cinemas
(after Clive, Ewan, Priya, and Nadia kill Finch's motorized pan-head hands-off),
delivers two earned consensual adult sensual sequences under trg_offstage_parity_vow
(50% non-graphic soft-erotic prose / 50% crisp HBO fade-to-black into dawn
reckoning), closes on a razor-sharp Season 4 Finale runway (Beat 240: 13 days to
Lyttelton's Nov 11 capture, 14 days to Nov 12 Court of Appeal, 17 days to Nov 15
Broadway solvency & £52K youth-endowment cutoff), appends a Chunk 17 chronicle
summary to engine.arc_summaries, and exports:
  - world_state.json (240 cumulative beats)
  - beats.jsonl (240 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 240 beats, zero em-dashes, zero en-dashes)
  - benchmark_qa.jsonl (cross-season Beat 1->240 multi-hop & trigger QA)
  - chunk_18_handoff.md (Season 4 Finale handoff brief for Beats 241-256)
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
CHUNK16_SCRIPT = OUT_DIR / "build_chunk_16.py"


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


def ensure_chunk_16_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-224 Chunk 16 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 224:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 16 checkpoint (Beats 1-224) first...")
        subprocess.run([sys.executable, str(CHUNK16_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 224, f"Expected Chunk 16 checkpoint at beat_count==224, got {engine.beat_count}"
    return engine


def build_chunk_17_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 225-228: Unrecorded Air on Scottish Spruce, The 5:45 PM Writ Unsealed, Five Stars Across Waterloo Bridge, Southwark Slate Before Chancery."""

    # =========================================================================
    # BEAT 225: Thu Oct 14, 2027 - 20:55:00Z (+3h40m from Beat 224; 9:55 PM BST / 4:55 PM EDT)
    # National Theatre South Bank, Lyttelton Mainstage & Rear Sound Rail.
    # Opening Night unrecorded live performance climax: 86-second Amber Nine crossfade
    # on Ewan's flush spruce ramp, 9 seconds of unrecorded hush across 890 seats,
    # Imogen's mother & Rafael's mother in Row Six, Gallagher/Owen/Nadia in Row Four.
    # Opening Week inches to 93.9% (still 0.1% shy of NT Finance's 94.0% floor!)
    # and Gareth unlocks the steel ledger for the 10:15 PM High Court writ unsealing.
    # =========================================================================
    p225 = (
        "Three hours and forty minutes after sealing Thames Broadcast's High Court writ inside Gareth's ledger, "
        "at nine-fifty-five PM on Thursday Opening Night, October 14, I stand completely motionless at the dark rear sound rail "
        "of the packed eight-hundred-ninety-seat Lyttelton auditorium beside Daniel, Tessa Byrne, Harriet Benton, and Ewan MacAllister, "
        "with zero cameras in the circle and Beat One-Twenty-Four's stitched notebook closed inside my coat. "
        "As Claire calls the final eighty-six-second Amber Nine crossfade, Rafael glides dead level across Ewan's flush Sitka spruce ramp "
        "without a flicker of knee strain while Imogen Adeyemi locks Callum's sideways chair and Simone's porch stillness into nine unbroken "
        "seconds of unrecorded South Bank hush before all eight hundred ninety seats erupt around Row Four and Row Six. "
        "Only after all five leads take one flat linked bow and Harriet whispers that walk-up returns just nudged Opening Week to ninety-three-point-nine percent, "
        "still one-tenth shy of Finance's ninety-four-point-zero floor, do I speak quietly beside Daniel and Gareth: "
        "\"Nine full seconds across eight hundred ninety seats without a single camera lens stealing one blink, Daniel. "
        "Rafael took Ewan's spruce ramp dead level with his mother watching from Row Six, Imogen's mother is standing beside her wiping her eyes, "
        "and Robert Gallagher capped his pen before blackout even lifted. Ninety-three-point-nine percent tonight means morning print decides "
        "that last tenth for Harriet's board. Give our actors fifteen minutes to hug their families in the stalls, then bring Priya and Gareth's "
        "locked ledger upstairs to the River Boardroom at ten-fifteen sharp so we read Thames Broadcast's writ in full.\""
    )

    script225 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON AUDITORIUM - NIGHT",
        "",
        "9:55 PM BST / 4:55 PM EDT. Zero cameras occupy the dark circle. Under Amber Nine on Ewan's Sitka spruce, Rafael glides dead level across the flush stage-right ramp toward Simone, Imogen, Hannah, and Callum's sideways chair. Nine unbroken seconds hold 890 patrons motionless before blackout detonates into a roaring standing ovation.",
        "",
        "CLAIRE (OVER HEADSET)",
        f"""Eighty-six seconds flat on Ewan's ramp, zero lateral twist on Rafael's knee, zero lenses in the room, and nine full seconds before the stalls remembered how to breathe! House lights up, company taking one flat five-lead bow! {sc("W", "location", "loc_lyttelton_stage", 75, {"atmosphere": "electric_86_second_amber_nine_stillness -> transcendent_unrecorded_oct_14_opening_night_ovation"}, "All five equal leads held 890 patrons through 86-second level spruce shift and 9 seconds of unrecorded stillness")}""",
        "",
        "Down in Row Four, Robert Gallagher stands first capping his fountain pen beside Owen Pritchard and Nadia Osei. Two rows behind them, Imogen's mother from Manchester grips Rafael's mother's forearm beaming through the applause.",
        "",
        "EWAN",
        "Did you hear that flush spruce ramp under Rafael's boots, Daniel? Not one creak, not one knee hitch, and not one bloody camera fan anywhere in the house! Scottish timber held the South Bank!",
        "",
        "DANIEL",
        f"""Nine seconds, Julian. Nine real seconds nobody on earth can scrub backward on a telephone. Watching Imogen hold that silence beside Simone while Callum's chair caught the last edge of Amber Nine... God, I am glad I fought for three unrecorded weeks. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "austere_costed_compromise -> fiercely_vindicated_live_stillness"}, "Daniel witnessed his three-week unrecorded Opening Night mandate land across 890 live seats")}""",
        "",
        "Harriet Benton glances down once at her glowing box-office terminal in the aisle shadow, voice taut beneath her genuine smile.",
        "",
        "HARRIET",
        f"""Box office just closed tonight's final walk-up returns, Julian and Tessa: tonight sold one hundred point zero percent, pulling Lyttelton Opening Week from ninety-three-point-eight up to ninety-three-point-nine percent! One razor-thin tenth shy of Finance's ninety-four-point-zero mandate, resting squarely on Robert Gallagher's morning notice! {sc("N", "rule_or_effect", "trg_south_bank_autumn_repertory_transfer", 50, {"activation_status": "firing", "intensity_level": "opening_night_triumph_93_9pct_one_tenth_shy_of_94_0pct_awaiting_morning_reviews"}, "Lyttelton Opening Night sold 100% nudging Opening Week to 93.9%, 0.1% shy of NT Finance's 94.0% floor", trigger_id="trg_south_bank_autumn_repertory_transfer")}""",
        "",
        "TESSA",
        "And Owen Pritchard just texted from the lobby: Peter Halvorsen and Nadia Patel brought Duke of York's down to thunder across Waterloo Bridge too. Gareth is already unlocking the steel ledger case backstage.",
        "",
        "JULIAN",
        f"""Nine full seconds across eight hundred ninety seats without a single camera lens stealing one blink, Daniel. Rafael took Ewan's spruce ramp dead level with his mother watching from Row Six, Imogen's mother is standing beside her wiping her eyes, and Robert Gallagher capped his pen before blackout even lifted. Ninety-three-point-nine percent tonight means morning print decides that last tenth for Harriet's board. Give our actors fifteen minutes to hug their families in the stalls, then bring Priya and Gareth's locked ledger upstairs to the River Boardroom at ten-fifteen sharp so we read Thames Broadcast's writ in full. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "razor_season_4_act_2_cliffhanger_command -> serene_opening_night_resolve"}, "Julian honored unrecorded Opening Night live craft before calling the 10:15 PM High Court unsealing")}""",
        "",
        "GARETH",
        "Steel case stays locked until ten-fifteen sharp, Julian. Let five sovereign actors have their families first; High Court waits twenty minutes upstairs.",
    ])

    beat225 = {
        "turn_metadata": {
            "beat_id": 225,
            "scene_title": "Unrecorded Air on Scottish Spruce",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-10-14T20:55:00Z",
            "in_world_day_label": "Thursday, Oct 14, 2027 - 09:55 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 40 minutes",
            "calendar_check": "Advances monotonically +3h40m from Beat 224 (2027-10-14T17:15:00Z) to Thu Oct 14 20:55:00Z (9:55 PM BST); Lyttelton Opening Night curtain verified.",
            "why_cut_here": "Enters directly on the 9-second unrecorded live stillness and 86-second ramp payoff, cutting right as 93.9% leaves one razor tenth pending morning press and Gareth's locked writ clock ticks to 10:15 PM.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and the Co-Op want fifteen unpolluted minutes of Opening Night grace while Harriet needs the final 0.1% for NT Finance and Gareth holds Thames Broadcast's sealed writ for 10:15 PM",
                    "what_if_they_fail": "Opening Night's triumph blurs straight into courtroom panic before morning reviews even lock 94.0%",
                    "why_now": "Curtain just fell at 9:55 PM BST, leaving 20 minutes before 10:15 PM unsealing",
                },
                "value_charge_flip": "live_craft_triumph: threatened -> incandescently_proven_yet_surrounded_by_legal_siege",
                "active_opposition_and_clock": "Thames Broadcast's 5:45 PM High Court antitrust writ locked inside Gareth's case for 10:15 PM + NT Finance's 94.0% floor (currently 93.9%)",
                "someone_behaves_badly": None,
            },
            "core_problem": "Live unrecorded craft just achieved a 9-second triumph across 890 seats, yet commercial antitrust litigation and 0.1% of box-office math wait outside the stage door.",
            "pressure_and_dilemma": "Claim the unrepeatable human joy of Opening Night for twenty minutes while knowing a High Court injunction threatens both Barclays' £90K bridge and Nordic's £360K deal at 10:15 PM.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "On theatre property during Opening Night curtain call; personal parity holds steady."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Clause Four zero-fee freeze remains active on Broadway while St. Mark rebounds at 90.5%."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Lyttelton Opening Night sells 100%, edging Opening Week to 93.9%, 0.1% shy of NT Finance's 94.0% mandate."},
                {"trigger_id": "trg_live_capture_broadcast_rights_dilemma", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"], "interaction_or_collision": "Zero cameras entered Lyttelton tonight honoring Daniel's three-week unrecorded rule."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Imogen Adeyemi opens on full equal fifth parity with her Manchester mother in Row Six and one flat five-lead bow."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Both houses opened live cleanly across Waterloo Bridge while Thames Broadcast's writ awaits 10:15 PM unsealing."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Condition One (Lyttelton >=94.0%) sits 0.1% away at 93.9%; Condition Two (£90K Barclays) faces Monday's High Court freeze motion."},
            ],
            "who_knows_what": {
                "npc_harriet": {
                    "knows": ["Lyttelton Opening Night sold 100%, pulling Opening Week to 93.9% (0.1% shy of NT Finance's 94.0% floor)", "Thames Broadcast's High Court writ opens upstairs at 10:15 PM"],
                    "falsely_believes": ["Clearing 94.0% tomorrow morning will automatically convince NT Finance to co-fund High Court defense costs"],
                    "hides": ["Fierce relief watching Robert Gallagher cap his pen in Row Four before blackout even lifted"],
                    "must_not_know": ["That Thames Broadcast's parent is preparing to permanently cancel NT's £90K youth grant if they lose in Chancery"],
                    "nested_tom": ["Harriet believes Gallagher's morning notice will easily push Lyttelton past 94.0% before Friday noon"],
                },
                "npc_daniel": {
                    "knows": ["All five leads held 9 full seconds of unrecorded hush across 890 seats on Ewan's spruce ramp"],
                    "falsely_believes": ["Priya's union exemption will squash Thames Broadcast's writ in ten minutes flat"],
                    "hides": ["Quiet awe at Imogen's Manchester mother weeping beside Rafael's mother in Row Six"],
                    "must_not_know": ["That Clive Henshaw's September 29 midnight email to Copenhagen will create a dangerous discovery flashpoint Saturday"],
                    "nested_tom": ["Daniel believes Julian sealing the writ until 10:15 PM saved the exact stillness that just conquered Row Four"],
                },
                "npc_ewan": {
                    "knows": ["His flush Sitka spruce ramp carried Rafael's knee across 86 seconds with zero creak or twist"],
                    "falsely_believes": ["His carpentry work for October is mostly finished until Lyttelton's November 11 capture"],
                    "hides": ["Deep fatherly pride hearing 890 Londoners go silent on Clydebank spruce"],
                    "must_not_know": ["That Alistair Finch's contractor is about to mount a motorized pan-head under Duke of York's baffle before Oct 28"],
                    "nested_tom": ["Ewan believes his brass pins inside Gareth's steel case will stay safe until Covent Garden's inspection"],
                },
            },
            "cause_and_effect": "Beat 224 sealed Thames Broadcast's High Court writ until 10:15 PM -> Because of that, all five leads played Opening Night unpolluted to 9 seconds of unrecorded hush and 93.9% Opening Week -> Irreversible consequence: live craft conquers Row Four, setting up the 10:15 PM unsealing of Thames Broadcast's High Court writ upstairs.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet",
                    "obvious_cliche_reaction": "Breaks into triumphant tears claiming NT Finance is already beaten.",
                    "original_chosen_reaction": "Smiles genuinely yet immediately reports the exact 93.9% decimal still 0.1% short of 94.0%.",
                    "new_light_reframe": "Keeps institutional gravity alive even at peak artistic ovation.",
                    "voice_fingerprint_check": "Box-office decimals and Finance Chair thresholds belong distinctly to Harriet Benton.",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Gives a grand victory speech thanking Julian for everything.",
                    "original_chosen_reaction": "Fixes narrowly on the fact that nobody on earth can scrub 9 live seconds backward on a phone.",
                    "new_light_reframe": "Grounds his playwright ethos in concrete tactile reality rather than sentiment.",
                    "voice_fingerprint_check": "Dry, unvarnished obsession with unrepeatable live pauses is purely Daniel.",
                },
                {
                    "character_id": "npc_ewan",
                    "obvious_cliche_reaction": "Stays silently in the background clapping politely.",
                    "original_chosen_reaction": "Brags briskly about zero creak on the flush spruce ramp and zero camera fans in the circle.",
                    "new_light_reframe": "Elevates blue-collar union craft to equal authorship of the silence.",
                    "voice_fingerprint_check": "Clydeside timber pride and blunt brogue belong uniquely to Ewan MacAllister.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep earned quiet from staying wholly hands-off at the rear rail, tempered by sharp readiness for 10:15 PM.",
                    "whole_life_pressure": "Broadway director fees still frozen at zero under Clause Four while living lean in Southwark.",
                    "sensory_perceptions": {
                        "sight": "Five equal silhouettes taking one linked bow across warm Sitka spruce as 890 patrons rise.",
                        "hearing": "Roaring stalls applause rolling up to the sound rail after nine seconds of total hush.",
                        "touch_and_kinesthetics": "Hands resting cool and motionless on the brushed aluminum rail beside Beat 124's closed notebook.",
                        "smell": "Warm Sitka spruce dust and wool coats in a packed auditorium.",
                        "taste": "Dry autumn air and faint lobby espresso.",
                    },
                    "triggered_memories": ["Beat 1 white spike tape under fluorescent tubes nearly a full year ago."],
                    "emotions": {"surface_emotion": "serene_unhurried_pride", "hidden_underlying_emotion": "razor_alertness_for_10_15_pm_writ"},
                    "needs": ["Give the actors fifteen clean minutes with their families before High Court business begins"],
                    "intentions": "Convene the River Boardroom at 10:15 PM sharp with Priya and Gareth.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Relief that his stubborn three-week unrecorded rule justified itself across 890 strangers.",
                    "whole_life_pressure": "Brooklyn apartment radiator inspection email waiting unread on his phone.",
                    "sensory_perceptions": {
                        "sight": "Robert Gallagher capping his fountain pen in Row Four beside Owen Pritchard.",
                        "hearing": "Sustained standing applause bouncing softly off concrete Lyttelton walls.",
                        "touch_and_kinesthetics": "Fingers resting lightly on his capped red pen inside his jacket pocket.",
                        "smell": "Warm timber and faint theatre-programme ink.",
                        "taste": "Bitter canteen tea from half-hour.",
                    },
                    "triggered_memories": ["Beat 56's seven seconds at St. Mark Critics' Preview."],
                    "emotions": {"surface_emotion": "quiet_fierce_vindication", "hidden_underlying_emotion": "dread_over_10_15_pm_lawsuit"},
                    "needs": ["Savor ten minutes of live unrecorded triumph before lawyers take the room"],
                    "intentions": "Walk down to hug Simone and Imogen before climbing upstairs at 10:15 PM.",
                    "internal_monologue": "Nine seconds nobody can rewind on a phone screen. Worth every bitter row with Martha.",
                },
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Institutional vigilance refusing to let euphoria erase a 0.1% Finance shortfall.",
                    "whole_life_pressure": "Finance Chair requested an 8:00 AM Friday box-office confirmation call.",
                    "sensory_perceptions": {
                        "sight": "Glowing 93.9% figure on her handheld terminal contrasting with the roaring stalls.",
                        "hearing": "Claire's jubilant headset sign-off echoing faintly from the booth.",
                        "touch_and_kinesthetics": "Cold smartphone glass gripped tight in her palm.",
                        "smell": "Programme paper and cool concrete air.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Last Friday's brutal NT Finance Committee hearing over Thames Broadcast's £90K freeze."],
                    "emotions": {"surface_emotion": "poised_taut_joy", "hidden_underlying_emotion": "sharp_anxiety_over_monday_chancery_costs"},
                    "needs": ["Clear 94.0% cleanly off morning reviews and see what Thames Broadcast actually filed"],
                    "intentions": "Meet Priya upstairs at 10:15 PM with South Bank's legal officer on standby.",
                    "internal_monologue": "Ninety-three-point-nine. Gallagher capped his pen before the lights even came up, so tomorrow we clear ninety-four, unless Thames Broadcast freezes Barclays first.",
                },
                {
                    "character_id": "npc_ewan",
                    "entity_type": "human",
                    "unconscious_effects": "Craftsman's satisfaction hearing his flush bevel hold Rafael's stride completely silent.",
                    "whole_life_pressure": "Early morning timber supplier invoice back in Leith.",
                    "sensory_perceptions": {
                        "sight": "Rafael striding smoothly off the stage-right ramp without favoring his taped knee.",
                        "hearing": "Zero board squeak under 86 seconds of dead quiet.",
                        "touch_and_kinesthetics": "Sawdust-roughened thumbs hooked casually in his wool waistcoat.",
                        "smell": "Kiln-dried Sitka spruce warming under stage lamps.",
                        "taste": "Sharp Scottish peppermint.",
                    },
                    "triggered_memories": ["His father inspecting ship decking on the Clyde."],
                    "emotions": {"surface_emotion": "blunt_clydeside_pride", "hidden_underlying_emotion": "warm_respect_for_the_five_actors"},
                    "needs": ["Buy Rafael a pint once the lawyers finish upstairs"],
                    "intentions": "Check the stage-right ramp bolts after the house clears.",
                    "internal_monologue": "Not a single creak under that lad's knee. Let Mayfair keep their velvet drapes; spruce carried the night.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp legal urgency mapping TULRCA statutory immunity ahead of 10:15 PM.",
                    "whole_life_pressure": "Missed dinner waiting in NT's River Boardroom reviewing 48 pages of Chancery pleadings.",
                    "sensory_perceptions": {"sight": "Highlighted Chancery Competition Act paragraphs under a desk lamp.", "hearing": "Muffled distant applause rising through concrete floors.", "touch_and_kinesthetics": "Red pen clicking briskly against blue court ribbon.", "smell": "Cold coffee and toner.", "taste": "Stale black coffee."},
                    "triggered_memories": ["Her first UK labor injunction defense at Gray's Inn."],
                    "emotions": {"surface_emotion": "razor_forensic_focus", "hidden_underlying_emotion": "fierce_determination_to_hold_finch_in_the_ring"},
                    "needs": ["Brief the full Co-Op and Martha cleanly at 10:15 PM"],
                    "intentions": "Lay out the exact TULRCA labor-exemption line vs. producer-cartel risk.",
                    "internal_monologue": "Thames Broadcast is betting Alistair Finch bolts before Monday morning. If he stays under oath, their cartel claim breaks.",
                    "offscreen_activity": "Annotations complete on Thames Broadcast's 5:45 PM High Court writ inside the River Boardroom while phoning Equity UK's Queen's Counsel.",
                },
            ],
        },
        "screenplay_beat": {"script": script225},
        "player_handoff": {
            "active_dilemma": "Opening Night conquered Row Four with 9 seconds of unrecorded stillness and lifted Opening Week to 93.9% (0.1% shy of NT Finance's 94.0% floor), and now the 10:15 PM clock strikes to unseal Thames Broadcast's High Court antitrust writ upstairs.",
            "prompt": "Walk upstairs into the River Boardroom at 10:15 PM with the five leads, Daniel, Tessa, Harriet, Gareth, and Martha on screen as Priya Subramanian unseals Thames Broadcast's High Court antitrust motion.",
        },
    }

    # =========================================================================
    # BEAT 226: Thu Oct 14, 2027 - 21:20:00Z (+25m from Beat 225; 10:20 PM BST / 5:20 PM EDT)
    # National Theatre South Bank, River Boardroom.
    # Unsealing Thames Broadcast's 5:45 PM High Court Chancery antitrust/tortious-interference
    # writ. Realistic UK law (Competition Act 1998 Ch. I vs. TULRCA/Albany labor exemption).
    # Clive reports Copenhagen's fiduciary escrow-freeze warning; Martha warns Barclays' £90K
    # freeze activates Nov 15 closing; Hannah snaps at trusting Alistair Finch.
    # =========================================================================
    p226 = (
        "Twenty-five minutes later at ten-twenty PM inside National Theatre's glass-walled River Boardroom overlooking dark Thames lights, "
        "after Simone, Imogen Adeyemi, Rafael, Hannah Doyle, and Callum Reid finish hugging their families downstairs and gather around the oak table "
        "beside Daniel, Claire, Tessa Byrne, Harriet Benton, Gareth Price, and Clive Henshaw with Martha Rosen and Greg Okafor live on Manhattan speaker, "
        "Priya Subramanian cuts the blue court ribbon and lays out Thames Broadcast Holdings' emergency Monday ten-thirty AM High Court Chancery motion: "
        "Competition Act Chapter One unlawful producer cartelization and tortious interference demanding an immediate freeze on Nordic's three-hundred-sixty-thousand-pound deal "
        "AND Barclays' ninety-thousand-pound Broadway winter bridge. "
        "Listening calmly as Clive warns Copenhagen's general counsel will freeze our remaining two hundred seventy thousand if any injunction lands Monday, "
        "Martha snaps across the wire over forty Broadway paycheques, and Hannah Doyle erupts refusing to gamble our entire survival on Alistair Finch not cutting a Mayfair back-door exit before Monday, "
        "I keep both hands flat on the oak beside Priya's red-tabbed statute book and cut straight to the legal bone: "
        "\"Hear Priya's statutory knife edge cleanly: under British labor law, Equity UK negotiating perpetual actor residuals is immune from antitrust attack, "
        "so Thames Broadcast's Monday motion hinges on proving Alistair Finch and our Co-Op conspired as commercial producers behind closed doors. "
        "Hannah is right not to trust Mayfair sentiment; we rely on Alistair's math. "
        "Schedule Nine and Nadia Patel's thirteen-to-one ballot still block Finch from any non-residual stream, so if Thames Broadcast freezes Nordic Monday, Alistair loses October twenty-eighth too. "
        "Priya, call Halvorsen, Nadia, and Kenneth tonight: at eleven-thirty tomorrow after morning reviews print, we walk into Duke of York's in broad daylight and see straight to Finch's face whether he stands beside Equity UK or folds.\""
    )

    script226 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - NIGHT",
        "",
        "10:20 PM BST / 5:20 PM EDT. Dark Thames lamps blur past rain-streaked glass. Priya lays Thames Broadcast's blue-ribboned High Court Chancery motion beside Gareth's ledger before the London company while Martha and Greg listen live.",
        "",
        "PRIYA",
        f"""Read the exact legal trap: Thames Broadcast Holdings filed in High Court Chancery for an emergency Monday ten-thirty AM hearing alleging Competition Act Chapter One producer cartelization and tortious interference over Duke of York's cancelled US stream! Under UK TULRCA and Albany labor immunity, Equity UK bargaining over performer residuals is strictly exempt. Their ONLY shot at freezing Nordic's three hundred sixty thousand AND Barclays' ninety thousand Monday is convincing the judge your Co-Op and Alistair Finch conspired as commercial producers to divide October twenty-eighth and November eleventh! {sc("M", "person_or_agent", "npc_priya", 50, {"emotional": "razor_forensic_command -> steel_chancery_readiness"}, "Priya unsealed Thames Broadcast's High Court motion and isolated the TULRCA labor-exemption vs. producer-cartel fault line")}""",
        "",
        "Clive Henshaw taps a grim Copenhagen email flat onto the oak.",
        "",
        "CLIVE",
        f"""Nordic Art-House's general counsel read the writ thirty minutes ago. If Chancery grants even a temporary freeze Monday, Copenhagen suspends our remaining two hundred seventy thousand and demands Barclays' ninety thousand back! {sc("W", "group_or_faction", "grp_production_equity", 50, {"alert_level": "chancery_hearing_monday_1030am_copenhagen_escrow_review_barclays_90k_at_risk"}, "Copenhagen placed Nordic's £360K Clean-Glass package under fiduciary review pending Monday's 10:30 AM Chancery ruling")}""",
        "",
        "MARTHA (V.O.)",
        "And if Barclays freezes that ninety thousand Monday, Julian, my November fifteenth Broadway closing notice locks automatically even if St. Mark clears ninety-two percent Sunday!",
        "",
        "Hannah Doyle shoves her chair back sharply across the oak.",
        "",
        "HANNAH",
        f"""Hold everything! Our survival in High Court Monday depends on Alistair Finch NOT walking into the Garrick Club over breakfast tomorrow and cutting a Mayfair exit with Thames Broadcast?! I voted yes Monday for Nadia Patel's fourteen actors, NOT to hand our throats to Finch's lawyers! {sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "incandescent_principled_revulsion -> razor_anti_mayfair_fury"}, "Hannah erupted over Monday's Chancery defense relying on Alistair Finch refusing a private exit")}""",
        "",
        "HARRIET",
        "National Theatre's general counsel just warned me South Bank will NOT underwrite High Court defense costs unless Duke of York's stands beside Equity UK in open court Monday!",
        "",
        "JULIAN",
        f"""Hear Priya's statutory knife edge cleanly: under British labor law, Equity UK negotiating perpetual actor residuals is immune from antitrust attack, so Thames Broadcast's Monday motion hinges on proving Alistair Finch and our Co-Op conspired as commercial producers behind closed doors. Hannah is right not to trust Mayfair sentiment; we rely on Alistair's math. Schedule Nine and Nadia Patel's thirteen-to-one ballot still block Finch from any non-residual stream, so if Thames Broadcast freezes Nordic Monday, Alistair loses October twenty-eighth too. Priya, call Halvorsen, Nadia, and Kenneth tonight: at eleven-thirty tomorrow after morning reviews print, we walk into Duke of York's in broad daylight and see straight to Finch's face whether he stands beside Equity UK or folds. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "serene_opening_night_resolve -> razor_chancery_strategy_focus"}, "Julian framed Monday's High Court fight around Alistair Finch's own Schedule Nine and Oct 28 commercial math")}""",
        "",
        "SIMONE",
        "Eleven-thirty tomorrow morning in St. Martin's Lane, after Gallagher's print notice hits. Go get five hours of sleep, all of you; tonight belonged to Scottish spruce, tomorrow belongs to Chancery.",
    ])

    beat226 = {
        "turn_metadata": {
            "beat_id": 226,
            "scene_title": "The 5:45 PM Writ Unsealed",
            "location_id": "loc_nt_river_room",
            "in_world_timestamp": "2027-10-14T21:20:00Z",
            "in_world_day_label": "Thursday, Oct 14, 2027 - 10:20 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "25 minutes",
            "calendar_check": "Advances monotonically +25m from Beat 225 (2027-10-14T20:55:00Z) to Thu Oct 14 21:20:00Z (10:20 PM BST); River Boardroom spatial continuity verified.",
            "why_cut_here": "Unseals the exact UK competition vs. labor-exemption legal architecture, explodes Hannah's genuine friction over relying on Alistair Finch, and cuts straight to Friday 11:30 AM St. Martin's Lane.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Priya and Julian want the Co-Op and Alistair Finch aligned under UK statutory labor immunity before Monday 10:30 AM while Clive's Copenhagen board threatens escrow withdrawal and Hannah refuses to trust Mayfair",
                    "what_if_they_fail": "High Court freezes Nordic's £360K deal and Barclays' £90K bridge Monday, firing St. Mark's Nov 15 closing notice",
                    "why_now": "Monday 10:30 AM Chancery hearing sits 84 hours away and Finch could cut a private breakfast exit tomorrow morning",
                },
                "value_charge_flip": "legal_security: uncertain -> acutely_contingent_on_rival_standing_firm",
                "active_opposition_and_clock": "Thames Broadcast Holdings Monday 10:30 AM Chancery injunction + Copenhagen escrow review + NT general counsel cost refusal",
                "someone_behaves_badly": "Hannah shoves her chair back sharply and vents raw fury over relying on Alistair Finch's honesty after Beat 100 and Beat 220's non-amnesty rider.",
            },
            "core_problem": "UK TULRCA/Albany labor immunity defeats Thames Broadcast's antitrust writ cleanly ONLY if both houses prove they bound Clean-Glass under lawful union bargaining rather than commercial producer collusion, forcing the Co-Op to rely on Alistair Finch not folding.",
            "pressure_and_dilemma": "Either test Alistair Finch face-to-face in daylight tomorrow using his own Oct 28 cinema math, or fight Chancery split while Copenhagen pulls £360K and Martha loses St. Mark.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Company crisis room; Simone protects offstage equilibrium by cutting the meeting clean at 10:30 PM."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Clause Four remains frozen on Broadway; St. Mark depends on Barclays' £90K surviving Monday."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "NT general counsel refuses High Court defense indemnity unless Covent Garden stands alongside South Bank."},
                {"trigger_id": "trg_live_capture_broadcast_rights_dilemma", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"], "interaction_or_collision": "Copenhagen puts the remaining £270K and cleared £90K on fiduciary watch pending Monday 10:30 AM Chancery."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads remain unified inside the River Boardroom."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Directly attacked as a Competition Act Ch. I cartel; defended strictly via UK TULRCA/Albany union statutory exemption."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Martha warns Barclays' £90K freeze Monday automatically locks St. Mark's Nov 15 closing notice."},
            ],
            "who_knows_what": {
                "npc_priya": {
                    "knows": ["Thames Broadcast relies on framing the Oct 11 Duke of York's deal as a commercial producer cartel rather than Equity UK collective labor bargaining", "Julian scheduled a daylight St. Martin's Lane meeting at 11:30 AM Friday"],
                    "falsely_believes": ["All prior correspondence in the disclosure bundle is strictly clean union record"],
                    "hides": ["Quiet respect for how swiftly Julian grasped the Competition Act vs. TULRCA fault line"],
                    "must_not_know": ["That Clive Henshaw sent a frustrated Sept 29 midnight email to Copenhagen talking about squeezing Thames Broadcast out of London"],
                    "nested_tom": ["Priya believes Alistair Finch's own commercial self-interest over Oct 28 will outweigh Thames Broadcast's pressure"],
                },
                "npc_clive": {
                    "knows": ["Copenhagen's general counsel will pull the £270K balance and recall £90K if Monday's judge grants an interim injunction"],
                    "falsely_believes": ["His private late-night September emails to Copenhagen are irrelevant to a UK labor-law hearing"],
                    "hides": ["Faint, nagging unease remembering a sharp vent email he sent Copenhagen on Sept 29 after Thames Broadcast rejected residuals"],
                    "must_not_know": ["That Thames Broadcast's silks are already drafting a targeted discovery subpoena for his Sept 28-30 Copenhagen inbox"],
                    "nested_tom": ["Clive believes Equity UK's barristers will focus strictly on the Oct 5 and Oct 11 signed documents"],
                },
                "npc_hannah": {
                    "knows": ["Monday's Chancery defense requires Alistair Finch not cutting a quiet side exit over Friday breakfast"],
                    "falsely_believes": ["Alistair Finch will almost certainly sell South Bank out the second Thames Broadcast offers him cash"],
                    "hides": ["Bitter irritation that winning Opening Night gave her less than thirty minutes before Finch's name owned the room again"],
                    "must_not_know": ["That Thames Broadcast actually IS sliding a £160K private exit memo under Finch's Curzon Street door at 8:00 AM tomorrow"],
                    "nested_tom": ["Hannah believes Julian's cool math overestimates how much honor Finch has left"],
                },
            },
            "cause_and_effect": "Beat 225 concluded Opening Night at 93.9% -> Because of that, the company unsealed Thames Broadcast's writ at 10:20 PM exposing the TULRCA labor-exemption vs. producer-cartel trap and Copenhagen's escrow freeze warning -> Irreversible consequence: Julian sets an 11:30 AM Friday confrontation with Alistair Finch inside Duke of York's after morning reviews print.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_priya",
                    "obvious_cliche_reaction": "Promises easy courtroom victory while waving her briefcase.",
                    "original_chosen_reaction": "Pinpoints the exact Competition Act Chapter I vs. TULRCA/Albany legal crack that threatens Barclays' £90K.",
                    "new_light_reframe": "Makes UK competition/labor law an authentic, gripping dramatic engine.",
                    "voice_fingerprint_check": "Precise statutory framing and zero fluff belong strictly to Priya Subramanian.",
                },
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Nods solemnly about trusting former enemies.",
                    "original_chosen_reaction": "Shoves her chair back and refuses to pretend Beat 220's non-amnesty rider suddenly disappeared.",
                    "new_light_reframe": "Prevents easy reconciliation and sharpens Friday morning's genuine suspense over Finch.",
                    "voice_fingerprint_check": "Sharp Dublin-London steel and refusal of Mayfair absolution belong only to Hannah.",
                },
                {
                    "character_id": "npc_clive",
                    "obvious_cliche_reaction": "Assures everyone Nordic Art-House will back them no matter what.",
                    "original_chosen_reaction": "Delivers Copenhagen's cold fiduciary escrow-freeze warning bluntly.",
                    "new_light_reframe": "Reminds everyone European art-house money obeys boards and lawyers too.",
                    "voice_fingerprint_check": "Direct, weary broadcast-producer realism belongs strictly to Clive.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Analytical clarity kicking straight into gear without sliding back into covert manipulation.",
                    "whole_life_pressure": "Exhausted from Opening Night adrenaline with zero sleep buffer before Friday 11:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Blue court ribbon coiled beside Priya's red statute tabs on oak.",
                        "hearing": "Martha's tight Manhattan voice crackling over the boardroom speaker.",
                        "touch_and_kinesthetics": "Warm oak edge steady under his flat palms.",
                        "smell": "Rain-damp wool coats and cold filter coffee.",
                        "taste": "Dry tap water.",
                    },
                    "triggered_memories": ["Beat 219's velvet-stalls negotiation where Finch turned defeat into Oct 28 cinema leverage."],
                    "emotions": {"surface_emotion": "cool_forensic_command", "hidden_underlying_emotion": "sharp_awareness_that_barclays_90k_hangs_on_finch"},
                    "needs": ["Keep Hannah grounded and test Finch's real commercial math in daylight Friday"],
                    "intentions": "Meet Alistair Finch at 11:30 AM Friday with Priya, Halvorsen, Nadia Patel, and Kenneth Hargrave.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Barrister-sharp focus guarding Equity UK's historic residual precedent from antitrust sabotage.",
                    "whole_life_pressure": "Needs to file respondents' skeleton argument at the Rolls Building by 4:00 PM Saturday.",
                    "sensory_perceptions": {
                        "sight": "Highlighted Competition Act paragraphs reflecting overhead glass.",
                        "hearing": "Hannah's chair scraping hard across boardroom timber.",
                        "touch_and_kinesthetics": "Fingers pressed firmly over the blue court ribbon.",
                        "smell": "Fresh photocopier toner.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Her Beat 215 jubilation after Nadia Patel's 13-to-1 Equity ballot."],
                    "emotions": {"surface_emotion": "razor_forensic_command", "hidden_underlying_emotion": "fierce_urgency_to_lock_finch_under_oath"},
                    "needs": ["Obtain Alistair Finch's sworn witness statement confirming union collective pressure"],
                    "intentions": "Draft the Chancery Joint Labor-Exemption undertaking overnight before 11:30 AM.",
                    "internal_monologue": "One sworn statement from Finch admitting Nadia's ballot and Schedule Nine forced his hand, and Thames Broadcast's cartel claim collapses.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Burned reflex from Philippa Shaw's January betrayal flaring at Finch's name.",
                    "whole_life_pressure": "Throat still raw from two hours on Lyttelton's spruce.",
                    "sensory_perceptions": {
                        "sight": "Thames lights blurring through cold rain behind Harriet's shoulder.",
                        "hearing": "Clive's grim Copenhagen escrow warning.",
                        "touch_and_kinesthetics": "Palms gripping the wooden chair back tight.",
                        "smell": "Stage greasepaint and rain.",
                        "taste": "Warm honey-lemon lozenge.",
                    },
                    "triggered_memories": ["Beat 106 watching Philippa Shaw admit taking £45K from Finch's advisory trust."],
                    "emotions": {"surface_emotion": "blunt_principled_fury", "hidden_underlying_emotion": "fear_that_finchs_treachery_could_cost_marthas_crew_their_jobs"},
                    "needs": ["Ensure nobody hands Finch a silent escape hatch tomorrow morning"],
                    "intentions": "Demand full daylight minutes on whatever transpires in Covent Garden Friday.",
                    "internal_monologue": "Forty minutes after the best opening night of my life and we are back praying Alistair Finch keeps his word. Never again without iron teeth.",
                },
                {
                    "character_id": "npc_clive",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet guilt over whether his Copenhagen colleagues feel blindsided by London litigation.",
                    "whole_life_pressure": "Two weeks out from Duke of York's Oct 28 camera rig load-in.",
                    "sensory_perceptions": {
                        "sight": "Copenhagen general counsel's terse email glowing on his tablet.",
                        "hearing": "Martha's sharp Manhattan urgency over speaker.",
                        "touch_and_kinesthetics": "Rubbing the stiff back of his neck.",
                        "smell": "Rainwater and warm electronics.",
                        "taste": "Cold espresso.",
                    },
                    "triggered_memories": ["Flying back from Copenhagen in Beat 207 convinced the worst fight was behind them."],
                    "emotions": {"surface_emotion": "weary_fiduciary_candor", "hidden_underlying_emotion": "nagging_dread_about_high_court_discovery"},
                    "needs": ["Keep Copenhagen from pulling the £90K wire before Monday"],
                    "intentions": "Ring Nordic Art-House's board chair at 7:00 AM CET to hold escrow steady through Monday.",
                    "internal_monologue": "If Copenhagen flinches before Monday's judge speaks, forty Broadway workers pay the price. Better pray Finch wants October twenty-eighth badly enough.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cool commercial calculation weighing his Oct 28 European cinema crown against adverse High Court costs.",
                    "whole_life_pressure": "Post-Opening Night champagne reception winding down at Rules restaurant in Covent Garden.",
                    "sensory_perceptions": {"sight": "Four-and-a-half-star early digital press proofs glowing on his phone.", "hearing": "Clinking crystal glasses and quiet Mayfair murmurs.", "touch_and_kinesthetics": "Heavy silver pen resting cool against his blazer pocket.", "smell": "Roast game and crisp champagne.", "taste": "Dry vintage brut."},
                    "triggered_memories": ["Beat 219's crisp satisfaction turning union defeat into Oct 28 first-mover dominance."],
                    "emotions": {"surface_emotion": "urbane_opening_night_poise", "hidden_underlying_emotion": "cold_irritation_at_thames_broadcast_dragging_him_into_chancery"},
                    "needs": ["Read whatever private exit Thames Broadcast's QC sends by 8:00 AM before deciding his Monday play"],
                    "intentions": "Keep all options cold until Friday morning reviews print.",
                    "internal_monologue": "Thames Broadcast hates losing almost as much as I do. Let us see what they slide under my Curzon Street door before I answer Julian.",
                    "offscreen_activity": "Receives a late-night text from Thames Broadcast's senior QC promising a private settlement offer at 8:00 AM sharp.",
                },
            ],
        },
        "screenplay_beat": {"script": script226},
        "player_handoff": {
            "active_dilemma": "Thames Broadcast's Monday 10:30 AM Chancery motion threatens to freeze Nordic's £360K deal and Barclays' £90K Broadway bridge unless both houses prove union labor immunity rather than commercial producer collusion.",
            "prompt": "Meet Alistair Finch at 11:30 AM Friday in Duke of York's Dress Circle Bar after morning reviews print, alongside Priya Subramanian, Peter Halvorsen, Nadia Patel, and Kenneth Hargrave.",
        },
    }

    # =========================================================================
    # BEAT 227: Fri Oct 15, 2027 - 10:30:00Z (+13h10m from Beat 226; 11:30 AM BST / 6:30 AM EDT)
    # Duke of York's Theatre, Covent Garden - Sunlit Upper Dress Circle Bar.
    # Morning reviews land: 5 stars for Lyttelton (pushing Opening Week to 94.6%,
    # CLEARING NT Finance's 94.0% floor!) and 4.5 stars for Duke of York's Hargrave.
    # Alistair Finch lays Thames Broadcast's 8:00 AM £160K private exit memo flat on the
    # bar! Real commercial calculus + Julian/Priya lock a daylight Chancery defense pact
    # (with Alistair demanding Julian & Daniel's unvarnished Oct 11 notes in the bundle too).
    # =========================================================================
    p227 = (
        "Thirteen hours later on Friday morning, October 15, at eleven-thirty AM inside the sunlit upper dress-circle bar "
        "of Duke of York's Theatre overlooking St. Martin's Lane, with Robert Gallagher's five-star Lyttelton review "
        "and four-and-a-half-star Duke of York's notice folded beside Harriet Benton's eleven-twenty text confirming "
        "overnight box office just drove Lyttelton Opening Week to ninety-four-point-six percent cleanly past Finance's ninety-four-point-zero floor, "
        "I sit opposite Alistair Finch alongside Priya Subramanian, Peter Halvorsen, Nadia Patel, and Kenneth Hargrave. "
        "When Finch calmly sets an eight AM back-channel offer from Thames Broadcast's counsel onto the brass bar top, "
        "offering to drop Covent Garden from Monday's lawsuit plus one hundred sixty thousand pounds if Finch withdraws from Nordic's dual-house accord before Monday ten-thirty, "
        "and coldly prices his own one-hundred-twenty-thousand-pound adverse Chancery cost risk, I do not appeal to Mayfair virtue and put the exact steel arithmetic straight across the wood: "
        "\"Keep that eight AM memo face-up, Alistair, because we both know why it is still unsigned. "
        "Take Thames Broadcast's hundred and sixty thousand today and Schedule Nine plus Nadia's thirteen-to-one ballot STILL lock every camera out of St. Martin's Lane, "
        "leaving you with zero European cinemas and an open Equity picket Tuesday. "
        "Stand beside Equity UK Monday under Priya's primary TULRCA carriage, swear plainly that Nadia's ballot and Schedule Nine forced your hand rather than producer collusion, and keep October twenty-eighth across four hundred screens. "
        "Daniel and I put our own unedited October eleventh notes in the sworn bundle too, zero polish. In or out, Alistair?\""
    )

    script227 = "\n".join([
        "INT. DUKE OF YORK'S THEATRE, COVENT GARDEN - UPPER DRESS CIRCLE BAR - MORNING",
        "",
        "11:30 AM BST / 6:30 AM EDT. Sun hits folded five-star Lyttelton and four-and-a-half-star Hargrave reviews. Alistair Finch slides an 8:00 AM solicitor's memo across mahogany before Julian, Priya, Halvorsen, Nadia Patel, and Kenneth.",
        "",
        "HARRIET (V.O.)",
        f"""Eleven-twenty update: Gallagher's five-star notice just pushed Lyttelton Opening Week from ninety-three-point-nine to ninety-four-point-six percent! National Theatre Finance's ninety-four-point-zero floor is cleared! {sc("N", "rule_or_effect", "trg_south_bank_autumn_repertory_transfer", 75, {"activation_status": "firing", "intensity_level": "lyttelton_cleared_94_6pct_past_nt_finance_94_0pct_floor_off_five_star_reviews"}, "Overnight 5-star reviews lifted Lyttelton Opening Week to 94.6%, clearing NT Finance's 94.0% floor", trigger_id="trg_south_bank_autumn_repertory_transfer")}""",
        "",
        "Julian clicks off speaker. Alistair taps his 8:00 AM sheet.",
        "",
        "ALISTAIR",
        "Congratulations on ninety-four-point-six, Julian, and four-and-a-half stars, Peter and Miss Patel. Now read real arithmetic. At eight AM Thames Broadcast offered to drop Duke of York's from Monday's writ and pay one hundred sixty thousand pounds if I exit Nordic before Monday ten-thirty. Standing beside you exposes my company to one hundred twenty thousand in adverse Chancery costs. Give me one adult reason not to sign this.",
        "",
        "KENNETH",
        "Because if you collapse Nordic for their cheque, Alistair, Schedule Nine stays bolted shut on Hargrave forever. You get zero European screens.",
        "",
        "NADIA PATEL",
        "And our thirteen-to-one Equity ballot stays live, Mr. Finch. Walk away from perpetual residuals and fourteen actors refuse every camera truck through January.",
        "",
        "PRIYA",
        f"""Whereas Equity UK takes primary Chancery carriage under TULRCA immunity if you swear truthfully that collective union and copyright pressure drove your signature, placing every Oct 5 through Oct 11 minute into open court! {sc("N", "rule_or_effect", "trg_cross_thames_clean_glass_union_front", 50, {"activation_status": "firing", "intensity_level": "chancery_joint_labor_exemption_defense_proposed_to_finch"}, "Priya offered Equity UK primary Chancery carriage contingent on Finch's sworn collective-pressure statement", trigger_id="trg_cross_thames_clean_glass_union_front")}""",
        "",
        "JULIAN",
        f"""Keep that eight AM memo face-up, Alistair, because we both know why it is still unsigned. Take Thames Broadcast's hundred and sixty thousand today and Schedule Nine plus Nadia's thirteen-to-one ballot STILL lock every camera out of St. Martin's Lane, leaving you with zero European cinemas and an open Equity picket Tuesday. Stand beside Equity UK Monday under Priya's primary TULRCA carriage, swear plainly that Nadia's ballot and Schedule Nine forced your hand rather than producer collusion, and keep October twenty-eighth across four hundred screens. Daniel and I put our own unedited October eleventh notes in the sworn bundle too, zero polish. In or out, Alistair? {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "razor_chancery_strategy_focus -> unsentimental_equal_steel_clarity"}, "Julian locked Finch's Monday Chancery alignment strictly on commercial and copyright math plus mutual open disclosure")}""",
        "",
        "Alistair studies Julian two cool beats, then tears Thames Broadcast's memo cleanly into a brass ashtray.",
        "",
        "ALISTAIR",
        f"""Swearing under oath that a twenty-five-year-old Associate Director and Equity backed Mayfair into a corner will make the Garrick insufferable, Miss Subramanian. Still, October twenty-eighth across four hundred screens beats hiding behind a cheque. Draft my affidavit for two PM, Priya, and Julian, make sure every Copenhagen email is spotless before Saturday disclosure closes. {sc("M", "person_or_agent", "npc_alistair", 75, {"emotional": "razor_pragmatic_commercial_pivot -> cold_chancery_coalition_resolve", "social_relational": "rejected_thames_160k_exit_and_joined_equity_chancery_labor_exemption_defense"}, "Alistair tore up Thames Broadcast's £160K private exit memo to defend his Oct 28 European Clean-Glass crown under oath")}""",
        "",
        "HALVORSEN",
        "Well played, Alistair. Never thought I would watch you and Equity UK share a Rolls Building bench.",
    ])

    beat227 = {
        "turn_metadata": {
            "beat_id": 227,
            "scene_title": "Five Stars Across Waterloo Bridge",
            "location_id": "loc_duke_of_yorks_stalls",
            "in_world_timestamp": "2027-10-15T10:30:00Z",
            "in_world_day_label": "Friday, Oct 15, 2027 - 11:30 AM BST",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 10 minutes",
            "calendar_check": "Advances monotonically +13h10m from Beat 226 (2027-10-14T21:20:00Z) to Fri Oct 15 10:30:00Z (11:30 AM BST); Duke of York's Dress Circle Bar verified.",
            "why_cut_here": "Delivers 5-star reviews and Lyttelton's 94.6% NT Finance clearance, forces Alistair Finch to weigh a real £160K exit memo against Oct 28 European cinema screens, and plants his chilling parting warning about Copenhagen's emails before Saturday discovery!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Priya want Alistair Finch to reject Thames Broadcast's £160K private exit and swear under Chancery oath that union/copyright pressure drove the Oct 11 deal; Finch wants adverse cost shielding and unvarnished mutual disclosure",
                    "what_if_they_fail": "Finch exits Nordic, collapsing the £360K deal and freezing Barclays' £90K Broadway bridge Monday",
                    "why_now": "Thames Broadcast's 8:00 AM settlement memo demands an answer before lunch ahead of Saturday disclosure",
                },
                "value_charge_flip": "chancery_alignment: fractured -> locked_with_discovery_timebomb_planted",
                "active_opposition_and_clock": "Thames Broadcast's £160K divide-and-conquer offer + Saturday 4:00 PM Rolls Building disclosure cutoff",
                "someone_behaves_badly": "Alistair Finch deliberately dangles Thames Broadcast's £160K private exit memo across the mahogany bar to force Equity UK to carry lead legal costs and demand Julian's unedited notes.",
            },
            "core_problem": "Alistair Finch can pocket £160K and escape High Court risk today, yet doing so still leaves him trapped by Kenneth's Schedule Nine bar and Nadia's 13-to-1 ballot with zero cinema distribution.",
            "pressure_and_dilemma": "Swallow Mayfair pride under High Court oath beside Equity UK to keep Oct 28's 400 cinemas alive, or walk away into a bitter Covent Garden stalemate.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Daytime legal meeting at Duke of York's; offstage parity resumes tonight in Southwark."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Clause Four still frozen entering Week 41 weekend; protecting Barclays' £90K keeps St. Mark alive."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Lyttelton hits 94.6% off Gallagher's 5-star review, clearing NT Finance's 94.0% Opening-Week floor."},
                {"trigger_id": "trg_live_capture_broadcast_rights_dilemma", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"], "interaction_or_collision": "Finch refuses Thames Broadcast's £160K exit to preserve Nordic's £360K dual-house Clean-Glass package."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Gallagher's 5-star praise for Imogen Adeyemi propelled overnight South Bank box office past 94.0%."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Finch commits to swearing under Chancery oath that Nadia's 13-to-1 ballot and Schedule Nine drove Covent Garden into Clean-Glass."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Condition One (Lyttelton >=94.0%) cleared at 94.6%; Condition Two (£90K Barclays) defended jointly Monday."},
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": ["Lyttelton cleared 94.6% on 5-star reviews while Duke of York's earned 4.5 stars", "Taking Thames Broadcast's £160K exit still leaves him blocked by Schedule Nine and Nadia's 13-to-1 ballot", "Equity UK will carry primary Chancery defense costs if he swears truthfully to collective union pressure"],
                    "falsely_believes": ["All Copenhagen correspondence from Clive Henshaw is probably tidy corporate prose"],
                    "hides": ["Dry, fierce determination to crush Thames Broadcast in court and own 400 European cinemas on Oct 28"],
                    "must_not_know": ["That Clive Henshaw's Sept 29 midnight email to Copenhagen is about to trigger a Saturday subpoena"],
                    "nested_tom": ["Alistair believes Julian respected him enough not to waste time preaching morality when £160K sat on the bar"],
                },
                "npc_nadia_patel": {
                    "knows": ["Her 13-to-1 Equity ballot just stopped Alistair Finch from walking away from Clean-Glass for £160K", "Hargrave earned 4.5 stars across London press"],
                    "falsely_believes": ["Tearing up Thames Broadcast's exit memo means Monday's High Court hearing is now mostly formality"],
                    "hides": ["Quiet, startled realization that her 25-year-old signature just steered a veteran West End producer"],
                    "must_not_know": ["That Clive's Sept 29 email will nearly blow up the defense tomorrow morning"],
                    "nested_tom": ["Nadia believes Peter Halvorsen looks more alive at Duke of York's than she has ever seen him"],
                },
                "npc_kenneth": {
                    "knows": ["His Schedule Nine streaming prohibition held firm as the linchpin preventing Finch from taking Thames Broadcast's exit"],
                    "falsely_believes": ["Once Monday's injunction fails, Thames Broadcast will drop litigation permanently"],
                    "hides": ["Dry Lincoln's Inn satisfaction watching a bully's own contract discipline him cleanly"],
                    "must_not_know": ["That Thames Broadcast will appeal to the Court of Appeal after Monday's ruling"],
                    "nested_tom": ["Kenneth believes Alistair is genuinely impressed by Priya Subramanian's legal precision"],
                },
            },
            "cause_and_effect": "Beat 226 sent Julian and Priya to test Finch's math -> Because of that, 5-star reviews cleared Lyttelton's 94.6% floor and Finch tore up Thames Broadcast's £160K exit memo to defend his Oct 28 European cinema crown beside Equity UK -> Irreversible consequence: both banks of the Thames lock into a joint High Court affidavit bundle ahead of Saturday disclosure.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Sneers villainously and signs Thames Broadcast's exit out of spite.",
                    "original_chosen_reaction": "Prices his £120K cost risk coldly, sees Schedule Nine + 13-to-1 leave him zero screens if he folds, and tears up £160K purely for commercial mastery of Oct 28.",
                    "new_light_reframe": "Makes Finch a formidable, three-dimensional rival whose pride and math align with the defense.",
                    "voice_fingerprint_check": "Garrick Club irony paired with surgical West End ROI math is uniquely Alistair Finch.",
                },
                {
                    "character_id": "npc_kenneth",
                    "obvious_cliche_reaction": "Gives a passionate speech about the soul of theatre.",
                    "original_chosen_reaction": "Reminds Alistair in two dry sentences that Schedule Nine stays bolted shut forever if Nordic collapses.",
                    "new_light_reframe": "Grounds the leverage in ironclad copyright rather than sentiment.",
                    "voice_fingerprint_check": "Crisp Lincoln's Inn economy belongs strictly to Kenneth Hargrave.",
                },
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Threatens to quit again over Finch's exit memo.",
                    "original_chosen_reaction": "Offers one dry, amused line marveling at Finch sharing a Rolls Building bench with Equity UK.",
                    "new_light_reframe": "Underscores the historic irony of two former adversaries fighting side by side.",
                    "voice_fingerprint_check": "Dry veteran Chicago observer wit belongs uniquely to Peter Halvorsen.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp satisfaction seeing commercial arithmetic and union solidarity lock cleanly without a single covert trick.",
                    "whole_life_pressure": "Needs to review his own Oct 11 notes with Daniel before Saturday's sworn bundle.",
                    "sensory_perceptions": {
                        "sight": "Torn halves of Thames Broadcast's £160K memo resting inside a polished brass ashtray.",
                        "hearing": "Midday St. Martin's Lane traffic murmuring past tall sunlit windows.",
                        "touch_and_kinesthetics": "Warm sunlit mahogany steady beneath his fingertips.",
                        "smell": "Beeswax polish and fresh newsprint.",
                        "taste": "Crisp black coffee.",
                    },
                    "triggered_memories": ["Beat 219 in the velvet stalls downstairs four days earlier."],
                    "emotions": {"surface_emotion": "unsentimental_strategic_clarity", "hidden_underlying_emotion": "quiet_admiration_for_finchs_sheer_nerve"},
                    "needs": ["Keep disclosure 100% spotless before Saturday's 4:00 PM filing cutoff"],
                    "intentions": "Brief Daniel and Tessa on Finch's affidavit and protect tonight's second Lyttelton performance.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Competitive pride refusing to let Thames Broadcast dictate Covent Garden's European future.",
                    "whole_life_pressure": "Three Mayfair investors waiting on his 1:00 PM phone call about Monday's press.",
                    "sensory_perceptions": {
                        "sight": "Four-and-a-half-star Hargrave print proof beside Julian's steady gaze.",
                        "hearing": "Crisp tear of bond paper echoing across the quiet bar.",
                        "touch_and_kinesthetics": "Dry paper fibers falling cleanly off his fingertips into brass.",
                        "smell": "Old mahogany and citrus floor polish.",
                        "taste": "Clean sparkling water.",
                    },
                    "triggered_memories": ["Watching five actors on raw spruce in Edinburgh (Beat 187) and realizing commercial gravity was shifting."],
                    "emotions": {"surface_emotion": "dry_mayfair_command", "hidden_underlying_emotion": "sharp_sting_over_swearing_nadia_backed_him_down"},
                    "needs": ["Protect October 28 across 400 European screens and cap adverse legal exposure"],
                    "intentions": "Review Priya's draft affidavit with his own silk at 2:00 PM sharp.",
                    "internal_monologue": "Garrick Club will dine out on my Equity affidavit for six months, and I will dine out on four hundred European screens first.",
                },
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline focus turning Finch's torn memo into a razor-sharp Chancery victory blueprint.",
                    "whole_life_pressure": "Twenty-eight hours to finalize every witness affidavit and disclosure index.",
                    "sensory_perceptions": {
                        "sight": "Alistair's torn memo sitting in the ashtray beside Nadia's steady hand.",
                        "hearing": "Harriet's earlier 94.6% triumph still ringing clear.",
                        "touch_and_kinesthetics": "Fountain pen poised smoothly over her legal pad.",
                        "smell": "Morning coffee and sunlight on velvet drapes.",
                        "taste": "Mint tea.",
                    },
                    "triggered_memories": ["Her first time reading Schedule Four's insulting £1,500 buyout in Beat 194."],
                    "emotions": {"surface_emotion": "crisp_solicitor_precision", "hidden_underlying_emotion": "exhilaration_holding_both_banks_of_the_thames_under_union_law"},
                    "needs": ["Audit every single South Bank, Covent Garden, and Copenhagen document before Saturday 4 PM"],
                    "intentions": "Draft Finch's sworn statement by 2:00 PM and call Clive Henshaw for his full email archive.",
                    "internal_monologue": "Now get Clive's Copenhagen emails verified word for word so Thames Broadcast cannot ambush us at the Rolls Building.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep luminous steadiness after five-star notices and 94.6% box office.",
                    "whole_life_pressure": "Vocal warm-up ahead of Friday evening's second sold-out Lyttelton performance.",
                    "sensory_perceptions": {"sight": "Five-star print review taped beside Claire's Lyttelton callboard.", "hearing": "Imogen laughing over tea with Rafael in the green room.", "touch_and_kinesthetics": "Warm ceramic mug cradled in both palms.", "smell": "Ginger tea and Scottish spruce.", "taste": "Warm ginger and honey."},
                    "triggered_memories": ["Beat 62 morning after Broadway Opening Night reading Gallagher's review on Grove Street."],
                    "emotions": {"surface_emotion": "grounded_morning_joy", "hidden_underlying_emotion": "quiet_desire_for_one_unguarded_evening_with_julian_before_court"},
                    "needs": ["Hold Friday evening's performance pure and meet Julian off the clock tonight"],
                    "intentions": "Send Julian a two-word Southwark text once Friday curtain falls.",
                    "internal_monologue": "Ninety-four-point-six on pure live wood. Tonight we leave lawyers on the far side of Southwark Bridge.",
                    "offscreen_activity": "Prepares calmly in Lyttelton's green room beside Imogen and Rafael as Friday evening tickets sell out completely.",
                },
            ],
        },
        "screenplay_beat": {"script": script227},
        "player_handoff": {
            "active_dilemma": "Lyttelton cleared NT Finance's 94.0% floor at 94.6% and Alistair Finch tore up Thames Broadcast's £160K exit memo to swear beside Equity UK Monday, yet Saturday's High Court disclosure cutoff looms 28 hours away.",
            "prompt": "Return to your quiet Southwark flat with Simone Friday night after the second sold-out Lyttelton performance, honoring trg_offstage_parity_vow ahead of Saturday's Chancery disclosure deadline.",
        },
    }

    # =========================================================================
    # BEAT 228: Fri Oct 15, 2027 - 21:15:00Z (+10h45m from Beat 227; 10:15 PM BST / 5:15 PM EDT)
    # Southwark Brick Flat, London.
    # Offstage Parity Intimacy Sequence #1 (50% non-graphic soft-erotic adult prose /
    # 50% crisp HBO fade-to-black into Beat 229 dawn reckoning).
    # Zero 'bare [body part]', >=0.80 dialogue ratio, 350-500 words!
    # =========================================================================
    p228 = (
        "Ten hours and forty-five minutes later on Friday night, October 15, at ten-fifteen PM inside our quiet brick flat "
        "near Borough Market after Lyttelton closed its second sold-out night at ninety-six-point-one percent, "
        "I switch both our phones completely dark beside Beat Sixty-Four's Grove Street brass key and our plain London latch key "
        "on the narrow oak table under one low amber reading lamp. Stepping across worn floorboards toward the rain-misted casement "
        "where Simone waits in a soft midnight-blue silk slip dress with her dark hair unpinned over one shoulder, "
        "I drop every trace of Monday's courtroom chessboard under our Offstage Parity Rule and give her the unadorned truth: "
        "\"Both phones dark beside our two keys, Simone, and zero Chancery briefs allowed past that latch until nine AM tomorrow. "
        "Take one unvarnished truth under our rule before I kiss you: sitting inside Duke of York's this morning watching Alistair Finch tear up one hundred sixty thousand pounds "
        "strictly because Nadia Patel and Kenneth Hargrave held their own lines felt strange in the best way. "
        "And standing at Lyttelton's rear rail last night while nine seconds of silence held eight hundred ninety people without me calling a single note "
        "gave me a quiet pride I never once felt clicking brass. Leave Monday morning out in the river rain and come close to me.\""
    )

    script228 = "\n".join([
        "INT. SOUTHWARK BRICK FLAT - LONDON - NIGHT",
        "",
        "10:15 PM BST. Cool Thames rain dots dark Borough panes. One warm reading lamp glows over Beat 64's Grove Street brass key, their plain London latch key, and two dark phones. Simone turns from the window in a soft midnight-blue silk slip dress.",
        "",
        "JULIAN",
        f"""Both phones dark beside our two keys, Simone, and zero Chancery briefs allowed past that latch until nine AM tomorrow. Take one unvarnished truth under our rule before I kiss you: sitting inside Duke of York's this morning watching Alistair Finch tear up one hundred sixty thousand pounds strictly because Nadia Patel and Kenneth Hargrave held their own lines felt strange in the best way. And standing at Lyttelton's rear rail last night while nine seconds of silence held eight hundred ninety people without me calling a single note gave me a quiet pride I never once felt clicking brass. Leave Monday morning out in the river rain and come close to me. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 50, {"activation_status": "firing", "intensity_level": "post_opening_night_southwark_adult_parity_before_chancery"}, "Julian powered phones off and spoke wholly unarmored beside both house keys under trg_offstage_parity_vow", trigger_id="trg_offstage_parity_vow")}""",
        "",
        "Simone smiles slow and luminous, stepping smoothly across worn oak boards straight into his reach as both warm hands slide gently along the nape of his neck.",
        "",
        "SIMONE",
        f"""Ninety-four-point-six percent on pure live wood, five stars from Robert Gallagher, and tonight ninety-six-point-one without a single lens in the dark. Look at how steady you sound when nobody in the room is asking you to rescue them, Julian. When I stepped onto that spruce last night beside Imogen and felt Rafael glide across Ewan's ramp without flinching, I did not look toward the rear rail once, because I already knew you were trusting us completely. Now stop talking about Alistair Finch and kiss me slow. {sc("M", "person_or_agent", "npc_simone", 50, {"location": "loc_southwark_flat", "emotional": "radiant_unarmored_closeness -> deeply_grounded_post_opening_warmth", "social_relational": "unguarded_post_opening_adult_intimacy_in_southwark"}, "Simone met Julian in total unhurried post-opening closeness under trg_offstage_parity_vow")}""",
        "",
        "Her lips part warm beneath his deep, unhurried kiss as Julian's palms glide gently down smooth silk along her waist and lower back, drawing her flush against his chest in the quiet amber glow.",
        "",
        "SIMONE",
        "Stay slow right here, Julian. No High Court clocks, no five-star headlines, just your mouth warm along my neck and your hands steady on me while rain falls over Borough roofs. Let me feel your pulse quiet against mine.",
        "",
        "His lips trace softly from the corner of her mouth along her heated jawline to the quiet pulse below her ear and across her smooth collarbone. Her fingertips slip open the buttons of his dark linen shirt, gliding warm across his chest as unhurried breath mingles close in the dim room.",
        "",
        "SIMONE",
        f"""Right there, Julian. Keep your mouth warm along my throat and forget every solicitor in London until morning wakes up. Come inside with me now. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "loc_southwark_flat", "emotional": "unsentimental_equal_steel_clarity -> deeply_unarmored_southwark_belonging"}, "Julian met Simone in complete unhurried adult intimacy before Saturday's Chancery discovery")}""",
        "",
        "Warm palms ease the slender midnight-blue strap softly off her shoulder, warm skin meeting heated skin without rush as she kisses him deep once more beside the bedroom arch and clicks the amber lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat228 = {
        "turn_metadata": {
            "beat_id": 228,
            "scene_title": "Southwark Slate Before Chancery",
            "location_id": "loc_southwark_flat",
            "in_world_timestamp": "2027-10-15T21:15:00Z",
            "in_world_day_label": "Friday, Oct 15, 2027 - 10:15 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 45 minutes",
            "calendar_check": "Advances monotonically +10h45m from Beat 227 (2027-10-15T10:30:00Z) to Fri Oct 15 21:15:00Z (10:15 PM BST); Southwark brick flat verified.",
            "why_cut_here": "Delivers an earned 50/50 HBO adult intimacy beat under trg_offstage_parity_vow right after five-star Opening Night triumph and Finch's affidavit pact, fading cleanly to black ahead of Saturday morning's discovery ambush.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone want one wholly unarmored night off theatre property honoring live craft and equal closeness before Saturday's High Court disclosure",
                    "what_if_they_fail": "High Court litigation colonizes their private home and turns parity back into crisis triage",
                    "why_now": "Both phones power dark at 10:15 PM Friday before Saturday 9:00 AM disclosure review",
                },
                "value_charge_flip": "relational_closeness: guarded_by_crisis -> luminous_unarmored_parity",
                "active_opposition_and_clock": "Saturday 4:00 PM Rolls Building disclosure cutoff waiting silently outside the silenced phones",
                "someone_behaves_badly": None,
            },
            "core_problem": "Preserving genuine unhurried adult belonging when courtroom deadlines and institutional glory press hard against every waking hour.",
            "pressure_and_dilemma": "Switch the world off honestly beside both keys tonight knowing Saturday dawn brings the final Chancery bundle audit.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "firing", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Fires cleanly in full unarmored Southwark parity; zero stage tricks or work triage."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Broadway Week 41 runs into Saturday matinees while phones stay dark."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Lyttelton's second night hit 96.1% after clearing NT Finance's 94.0% floor."},
                {"trigger_id": "trg_live_capture_broadcast_rights_dilemma", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"], "interaction_or_collision": "Pending Monday 10:30 AM Chancery ruling."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads thriving on equal terms after five-star notices."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "active_latent", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Alistair Finch signed on to Equity UK's Chancery labor-exemption defense earlier today."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Condition One cleared at 94.6%; Condition Two faces Monday's Chancery hearing."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Lyttelton cleared 94.6% and sold 96.1% tonight off five-star reviews", "Alistair Finch tore up Thames Broadcast's £160K exit memo to swear beside Equity UK Monday"],
                    "falsely_believes": ["Saturday morning's Chancery disclosure bundle will pass routine sign-off cleanly"],
                    "hides": ["Quiet awe at how completely Julian's ego armor has dissolved into genuine peace"],
                    "must_not_know": ["That Thames Broadcast's silks are serving an 8:30 AM Saturday subpoena targeting Clive Henshaw's Sept 29 Copenhagen vent email"],
                    "nested_tom": ["Simone believes Monday's High Court ruling will finally let them breathe through November"],
                },
            },
            "cause_and_effect": "Beat 227 locked Alistair Finch into Equity UK's Chancery defense and cleared 94.6% -> Because of that, Julian and Simone share a deeply earned unarmored night under trg_offstage_parity_vow -> Irreversible consequence: their grounded emotional anchor braces them straight before Saturday dawn's discovery shock.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Melts into passive romance praising Julian as a hero.",
                    "original_chosen_reaction": "Names explicitly that she did not look at the rear rail once onstage because she felt his trust completely, then claims unhurried closeness as his equal.",
                    "new_light_reframe": "Fuses artistic autonomy directly into adult sensual warmth.",
                    "voice_fingerprint_check": "Lucid, unsentimental warmth paired with clear agency belongs only to Simone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical exhale releasing nine months of coiled institutional tension.",
                    "whole_life_pressure": "Zero phones until 9:00 AM Saturday.",
                    "sensory_perceptions": {
                        "sight": "Amber lamplight catching midnight-blue silk and two brass keys on oak.",
                        "hearing": "Soft October rain pattering along Southwark roof slates.",
                        "touch_and_kinesthetics": "Warm palms resting along smooth silk and heated skin.",
                        "smell": "Rain-cooled brick and warm skin.",
                        "taste": "Warm lips and clean evening air.",
                    },
                    "triggered_memories": ["Beat 64's spare Grove Street key placed into his palm nearly a year ago."],
                    "emotions": {"surface_emotion": "deep_unguarded_warmth", "hidden_underlying_emotion": "profound_gratitude_for_equal_belonging"},
                    "needs": ["Be wholly present with Simone off the clock until dawn"],
                    "intentions": "Leave Chancery outside the latch until 9:00 AM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Complete trust letting her lower every shield after two scorching Lyttelton performances.",
                    "whole_life_pressure": "Saturday two-show matinee and evening day begins at 1:30 PM tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Julian's unmasked steadiness in the warm reading-lamp glow.",
                        "hearing": "Slow breath mingling beneath soft Borough rain.",
                        "touch_and_kinesthetics": "Warm lips tracing her jawline and smooth collarbone.",
                        "smell": "Clean linen and autumn rain.",
                        "taste": "Warmth and quiet skin.",
                    },
                    "triggered_memories": ["Beat 22 on Grove Street when he first left his wool coat and lighter at her hallway bench."],
                    "emotions": {"surface_emotion": "radiant_unhurried_desire", "hidden_underlying_emotion": "deep_settled_belonging"},
                    "needs": ["Unarmored physical and emotional closeness before Saturday's two-show day"],
                    "intentions": "Draw Julian into the darkened bedroom without a single clock in the room.",
                    "internal_monologue": "Nine seconds of pure live silence, and now nobody on either bank of the river owns a single breath of tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Late-night vigilance cross-checking every exhibit for Saturday's 4:00 PM filing.",
                    "whole_life_pressure": "Working past 10:30 PM at Equity UK's Guild House desk.",
                    "sensory_perceptions": {"sight": "Stack of signed affidavits from Finch, Halvorsen, Nadia, and Kenneth.", "hearing": "Quiet hum of desk fan.", "touch_and_kinesthetics": "Stiff wrists from hours of typing.", "smell": "Paper and tea.", "taste": "Lukewarm Earl Grey."},
                    "triggered_memories": ["Alistair's dry parting reminder to check every email from Copenhagen."],
                    "emotions": {"surface_emotion": "focused_discipline", "hidden_underlying_emotion": "unease_that_clive_has_not_yet_uploaded_his_september_sent_folder"},
                    "needs": ["Receive Clive Henshaw's complete September email archive first thing Saturday"],
                    "intentions": "Ring Clive at 8:00 AM sharp before Thames Broadcast's counsel serves discovery requests.",
                    "internal_monologue": "Finch's affidavit is rock-solid. Now pray Clive Henshaw did not write anything foolish to Copenhagen back in September.",
                    "offscreen_activity": "Completes the respondents' skeleton argument at Guild House and emails Clive Henshaw an 8:00 AM urgent archive request.",
                },
            ],
        },
        "screenplay_beat": {"script": script228},
        "player_handoff": {
            "active_dilemma": "Friday night closes in luminous unarmored Southwark parity as both phones rest dark before Saturday morning's High Court disclosure deadline.",
            "prompt": "Fade in at 9:00 AM Saturday morning in the sunlit Southwark kitchen as you power your phones back on straight into Priya Subramanian's urgent discovery crisis over Clive Henshaw's September 29 Copenhagen email.",
        },
    }

    return [(p225, beat225), (p226, beat226), (p227, beat227), (p228, beat228)]


def build_chunk_17_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 229-232: Dawn Aftermath: The September Twenty-Nine Email, Clive's Midnight Email in Daylight, Week Forty-One: Ninety-One Point Two, The Rolls Building Courtroom Twelve."""

    # =========================================================================
    # BEAT 229: Sat Oct 16, 2027 - 08:00:00Z (+10h45m from Beat 228; 9:00 AM BST / 4:00 AM EDT)
    # Southwark Brick Flat Kitchen.
    # FADE IN dawn aftermath! St. Mark enters weekend at 91.1% (on track for Week 1 of 2),
    # YET Priya calls urgent: Thames Broadcast subpoenaed Clive Henshaw's Sept 28-30
    # Copenhagen inbox, exposing a frustrated Sept 29 midnight vent email about squeezing
    # Thames Broadcast out of London cinema!
    # =========================================================================
    p229 = (
        "Cutting ten hours and forty-five minutes past the fade-to-black into crisp Saturday morning light, October 16, "
        "at nine o'clock inside our sunlit Southwark kitchen beside two steaming mugs of black coffee and both brass house keys on the oak counter, "
        "I power my phone back on straight into a sharp morning split. First, Martha Rosen's early New York update reports St. Mark Week Forty-One "
        "heading into Saturday matinees at ninety-one-point-one percent, putting Broadway firmly on track for Qualifying Week One toward thawing Clause Four; "
        "second, Priya Subramanian breaks in urgent on speaker beside Gareth Price from Lincoln's Inn reporting that Thames Broadcast's silks just served "
        "a targeted pre-hearing discovery demand for Clive Henshaw's September twenty-eight through thirtieth Copenhagen emails, uncovering a single frustrated "
        "September twenty-ninth midnight vent where Clive wrote that South Bank and Covent Garden teaming up could squeeze Thames Broadcast straight out of London cinema. "
        "Setting the coffee pot down flat beside Simone without flinching or letting anyone whisper about redacting an exhibit, I answer Priya straight: "
        "\"Nobody touches a redaction pen and nobody tries burying a midnight email under Chancery rules, Priya. "
        "Look at the calendar date sitting on top of Clive's sentence: September twenty-ninth, six full days before Peter Halvorsen ever walked onto Lyttelton's spruce "
        "and nine days before Nadia Patel held Covent Garden's thirteen-to-one ballot. Out of context in front of a High Court judge, it looks like a producer cartel; "
        "placed straight into our own sworn disclosure bundle beside Gareth's October fifth minutes, it proves Clive was venting alone before any cross-Thames labor front even existed. "
        "Call Alistair Finch, Peter Halvorsen, Clive, Daniel, and Hannah into the River Boardroom at two-thirty sharp before Saturday's four o'clock Rolls Building filing closes.\""
    )

    script229 = "\n".join([
        "INT. SOUTHWARK BRICK FLAT - KITCHEN - MORNING",
        "",
        "FADE IN.",
        "",
        "9:00 AM BST / 4:00 AM EDT. Crisp Saturday sun hits two stoneware mugs and both brass house keys on the oak counter. Simone leans steady in a soft slate sweater scrolling Martha's overnight text as Priya Subramanian crackles urgent on speaker beside Gareth Price.",
        "",
        "SIMONE",
        "Good news from Forty-Fourth Street first before coffee cools: Martha says St. Mark Week Forty-One enters Saturday matinees at ninety-one-point-one percent with zero discounts, right on track to notch Qualifying Week One toward thawing Clause Four.",
        "",
        "PRIYA (V.O.)",
        f"""Hold the relief, you two! Thirty minutes ago Thames Broadcast's silks served an expedited pre-hearing Chancery discovery demand covering Clive Henshaw's September twenty-eighth through thirtieth Copenhagen inbox! Clive just rang me grey-faced: on September twenty-ninth at midnight, furious after Thames Broadcast rejected perpetual residuals, he sent Copenhagen's chair a vent email writing that 'South Bank and Covent Garden teaming up could squeeze Thames Broadcast straight out of London cinema'! {sc("M", "person_or_agent", "npc_clive", 50, {"emotional": "humbled_radical_craft_commitment -> acute_discovery_dread"}, "Thames Broadcast subpoenaed Clive Henshaw's Sept 29 midnight Copenhagen vent email ahead of Monday's Chancery hearing")}""",
        "",
        "GARETH (V.O.)",
        "Out of context in front of a Chancery judge Monday at ten-thirty, Martin Cavendish will wave that single line as smoking-gun proof of an illegal commercial producer cartel rather than Equity UK collective labor bargaining! Our sworn filing cutoff at the Rolls Building locks today at four PM sharp!",
        "",
        "SIMONE",
        "Wait a second: Alistair Finch warned you yesterday morning to make sure every single email from Copenhagen was clean before Saturday disclosure closed. If Finch hears about that line from Thames Broadcast's silks instead of us, he could still bolt before Monday.",
        "",
        "JULIAN",
        f"""Nobody touches a redaction pen and nobody tries burying a midnight email under Chancery rules, Priya. Look at the calendar date sitting on top of Clive's sentence: September twenty-ninth, six full days before Peter Halvorsen ever walked onto Lyttelton's spruce and nine days before Nadia Patel held Covent Garden's thirteen-to-one ballot. Out of context in front of a High Court judge, it looks like a producer cartel; placed straight into our own sworn disclosure bundle beside Gareth's October fifth minutes, it proves Clive was venting alone before any cross-Thames labor front even existed. Call Alistair Finch, Peter Halvorsen, Clive, Daniel, and Hannah into the River Boardroom at two-thirty sharp before Saturday's four o'clock Rolls Building filing closes. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "deeply_unarmored_southwark_belonging -> razor_disclosure_command"}, "Julian refused concealment and ordered full daylight disclosure of Clive's Sept 29 email inside the respondents' own Chancery chronology")}""",
        "",
        "PRIYA (V.O.)",
        "Copy that! Calling Alistair's silk and Clive right now. Two-thirty sharp in the River Boardroom; brace yourself, Clive is already taking this hard.",
        "",
        "Simone pours hot coffee neat into Julian's travel mug, dry steel flashing across her morning eyes.",
        "",
        "SIMONE",
        "First Entry Zero-Two-B in Chelsea, now a midnight Copenhagen email ninety minutes before filing cutoff. You still hate hiding ugly ink, Julian. Go hold two-thirty together while Imogen and I take Saturday matinee.",
    ])

    beat229 = {
        "turn_metadata": {
            "beat_id": 229,
            "scene_title": "Dawn Aftermath: The September Twenty-Nine Email",
            "location_id": "loc_southwark_flat",
            "in_world_timestamp": "2027-10-16T08:00:00Z",
            "in_world_day_label": "Saturday, Oct 16, 2027 - 09:00 AM BST",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 45 minutes",
            "calendar_check": "Advances monotonically +10h45m from Beat 228 (2027-10-15T21:15:00Z) to Sat Oct 16 08:00:00Z (9:00 AM BST); crisp FADE IN dawn continuity verified.",
            "why_cut_here": "Snaps from Beat 228's quiet fade-to-black straight into an authentic pre-hearing legal landmine: Thames Broadcast's subpoena of Clive's Sept 29 midnight vent email with seven hours to Saturday's 4:00 PM filing cutoff.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Priya and Julian need to neutralize Clive's subpoenaed Sept 29 vent email before 4:00 PM Saturday filing without losing Alistair Finch or violating Chancery disclosure duty",
                    "what_if_they_fail": "Thames Broadcast's KC frames the email as commercial cartel proof Monday and freezes Nordic's £360K + Barclays' £90K",
                    "why_now": "Rolls Building sworn bundle filing closes at 4:00 PM sharp today (7 hours away)",
                },
                "value_charge_flip": "legal_defense_integrity: airtight -> threatened_by_own_ally_email",
                "active_opposition_and_clock": "Thames Broadcast KC's discovery subpoena + Saturday 4:00 PM Rolls Building filing cutoff",
                "someone_behaves_badly": None,
            },
            "core_problem": "One frustrated midnight sentence from Clive Henshaw on Sept 29 threatens to collapse Equity UK's entire statutory TULRCA labor-exemption defense into a commercial producer cartel scandal.",
            "pressure_and_dilemma": "Either disclose Clive's ugly email voluntarily inside their own chronological bundle and risk Finch or Hannah exploding at 2:30 PM, or try fighting discovery and risk catastrophic Chancery sanctions Monday.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Clean morning handoff under Offstage Parity; Simone heads to Saturday matinee while Julian meets Chancery counsel."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "St. Mark holds 91.1% entering Week 41 weekend toward thawing Clause Four."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Saturday two-show sold-out day begins at 1:30 PM on Lyttelton's spruce."},
                {"trigger_id": "trg_live_capture_broadcast_rights_dilemma", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"], "interaction_or_collision": "Clive's subpoenaed Sept 29 email directly endangers Nordic's £360K Clean-Glass clearance Monday."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Simone and Imogen carry Saturday matinee cleanly while Julian handles the River Boardroom."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Chronology (Sept 29 vs. Oct 5 crossing & Oct 8 ballot) becomes the decisive shield for UK labor immunity."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "St. Mark at 91.1% protects Condition Three, while Barclays' £90K still hinges on Monday's ruling."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["St. Mark sits at 91.1% entering Saturday matinee", "Thames Broadcast subpoenaed Clive Henshaw's Sept 29 midnight email about squeezing Thames Broadcast out of London", "Julian called a 2:30 PM River Boardroom summit to put the email straight into their own sworn chronology"],
                    "falsely_believes": ["Clive will calmly apologize and sign the chronology affidavit without friction"],
                    "hides": ["Quiet pride seeing Julian immediately choose daylight over concealment"],
                    "must_not_know": ["That Clive is about to snap defensively at Hannah and Daniel at 2:30 PM"],
                    "nested_tom": ["Simone believes Alistair Finch will respect Julian for showing him the grenade before Thames Broadcast does"],
                },
                "npc_priya": {
                    "knows": ["Clive sent the Sept 29 email six days before Halvorsen crossed Waterloo Bridge", "Julian ordered full voluntary disclosure in the respondents' bundle before 4:00 PM"],
                    "falsely_believes": ["Alistair Finch might panic when he sees Clive's email at 2:30 PM"],
                    "hides": ["Sharp relief that Julian refused redaction tricks immediately"],
                    "must_not_know": ["That Finch will actually back full disclosure coldly to prevent Chancery sanctions"],
                    "nested_tom": ["Priya believes Martin Cavendish will still use the email Monday to argue producer cross-conditioning"],
                },
            },
            "cause_and_effect": "Beat 228 closed in unarmored Southwark parity -> Because of that, dawn hits with Thames Broadcast subpoenaing Clive's Sept 29 midnight email -> Irreversible consequence: Julian summons Clive, Finch, Halvorsen, Daniel, Hannah, and Priya to the River Boardroom at 2:30 PM before 4:00 PM filing cutoff.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Panics and begs Julian to keep Alistair Finch in the dark.",
                    "original_chosen_reaction": "Immediately recalls Finch's exact Friday warning and notes that hiding it from Finch guarantees he bolts.",
                    "new_light_reframe": "Shows Simone's razor-sharp tactical recall alongside her emotional steadiness.",
                    "voice_fingerprint_check": "Dry memory of Entry 02-B paired with cool stage-partner warmth belongs only to Simone.",
                },
                {
                    "character_id": "npc_priya",
                    "obvious_cliche_reaction": "Shouts angrily at Clive for ruining everything.",
                    "original_chosen_reaction": "Reports the subpoena verbatim and warns Julian calmly that Clive is already raw heading into 2:30 PM.",
                    "new_light_reframe": "Maintains seasoned solicitor composure under a 7-hour filing clock.",
                    "voice_fingerprint_check": "Concise Chancery terminology and human realism belong strictly to Priya.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Season 2 Entry 02-B instinct firing cleanly: own ugly paper in broad daylight before an adversary weaponizes it.",
                    "whole_life_pressure": "Seven hours to lock a High Court sworn bundle before 4:00 PM Saturday cutoff.",
                    "sensory_perceptions": {
                        "sight": "Pale Saturday sun glinting across two brass keys and steaming ceramic mugs.",
                        "hearing": "Priya's taut voice crackling over the oak-counter speaker.",
                        "touch_and_kinesthetics": "Warm travel mug firm in his palm.",
                        "smell": "Fresh dark roast coffee and toasted sourdough.",
                        "taste": "Sharp black coffee.",
                    },
                    "triggered_memories": ["Beat 102 walking into Owen Pritchard's London Bridge office to own Entry 02-B on live tape."],
                    "emotions": {"surface_emotion": "crisp_unflinching_clarity", "hidden_underlying_emotion": "sharp_awareness_that_one_sentence_could_still_cost_barclays_90k"},
                    "needs": ["Keep Clive, Hannah, and Alistair aligned through 4:00 PM disclosure"],
                    "intentions": "Lead the 2:30 PM River Boardroom chronology audit cleanly.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded warmth from last night anchoring her poise through Saturday's legal ambush.",
                    "whole_life_pressure": "Two sold-out Lyttelton shows today (2:15 PM matinee & 7:30 PM evening).",
                    "sensory_perceptions": {
                        "sight": "Julian setting the coffee carafe down dead steady without a blink of panic.",
                        "hearing": "Gareth Price warning about Martin Cavendish QC over speaker.",
                        "touch_and_kinesthetics": "Warm wool sweater sleeves pushed up to her forearms.",
                        "smell": "Fresh coffee and cool autumn river breeze through cracked glass.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Beat 75 dawn coffee on Grove Street when Finch leaked 92.3% to Nadia Osei."],
                    "emotions": {"surface_emotion": "lucid_morning_steel", "hidden_underlying_emotion": "deep_admiration_watching_julian_refuse_concealment"},
                    "needs": ["Get to half-hour call rested and leave Julian steady for 2:30 PM"],
                    "intentions": "Carry Saturday's two Lyttelton shows with Imogen and Rafael.",
                    "internal_monologue": "Alistair practically predicted this yesterday morning. Good thing Julian already learned how to put ugly ink on the table first.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_clive",
                    "entity_type": "human",
                    "unconscious_effects": "Raw defensive shame over jeopardizing forty Broadway workers with one late-night vent.",
                    "whole_life_pressure": "Nordic Art-House's lawyer ringing his second line demanding an immediate explanation.",
                    "sensory_perceptions": {"sight": "Printed Sept 29 email glaring on his kitchen table.", "hearing": "Phone vibrating nonstop on wood.", "touch_and_kinesthetics": "Restless pacing across narrow Soho floorboards.", "smell": "Stale toast.", "taste": "Dry metallic coffee."},
                    "triggered_memories": ["Beat 203 owning his 2mm focus-ring slip in front of the entire Lyttelton stalls."],
                    "emotions": {"surface_emotion": "bristling_defensive_pride", "hidden_underlying_emotion": "acute_guilt_over_putting_nordic_and_st_mark_at_risk"},
                    "needs": ["Avoid being treated like a traitor by Hannah and Daniel at 2:30 PM"],
                    "intentions": "Bring his entire unedited Sept 28-30 email thread to the River Boardroom.",
                    "internal_monologue": "I burned twenty years of commercial ties with Thames Broadcast to save their residuals, and now one angry midnight sentence makes me look like a cartel boss.",
                    "offscreen_activity": "Prints his complete unedited Sept 28-30 Copenhagen email archive ahead of the 2:30 PM River Boardroom confrontation.",
                },
            ],
        },
        "screenplay_beat": {"script": script229},
        "player_handoff": {
            "active_dilemma": "Thames Broadcast subpoenaed Clive Henshaw's Sept 29 midnight vent email about squeezing them out of London cinema, threatening to shatter Equity UK's labor-exemption shield before 4:00 PM Saturday filing.",
            "prompt": "Convene Clive Henshaw, Alistair Finch, Peter Halvorsen, Priya Subramanian, Daniel, Hannah Doyle, and Gareth Price in the River Boardroom at 2:30 PM to put Clive's email straight into daylight chronology.",
        },
    }

    # =========================================================================
    # BEAT 230: Sat Oct 16, 2027 - 13:30:00Z (+5h30m from Beat 229; 2:30 PM BST / 9:30 AM EDT)
    # National Theatre South Bank, River Boardroom.
    # 90 minutes to 4:00 PM Rolls Building filing cutoff!
    # FRICTION BEAT: Clive Henshaw snaps defensively over his Sept 29 midnight email;
    # Hannah Doyle fires straight back distrusting Alistair Finch; Finch surprises the
    # room with ruthless Chancery discipline backing voluntary disclosure + exact chronology.
    # =========================================================================
    p230 = (
        "Five and a half hours later on Saturday afternoon, October 16, at two-thirty PM inside National Theatre's River Boardroom "
        "ninety minutes before the Rolls Building four o'clock filing cutoff, while Simone, Imogen Adeyemi, Rafael, and Callum Reid run Act One downstairs, "
        "I sit beside Priya Subramanian, Gareth Price, Daniel, and Hannah Doyle opposite Clive Henshaw, Alistair Finch, and Peter Halvorsen. "
        "When Clive slaps his printed September twenty-ninth email onto the oak and explodes defensively that he burned twenty years of commercial bridges "
        "to save our residuals only to be cross-examined like a cartel boss, and Hannah cuts straight across him accusing Alistair of hunting an excuse to jump ship before Monday, "
        "I wait half a beat as Finch's cold solicitor calculus shuts both tempers down, then lock Clive's unvarnished affidavit straight into Priya's sworn bundle: "
        "\"Stop throwing rocks across this oak, both of you, because Alistair just gave us the Chancery law that keeps everyone standing Monday. "
        "Hiding your September twenty-ninth vent hands Cavendish an instant injunction, Clive. "
        "Nobody calls you a traitor: you owned two millimeters on Lens Two three weeks ago, and today you own one midnight sentence the exact same way. "
        "Put the full thread straight into our sworn bundle beside Gareth's October fifth minutes and Nadia's ballot so the judge sees six empty days separating your rant from Equity's labor front. "
        "Sign the plain affidavit now, Clive, and Alistair, initial the disclosure index before three-forty-five.\""
    )

    script230 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - AFTERNOON",
        "",
        "2:30 PM BST / 9:30 AM EDT. Ninety minutes to filing cutoff. Clive slaps his September 29 email onto the oak before Julian, Priya, Gareth, Daniel, Hannah, Alistair Finch, and Halvorsen.",
        "",
        "CLIVE",
        f"""Read it and get it over with, Daniel! At twelve-oh-four AM September twenty-ninth, six hours after Thames Broadcast spat on residuals, I wrote Copenhagen that 'South Bank and Covent Garden teaming up could squeeze Thames Broadcast straight out of London cinema'! I burned twenty years of British television for you lot, and now everybody stares at me like a cartel boss! {sc("M", "person_or_agent", "npc_clive", 50, {"emotional": "acute_discovery_dread -> raw_defensive_eruption"}, "Clive snapped defensively under scrutiny over his Sept 29 midnight Copenhagen email")}""",
        "",
        "Hannah glares straight past Clive at Alistair Finch.",
        "",
        "HANNAH",
        "Spare us the wounded act, Clive! Look at Alistair sitting across from you! One sloppy email gives Mayfair the excuse to tear up his affidavit before Monday ten-thirty!",
        "",
        "Alistair lifts Clive's email cleanly by one corner, checking the timestamp.",
        "",
        "ALISTAIR",
        f"""Settle down, Miss Doyle; if I wanted out, I would have banked one hundred sixty thousand yesterday. Concealing a discoverable email guarantees an adverse injunction against ALL of us. Volunteering Mr. Henshaw's midnight rant inside OUR OWN sworn bundle beside Mr. Price's October fifth Equity log proves neither Peter nor I spoke a syllable to South Bank for six full days after Clive sent it. Put the grenade on the judge's desk with the pin pulled first. {sc("M", "person_or_agent", "npc_alistair", 25, {"emotional": "cold_chancery_coalition_resolve -> surgical_disclosure_command"}, "Alistair shocked Hannah by backing full voluntary disclosure of Clive's Sept 29 email to neutralize Cavendish's ambush")}""",
        "",
        "PRIYA",
        "Alistair is dead right on Chancery procedure. Volunteering the thread preserves TULRCA immunity. Still, fair warning: the judge will still probe Copenhagen's three-hundred-sixty-thousand dual-house commercial tie-in Monday.",
        "",
        "JULIAN",
        f"""Stop throwing rocks across this oak, both of you, because Alistair just gave us the Chancery law that keeps everyone standing Monday. Hiding your September twenty-ninth vent hands Cavendish an instant injunction, Clive. Nobody calls you a traitor: you owned two millimeters on Lens Two three weeks ago, and today you own one midnight sentence the exact same way. Put the full thread straight into our sworn bundle beside Gareth's October fifth minutes and Nadia's ballot so the judge sees six empty days separating your rant from Equity's labor front. Sign the plain affidavit now, Clive, and Alistair, initial the disclosure index before three-forty-five. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "razor_disclosure_command -> grounded_coalition_discipline"}, "Julian steadied Clive and locked full unedited chronology into the 4:00 PM Rolls Building bundle")}""",
        "",
        "Clive lets out a slow, rough exhale, reaching cleanly for Priya's black fountain pen.",
        "",
        "CLIVE",
        f"""Fine. Zero varnish, full thread attached. Sorry I barked at you, Hannah. {sc("M", "person_or_agent", "npc_clive", 25, {"emotional": "raw_defensive_eruption -> chastened_steady_accountability"}, "Clive signed his unedited Sept 29 affidavit voluntarily ahead of the 4:00 PM Chancery filing")}""",
        "",
        "HALVORSEN",
        "Bundle files at three-forty-five sharp. Now pray Broadway clears ninety-one tomorrow night before we walk into Courtroom Twelve.",
    ])

    beat230 = {
        "turn_metadata": {
            "beat_id": 230,
            "scene_title": "Clive's Midnight Email in Daylight",
            "location_id": "loc_nt_river_room",
            "in_world_timestamp": "2027-10-16T13:30:00Z",
            "in_world_day_label": "Saturday, Oct 16, 2027 - 02:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 30 minutes",
            "calendar_check": "Advances monotonically +5h30m from Beat 229 (2027-10-16T08:00:00Z) to Sat Oct 16 13:30:00Z (2:30 PM BST); River Boardroom spatial continuity verified.",
            "why_cut_here": "Plays out real defensive friction from Clive and Hannah, flips expectations when Alistair Finch backs ruthless Chancery transparency to protect his Oct 28 deal, and locks the 3:45 PM Rolls Building bundle while Priya plants the exact dual-house tie-in risk Monday's judge will probe.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Priya want Clive to sign an unvarnished affidavit owning his Sept 29 email and Alistair to stay locked in the bundle before 4:00 PM; Clive wants respect for burning his commercial career and Hannah expects Mayfair betrayal",
                    "what_if_they_fail": "Concealing or fragmenting over the email guarantees an adverse Chancery injunction Monday morning",
                    "why_now": "90 minutes remain until Saturday 4:00 PM Rolls Building filing cutoff",
                },
                "value_charge_flip": "coalition_cohesion: cracking -> forged_through_ruthless_candor",
                "active_opposition_and_clock": "Saturday 4:00 PM Rolls Building sworn filing cutoff + Priya's warning over Monday's dual-house tie-in scrutiny",
                "someone_behaves_badly": "Clive slams his email on the oak snapping at Daniel and Hannah, and Hannah fires straight back accusing Alistair of hunting an exit hatch.",
            },
            "core_problem": "Defensive pride and ancient Mayfair mistrust threaten to fracture the Chancery coalition 90 minutes before sworn filing closes.",
            "pressure_and_dilemma": "Voluntarily hand the judge their ugliest private email to establish honest six-day chronology, knowing the dual-house commercial tie-in remains exposed to Chancery scrutiny Monday.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone is onstage in Saturday matinee downstairs while Julian locks Chancery papers upstairs."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Open-ledger transparency ethos carries straight into High Court disclosure."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "South Bank matinee runs smoothly beneath the River Boardroom."},
                {"trigger_id": "trg_live_capture_broadcast_rights_dilemma", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"], "interaction_or_collision": "Priya flags that the £360K dual-house commercial tie-in will draw Mr. Justice Henderson's sharp scrutiny Monday."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Hannah guards the ensemble's non-amnesty stance even during joint court prep."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Full chronological bundle (Sept 29 vs. Oct 5 minutes & Oct 8 13-to-1 ballot) locks for 3:45 PM Rolls Building filing."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Halvorsen notes Broadway's Sunday Week 41 close looms right ahead of Monday's hearing."},
            ],
            "who_knows_what": {
                "npc_clive": {
                    "knows": ["His unedited Sept 29 email goes voluntarily into the respondents' sworn bundle alongside Gareth's Oct 5 minutes", "Alistair Finch backed full disclosure rather than walking away"],
                    "falsely_believes": ["Volunteering the email completely removes all Chancery risk to the £360K dual-house package"],
                    "hides": ["Deep relief that Julian reminded him of Beat 203 instead of scolding him"],
                    "must_not_know": ["That Mr. Justice Henderson will still order a strict 30-day Ring-Fence Undertaking splitting the £270K balance into two independent capture gates"],
                    "nested_tom": ["Clive believes Priya's caution about dual-house tie-ins is just standard solicitor prudence"],
                },
                "npc_hannah": {
                    "knows": ["Alistair Finch refused to use Clive's email as an exit hatch because he wants Oct 28 intact", "Clive signed his unvarnished affidavit honestly"],
                    "falsely_believes": ["National Theatre's upper management stands solidly behind Monday's joint defense"],
                    "hides": ["Grudging, unsentimental respect for Finch's cold nerve under legal fire"],
                    "must_not_know": ["That Thames Broadcast will email National Theatre tomorrow evening offering to unfreeze £90K of youth grants in exchange for a Monday 'non-alignment' filing"],
                    "nested_tom": ["Hannah believes Finch only stayed because his commercial math leaves him no better door"],
                },
                "npc_alistair": {
                    "knows": ["Voluntary chronological disclosure protects against Chancery sanctions and frames Sept 29 as Clive's solo speculation"],
                    "falsely_believes": ["Once Monday's injunction fails, Thames Broadcast will accept defeat cleanly"],
                    "hides": ["Cold amusement watching Hannah Doyle realize he understands court discipline better than she credited"],
                    "must_not_know": ["That Thames Broadcast is targeting NT's £90K youth grants tomorrow night AND will appeal Monday's ruling to the Court of Appeal"],
                    "nested_tom": ["Alistair believes Priya Subramanian is the sharpest union lawyer he has ever shared a table with"],
                },
            },
            "cause_and_effect": "Beat 229 surfaced Clive's subpoenaed Sept 29 email -> Because of that, Clive's defensive blowup and Hannah's mistrust collide until Alistair and Julian lock full chronological voluntary disclosure before 4:00 PM -> Irreversible consequence: the sworn High Court bundle files spotless at 3:45 PM, setting up Sunday's Broadway tally and Monday's Rolls Building showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clive",
                    "obvious_cliche_reaction": "Breaks down weeping and begs forgiveness immediately.",
                    "original_chosen_reaction": "Slams his printed email down bristling with wounded pride after burning 20 years of TV bridges, cooling only when treated like an adult peer.",
                    "new_light_reframe": "Makes Clive a real human being with pride and scars rather than a plot device.",
                    "voice_fingerprint_check": "Blunt British television-director frustration belongs uniquely to Clive.",
                },
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Uses the email to betray the Co-Op dramatically.",
                    "original_chosen_reaction": "Corrects Hannah calmly on Chancery duty of full disclosure and recommends putting the grenade on the judge's desk first.",
                    "new_light_reframe": "Elevates Alistair into a chillingly competent institutional operator.",
                    "voice_fingerprint_check": "Dry, lethal procedural sophistication belongs solely to Alistair Finch.",
                },
                {
                    "character_id": "npc_priya",
                    "obvious_cliche_reaction": "Declares the case won once Clive signs.",
                    "original_chosen_reaction": "Validates the disclosure play yet immediately warns that Monday's judge will still probe the £360K dual-house commercial tie-in.",
                    "new_light_reframe": "Foreshadows Monday's exact Chancery Ring-Fence ruling organically.",
                    "voice_fingerprint_check": "Unsentimental risk forecasting belongs strictly to Priya Subramanian.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Calm steadiness diffusing defensive pride without lecturing anyone in the room.",
                    "whole_life_pressure": "Running on five hours' sleep while juggling Saturday two-show logistics and Monday's court hearing.",
                    "sensory_perceptions": {
                        "sight": "Clive's printed email lying center table between Alistair's cuff and Gareth's red stamp.",
                        "hearing": "Distant muffled matinee applause vibrating softly through concrete floors.",
                        "touch_and_kinesthetics": "Hands resting quiet against the cool oak rim.",
                        "smell": "Fresh ink and faint Thames damp.",
                        "taste": "Plain mineral water.",
                    },
                    "triggered_memories": ["Beat 203 watching Clive throw Lens Two in the Thames rather than defend a bad reflex."],
                    "emotions": {"surface_emotion": "composed_coalition_anchor", "hidden_underlying_emotion": "sharp_focus_on_priyas_dual_house_tie_in_warning"},
                    "needs": ["Get Clive's affidavit and Finch's initials filed by 3:45 PM sharp"],
                    "intentions": "Deliver the sworn index to Equity UK's clerk and check in with Simone between shows.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clive",
                    "entity_type": "human",
                    "unconscious_effects": "Burned pride softening the instant Julian cites his honest Lens Two admission instead of piling on.",
                    "whole_life_pressure": "Copenhagen's counsel waiting on a 4:15 PM CET confirmation of clean filing.",
                    "sensory_perceptions": {
                        "sight": "Priya's black fountain pen resting cleanly beside the signature line.",
                        "hearing": "Alistair unexpectedly defending full voluntary disclosure.",
                        "touch_and_kinesthetics": "Warm pen barrel steadying in his fingers.",
                        "smell": "Cold coffee and crisp bond paper.",
                        "taste": "Dry throat.",
                    },
                    "triggered_memories": ["Sending that angry email at 12:04 AM Sept 29 after Thames Broadcast mocked perpetual residuals."],
                    "emotions": {"surface_emotion": "chastened_steady_accountability", "hidden_underlying_emotion": "relief_that_nobody_treated_him_as_disposable"},
                    "needs": ["Sign clean and prove his loyalty through flawless Oct 28 and Nov 11 glass"],
                    "intentions": "Transmit the stamped filing receipt straight to Copenhagen's chair at 4:05 PM.",
                    "internal_monologue": "Julian did not rub my face in it, and even Alistair kept his head. Sign it clean and face Monday.",
                },
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Professional relish demonstrating real High Court discipline in front of Hannah Doyle.",
                    "whole_life_pressure": "Duke of York's Saturday matinee sold 97% downstairs across the river.",
                    "sensory_perceptions": {
                        "sight": "Sept 29 timestamp proving six full calendar days before Oct 5.",
                        "hearing": "Hannah's sharp breath easing half a degree.",
                        "touch_and_kinesthetics": "Crisp fountain nib gliding cleanly across the disclosure index.",
                        "smell": "Polished oak and rain.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Watching lesser West End producers lose Chancery injunctions by hiding inconvenient emails."],
                    "emotions": {"surface_emotion": "surgical_mayfair_cool", "hidden_underlying_emotion": "wry_amusement_at_sharing_tactical_instincts_with_julian"},
                    "needs": ["Ensure Monday clears his Oct 28 cinema date without adverse costs"],
                    "intentions": "Brief his silk at 5:00 PM on the volunteered Sept 29 chronology.",
                    "internal_monologue": "Put the grenade on the judge's desk with the pin pulled first. Martin Cavendish is going to hate Monday morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Cautious optimism from 94.6% tempered by her Finance Chair's nervous silence.",
                    "whole_life_pressure": "Monitoring weekend Lyttelton ticket sales aiming past 95.0%.",
                    "sensory_perceptions": {"sight": "94.9% Saturday cumulative box office climbing on her desk screen.", "hearing": "Faint crowd murmur from Lyttelton's foyer.", "touch_and_kinesthetics": "Reading glasses balanced neatly on her collar.", "smell": "Fresh tea.", "taste": "Warm Darjeeling."},
                    "triggered_memories": ["Last Friday's brutal Finance Committee grilling over £90K in frozen youth grants."],
                    "emotions": {"surface_emotion": "poised_watchfulness", "hidden_underlying_emotion": "fear_her_finance_chair_will_wobble_before_monday"},
                    "needs": ["Close Opening Week above 95.0% Sunday night"],
                    "intentions": "Stay close to NT's general counsel ahead of Sunday evening's final prep.",
                    "internal_monologue": "Ninety-four-point-nine and climbing. Just hold the Finance Chair steady through Monday morning.",
                    "offscreen_activity": "Tracks Saturday's sold-out Lyttelton matinee and evening tallies from South Bank's repertoire office.",
                },
            ],
        },
        "screenplay_beat": {"script": script230},
        "player_handoff": {
            "active_dilemma": "Clive's unvarnished Sept 29 affidavit and Finch's initialed index file at the Rolls Building at 3:45 PM, setting up Sunday's Week 41 Broadway tally and Monday's High Court confrontation.",
            "prompt": "Convene the Sunday night transatlantic link in Lyttelton's green room twelve hours before Monday 10:30 AM Chancery to log St. Mark's Week 41 close, Lyttelton's Opening Week close, and Thames Broadcast's last-minute squeeze on National Theatre.",
        },
    }

    # =========================================================================
    # BEAT 231: Sun Oct 17, 2027 - 21:15:00Z (+31h45m from Beat 230; 10:15 PM BST / 5:15 PM EDT)
    # National Theatre South Bank, Lyttelton Green Room (Transatlantic Link).
    # St. Mark Broadway Week 41 closes at 91.2% (Qualifying Week 1 of 2 to thaw Clause Four!
    # Fees stay honestly frozen at zero through Week 42!).
    # Lyttelton Opening Week closes at 95.1% (+1.1% above NT Finance's 94.0% floor -> Condition One
    # of trg_broadway_clause_four_winter_bridge permanently cleared!).
    # PINCH: Thames Broadcast just sent NT a 9:00 PM letter offering to unfreeze £90K youth grants
    # immediately if NT files a neutral 'non-alignment' statement at 10:30 AM Monday!
    # =========================================================================
    p231 = (
        "Thirty-one hours and forty-five minutes later on Sunday night, October 17, at ten-fifteen PM inside Lyttelton's quiet green room "
        "twelve hours before Monday's ten-thirty AM Rolls Building hearing, I sit beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, "
        "Daniel, Tessa Byrne, Harriet Benton, Priya Subramanian, and Gareth Price facing Martha Rosen and Greg Okafor live on St. Mark's Manhattan monitor. "
        "Watching Greg Okafor stamp Week Forty-One cleanly at ninety-one-point-two percent to notch Qualifying Week One toward thawing Clause Four "
        "while my Broadway fees stay honestly frozen at zero through next Sunday, and hearing Harriet confirm Lyttelton's Opening Week closed at ninety-five-point-one percent "
        "to lock Condition One of our Winter Bridge permanently, the room chills the second Harriet lays a nine PM letter from Thames Broadcast's solicitors across the oak: "
        "offering to unfreeze National Theatre's ninety thousand pounds in winter youth-education grants tomorrow morning IF South Bank files a neutral non-alignment statement "
        "distancing itself from Equity UK's residual front at ten-thirty AM, with Harriet's Finance Chair sitting in the public gallery tomorrow to watch every syllable. "
        "Refusing to guilt Harriet or pretend ninety thousand pounds of school workshops is cheap, I answer both oceans straight: "
        "\"Log ninety-one-point-two percent for Week Forty-One, Greg: Qualifying Week One toward thawing Clause Four stands in ink while my fees stay honestly at zero through Week Forty-Two. "
        "Log ninety-five-point-one percent for Lyttelton Opening Week, Gareth: Condition One is permanently cleared, answering Finance's floor by one-point-one points. "
        "Now look straight at Thames Broadcast's nine PM bribe, Harriet: they are dangling twelve state schools tonight ONLY because Finch refused to fold and Clive's chronology held clean. "
        "Put that letter right beside ninety-five-point-one percent for your Finance Chair tomorrow, let Equity and Alistair carry TULRCA in Courtroom Twelve, and if Thames Broadcast punishes those schools after losing, our Co-Op answers that shortfall in daylight.\""
    )

    script231 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON GREEN ROOM - NIGHT",
        "",
        "10:15 PM BST / 5:15 PM EDT. Twelve hours to Chancery. Greg stamps St. Mark's Week 41 sheet on screen beside Martha as the London company gathers around oak.",
        "",
        "GREG (ON SCREEN)",
        f"""Audited Week Forty-One close at St. Mark: ninety-one-point-two percent with zero discounts! Qualifying Week One above Clause Four's ninety-point-zero floor logged at five-sixteen PM! Producer and director fees remain frozen honestly at zero pending one more qualifying week next Sunday! {sc("N", "rule_or_effect", "trg_transatlantic_coop_guild_charter", 50, {"activation_status": "firing", "intensity_level": "week_41_91_2pct_qualifying_week_one_of_two_clause_four_still_frozen"}, "St. Mark closed Week 41 at 91.2%, securing Qualifying Week 1 of 2 needed to thaw Clause Four", trigger_id="trg_transatlantic_coop_guild_charter")}""",
        "",
        "MARTHA (ON SCREEN)",
        "Our resident cast clawed back from eighty-nine-point-eight to ninety-one-point-two without a single flash code! Hold Barclays' ninety thousand clean tomorrow, Priya!",
        "",
        "Harriet sets a box-office wrap beside a 9:00 PM solicitor's letter.",
        "",
        "HARRIET",
        f"""Lyttelton Opening Week closed tonight at ninety-five-point-one percent, clearing Finance's ninety-four-point-zero floor by one-point-one points! Condition One is permanently satisfied! Now read Thames Broadcast's nine PM email to National Theatre counsel: they offer to unfreeze our ninety thousand in winter youth-education grants tomorrow IF South Bank files a neutral 'non-alignment' statement at ten-thirty distancing us from Equity's Front! My Finance Chair just confirmed he sits in the public gallery tomorrow! {sc("N", "rule_or_effect", "trg_broadway_clause_four_winter_bridge", 50, {"activation_status": "firing", "intensity_level": "condition_one_95_1pct_cleared_condition_two_90k_faces_monday_chancery_week_41_91_2pct"}, "Lyttelton closed Opening Week at 95.1% (Condition One permanently satisfied) as St. Mark hit 91.2% ahead of Monday's Chancery hearing", trigger_id="trg_broadway_clause_four_winter_bridge")}""",
        "",
        "IMOGEN",
        "Holding twelve state schools' winter workshops hostage at nine o'clock right after we sold ninety-five-point-one percent of their theatre?! Pure blackmail on charity stationery!",
        "",
        "PRIYA",
        "Cavendish read our Saturday bundle, realized Clive's chronology holds and Alistair did not bolt, and now wants South Bank's logo off our bench!",
        "",
        "JULIAN",
        f"""Log ninety-one-point-two percent for Week Forty-One, Greg: Qualifying Week One toward thawing Clause Four stands in ink while my fees stay honestly at zero through Week Forty-Two. Log ninety-five-point-one percent for Lyttelton Opening Week, Gareth: Condition One is permanently cleared, answering Finance's floor by one-point-one points. Now look straight at Thames Broadcast's nine PM bribe, Harriet: they are dangling twelve state schools tonight ONLY because Finch refused to fold and Clive's chronology held clean. Put that letter right beside ninety-five-point-one percent for your Finance Chair tomorrow, let Equity and Alistair carry TULRCA in Courtroom Twelve, and if Thames Broadcast punishes those schools after losing, our Co-Op answers that shortfall in daylight. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "grounded_coalition_discipline -> austere_pre_chancery_resolve"}, "Julian refused to press Harriet into secrecy while pledging Co-Op daylight accountability if Thames Broadcast retaliated against NT's youth grants")}""",
        "",
        "HARRIET",
        f"""Thank you for not pretending ninety thousand pounds of school workshops is pocket change, Julian. I am refusing their non-alignment deal at eight-thirty AM, and praying my Finance Chair listens closely inside Courtroom Twelve. Ten-thirty sharp tomorrow, everyone. {sc("M", "person_or_agent", "npc_harriet", 50, {"emotional": "stark_career_jeopardy -> steel_institutional_courage"}, "Harriet refused Thames Broadcast's 9:00 PM non-alignment bribe despite her Finance Chair attending Courtroom 12")}""",
    ])

    beat231 = {
        "turn_metadata": {
            "beat_id": 231,
            "scene_title": "Week Forty-One: Ninety-One Point Two",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-10-17T21:15:00Z",
            "in_world_day_label": "Sunday, Oct 17, 2027 - 10:15 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "31 hours 45 minutes",
            "calendar_check": "Advances monotonically +31h45m from Beat 230 (2027-10-16T13:30:00Z) to Sun Oct 17 21:15:00Z (10:15 PM BST / 5:15 PM EDT); Sunday Broadway Week 41 close & Lyttelton Opening Week close verified.",
            "why_cut_here": "Certifies St. Mark's 91.2% Week 41 rebound (Week 1 of 2, Clause Four still honestly frozen) and Lyttelton's 95.1% Opening Week triumph, then drops Thames Broadcast's 9:00 PM youth-grant bribe straight onto Harriet's desk 12 hours before Courtroom 12.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Thames Broadcast wants National Theatre to file a Monday 'non-alignment' notice to split the court bench; Julian and Priya need Harriet to hold steady without lying to her Finance Chair",
                    "what_if_they_fail": "South Bank divorces Equity UK in open court Monday, weakening labor-exemption posture, OR Thames Broadcast permanently kills £90K of state-school youth workshops",
                    "why_now": "12 hours remain before Monday 10:30 AM Rolls Building hearing",
                },
                "value_charge_flip": "institutional_margin: buoyed_by_box_office -> squeezed_by_youth_grant_hostage",
                "active_opposition_and_clock": "Monday 10:30 AM Chancery hearing + Thames Broadcast's 9:00 PM £90K youth-grant squeeze + NT Finance Chair sitting in public gallery",
                "someone_behaves_badly": None,
            },
            "core_problem": "Thames Broadcast cannot break Alistair Finch or Clive's chronology, so it weaponizes £90,000 of innocent state-school youth workshops against Harriet Benton 12 hours before court.",
            "pressure_and_dilemma": "Either watch Harriet bend under her Finance Chair's gaze Monday morning, or refuse the non-alignment bribe and prepare to pay a real £90,000 youth-education bill if Thames Broadcast follows through.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Company green room prep ahead of Monday 10:30 AM Chancery."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Week 41 closes at 91.2% (Qualifying Week 1 of 2); Clause Four fees remain honestly frozen until Week 42 clears >=90.0%."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Lyttelton Opening Week closes at 95.1% (+1.1% above NT Finance's 94.0% floor) as Thames Broadcast targets NT's £90K youth grant."},
                {"trigger_id": "trg_live_capture_broadcast_rights_dilemma", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"], "interaction_or_collision": "12 hours remain before Mr. Justice Henderson rules on Nordic's £360K Clean-Glass agreement."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Imogen voices fierce working-class anger over Thames Broadcast weaponizing twelve state schools."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Thames Broadcast tries splitting National Theatre off the joint court bench via its 9:00 PM letter."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Condition One (Lyttelton >=94.0%) permanently cleared at 95.1%; Week 41 hits 91.2%; Condition Two (£90K Barclays) enters Courtroom 12 tomorrow."},
            ],
            "who_knows_what": {
                "npc_harriet": {
                    "knows": ["Lyttelton Opening Week officially closed at 95.1%", "Thames Broadcast offered to unfreeze £90K youth grants in exchange for a Monday 'non-alignment' statement", "Julian pledged Co-Op daylight accountability if Thames Broadcast cancels the youth grant after losing"],
                    "falsely_believes": ["Winning in Chancery tomorrow might shame Thames Broadcast into quietly restoring the £90K youth grant"],
                    "hides": ["Sharp knot in her stomach knowing her Finance Chair will be sitting ten feet behind her in Courtroom 12"],
                    "must_not_know": ["That Thames Broadcast's parent will permanently cancel the £90K youth grant in the Rolls Building corridor at 3:15 PM tomorrow"],
                    "nested_tom": ["Harriet believes refusing the bribe is the only way she can still look Tessa, Imogen, and herself in the mirror"],
                },
                "npc_martha": {
                    "knows": ["St. Mark closed Week 41 at 91.2% (Qualifying Week 1 of 2)", "Lyttelton closed Opening Week at 95.1% clearing Condition One"],
                    "falsely_believes": ["Surviving Monday's Chancery hearing means St. Mark's November 15 winter bridge is completely home free"],
                    "hides": ["Fierce pride in her resident Broadway cast rallying from 89.8% to 91.2% without discounts"],
                    "must_not_know": ["That Mr. Justice Henderson will ring-fence Nordic's remaining £160K South Bank balance strictly behind Lyttelton's Nov 11 independent audit"],
                    "nested_tom": ["Martha believes Week 42 will clear 90.0% cleanly next Sunday to thaw Clause Four"],
                },
            },
            "cause_and_effect": "Beat 230 filed the airtight chronological bundle at 3:45 PM Saturday -> Because of that, Thames Broadcast realized Finch and Clive won't crack and fired a 9:00 PM youth-grant non-alignment bribe at National Theatre as Broadway hit 91.2% and Lyttelton closed 95.1% -> Irreversible consequence: Harriet refuses non-alignment, bringing all parties unified into Monday's 10:30 AM Rolls Building showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet",
                    "obvious_cliche_reaction": "Caves instantly to save her job OR delivers a grand theatrical speech.",
                    "original_chosen_reaction": "Lays the 9:00 PM letter out bluntly, admits her Finance Chair will watch from the gallery, and rejects the bribe in two taut, unsentimental sentences.",
                    "new_light_reframe": "Elevates Harriet into a genuinely brave institutional operator paying real career risk.",
                    "voice_fingerprint_check": "Measured South Bank administrative steel belongs strictly to Harriet Benton.",
                },
                {
                    "character_id": "npc_imogen",
                    "obvious_cliche_reaction": "Stays quiet during a legal briefing.",
                    "original_chosen_reaction": "Cuts sharp straight at the state-school workshop hostage move, foreshadowing her leadership on the Youth Endowment Pledge in Beat 234.",
                    "new_light_reframe": "Connects her Beat 196 working-class Manchester roots straight to NT's youth workshops.",
                    "voice_fingerprint_check": "Direct northern bluntness and working-class clarity belong uniquely to Imogen Adeyemi.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed refusal to treat innocent schools as collateral damage in a legal victory.",
                    "whole_life_pressure": "Broadway fees remain zero until at least Monday Oct 25; Chancery hearing starts in 12 hours.",
                    "sensory_perceptions": {
                        "sight": "Greg's 91.2% ink stamp on screen beside Harriet's 95.1% printout and Thames Broadcast's crisp letter.",
                        "hearing": "Martha's fierce relief over transatlantic static.",
                        "touch_and_kinesthetics": "Hands resting warm on the green-room oak.",
                        "smell": "Herbal tea and stage spruce dust.",
                        "taste": "Plain warm water.",
                    },
                    "triggered_memories": ["Beat 176's 1972 Educational Matinee Trust turning a financial trap into public access."],
                    "emotions": {"surface_emotion": "austere_steady_command", "hidden_underlying_emotion": "deep_respect_for_harriet_holding_her_spine"},
                    "needs": ["Keep South Bank, Equity UK, and Covent Garden unified entering Courtroom 12 at 10:30 AM"],
                    "intentions": "Walk into the Rolls Building at 10:00 AM sharp beside Priya, Gareth, Alistair, Kenneth, and Nadia.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Institutional loyalty wrestling with disgust at Thames Broadcast using children's workshops as leverage.",
                    "whole_life_pressure": "Her Finance Chair texted 'See you in Courtroom 12 at 10:15' twenty minutes ago.",
                    "sensory_perceptions": {
                        "sight": "95.1% printed in bold black ink beside the 9:00 PM threat letter.",
                        "hearing": "Imogen's fierce outburst defending the twelve state schools.",
                        "touch_and_kinesthetics": "Silver spectacles folded briskly between her fingers.",
                        "smell": "Canteen coffee and rain-damp wool.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Signing onto the Lyttelton transfer in Beat 191 believing honest work could stand up to corporate money."],
                    "emotions": {"surface_emotion": "taut_institutional_courage", "hidden_underlying_emotion": "dread_over_facing_her_finance_chair_if_thames_cancels_the_90k"},
                    "needs": ["Refuse the bribe with clean governance and survive Monday's ruling"],
                    "intentions": "Send her 8:30 AM written refusal copying NT's Finance Chair and attend Courtroom 12.",
                    "internal_monologue": "Ninety-five-point-one percent earned me the right to say no to blackmail. God help us if Thames Broadcast actually pulls those twelve schools.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp pre-court preparation reviewing his sworn statement line by line with his silk.",
                    "whole_life_pressure": "Duke of York's closed Opening Week at 95.8% across Waterloo Bridge.",
                    "sensory_perceptions": {"sight": "Highlighted TULRCA statutory cases laid across his Mayfair desk.", "hearing": "Quiet chime of a mantle clock.", "touch_and_kinesthetics": "Smooth fountain pen rolling across linen paper.", "smell": "Cedar desk polish.", "taste": "Single-malt scotch, one finger."},
                    "triggered_memories": ["Martin Cavendish KC representing corporate media clients at the Garrick."],
                    "emotions": {"surface_emotion": "razor_chancery_focus", "hidden_underlying_emotion": "quiet_relish_at_ambushing_cavendish_with_his_own_sworn_affidavit"},
                    "needs": ["Walk out of Courtroom 12 Monday with Oct 28 wholly intact"],
                    "intentions": "Arrive at the Rolls Building at 10:00 AM sharp in tailored dark charcoal.",
                    "internal_monologue": "Cavendish expects me to flinch on the steps. Let him read my sworn statement under oath instead.",
                    "offscreen_activity": "Completes final witness briefing with his silk in Mayfair ahead of Monday 10:30 AM Chancery Courtroom 12.",
                },
            ],
        },
        "screenplay_beat": {"script": script231},
        "player_handoff": {
            "active_dilemma": "St. Mark hit 91.2% (Week 1 of 2) and Lyttelton closed Opening Week at 95.1%, yet Thames Broadcast's 9:00 PM youth-grant squeeze puts Harriet Benton under her Finance Chair's gaze as Courtroom 12 opens Monday at 10:30 AM.",
            "prompt": "Step into Chancery Courtroom 12 at the Rolls Building Monday morning as Martin Cavendish KC attacks Clive's Sept 29 email and Priya Subramanian, Alistair Finch, Kenneth Hargrave, and Nadia Patel mount the UK TULRCA labor-exemption defense before Mr. Justice Henderson.",
        },
    }

    # =========================================================================
    # BEAT 232: Mon Oct 18, 2027 - 09:45:00Z (+12h30m from Beat 231; 10:45 AM BST / 5:45 AM EDT)
    # Royal Courts of Justice - Rolls Building, Chancery Courtroom 12.
    # Grounded British High Court hearing! Martin Cavendish KC waves Clive's Sept 29 email;
    # Priya Subramanian counters with 6-day chronology, Kenneth's Schedule Nine copyright bar,
    # Nadia's 13-to-1 Equity ballot, and Alistair's sworn labor-pressure affidavit under UK
    # TULRCA / Albany labor immunity. Mr. Justice Henderson rejects dissolving Equity residuals
    # YET probes the £360K dual-house commercial cross-conditioning tie-in sharply before
    # adjourning to 3:15 PM for his written ruling!
    # =========================================================================
    p232 = (
        "Twelve hours and thirty minutes later on Monday morning, October 18, at ten-forty-five AM inside Chancery Courtroom Twelve "
        "of the Rolls Building on Fetter Lane, with Owen Pritchard and Nadia Osei scribbling quietly in the press bench and Harriet Benton's Finance Chair "
        "watching stone-faced from the public gallery, I sit motionless in the respondents' row beside Priya Subramanian, Gareth Price, Alistair Finch, "
        "Kenneth Hargrave, Clive Henshaw, and Nadia Patel. When Thames Broadcast's silk Martin Cavendish waves Clive's September twenty-ninth email before Mr. Justice Henderson "
        "demanding an emergency injunction freezing Nordic's three hundred sixty thousand and Barclays' ninety thousand as a Competition Act cartel, "
        "and Priya systematically dismantles Cavendish with six-day chronology, Kenneth's Schedule Nine bar, Nadia's thirteen-to-one Equity ballot, and Alistair's own sworn statement, "
        "Mr. Justice Henderson leans over the bench probing the ONE genuine legal seam left exposed: whether Copenhagen's ninety-thousand-pound deposit improperly cross-conditioned "
        "two competing theatres' commercial cinema releases outside collective bargaining. During the brief ten-minute court recess right before closing submissions, "
        "I lean quietly to Priya, Alistair, and Clive at the oak counsel bench without trying to act as a barrister: "
        "\"Justice Henderson already tipped his hand, Priya and Alistair: he will not touch Equity UK's perpetual residuals under TULRCA, "
        "and Schedule Nine killed Cavendish's tortious-interference claim dead. "
        "The ONLY hook endangering Barclays' ninety thousand at three-fifteen is Copenhagen's commercial cross-conditioning between October twenty-eighth and November eleventh. "
        "Volunteer an immediate Chancery Ring-Fence Undertaking separating Duke of York's one-hundred-ten-thousand balance from Lyttelton's one-hundred-sixty-thousand balance "
        "into two independent, non-cross-conditioned capture audits so Barclays' ninety thousand stays untouched AND neither house drags the other down.\""
    )

    script232 = "\n".join([
        "INT. ROLLS BUILDING, CHANCERY COURTROOM 12 - LONDON - MORNING",
        "",
        "10:45 AM BST / 5:45 AM EDT. Owen Pritchard and Nadia Osei write in the press row while Harriet's Finance Chair watches from the gallery. MARTIN CAVENDISH KC (55, silk gown) taps Clive's Sept 29 email before MR. JUSTICE HENDERSON (63, rimless spectacles).",
        "",
        "CAVENDISH",
        "My Lord, Exhibit C-4 from Mr. Henshaw's inbox strips away the union costume: 'South Bank and Covent Garden teaming up could squeeze Thames Broadcast straight out of London cinema.' Two commercial houses tied three hundred sixty thousand pounds together to freeze my client out. We seek an immediate interim freeze over Nordic's funds and Barclays' ninety thousand.",
        "",
        "Priya rises cleanly beside Equity counsel, opening Gareth's October 5 and October 8 tabs.",
        "",
        "PRIYA",
        f"""My Lord, Mr. Cavendish skipped three dates inside our voluntarily disclosed bundle. First, Mr. Henshaw wrote that email on September twenty-ninth, six days before Peter Halvorsen entered South Bank. Second, Kenneth Hargrave's Schedule Nine deed proves Duke of York's never held digital streaming rights, extinguishing tortious interference at law. Third, Miss Nadia Patel's sworn thirteen-to-one ballot and Mr. Finch's sworn affidavit prove perpetual actor residuals were won through collective union action exempt under TULRCA and Albany labor immunity! {sc("N", "rule_or_effect", "trg_cross_thames_clean_glass_union_front", 75, {"activation_status": "firing", "intensity_level": "tulrca_albany_labor_immunity_and_schedule_nine_argued_before_justice_henderson"}, "Priya anchored Equity's perpetual residual front in UK TULRCA/Albany statutory immunity and Schedule Nine copyright law", trigger_id="trg_cross_thames_clean_glass_union_front")}""",
        "",
        "Mr. Justice Henderson removes his spectacles slowly, peering down at Cavendish and Priya.",
        "",
        "JUSTICE HENDERSON",
        "I see zero statutory basis to enjoin Equity UK's collective residual standard or live performances, Mr. Cavendish, and Schedule Nine leaves tortious interference threadbare. However, Miss Subramanian, one Competition Act question remains live: Copenhagen's three-hundred-sixty-thousand package cross-conditioned two rival producers' release dates to unlock ninety thousand pounds. Ten-minute recess before final submissions; judgment at three-fifteen.",
        "",
        "The judge exits. Julian leans close to Priya, Alistair, and Clive at the oak bench.",
        "",
        "JULIAN",
        f"""Justice Henderson already tipped his hand, Priya and Alistair: he will not touch Equity UK's perpetual residuals under TULRCA, and Schedule Nine killed Cavendish's tortious-interference claim dead. The ONLY hook endangering Barclays' ninety thousand at three-fifteen is Copenhagen's commercial cross-conditioning between October twenty-eighth and November eleventh. Volunteer an immediate Chancery Ring-Fence Undertaking separating Duke of York's one-hundred-ten-thousand balance from Lyttelton's one-hundred-sixty-thousand balance into two independent, non-cross-conditioned capture audits so Barclays' ninety thousand stays untouched AND neither house drags the other down. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "loc_rolls_building_court_12", "emotional": "austere_pre_chancery_resolve -> surgical_ringfence_offer"}, "Julian proposed volunteering a Chancery Ring-Fence Undertaking to separate both capture audits and save Barclays' £90K")}""",
        "",
        "ALISTAIR",
        "Brilliant, Julian. Sever the producer cross-conditioning voluntarily before Cavendish can ask for it, keep October twenty-eighth running clean on my own legs, and save your Broadway ninety thousand. Call Copenhagen right now, Clive!",
        "",
        "PRIYA",
        "Drafting the Ring-Fence Undertaking in five minutes flat. If Henderson accepts it at three-fifteen, Cavendish loses the freeze completely!",
    ])

    beat232 = {
        "turn_metadata": {
            "beat_id": 232,
            "scene_title": "The Rolls Building, Courtroom Twelve",
            "location_id": "loc_rolls_building_court_12",
            "in_world_timestamp": "2027-10-18T09:45:00Z",
            "in_world_day_label": "Monday, Oct 18, 2027 - 10:45 AM BST",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 30 minutes",
            "calendar_check": "Advances monotonically +12h30m from Beat 231 (2027-10-17T21:15:00Z) to Mon Oct 18 09:45:00Z (10:45 AM BST); Rolls Building Chancery Courtroom 12 verified.",
            "why_cut_here": "Stages the grounded UK High Court legal clash (Competition Act Ch. I vs. TULRCA/Albany labor immunity & Schedule Nine copyright), hits the judge's realistic commercial cross-conditioning vulnerability, and cuts on Julian's surgical Ring-Fence Undertaking play ahead of 3:15 PM judgment.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Priya, and Alistair want Mr. Justice Henderson to dismiss Thames Broadcast's injunction and leave Barclays' £90K untouched while Cavendish wants a commercial-tying freeze",
                    "what_if_they_fail": "Henderson grants a temporary freeze on Nordic's £360K and Barclays' £90K, triggering St. Mark's Nov 15 closing notice",
                    "why_now": "10-minute Chancery recess before closing submissions and 3:15 PM judgment",
                },
                "value_charge_flip": "chancery_outcome: endangered_by_tying_hook -> pivoted_to_independent_ringfence_undertaking",
                "active_opposition_and_clock": "Martin Cavendish KC + Mr. Justice Henderson's 3:15 PM written ruling + Copenhagen's immediate phone approval",
                "someone_behaves_badly": None,
            },
            "core_problem": "UK TULRCA/Albany immunity defeats Thames Broadcast's assault on actor residuals, yet the dual-house £360K commercial cross-conditioning still gives the judge a narrow Competition Act hook to freeze Barclays' £90K.",
            "pressure_and_dilemma": "Volunteer a permanent Chancery Ring-Fence Undertaking severing Duke of York's Oct 28 audit (£110K) from Lyttelton's Nov 11 audit (£160K), saving Barclays' £90K today while raising the independent pass/fail stakes on BOTH broadcast nights!",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "High Court morning; Simone waits at Lyttelton ahead of evening call."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Open union governance records directly anchor the TULRCA statutory exemption."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Harriet's Finance Chair watches silently from the public gallery."},
                {"trigger_id": "trg_live_capture_broadcast_rights_dilemma", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"], "interaction_or_collision": "Dual-house commercial tying sits under direct Chancery scrutiny; Ring-Fence Undertaking poised to convert it cleanly at 3:15 PM."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Five-lead single-veto rights remain preserved inside the proposed independent Nov 11 audit."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Mr. Justice Henderson signals zero statutory grounds to dissolve Equity UK's perpetual residual standard."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Saving Barclays' £90K at 3:15 PM directly hinges on volunteering the Chancery Ring-Fence Undertaking."},
            ],
            "who_knows_what": {
                "npc_priya": {
                    "knows": ["Justice Henderson rejected dissolving Equity's residual standard and found Schedule Nine gutted tortious interference", "Volunteering a Chancery Ring-Fence Undertaking separating the £110K and £160K capture balances answers the judge's sole Competition Act concern"],
                    "falsely_believes": ["Losing the injunction will make Thames Broadcast's parent back off National Theatre's £90K youth grant"],
                    "hides": ["Fierce exhilaration knowing TULRCA labor immunity just held firm in the High Court"],
                    "must_not_know": ["That Cavendish's client will permanently cancel NT's £90K youth grant in the corridor at 3:15 PM AND file a Court of Appeal notice next week"],
                    "nested_tom": ["Priya believes Copenhagen will sign off on the Ring-Fence Undertaking within ten minutes to save its £90K wire"],
                },
                "npc_alistair": {
                    "knows": ["Severing commercial cross-conditioning frees Duke of York's Oct 28 capture to clear £110K strictly on its own audit"],
                    "falsely_believes": ["Independent capture clearance means Ewan's brass pins will be his sole remaining hurdle on Oct 28"],
                    "hides": ["Quiet professional admiration for Julian spotting the exact Chancery escape hatch in ten seconds"],
                    "must_not_know": ["That his own lighting contractor is going to tempt him with a quiet motorized pan-head workaround next Sunday"],
                    "nested_tom": ["Alistair believes Cavendish is about to lose his injunction cleanly at 3:15 PM"],
                },
            },
            "cause_and_effect": "Beat 231 brought Harriet and the unified respondents into Chancery -> Because of that, Priya's TULRCA/Schedule Nine defense defeats Cavendish's cartel attack while Henderson isolates commercial tying, prompting Julian's voluntary Chancery Ring-Fence Undertaking -> Irreversible consequence: both houses submit independent capture-audit undertakings ahead of 3:15 PM judgment.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_priya",
                    "obvious_cliche_reaction": "Gives a Hollywood courtroom speech about the soul of art.",
                    "original_chosen_reaction": "Cites exact dates, Kenneth's Schedule Nine deed, Nadia's 13-to-1 ballot, and TULRCA/Albany statutory immunity in four surgical sentences.",
                    "new_light_reframe": "Grounds British High Court drama in authentic UK labor & copyright law.",
                    "voice_fingerprint_check": "Dry, lethal statutory precision belongs solely to Priya Subramanian.",
                },
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Argues loudly against separating his contract from South Bank.",
                    "original_chosen_reaction": "Instantly grasps that a voluntary Ring-Fence saves Oct 28 AND Broadway's £90K simultaneously, barking Clive onto the Copenhagen line.",
                    "new_light_reframe": "Shows why Finch is a terrifyingly effective ally when incentives align.",
                    "voice_fingerprint_check": "Crisp commercial triage without sentiment belongs strictly to Alistair Finch.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp analytical clarity reading the judge's narrow legal concern without trying to dominate the courtroom.",
                    "whole_life_pressure": "St. Mark's £90K winter bridge hangs on the next four hours.",
                    "sensory_perceptions": {
                        "sight": "Oak paneling, red court ribbons, and Harriet's Finance Chair sitting motionless in the gallery.",
                        "hearing": "Rustling silk gowns and muted corridor chatter during the ten-minute recess.",
                        "touch_and_kinesthetics": "Cool oak bench rim steady under his elbow.",
                        "smell": "Old law bindings and faint floor wax.",
                        "taste": "Dry tap water.",
                    },
                    "triggered_memories": ["Beat 148 drafting Graham Whitaker's statutory reciprocity deed in Sloane Square."],
                    "emotions": {"surface_emotion": "surgical_calm_precision", "hidden_underlying_emotion": "sharp_awareness_that_ring_fencing_puts_massive_pressure_on_nov_11"},
                    "needs": ["Get Copenhagen's immediate consent to the Ring-Fence Undertaking before court reconvenes"],
                    "intentions": "Watch Priya submit the undertaking and wait for 3:15 PM judgment.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Barrister-sharp adrenaline seeing TULRCA statutory immunity hold in open Chancery.",
                    "whole_life_pressure": "Ten minutes to draft a watertight Chancery Ring-Fence Undertaking with Finch's silk.",
                    "sensory_perceptions": {
                        "sight": "Justice Henderson's rimless spectacles lifting cleanly as he dismissed tortious interference.",
                        "hearing": "Clive's urgent Danish-English phone call two paces behind the bench.",
                        "touch_and_kinesthetics": "Pen flying smoothly across legal foolscap.",
                        "smell": "Fresh ink and wool robes.",
                        "taste": "Dry throat.",
                    },
                    "triggered_memories": ["Her late-night Guild House prep mapping every statutory exception."],
                    "emotions": {"surface_emotion": "laser_courtroom_focus", "hidden_underlying_emotion": "fierce_pride_protecting_equity_uk_for_a_generation"},
                    "needs": ["Submit the signed Ring-Fence Undertaking before 11:00 AM reconvening"],
                    "intentions": "Deliver the final submission cleanly so Henderson lifts all freeze risk at 3:15 PM.",
                    "internal_monologue": "Henderson gave us the exact key out of the room. Sever the producer tie-in cleanly and Cavendish walks out empty-handed.",
                },
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Pure competitive relish watching Martin Cavendish lose his interim freeze.",
                    "whole_life_pressure": "Ten days until Duke of York's Oct 28 Clean-Glass broadcast.",
                    "sensory_perceptions": {
                        "sight": "Cavendish's clenched profile across the oak aisle.",
                        "hearing": "Julian laying out the Ring-Fence Undertaking in thirty seconds flat.",
                        "touch_and_kinesthetics": "Tailored charcoal cuff crisp against his wrist.",
                        "smell": "Dry paper and cedar.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Tearing up Thames Broadcast's £160K memo Friday morning."],
                    "emotions": {"surface_emotion": "cold_triumphant_poise", "hidden_underlying_emotion": "genuine_respect_for_julians_quick_chancery_read"},
                    "needs": ["Lock independent £110K clearance strictly on Oct 28's execution"],
                    "intentions": "Instruct his silk to co-sign Priya's Ring-Fence Undertaking immediately.",
                    "internal_monologue": "Ten days to four hundred screens on my own legs. Thank God I tore up that Friday memo.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet tension knowing every court victory brings November 11's camera day closer.",
                    "whole_life_pressure": "Watching Monday dark-day stage maintenance on Lyttelton's spruce beside Ewan.",
                    "sensory_perceptions": {"sight": "Empty dark rear circle rail where wool baffles will bolt in two weeks.", "hearing": "Ewan tapping spruce bolts softly downstage.", "touch_and_kinesthetics": "Uncapped red pen turning idly between his fingers.", "smell": "Kiln-dried Sitka spruce.", "taste": "Bitter canteen coffee."},
                    "triggered_memories": ["Beat 225's nine unrecorded live seconds on Opening Night."],
                    "emotions": {"surface_emotion": "watchful_restlessness", "hidden_underlying_emotion": "dread_that_saving_broadway_now_depends_entirely_on_him_letting_nov_11_film"},
                    "needs": ["Hear the 3:15 PM Chancery verdict cleanly"],
                    "intentions": "Meet Julian and Harriet in the River Boardroom once court adjourns.",
                    "internal_monologue": "If the judge splits the audits, Martha's entire November fifteenth winter rent lands straight on my single-veto pen November eleventh.",
                    "offscreen_activity": "Paces Lyttelton's empty dark-day stalls beside Ewan MacAllister waiting for the 3:15 PM Rolls Building ruling.",
                },
            ],
        },
        "screenplay_beat": {"script": script232},
        "player_handoff": {
            "active_dilemma": "Justice Henderson dismissed the attack on Equity UK's perpetual residuals yet probed dual-house commercial cross-conditioning; Julian, Priya, and Alistair submitted a voluntary Chancery Ring-Fence Undertaking ahead of 3:15 PM judgment.",
            "prompt": "Receive Mr. Justice Henderson's 3:15 PM ruling in the Rolls Building corridor: Barclays' £90K and Equity's residual standard survive under the new Ring-Fence Audit, YET Thames Broadcast permanently cancels National Theatre's £90K youth-education grants right in front of Harriet's Finance Chair.",
        },
    }

    return [(p229, beat229), (p230, beat230), (p231, beat231), (p232, beat232)]


def build_chunk_17_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 233-236: The Chancery Ruling: Severed Glass, Ninety Thousand Missing From the Schools, Week Forty-Two: Clause Four Thaws, The Pan-Head Under Velvet."""

    # =========================================================================
    # BEAT 233: Mon Oct 18, 2027 - 14:15:00Z (+4h30m from Beat 232; 3:15 PM BST / 10:15 AM EDT)
    # Royal Courts of Justice - Rolls Building Marble Corridor outside Courtroom 12.
    # Mr. Justice Henderson hands down judgment: DISMISSES Thames Broadcast's antitrust
    # freeze, UPHOLDS Equity UK's perpetual residual standard under TULRCA/Albany immunity,
    # and PROTECTS Barclays' £90,000 cleared deposit!
    # RETIRES trg_live_capture_broadcast_rights_dilemma cleanly into
    # NEW TRIGGER #1: trg_chancery_ringfence_capture_audit (30-day Chancery Ring-Fence
    # splitting Oct 28 Duke of York's £110K and Nov 11 Lyttelton £160K into independent
    # non-cross-conditioned capture audits!).
    # STEEP REAL COST: Cavendish delivers Thames Broadcast's permanent cancellation of
    # NT's £90,000 winter youth-education grants straight to Harriet's Finance Chair!
    # =========================================================================
    p233 = (
        "Four hours and thirty minutes later at three-fifteen PM in the pale marble corridor outside Chancery Courtroom Twelve "
        "minutes after Mr. Justice Henderson delivers his written ruling dismissing Thames Broadcast's antitrust injunction, "
        "upholding Equity UK's perpetual residual standard under TULRCA labor immunity, and leaving Barclays' ninety-thousand-pound Broadway winter bridge untouched, "
        "I stand beside Priya Subramanian, Gareth Price, Alistair Finch, Kenneth Hargrave, Clive Henshaw, Nadia Patel, and Harriet Benton as Owen Pritchard scribbles fast nearby. "
        "Yet celebration dies inside thirty seconds on two real institutional knives: first, Justice Henderson bound both houses to our voluntary Chancery Ring-Fence Undertaking, "
        "severing Duke of York's October twenty-eighth one-hundred-ten-thousand balance completely from Lyttelton's November eleventh one-hundred-sixty-thousand balance under independent audits; "
        "second, Martin Cavendish KC steps calmly past our row and hands Harriet Benton's stone-faced Finance Chair Thames Broadcast's formal permanent cancellation of ninety thousand pounds in National Theatre winter youth-education grants. "
        "Meeting Harriet's bruised gaze and Alistair's cool nod without flinching at the exact cost of winning, I stamp the new legal order cleanly into Equity's ledger: "
        "\"Retire our original forty-five-day live-capture dilemma permanently on open minutes, Gareth and Priya; Thames Broadcast's flat buyout and antitrust freeze are both dead in High Court ink, "
        "and Barclays' ninety thousand stays safe for Forty-Fourth Street. Log Mr. Justice Henderson's Chancery Ring-Fence and Dual-House Independent Capture Audit active immediately: "
        "zero producer cross-conditioning across the river, Alistair clears his one hundred ten thousand strictly on October twenty-eighth's brass-pinned audit, and South Bank earns our final one hundred sixty thousand strictly on November eleventh without cutting Daniel's single veto. "
        "Now look straight at the letter Cavendish just dropped on your Finance Chair, Harriet: winning in Chancery cost twelve state schools ninety thousand pounds of corporate patronage, "
        "and tomorrow at four o'clock in the River Boardroom our Co-Op puts a real, conflict-free plan on the oak to replace every single pound before November fifteenth.\""
    )

    script233 = "\n".join([
        "INT. ROLLS BUILDING - MARBLE CORRIDOR OUTSIDE COURTROOM 12 - AFTERNOON",
        "",
        "3:15 PM BST / 10:15 AM EDT. Afternoon glare crosses pale marble as heavy courtroom doors swing wide. Priya Subramanian holds Justice Henderson's stamped order beside Julian, Gareth, Alistair Finch, Kenneth Hargrave, Clive, Nadia Patel, and Harriet Benton while Owen Pritchard notes rapid lines nearby.",
        "",
        "PRIYA",
        f"""Judgment entered verbatim: Thames Broadcast's interim antitrust freeze is DISMISSED, Equity UK's perpetual residual standard stands legally protected under TULRCA and Albany statutory labor immunity, and Barclays' ninety-thousand-pound cleared Broadway deposit stays wholly untouched! Simultaneously, our forty-five-day live-capture buyout dilemma closes permanently today, replaced by Justice Henderson's binding thirty-day Chancery Ring-Fence Undertaking! {sc("N", "rule_or_effect", "trg_live_capture_broadcast_rights_dilemma", 75, {"activation_status": "active -> expired"}, "High Court dismissed Thames Broadcast's antitrust freeze permanently and converted the 45-day broadcast dilemma into Justice Henderson's Chancery Ring-Fence Undertaking", trigger_id="trg_live_capture_broadcast_rights_dilemma")}""",
        "",
        "CLIVE",
        "Copenhagen just countersigned the Ring-Fence addendum from Denmark! Zero cross-conditioning: Alistair's October twenty-eighth Duke of York's capture clears one hundred ten thousand strictly on its own brass-pinned audit, and Lyttelton's November eleventh capture clears South Bank's final one hundred sixty thousand strictly on its own legs!",
        "",
        "Martin Cavendish KC walks smoothly past the bench, pausing one polite beat to hand a thick cream envelope directly to Harriet Benton beside her grim Finance Chair.",
        "",
        "CAVENDISH",
        "A lawful judgment, Miss Subramanian, though we reserve our client's appellate rights. Miss Benton, for your Finance Chair's immediate attention: Thames Broadcast Holdings formally terminates its ninety-thousand-pound National Theatre winter youth-education grant effective this afternoon. Good day.",
        "",
        "Cavendish strides down the marble hall. Harriet's Finance Chair opens the envelope once, glances frostily at Harriet, and walks swiftly toward the lifts without speaking.",
        "",
        "HARRIET",
        f"""He was not bluffing for one second, Julian. Ninety thousand pounds of state-school winter workshops just vanished off South Bank's ledger in broad daylight, and my Finance Chair just called an emergency committee vote for tomorrow morning over our December repertory extension! {sc("W", "group_or_faction", "grp_production_equity", 75, {"alert_level": "chancery_antitrust_dismissed_barclays_90k_saved_but_thames_permanently_cancelled_90k_nt_youth_grant"}, "High Court saved Barclays' £90K and upheld Equity residuals, while Thames Broadcast permanently cancelled NT's £90K youth-education grant")}""",
        "",
        "ALISTAIR",
        "Expensive virtue, Harriet, though credit to Priya: TULRCA held like granite. Ten days until October twenty-eighth, Clive; keep South Bank strictly out of my Covent Garden audit as the judge ordered.",
        "",
        "JULIAN",
        f"""Retire our original forty-five-day live-capture dilemma permanently on open minutes, Gareth and Priya; Thames Broadcast's flat buyout and antitrust freeze are both dead in High Court ink, and Barclays' ninety thousand stays safe for Forty-Fourth Street. Log Mr. Justice Henderson's Chancery Ring-Fence and Dual-House Independent Capture Audit active immediately: zero producer cross-conditioning across the river, Alistair clears his one hundred ten thousand strictly on October twenty-eighth's brass-pinned audit, and South Bank earns our final one hundred sixty thousand strictly on November eleventh without cutting Daniel's single veto. Now look straight at the letter Cavendish just dropped on your Finance Chair, Harriet: winning in Chancery cost twelve state schools ninety thousand pounds of corporate patronage, and tomorrow at four o'clock in the River Boardroom our Co-Op puts a real, conflict-free plan on the oak to replace every single pound before November fifteenth. {sc("N", "rule_or_effect", "trg_chancery_ringfence_capture_audit", 100, {"name": "The High Court Ring-Fence & Dual-House Independent Capture Audit", "activation_status": "active", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "condition": "Enforces Mr. Justice Henderson's binding Chancery Ring-Fence Undertaking: Duke of York's (Oct 28, £110K balance) and National Theatre Lyttelton (Nov 11, £160K balance) must each pass strictly independent, non-cross-conditioned Clean-Glass acoustic (<=18.0 dB), physical brass-lock, and Equity UK/US residual audits with zero producer-tying communications across the Thames; failure or actor/playwright single veto on either night forfeits that house's remaining Nordic balance independently without clawing back Barclays' cleared £90,000.", "exceptions": ["Certified technical hardware failure rescheduled within 72 hours under Equity UK/US and Chancery notice", "Appellate court modification"], "hard_invariants": ["Forbids South Bank producers from directing Covent Garden's commercial capture choices or trading Daniel's and the five leads' single-veto rights to secure Nov 11's £160K balance"], "intensity_driver": "oct_28_duke_of_yorks_110k_and_nov_11_lyttelton_160k_independently_ringfenced", "cooldown_or_timer_hours": 576.0}, "Mr. Justice Henderson entered the binding 30-day Chancery Ring-Fence Undertaking separating Duke of York's Oct 28 (£110K) and Lyttelton's Nov 11 (£160K) capture audits", trigger_id="trg_chancery_ringfence_capture_audit", targets=["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"])}""",
        "",
        "KENNETH",
        "Four o'clock tomorrow in the River Boardroom, Harriet. Bring your Finance Chair's exact youth-workshop schedule; Martin Hargrave's nineteen seventy-two ink taught us a thing or two about public access.",
    ])

    beat233 = {
        "turn_metadata": {
            "beat_id": 233,
            "scene_title": "The Chancery Ruling: Severed Glass",
            "location_id": "loc_rolls_building_court_12",
            "in_world_timestamp": "2027-10-18T14:15:00Z",
            "in_world_day_label": "Monday, Oct 18, 2027 - 03:15 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 30 minutes",
            "calendar_check": "Advances monotonically +4h30m from Beat 232 (2027-10-18T09:45:00Z) to Mon Oct 18 14:15:00Z (3:15 PM BST); Rolls Building corridor verified.",
            "why_cut_here": "Pays off Monday's Chancery judgment with realistic 'yes, but at a steep cost': dismisses the antitrust freeze and saves Barclays' £90K, retires trg_live_capture_broadcast_rights_dilemma cleanly into trg_chancery_ringfence_capture_audit, AND delivers Thames Broadcast's permanent £90K NT youth-grant cancellation right before Harriet's Finance Chair.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "The coalition celebrates defeating the antitrust freeze while Cavendish permanently strips £90K from NT's youth workshops and Henderson ring-fences both remaining Nordic balances (£110K / £160K)",
                    "what_if_they_fail": "NT Finance cancels December's repertory extension tomorrow OR Lyttelton fails Nov 11's independent £160K audit",
                    "why_now": "3:15 PM judgment drops immediately into an emergency Tuesday morning NT Finance vote",
                },
                "value_charge_flip": "chancery_victory: triumphant_labor_precedent -> shadowed_by_permanent_90k_school_loss_and_ringfence_risk",
                "active_opposition_and_clock": "Thames Broadcast's permanent £90K youth-grant cancellation + Cavendish's appellate threat + Oct 28 & Nov 11 independent Chancery audit gates",
                "someone_behaves_badly": "Martin Cavendish KC calmly hands Harriet's Finance Chair a permanent £90K state-school cancellation envelope in the corridor minutes after losing in court.",
            },
            "core_problem": "Winning UK trade-union statutory immunity in the High Court does not make corporate retaliation painless: twelve state schools just lost £90K and South Bank's £160K balance now stands strictly isolated behind Nov 11's independent audit.",
            "pressure_and_dilemma": "Absorb the £90K youth-grant blow honestly without breaking the Chancery Ring-Fence across Covent Garden or touching Broadway's payroll.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "High Court corridor aftermath; Simone awaits the verdict at South Bank."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Barclays' £90K survives intact under open union governance."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "NT Finance Chair calls an emergency Tuesday vote over December's repertory extension after losing £90K in youth grants."},
                {"trigger_id": "trg_live_capture_broadcast_rights_dilemma", "status": "expired_explicitly", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"], "interaction_or_collision": "Cleanly retired on-screen: Thames Broadcast's £450K flat buyout and antitrust freeze are both dead; replaced by trg_chancery_ringfence_capture_audit."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads retain equal single-veto rights over Nov 11's independent audit."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Equity UK's perpetual residual standard is legally upheld in High Court under TULRCA/Albany immunity."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Barclays' £90K stays legally protected, yet St. Mark's Nov 15 closing notice now depends squarely on Lyttelton clearing its independent £160K audit Nov 11."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "firing", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Planted live: binds Oct 28 (£110K) and Nov 11 (£160K) into strictly separate, non-cross-conditioned capture audits."},
            ],
            "who_knows_what": {
                "npc_harriet": {
                    "knows": ["Justice Henderson dismissed the antitrust freeze and saved Barclays' £90K", "Thames Broadcast permanently terminated NT's £90,000 winter youth-education grants in front of her Finance Chair", "Julian and Kenneth called a 4:00 PM Tuesday River Boardroom meeting to replace the £90K cleanly"],
                    "falsely_believes": ["Her Finance Chair might accept a six-month repayment timeline for the £90K youth fund"],
                    "hides": ["Stinging dread walking back across Waterloo Bridge knowing tomorrow morning's committee vote could end December's transfer"],
                    "must_not_know": ["That NT Finance Committee will set a brutal 28-day November 15 deadline matching Martha's Broadway closing docket"],
                    "nested_tom": ["Harriet believes Kenneth Hargrave already has a concrete public-access structure in mind for 4:00 PM tomorrow"],
                },
                "npc_alistair": {
                    "knows": ["His Oct 28 Duke of York's capture is legally ring-fenced from South Bank and clears £110K strictly on its own Clean-Glass audit", "Julian cannot legally direct Covent Garden's commercial capture choices"],
                    "falsely_believes": ["His own lighting contractor can subtly enhance Duke of York's wide angle without breaking the literal focus-pin wording"],
                    "hides": ["Dry satisfaction watching South Bank absorb the £90K youth-grant wound while Covent Garden glides free into Oct 28"],
                    "must_not_know": ["That Ewan MacAllister will spot a motorized pan-head during Sunday rig check and machine a brass base-lock dowel to kill it"],
                    "nested_tom": ["Alistair believes Cavendish's appellate threat will aim straight at South Bank's public-subsidy tie-in rather than Covent Garden"],
                },
            },
            "cause_and_effect": "Beat 232 submitted the voluntary Ring-Fence Undertaking -> Because of that, Justice Henderson dismissed the freeze and protected Barclays' £90K while imposing trg_chancery_ringfence_capture_audit, and Thames Broadcast retaliated permanently against NT's £90K youth grant -> Irreversible consequence: Harriet faces a Tuesday morning NT Finance reckoning requiring a real £90K replacement plan by 4:00 PM Tuesday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Offers generously to donate £45K to save NT's schools.",
                    "original_chosen_reaction": "Calls it 'expensive virtue,' compliments Priya's TULRCA work, and sharply warns Clive to keep South Bank out of Covent Garden's ring-fenced audit.",
                    "new_light_reframe": "Preserves Finch's crisp, self-interested realism even after standing together in court.",
                    "voice_fingerprint_check": "Dry Mayfair boundary-policing without false warmth belongs uniquely to Alistair.",
                },
                {
                    "character_id": "npc_kenneth",
                    "obvious_cliche_reaction": "Offers another surprise family trust cheque out of thin air.",
                    "original_chosen_reaction": "Asks strictly for the exact youth-workshop schedule so they can build an earned public-access structure grounded in 1972 precedent rather than charity handouts.",
                    "new_light_reframe": "Prevents a magic-rescue trope and sets up Imogen & Julian's earned Beat 234 compact.",
                    "voice_fingerprint_check": "Measured Lincoln's Inn practicality belongs strictly to Kenneth Hargrave.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sober refusal to treat winning a lawsuit as a free pass when twelve state schools just took the blow.",
                    "whole_life_pressure": "St. Mark's £90K survived, yet now South Bank has a brand-new £90K wound due Tuesday.",
                    "sensory_perceptions": {
                        "sight": "Harriet's Finance Chair vanishing swiftly behind brushed steel lift doors.",
                        "hearing": "Owen Pritchard's pen scratching briskly across spiral paper in the echoing marble hall.",
                        "touch_and_kinesthetics": "Cool marble pillar behind his shoulder.",
                        "smell": "Floor polish and autumn rain carried off Fetter Lane.",
                        "taste": "Dry corridor air.",
                    },
                    "triggered_memories": ["Beat 176's nineteen seventy-two educational matinee turning Finch's blockade into twenty-five postgraduate seats."],
                    "emotions": {"surface_emotion": "sober_unflinching_accountability", "hidden_underlying_emotion": "fierce_determination_not_to_leave_harriet_or_those_schools_bleeding"},
                    "needs": ["Assemble a concrete conflict-free £90K youth-fund structure before 4:00 PM Tuesday"],
                    "intentions": "Meet Tessa, Daniel, Imogen, Kenneth, and Harriet at 4:00 PM Tuesday in the River Boardroom.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Cold institutional shock watching her Finance Chair walk away wordlessly.",
                    "whole_life_pressure": "Emergency NT Finance Committee session set for 9:30 AM Tuesday.",
                    "sensory_perceptions": {
                        "sight": "Cream termination letter crisp between her trembling fingers.",
                        "hearing": "Cavendish's polite parting warning about appellate rights.",
                        "touch_and_kinesthetics": "Chilled knuckles holding the thick envelope tight.",
                        "smell": "Paper and damp wool coats.",
                        "taste": "Bitter dry mouth.",
                    },
                    "triggered_memories": ["Last night promising Julian she would refuse Thames Broadcast's bribe in daylight."],
                    "emotions": {"surface_emotion": "bruised_composed_steel", "hidden_underlying_emotion": "acute_fear_for_decembers_extension_and_twelve_schools"},
                    "needs": ["Bring her Finance Committee a real, auditable replacement path by Tuesday afternoon"],
                    "intentions": "Compile every pound of the £90,000 winter youth-workshop ledger tonight for Tuesday 4:00 PM.",
                    "internal_monologue": "Cavendish lost the injunction and still drew blood in thirty seconds. If Julian and Kenneth do not bring real arithmetic tomorrow, December is gone.",
                },
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Deep professional pride at TULRCA holding, tempered immediately by Cavendish's appellate warning.",
                    "whole_life_pressure": "Equity UK National Council demanding a full legal briefing by 6:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Justice Henderson's embossed Chancery order resting cleanly inside her dark folio.",
                        "hearing": "Clive's relieved voice relaying Copenhagen's immediate Ring-Fence approval.",
                        "touch_and_kinesthetics": "Warm leather folio braced cleanly against her ribs.",
                        "smell": "Old courtroom oak and rain.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": ["First reading Schedule Four's £1,500 buyout four weeks ago."],
                    "emotions": {"surface_emotion": "triumphant_watchful_clarity", "hidden_underlying_emotion": "sharp_awareness_cavendish_will_appeal_before_nov_11"},
                    "needs": ["Prepare Equity UK's appellate counter-brief immediately"],
                    "intentions": "Log the Chancery order with Gareth Price and brief Greg Okafor in New York.",
                    "internal_monologue": "TULRCA held in High Court ink, and Barclays' ninety thousand is safe. Now watch Cavendish's appellate docket closely.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_imogen",
                    "entity_type": "human",
                    "unconscious_effects": "Electric northern grit hearing Owen Pritchard's early digital headline about Chancery and the cancelled school grant.",
                    "whole_life_pressure": "Preparing for Monday evening's post-curtain talk while texting her mum in Manchester.",
                    "sensory_perceptions": {"sight": "Owen Pritchard's breaking Chancery alert glowing on her phone in Lyttelton's green room.", "hearing": "Callum swearing cheerfully over the union win then freezing at the school grant line.", "touch_and_kinesthetics": "Steel tea flask warm between her palms.", "smell": "Yorkshire tea and spruce.", "taste": "Strong dark tea."},
                    "triggered_memories": ["Growing up watching Manchester state-school drama budgets get cut first every winter."],
                    "emotions": {"surface_emotion": "incandescent_practical_fire", "hidden_underlying_emotion": "fierce_resolve_to_turn_regional_cinema_tickets_into_the_school_fund"},
                    "needs": ["Put a working-class revenue answer on Harriet's table Tuesday afternoon"],
                    "intentions": "Run regional cinema ticket math with Tessa Byrne tonight before Tuesday 4:00 PM.",
                    "internal_monologue": "Thames Broadcast thinks cancelling twelve schools' workshops breaks us? Put every producer pound from twelve-pound Manchester and Glasgow cinema seats straight back into those classrooms.",
                    "offscreen_activity": "Calls Tessa Byrne from Lyttelton's green room to calculate Co-Op producer receipts from UK regional Clean-Glass premieres ahead of Tuesday 4:00 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": script233},
        "player_handoff": {
            "active_dilemma": "Justice Henderson dismissed the antitrust freeze and saved Barclays' £90K under trg_chancery_ringfence_capture_audit, retiring the old 45-day dilemma, YET Thames Broadcast permanently cancelled £90,000 in NT youth-education grants right in front of Harriet's Finance Chair.",
            "prompt": "Convene the Tuesday 4:00 PM River Boardroom meeting with Harriet Benton, Tessa Byrne, Imogen Adeyemi, Daniel, Hannah Doyle, Kenneth Hargrave, and Gareth Price to answer NT Finance's November 15 ultimatum without billionaire bailouts or touching cast residuals.",
        },
    }

    # =========================================================================
    # BEAT 234: Tue Oct 19, 2027 - 15:00:00Z (+24h45m from Beat 233; 4:00 PM BST / 11:00 AM EDT)
    # National Theatre South Bank, River Boardroom.
    # FRICTION BEAT: Harriet brings NT Finance's 28-day ultimatum: replace Thames Broadcast's
    # £90,000 youth-education grant cleanly by November 15 OR NT cancels December's repertory
    # extension! Daniel snaps bitterly over twelve schools taking the Chancery hit; Hannah
    # bristles at Alistair sailing cleanly into Oct 28.
    # PLANTS NEW TRIGGER #2: trg_south_bank_youth_endowment_pledge!
    # Imogen Adeyemi + Kenneth Hargrave + Julian dedicate 100% of Co-Op producer-share
    # receipts from UK £12 regional cinema premieres (Oct 28 & Nov 11) + 4 open-ledger £15
    # South Bank matinee craft sessions before Nov 15 straight into NT's Youth Access Fund,
    # zero touched actor residuals, zero touched Broadway payroll!
    # =========================================================================
    p234 = (
        "Twenty-four hours and forty-five minutes later on Tuesday afternoon, October 19, at four o'clock inside National Theatre's River Boardroom, "
        "I sit beside Imogen Adeyemi, Daniel, Hannah Doyle, Tessa Byrne, Gareth Price, and Kenneth Hargrave as Harriet Benton sets her Finance Committee's "
        "stamped morning resolution flat across the oak: replace Thames Broadcast's permanently cancelled ninety thousand pounds in winter youth-education grants "
        "cleanly before five PM on November fifteenth, or South Bank terminates our December repertory extension automatically. "
        "When Daniel snaps bitterly across the table that winning in Chancery only shoved the bill onto twelve state schools and Hannah bristles sharply "
        "that Alistair Finch sails clean into October twenty-eighth European glamour while South Bank carries the bruise, Imogen Adeyemi cuts across both tempers "
        "spreading Tessa's regional cinema ticket projections beside Kenneth Hargrave's nineteen seventy-two educational matinee ledger. "
        "Locking our second Season Four Act Three covenant straight into Gareth's and Harriet's books without begging one billionaire sponsor, I put the exact clean math in daylight: "
        "\"Stop blaming Equity's victory for Thames Broadcast's revenge, Daniel, and read the real ledger Imogen and Tessa built. "
        "We touch zero perpetual actor residuals and zero Broadway payroll. "
        "Stamp our Youth-Education and Regional Access Endowment Compact right now, Harriet and Gareth: "
        "one hundred percent of Co-Op producer receipts from Nordic's twelve-pound UK regional cinemas on October twenty-eighth and November eleventh "
        "across Manchester, Leeds, Glasgow, Belfast, and London, PLUS four fifteen-pound South Bank craft matinees before November fifteenth, "
        "flow straight into a ring-fenced Youth Access Fund replacing Thames Broadcast's ninety thousand pound for pound. "
        "Zero billionaire cheques, Harriet: put regional cinema seats straight behind those twelve schools tonight.\""
    )

    script234 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - AFTERNOON",
        "",
        "4:00 PM BST / 11:00 AM EDT. Harriet sets a stamped NT Finance resolution flat before Julian, Imogen, Daniel, Hannah, Tessa, Gareth, and Kenneth.",
        "",
        "HARRIET",
        "Nine-thirty AM Finance verdict in black ink: South Bank honours October and November, yet unless we replace Thames Broadcast's cancelled ninety-thousand-pound youth grant conflict-free by five PM November fifteenth, Finance declines our December extension automatically. Same exact November fifteenth date on Martha's Broadway docket.",
        "",
        "Daniel shoves his yellow legal pad across the oak.",
        "",
        "DANIEL",
        "Brilliant! We beat a bully in High Court yesterday, and twelve state schools pay ninety thousand pounds for our integrity while Nordic's one hundred sixty thousand stays locked till November eleventh!",
        "",
        "HANNAH",
        "And Alistair Finch walked out of the Rolls Building without a scratch, sailing straight into four hundred European screens on October twenty-eighth while South Bank holds an empty school hat!",
        "",
        "Imogen slaps Tessa's printed UK regional cinema projections cleanly over Daniel's pad.",
        "",
        "IMOGEN",
        f"""Stop sulking over Alistair for thirty seconds and read the column Tessa and I ran at noon! Nordic's twelve-pound regional UK cinema seats across Manchester, Leeds, Glasgow, Belfast, and London launch October twenty-eighth and peak November eleventh! Even after paying every penny of Priya's perpetual actor residuals, our Co-Op producer share plus four fifteen-pound public craft matinees on Ewan's spruce clears ninety thousand cleanly before November fifteenth! {sc("M", "person_or_agent", "npc_imogen", 50, {"emotional": "grounded_peer_deputy_command -> incandescent_working_class_leadership"}, "Imogen Adeyemi spearheaded turning £12 regional cinema producer receipts and £15 public craft matinees into NT's £90K Youth Access Fund")}""",
        "",
        "KENNETH",
        "Under Martin Hargrave's nineteen seventy-two educational precedent, my estate covers hall fees on all four South Bank craft matinees so every fifteen-pound ticket goes straight to those twelve schools, Harriet.",
        "",
        "JULIAN",
        f"""Stop blaming Equity's victory for Thames Broadcast's revenge, Daniel, and read the real ledger Imogen and Tessa built. We touch zero perpetual actor residuals and zero Broadway payroll. Stamp our Youth-Education and Regional Access Endowment Compact right now, Harriet and Gareth: one hundred percent of Co-Op producer receipts from Nordic's twelve-pound UK regional cinemas on October twenty-eighth and November eleventh across Manchester, Leeds, Glasgow, Belfast, and London, PLUS four fifteen-pound South Bank craft matinees before November fifteenth, flow straight into a ring-fenced Youth Access Fund replacing Thames Broadcast's ninety thousand pound for pound. Zero billionaire cheques, Harriet: put regional cinema seats straight behind those twelve schools tonight. {sc("N", "rule_or_effect", "trg_south_bank_youth_endowment_pledge", 100, {"name": "The Open-Ledger Youth-Education & Regional Access Endowment Compact", "activation_status": "active", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "condition": "Replaces Thames Broadcast's permanently cancelled £90,000 National Theatre winter youth-education grant cleanly before 5:00 PM Nov 15 to lock South Bank's December repertory extension: earmarks 100% of Co-Op producer-share UK regional cinema receipts from Oct 28 and Nov 11 (£12 tickets across Manchester, Leeds, Glasgow, Belfast, and London) plus four open-ledger £15 South Bank public craft matinees with zero cuts to Equity perpetual residuals or St. Mark Broadway payroll.", "exceptions": ["Certified venue structural emergency", "Unanimous Co-Op and NT Finance Committee extension"], "hard_invariants": ["Forbids replacing Thames Broadcast's £90,000 youth grant with secret billionaire sponsorship, residual reductions, or Broadway payroll cuts"], "intensity_driver": "90k_youth_access_fund_clock_live_toward_nov_15_double_reckoning", "cooldown_or_timer_hours": 648.0}, "Julian, Imogen, Kenneth, Tessa, Gareth, and Harriet signed trg_south_bank_youth_endowment_pledge dedicating UK regional cinema producer shares and £15 public craft matinees to replace Thames Broadcast's £90K youth grant by Nov 15", trigger_id="trg_south_bank_youth_endowment_pledge", targets=["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"])}""",
        "",
        "HARRIET",
        f"""Auditable regional cinema producer receipts paired with four fifteen-pound public matinees, zero billionaire strings, and Kenneth waiving hall fees? My Finance Chair cannot reject clean arithmetic. Signed at four-twelve PM! {sc("M", "person_or_agent", "npc_harriet", 25, {"emotional": "bruised_composed_steel -> galvanized_pragmatic_resolve"}, "Harriet countersigned trg_south_bank_youth_endowment_pledge to defend NT's December extension by Nov 15")}""",
        "",
        "GARETH",
        "Logged in Equity UK open minutes: ninety thousand pounds due November fifteenth, zero actor residuals touched. Watch Sunday's Week Forty-Two Broadway close next.",
    ])

    beat234 = {
        "turn_metadata": {
            "beat_id": 234,
            "scene_title": "Ninety Thousand Missing From the Schools",
            "location_id": "loc_nt_river_room",
            "in_world_timestamp": "2027-10-19T15:00:00Z",
            "in_world_day_label": "Tuesday, Oct 19, 2027 - 04:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "24 hours 45 minutes",
            "calendar_check": "Advances monotonically +24h45m from Beat 233 (2027-10-18T14:15:00Z) to Tue Oct 19 15:00:00Z (4:00 PM BST); River Boardroom spatial continuity verified.",
            "why_cut_here": "Plays out Daniel and Hannah's real bitterness over NT's £90K school loss, hands Imogen Adeyemi a defining Season 4 Act III leadership turn, and plants trg_south_bank_youth_endowment_pledge locking both the £90K school fund and Martha's Broadway bridge onto the exact same November 15 cliff!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Harriet needs a real £90,000 replacement plan for NT Finance by Nov 15 or December's extension dies; Imogen and Julian convert £12 regional cinema receipts and £15 public craft matinees into a self-funded Youth Access Endowment",
                    "what_if_they_fail": "Twelve state schools lose winter drama workshops and South Bank cancels December's repertory extension",
                    "why_now": "NT Finance Committee just bolted a 28-day November 15 deadline matching Martha's Broadway closing docket",
                },
                "value_charge_flip": "youth_access_crisis: bleak_institutional_wound -> audacious_working_class_revenue_pledge",
                "active_opposition_and_clock": "NT Finance Committee's Nov 15 5:00 PM £90,000 cutoff colliding straight with St. Mark's Nov 15 closing docket",
                "someone_behaves_badly": "Daniel slams his yellow pad snapping bitterly over Chancery costing twelve state schools £90K while Hannah lashes out over Alistair escaping unscathed.",
            },
            "core_problem": "Thames Broadcast's permanent £90K youth-grant cancellation threatens both twelve state schools and South Bank's December extension unless replaced cleanly without billionaire bailouts or actor residual cuts.",
            "pressure_and_dilemma": "Stake December's extension on £12 regional cinema turnout on Oct 28 and Nov 11 plus four £15 craft matinees, tying the Co-Op's fate directly to working-class audiences across Britain!",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Daytime boardroom session; Simone prepares downstairs for evening show."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Zero billionaire buyouts and zero Broadway payroll cuts preserved strictly."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "December South Bank extension now formally gated on replacing £90,000 by Nov 15."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Imogen Adeyemi leads the £12 regional cinema + £15 public craft matinee blueprint as full equal fifth peer."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "active_latent", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Perpetual Equity residuals remain 100% untouched by the Youth Access pledge."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Nov 15 now becomes a dual-continent double reckoning for both St. Mark and South Bank."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "firing", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Oct 28 and Nov 11 UK regional cinema premieres now drive the £90K youth endowment while remaining legally ring-fenced."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "Planted live: £90,000 target due Nov 15 via £12 regional cinema producer shares + four £15 public craft matinees."},
            ],
            "who_knows_what": {
                "npc_imogen": {
                    "knows": ["NT Finance set a Nov 15 £90K replacement deadline for December's extension", "Her £12 regional cinema + £15 craft matinee proposal is now binding South Bank and Equity UK ink"],
                    "falsely_believes": ["Duke of York's Oct 28 capture will roll smoothly into 400 cinemas with zero hardware friction"],
                    "hides": ["Fierce northern joy seeing working-class Manchester and Leeds tickets step directly into a corporate broadcaster's shoes"],
                    "must_not_know": ["That Alistair Finch's contractor is about to sneak a motorized pan-head beneath Duke of York's baffle before Oct 28"],
                    "nested_tom": ["Imogen believes Daniel is starting to soften toward wide brass-pinned cinema now that twelve schools depend on it"],
                },
                "npc_daniel": {
                    "knows": ["Twelve state schools AND St. Mark's Nov 15 closing notice both now lean heavily on Nov 11's Clean-Glass cinema receipts"],
                    "falsely_believes": ["He still has plenty of emotional distance left before Nov 11 arrives"],
                    "hides": ["A quiet, heavy ache realizing that pulling his single veto on Nov 11 now wounds not just Martha's crew, but twelve state schools too"],
                    "must_not_know": ["That Thames Broadcast will schedule a Court of Appeal hearing for Nov 12, twenty-four hours after Lyttelton films"],
                    "nested_tom": ["Daniel believes Julian never once tried to guilt him about his veto even while the stakes doubled"],
                },
            },
            "cause_and_effect": "Beat 233 saw Thames Broadcast permanently cancel NT's £90K youth grant -> Because of that, NT Finance bolted a Nov 15 deadline onto December's extension, prompting Imogen, Kenneth, and Julian to plant trg_south_bank_youth_endowment_pledge -> Irreversible consequence: November 15 becomes a dual-continent reckoning tying both South Bank's youth fund and Broadway's survival to Oct 28 and Nov 11 regional cinema turnout.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_imogen",
                    "obvious_cliche_reaction": "Offers a vague inspiring speech about children needing theatre.",
                    "original_chosen_reaction": "Slaps Tessa's printed UK regional cinema spreadsheets onto Daniel's legal pad with exact £12 ticket and £15 matinee math.",
                    "new_light_reframe": "Proves working-class access is real economic power, not sentimental charity.",
                    "voice_fingerprint_check": "Blunt Manchester arithmetic and impatience with self-pity belong uniquely to Imogen.",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Immediately announces he loves cameras now.",
                    "original_chosen_reaction": "Explodes bitterly at the unfairness of twelve schools paying for Chancery before sitting in heavy silence as the math lands.",
                    "new_light_reframe": "Preserves Daniel's authentic playwright conflict right up to the Season 4 Finale.",
                    "voice_fingerprint_check": "Sharp moral exasperation paired with quiet integrity belongs solely to Daniel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep alignment watching Imogen Adeyemi step naturally into Co-Op fiscal leadership without him steering her.",
                    "whole_life_pressure": "Five days until Sunday Week 42 Broadway close determines whether Clause Four thaws.",
                    "sensory_perceptions": {
                        "sight": "Tessa's regional cinema projections laid cleanly atop Harriet's stamped Finance resolution.",
                        "hearing": "Imogen's crisp Manchester cadence slicing right through boardroom gloom.",
                        "touch_and_kinesthetics": "Warm pen steady as he countersigns beside Harriet and Kenneth.",
                        "smell": "River damp and freshly brewed boardroom tea.",
                        "taste": "Plain hot tea.",
                    },
                    "triggered_memories": ["Beat 196 when Imogen first named her mother cleaning Manchester hospital floors for forty years."],
                    "emotions": {"surface_emotion": "razor_purposeful_clarity", "hidden_underlying_emotion": "quiet_pride_watching_the_fifth_lead_carry_the_table"},
                    "needs": ["Keep St. Mark steady through Sunday's Week 42 tally and respect the Chancery Ring-Fence ahead of Oct 28"],
                    "intentions": "Send the signed Youth Endowment Compact to Martha and Greg in New York tonight.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_imogen",
                    "entity_type": "human",
                    "unconscious_effects": "Personal fire from growing up in Manchester fueling every decimal she puts on oak.",
                    "whole_life_pressure": "Her mum already booked three £12 seats at Manchester HOME for October 28 and November 11.",
                    "sensory_perceptions": {
                        "sight": "Daniel's angry flush cooling into stunned respect over her column totals.",
                        "hearing": "Kenneth Hargrave offering to waive venue fees on all four craft matinees.",
                        "touch_and_kinesthetics": "Fingertips pressed squarely onto the Manchester and Leeds cinema lines.",
                        "smell": "Fresh photocopier ink and river air.",
                        "taste": "Yorkshire tea from her steel flask.",
                    },
                    "triggered_memories": ["Watching school arts clubs close in Salford when corporate grants vanished."],
                    "emotions": {"surface_emotion": "fierce_practical_command", "hidden_underlying_emotion": "deep_satisfaction_turning_regional_audiences_into_a_shield"},
                    "needs": ["Fill every single regional cinema seat on Oct 28 and Nov 11"],
                    "intentions": "Coordinate all five leads' craft matinee dates with Claire tomorrow morning.",
                    "internal_monologue": "Let Thames Broadcast keep their strings. Twelve-pound seats in Manchester and Glasgow are going to fund every single one of those classrooms.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ewan",
                    "entity_type": "human",
                    "unconscious_effects": "Restless craftsman's perfectionism itching to inspect Duke of York's rear dress-circle rig before Oct 28.",
                    "whole_life_pressure": "Coordinating his six Scottish BECTU crew shifts between South Bank maintenance and Covent Garden inspection.",
                    "sensory_perceptions": {"sight": "Two gleaming brass focus-lock pins and extra turned brass dowels in his tool roll.", "hearing": "Distant London bus rumble outside Lyttelton's dock.", "touch_and_kinesthetics": "Cool machined brass weighty inside his flannel pocket.", "smell": "Machine oil and Sitka spruce.", "taste": "Strong black tea."},
                    "triggered_memories": ["Beat 205 holding up his first two brass pins to keep Clive's lens honest."],
                    "emotions": {"surface_emotion": "steady_clydeside_vigilance", "hidden_underlying_emotion": "healthy_suspicion_of_mayfair_contractors_ahead_of_oct_28"},
                    "needs": ["Inspect Covent Garden's camera baffle personally Sunday night"],
                    "intentions": "Bring calipers and extra brass dowels across Waterloo Bridge Sunday after bows.",
                    "internal_monologue": "Alistair Finch signed clean in High Court, sure, yet I still inspect every bolt a Mayfair lighting firm touches before Thursday.",
                    "offscreen_activity": "Packs machined brass spare dowels and calipers in Lyttelton's loading dock for his Sunday night Covent Garden camera-baffle inspection.",
                },
            ],
        },
        "screenplay_beat": {"script": script234},
        "player_handoff": {
            "active_dilemma": "trg_south_bank_youth_endowment_pledge locks NT's £90K youth-grant replacement directly onto Oct 28 & Nov 11 UK regional cinema seats and four £15 craft matinees by Nov 15, while Sunday's Week 42 Broadway close decides whether Clause Four finally thaws.",
            "prompt": "Step into Sunday night's October 24 transatlantic audit link in Lyttelton's green room as Greg Okafor stamps St. Mark's Week 42 close and Ewan MacAllister calls urgent from Duke of York's dress circle four days before Oct 28.",
        },
    }

    # =========================================================================
    # BEAT 235: Sun Oct 24, 2027 - 21:30:00Z (+5d 6h30m from Beat 234; 10:30 PM BST / 5:30 PM EDT)
    # National Theatre South Bank, Lyttelton Green Room (Transatlantic Link).
    # REAL PAYOFF: St. Mark Broadway closes Week 42 at 91.6% (following Week 41's 91.2%) ->
    # CLAUSE FOUR AUTOMATIC FEE FREEZE OFFICIALLY THAWS MONDAY MORNING OCT 25!
    # YET NO CHEAP VICTORY: Martha warns Nov 15 closing docket STILL stays alive until
    # Lyttelton's Nov 11 £160K balance clears!
    # AND COVENT GARDEN FLASHPOINT: Ewan MacAllister, Halvorsen, and Nadia Patel break in
    # on speaker from Duke of York's rear circle: Finch's lighting contractor mounted a
    # silent motorized horizontal pan-head under Clive's camera mount!
    # =========================================================================
    p235 = (
        "Five days and six and a half hours later on Sunday night, October 24, at ten-thirty PM inside Lyttelton's green room "
        "four days before Duke of York's October twenty-eighth Clean-Glass broadcast, I sit beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, "
        "Daniel, Tessa Byrne, Harriet Benton, and Gareth Price facing Martha Rosen and Greg Okafor live from Manhattan. "
        "Watching Greg stamp St. Mark Week Forty-Two cleanly at ninety-one-point-six percent following Week Forty-One's ninety-one-point-two, "
        "officially thawing Clause Four's automatic fee freeze Monday morning so Martha's and my Broadway fees resume honestly while Lyttelton holds ninety-five-point-four percent across Week Two, "
        "Martha cuts straight through applause reminding everyone St. Mark's November fifteenth closing notice STILL stays legally on the docket until Lyttelton's November eleventh one-hundred-sixty-thousand wire clears. "
        "Seconds later Ewan MacAllister, Peter Halvorsen, and Nadia Patel crackle urgent on Claire's Covent Garden speaker from Duke of York's rear dress circle: "
        "Ewan's Sunday rig inspection just uncovered a silent motorized horizontal pan-head bolted beneath Clive's camera mount by Alistair Finch's commercial lighting contractor, "
        "leaving Ewan's brass focus pin untouched while sneaking remote camera movement past the letter of the spec. "
        "Catching Daniel's instant flare and remembering Mr. Justice Henderson's Chancery Ring-Fence barring South Bank from dictating Covent Garden's commercial choices, I hold the room razor-disciplined: "
        "\"Ninety-one-point-two last Sunday, ninety-one-point-six tonight with zero flash codes: stamp Clause Four thawed cleanly for nine AM tomorrow, Greg, "
        "and thank every resident artist on Forty-Fourth Street for dragging St. Mark back into daylight. Martha is dead right not to pop corks yet: November fifteenth still stands until November eleventh clears one hundred sixty thousand AND we close ninety thousand for South Bank's schools. "
        "Now hear me dead clear on Covent Garden's pan-head before anyone crosses Waterloo Bridge swinging punches: under Justice Henderson's Chancery Ring-Fence, South Bank producers CANNOT dictate Alistair Finch's commercial rig or Cavendish gets his antitrust appeal handed to him on a platter. "
        "Tomorrow at three PM I will stand strictly silent as a witness behind Covent Garden's glass rail while Ewan, Clive Henshaw, Priya Subramanian, Peter Halvorsen, and Nadia Patel enforce Equity UK's fixed-glass hardware spec on their own authority.\""
    )

    script235 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON GREEN ROOM - NIGHT",
        "",
        "10:30 PM BST / 5:30 PM EDT. Four days to Duke of York's Oct 28 broadcast. On Manhattan video, Greg Okafor stamps St. Mark's Week 42 sheet beside Martha Rosen while Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Tessa, Harriet, and Gareth watch from South Bank.",
        "",
        "GREG (ON SCREEN)",
        f"""Audited Week Forty-Two close at St. Mark, New York: ninety-one-point-six percent paid capacity with zero discount codes! Following Week Forty-One's ninety-one-point-two, two consecutive qualifying weeks above ninety-point-zero are verified at five-thirty-one PM! Clause Four's automatic fee suspension officially thaws at nine AM Monday! {sc("N", "rule_or_effect", "trg_transatlantic_coop_guild_charter", 75, {"activation_status": "firing", "intensity_level": "week_42_91_6pct_clause_four_fee_freeze_officially_thawed_mon_oct_25"}, "St. Mark closed Week 42 at 91.6% (after 91.2%), officially thawing Clause Four's zero-fee freeze effective Monday morning", trigger_id="trg_transatlantic_coop_guild_charter")}""",
        "",
        "MARTHA (ON SCREEN)",
        f"""Thank God for our resident cast: Julian's and my fees resume tomorrow morning, and Lyttelton held ninety-five-point-four percent across Week Two! Still, keep your champagne corked: St. Mark's November fifteenth winter closing notice stays legally on our Co-Op docket until Lyttelton's November eleventh one-hundred-sixty-thousand Nordic wire clears Barclays! {sc("M", "person_or_agent", "pc_julian", 50, {"financial_state": "35k_savings_returned_and_broadway_director_fees_thawed_clean_week_42_91_6pct"}, "Julian's Broadway director fees resumed cleanly after St. Mark cleared 91.2% and 91.6% across Weeks 41-42")}""",
        "",
        "Claire's second speaker snaps sharp from across Waterloo Bridge. Ewan MacAllister's furious Glasgow brogue fills the green room beside Peter Halvorsen and Nadia Patel.",
        "",
        "EWAN (V.O.)",
        "Stop your Sunday supper, everybody! Just took my calipers up to Duke of York's rear dress-circle rail ahead of Thursday's broadcast! Alistair Finch's West End lighting contractor bolted a whisper-quiet motorized horizontal pan-head straight under Clive's tripod base! Sixteen-point-two decibels, leaving my brass focus pin untouched inside the barrel while sneaking remote panning movement straight past the letter of the spec!",
        "",
        "DANIEL",
        "Remote motorized panning?! Three days before four hundred cinemas?! That slick Mayfair bastard tried to smuggle a moving camera under Ewan's brass pin! Walk across that bridge tomorrow and tear the rig out!",
        "",
        "NADIA PATEL (V.O.)",
        "Wait, Daniel: Alistair is already claiming his Oct 11 paper only locked optical focus, not tripod pan! Priya and Clive are meeting us in the dress circle tomorrow at three PM!",
        "",
        "JULIAN",
        f"""Ninety-one-point-two last Sunday, ninety-one-point-six tonight with zero flash codes: stamp Clause Four thawed cleanly for nine AM tomorrow, Greg, and thank every resident artist on Forty-Fourth Street for dragging St. Mark back into daylight. Martha is dead right not to pop corks yet: November fifteenth still stands until November eleventh clears one hundred sixty thousand AND we close ninety thousand for South Bank's schools. Now hear me dead clear on Covent Garden's pan-head before anyone crosses Waterloo Bridge swinging punches: under Justice Henderson's Chancery Ring-Fence, South Bank producers CANNOT dictate Alistair Finch's commercial rig or Cavendish gets his antitrust appeal handed to him on a platter. Tomorrow at three PM I will stand strictly silent as a witness behind Covent Garden's glass rail while Ewan, Clive Henshaw, Priya Subramanian, Peter Halvorsen, and Nadia Patel enforce Equity UK's fixed-glass hardware spec on their own authority. {sc("N", "rule_or_effect", "trg_chancery_ringfence_capture_audit", 50, {"activation_status": "firing", "intensity_level": "finch_motorized_panhead_caught_by_ewan_julian_honoring_ringfence_hands_off"}, "Ewan discovered Finch's motorized pan-head at Duke of York's while Julian enforced strict Chancery Ring-Fence hands-off discipline", trigger_id="trg_chancery_ringfence_capture_audit")}""",
        "",
        "EWAN (V.O.)",
        "Stand silent all you like, Julian! I am already machining a solid brass base-lock dowel at dawn. See you at three in Covent Garden!",
    ])

    beat235 = {
        "turn_metadata": {
            "beat_id": 235,
            "scene_title": "Week Forty-Two: Clause Four Thaws",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-10-24T21:30:00Z",
            "in_world_day_label": "Sunday, Oct 24, 2027 - 10:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "5 days 6 hours 30 minutes",
            "calendar_check": "Advances monotonically +5d 6h30m from Beat 234 (2027-10-19T15:00:00Z) to Sun Oct 24 21:30:00Z (10:30 PM BST / 5:30 PM EDT); Sunday Broadway Week 42 close verified.",
            "why_cut_here": "Pays off Broadway's two-week Clause Four thaw (91.2% + 91.6%) honestly while keeping Martha's Nov 15 closing docket tethered to Nov 11's £160K wire, then ignites Alistair Finch's motorized pan-head technical literalism at Duke of York's colliding head-on with Justice Henderson's Chancery Ring-Fence!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ewan, Nadia, and Daniel want Finch's motorized pan-head killed before Oct 28; Julian must honor Justice Henderson's Chancery Ring-Fence without dictating Covent Garden's commercial choices",
                    "what_if_they_fail": "Either Finch sneaks moving camera panning into Clean-Glass cinema OR Julian violates the Chancery Ring-Fence handing Cavendish an appellate weapon",
                    "why_now": "4 days remain before Oct 28's 412-cinema broadcast and tomorrow 3:00 PM is Duke of York's final hardware lock",
                },
                "value_charge_flip": "broadway_and_hardware_stability: buoyed_by_clause_four_thaw -> ambushed_by_covent_garden_panhead_loophole",
                "active_opposition_and_clock": "Alistair Finch's literalist motorized pan-head loophole + Justice Henderson's Ring-Fence bar + 96 hours to Oct 28 capture",
                "someone_behaves_badly": "Alistair Finch's contractor quietly bolted a motorized horizontal pan-head under Clive's tripod mount exploiting a narrow reading of focus-lock language.",
            },
            "core_problem": "Clause Four finally thaws at 91.6%, yet Alistair Finch is exploiting a technical loophole (pan vs. focus) right inside the Chancery Ring-Fence where Julian cannot legally intervene.",
            "pressure_and_dilemma": "Trust Ewan MacAllister, Clive Henshaw, Priya Subramanian, Peter Halvorsen, and Nadia Patel to defeat Finch's pan-head completely without South Bank crossing the Ring-Fence.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Green room transatlantic audit; Simone sits steady beside Julian."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Week 42 closes at 91.6% (after 91.2%), officially thawing Clause Four's automatic zero-fee freeze effective Mon Oct 25 9:00 AM."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Lyttelton holds strong at 95.4% across Week Two."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads thriving seamlessly across Week Two on Ewan's flush 86-second spruce ramp."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Finch's motorized pan-head directly tests Equity UK's single fixed-perspective Clean-Glass hardware standard."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Clause Four thaws cleanly, yet Martha warns Nov 15 closing notice stays live until Nov 11's £160K wire clears."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "firing", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Directly constrains Julian: South Bank cannot dictate Covent Garden's commercial rig without handing Cavendish an appellate weapon."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "Depends heavily on Oct 28 regional UK cinema turnout running clean without union cancellation."},
            ],
            "who_knows_what": {
                "npc_ewan": {
                    "knows": ["Finch's contractor bolted a 16.2 dB motorized horizontal pan-head under Clive's tripod mount", "Julian must stay silent behind the glass rail tomorrow under Justice Henderson's Ring-Fence"],
                    "falsely_believes": ["Finch will back down immediately the second he sees a machined brass base-lock dowel"],
                    "hides": ["Fierce Clydeside indignation at a West End lighting firm trying to outsmart Scottish brass"],
                    "must_not_know": ["That Finch is prepared to argue literal contract wording hard until Clive and Nadia both threaten to pull the plug"],
                    "nested_tom": ["Ewan believes Clive Henshaw will stand rock-solid beside his brass dowel tomorrow afternoon"],
                },
                "npc_martha": {
                    "knows": ["St. Mark closed Week 42 at 91.6%, officially thawing Clause Four Monday morning", "Nov 15 closing notice remains tethered to Lyttelton's Nov 11 £160K balance"],
                    "falsely_believes": ["Winning Chancery ended Thames Broadcast's legal attacks on Nov 11"],
                    "hides": ["Deep, unsentimental relief finally seeing her own producer paycheque thaw after two grueling zero-fee weeks"],
                    "must_not_know": ["That Thames Broadcast is preparing a formal Court of Appeal notice targeting Nov 12"],
                    "nested_tom": ["Martha believes Julian staying hands-off inside Covent Garden tomorrow shows how much sharper his legal discipline has grown"],
                },
            },
            "cause_and_effect": "Beat 234 tied NT's £90K youth fund to Oct 28 & Nov 11 regional cinema -> Because of that, Broadway's Week 42 91.6% thaw arrives right as Ewan catches Finch's motorized pan-head loophole inside Duke of York's -> Irreversible consequence: Julian locks strict Ring-Fence hands-off discipline for Monday 3:00 PM in Covent Garden, leaving Ewan, Clive, Priya, Halvorsen, and Nadia to confront Finch on their own spine.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Breaks out champagne declaring Broadway saved forever.",
                    "original_chosen_reaction": "Notes her fees resume Monday yet immediately clamps down warning Nov 15 still stays on the docket until Nov 11's £160K clears.",
                    "new_light_reframe": "Maintains relentless institutional arithmetic through the thaw.",
                    "voice_fingerprint_check": "Unsentimental Broadway ledger realism belongs strictly to Martha Rosen.",
                },
                {
                    "character_id": "npc_ewan",
                    "obvious_cliche_reaction": "Waits passively for lawyers to write letters.",
                    "original_chosen_reaction": "Announces he is machining a solid brass base-lock dowel at dawn to bolt pan AND focus shut physically.",
                    "new_light_reframe": "Turns craftsmanship itself into a direct physical check against corporate loopholes.",
                    "voice_fingerprint_check": "Calipers, machined brass, and blunt Glasgow grit belong uniquely to Ewan.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet exhale at Clause Four thawing cleanly, instantly balanced by sharp legal restraint over Justice Henderson's Ring-Fence.",
                    "whole_life_pressure": "Three days to Oct 28 and eighteen days to Nov 11; zero room for Ring-Fence mistakes.",
                    "sensory_perceptions": {
                        "sight": "Greg's 91.6% stamp on the Manhattan screen beside Simone's steady smile.",
                        "hearing": "Ewan's indignant Glasgow brogue booming through Claire's second speaker.",
                        "touch_and_kinesthetics": "Hands resting relaxed and quiet on the green-room oak.",
                        "smell": "Warm spruce dust and evening tea.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 214 refusing to lecture Nadia Patel across the river and watching her win 13 to 1 on her own spine."],
                    "emotions": {"surface_emotion": "disciplined_ringfence_restraint", "hidden_underlying_emotion": "fierce_trust_in_clive_ewan_and_nadia"},
                    "needs": ["Witness Monday 3:00 PM silently without crossing a single Ring-Fence line"],
                    "intentions": "Walk across Waterloo Bridge Monday at 2:45 PM with hands in pockets behind the rear glass rail.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Old anti-camera distrust flaring red-hot at the phrase 'motorized horizontal pan-head.'",
                    "whole_life_pressure": "Two weeks left before his three-week unrecorded sanctuary expires Nov 4.",
                    "sensory_perceptions": {
                        "sight": "Julian raising one calm palm to stop him from storming Waterloo Bridge.",
                        "hearing": "Nadia Patel reporting Alistair's literalist focus-vs-pan loophole.",
                        "touch_and_kinesthetics": "Red pen gripped tight between thumb and forefinger.",
                        "smell": "Green-room tea and damp coats.",
                        "taste": "Bitter cold tea.",
                    },
                    "triggered_memories": ["Beat 202 catching Clive's 2mm focus-ring pull on Lens Two."],
                    "emotions": {"surface_emotion": "blazing_suspicion", "hidden_underlying_emotion": "dread_that_clive_might_waver_under_finchs_persuasion"},
                    "needs": ["See whether Clive Henshaw genuinely kills the motorized pan-head himself tomorrow"],
                    "intentions": "Wait for Ewan and Clive's 3:30 PM verdict before trusting a single bolt on Nov 11.",
                    "internal_monologue": "If Clive Henshaw lets Finch keep a moving tripod head in Covent Garden tomorrow, my single-veto pen stays dead locked for November eleventh.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_clive",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, cold fury realizing Alistair's lighting contractor bolted a pan-head under his tripod without consulting him.",
                    "whole_life_pressure": "412 European cinemas already testing satellite downlinks for Thursday night.",
                    "sensory_perceptions": {"sight": "Ewan's text photo of the black motorized pan-head glowing on his phone.", "hearing": "Rain tapping his Soho studio glass.", "touch_and_kinesthetics": "Hands tucked tight in his cardigan pockets.", "smell": "Wet pavement and tea.", "taste": "Dry ginger tea."},
                    "triggered_memories": ["Beat 203 swearing in front of Daniel and Simone never to steal an actor's breath with a moving frame again."],
                    "emotions": {"surface_emotion": "quiet_offended_craft_resolve", "hidden_underlying_emotion": "determination_to_prove_to_daniel_he_meant_every_word"},
                    "needs": ["Remove that motorized pan-head personally in front of Alistair Finch at 3:00 PM tomorrow"],
                    "intentions": "Meet Ewan, Priya, and Nadia at Duke of York's at 2:45 PM with wrenches in hand.",
                    "internal_monologue": "Alistair thought a television director secretly misses moving cameras. Tomorrow at three he finds out I meant what I said on September twenty-eighth.",
                    "offscreen_activity": "Packs his own tripod hex keys and emails Copenhagen's technical lead confirming zero motorized mounts will touch Thursday's Clean-Glass feed.",
                },
            ],
        },
        "screenplay_beat": {"script": script235},
        "player_handoff": {
            "active_dilemma": "St. Mark thawed Clause Four cleanly at 91.6%, yet Alistair Finch bolted a silent motorized horizontal pan-head under Duke of York's camera mount three days before Oct 28 while Justice Henderson's Ring-Fence bars Julian from intervening.",
            "prompt": "Stand silent behind Duke of York's rear dress-circle rail Monday at 3:00 PM honoring the Chancery Ring-Fence as Alistair Finch argues literal focus-pin wording straight against Clive Henshaw, Ewan MacAllister, Priya Subramanian, Peter Halvorsen, and Nadia Patel.",
        },
    }

    # =========================================================================
    # BEAT 236: Mon Oct 25, 2027 - 14:00:00Z (+16h30m from Beat 235; 3:00 PM BST / 10:00 AM EDT)
    # Duke of York's Theatre, Covent Garden - Rear Dress Circle Rail.
    # FRICTION BEAT: Alistair Finch defends the 16.2 dB motorized pan-head with razor
    # Mayfair literalism. Julian honors Justice Henderson's Chancery Ring-Fence completely
    # hands-off, refusing to order Covent Garden across the river!
    # EARNED ALLY AGENCY: Clive Henshaw refuses outright to operate a moving mount,
    # Ewan MacAllister drops his machined brass base-lock dowel locking pan AND focus dead
    # solid, and Nadia Patel invokes Covent Garden's 13-to-1 Equity ballot on fixed-glass
    # cinema. Finch yields with cold precision, locking Oct 28 to 100% pure unmoving wide glass!
    # =========================================================================
    p236 = (
        "Sixteen and a half hours later on Monday afternoon, October 25, at three o'clock inside the sunlit rear dress circle "
        "of Duke of York's Theatre three days before Covent Garden's October twenty-eighth broadcast, I stand two full paces behind the brass glass rail "
        "with both hands tucked quietly inside my wool coat pockets so not a single syllable crosses Justice Henderson's Chancery Ring-Fence. "
        "Below bright house work-lights, Alistair Finch stands immaculate beside Ewan MacAllister's wool-lined acoustic baffle, arguing with crisp Mayfair literalism "
        "that sixteen-point-two decibels clears eighteen decibels and Ewan's brass pin locks only optical focus, leaving a silent horizontal pan-head wholly legal. "
        "Watching Clive Henshaw refuse outright to touch a motorized head, Ewan drop a freshly turned brass base-lock dowel onto the velvet rail beside Priya Subramanian, "
        "and Nadia Patel remind Finch evenly beside Peter Halvorsen that Covent Garden's thirteen-to-one ballot covers fixed single-perspective glass, "
        "I speak only when Alistair glances sharply back across the rail inviting me to overstep Justice Henderson's order: "
        "\"Nice try baiting a South Bank producer into giving Covent Garden orders, Alistair; Martin Cavendish would love claiming I breached Justice Henderson's Ring-Fence. "
        "My hands stay inside my wool coat and off your contract. "
        "Look at the four people beside your tripod: Peter Halvorsen, Nadia Patel holding thirteen Equity ballots, Clive Henshaw refusing a moving mount, "
        "and a Clydeside carpenter holding a brass base-lock dowel. Settle your hardware with your own house; South Bank watches Thursday strictly across the river.\""
    )

    script236 = "\n".join([
        "INT. DUKE OF YORK'S THEATRE, COVENT GARDEN - REAR DRESS CIRCLE - AFTERNOON",
        "",
        "3:00 PM BST / 10:00 AM EDT. House lamps hit Clive's wool-baffled 35mm camera atop a motorized pan-head. Julian stands behind the glass rail, hands pocketed, facing Alistair, Clive, Ewan, Priya, Halvorsen, and Nadia.",
        "",
        "ALISTAIR",
        "Read Clause Four line by line, Miss Subramanian: brass focus-lock pin inside the barrel, noise under eighteen decibels. Our meter reads sixteen-point-two, and Mr. MacAllister's focus pin has not budged. Tracking gently across a wider Victorian proscenium breaches zero written words of Clean-Glass!",
        "",
        "Clive steps forward with a silver hex wrench and unplugs the motorized head's power lead cleanly.",
        "",
        "CLIVE",
        f"""Put your literalist contract away, Alistair. I threw Lens Two in the Thames on September twenty-eighth because my thumb stole an actor's breath, and Copenhagen signed MY name onto fixed wide thirty-five-millimeter glass. I will NOT run a motorized pan-head Thursday, period. {sc("M", "person_or_agent", "npc_clive", 50, {"emotional": "chastened_steady_accountability -> unshakeable_craft_sovereignty"}, "Clive personally disconnected Finch's motorized pan-head refusing to compromise fixed wide Clean-Glass")}""",
        "",
        "Ewan clanks a gleaming machined brass base-lock dowel onto the velvet rail.",
        "",
        "EWAN",
        "Sixteen-point-two decibels or not, Mr. Finch, your lighting firm tried slipping a mechanical collar under Clydeside brass! Drop this base-lock dowel through the tripod plate beside my focus pin, and neither barrel nor mount moves a hair!",
        "",
        "NADIA PATEL",
        f"""And read our certified October eighth Equity ballot, Mr. Finch: thirteen of fourteen actors authorized fixed single-perspective Clean-Glass ONLY. Leave a motorized head bolted here and Priya files equipment refusal at four PM, killing Thursday's four hundred screens and your one hundred ten thousand stone dead. {sc("M", "person_or_agent", "npc_nadia_patel", 25, {"emotional": "fierce_unshakeable_ensemble_authority -> effortless_west_end_command"}, "Nadia Patel enforced Covent Garden's 13-to-1 Equity ballot blocking Finch's motorized pan-head loophole")}""",
        "",
        "Alistair glances sharply back across the rail at Julian.",
        "",
        "ALISTAIR",
        "Remarkably silent behind glass today, Julian. Not lecturing Mayfair on theatrical purity?",
        "",
        "JULIAN",
        f"""Nice try baiting a South Bank producer into giving Covent Garden orders, Alistair; Martin Cavendish would love claiming I breached Justice Henderson's Ring-Fence. My hands stay inside my wool coat and off your contract. Look at the four people beside your tripod: Peter Halvorsen, Nadia Patel holding thirteen Equity ballots, Clive Henshaw refusing a moving mount, and a Clydeside carpenter holding a brass base-lock dowel. Settle your hardware with your own house; South Bank watches Thursday strictly across the river. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_duke_of_yorks_stalls", "emotional": "disciplined_ringfence_restraint -> serene_hands_off_trust"}, "Julian refused Finch's Ring-Fence bait and let Clive, Ewan, Priya, and Nadia enforce Clean-Glass independently")}""",
        "",
        "Alistair eyes Clive's unplugged lead and Ewan's brass dowel, then exhales dryly.",
        "",
        "ALISTAIR",
        f"""Remove the motorized head, bolt Mr. MacAllister's brass base dowel through the plate, and log sixteen-point-one decibels, Miss Subramanian. Well guarded. Thursday at seven-thirty, Peter; let Europe see unmoving glass. {sc("N", "rule_or_effect", "trg_chancery_ringfence_capture_audit", 50, {"activation_status": "firing", "intensity_level": "duke_of_yorks_panhead_removed_brass_base_dowel_locked_at_16_1db_for_oct_28"}, "Alistair removed the motorized pan-head and accepted Ewan's machined brass base-lock dowel at 16.1 dB ahead of Oct 28", trigger_id="trg_chancery_ringfence_capture_audit")}""",
        "",
        "HALVORSEN",
        "Pure wide frame, zero ghost hands on the mount. See you after bows Thursday, Julian.",
    ])

    beat236 = {
        "turn_metadata": {
            "beat_id": 236,
            "scene_title": "The Pan-Head Under Velvet",
            "location_id": "loc_duke_of_yorks_stalls",
            "in_world_timestamp": "2027-10-25T14:00:00Z",
            "in_world_day_label": "Monday, Oct 25, 2027 - 03:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "16 hours 30 minutes",
            "calendar_check": "Advances monotonically +16h30m from Beat 235 (2027-10-24T21:30:00Z) to Mon Oct 25 14:00:00Z (3:00 PM BST); Duke of York's rear dress circle verified.",
            "why_cut_here": "Delivers a crisp, non-preachy technical and legal duel: Finch argues literal contract wording and baits Julian to breach Justice Henderson's Ring-Fence; Julian stays completely hands-off while Clive, Ewan, and Nadia win cleanly on their own spine, locking Oct 28 at 16.1 dB with both brass focus pin AND base-lock dowel!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alistair Finch wants to keep a silent motorized pan-head on literal wording (and baits Julian to breach the Ring-Fence); Clive, Ewan, and Nadia insist on locking pan AND focus dead immobile",
                    "what_if_they_fail": "Clean-Glass degrades into covert moving-camera capture OR Covent Garden loses £110K and Oct 28 regional cinema youth receipts",
                    "why_now": "72 hours remain before Thursday Oct 28's 412-cinema broadcast",
                },
                "value_charge_flip": "clean_glass_hardware_integrity: threatened_by_loophole -> double_locked_in_brass_without_julian_intervening",
                "active_opposition_and_clock": "Alistair Finch's literalist loophole + Ring-Fence trap + 72 hours to Oct 28 broadcast",
                "someone_behaves_badly": "Alistair Finch deliberately defends a covert motorized pan-head on pure textual literalism and tries baiting Julian into violating Justice Henderson's Chancery Ring-Fence.",
            },
            "core_problem": "A clever commercial producer will always test every millimeter of unwritten technical space unless the artists and crew holding the room own the standard themselves.",
            "pressure_and_dilemma": "Hold strict hands-off restraint behind the glass rail even when provoked face-to-face, trusting Clive Henshaw, Ewan MacAllister, and Nadia Patel to defend Clean-Glass on their own authority.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Daytime Covent Garden inspection; sets up Wednesday night's Southwark parity reflection."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Clause Four thawed cleanly at 9:00 AM this morning; Broadway fees resumed."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "South Bank stays cleanly on its own side of Waterloo Bridge."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Ewan's new brass base-lock dowel will also bolt directly onto Lyttelton's Nov 11 mount."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Clive, Ewan, and Nadia expand physical hardware law cleanly to include Ewan's machined brass base-lock dowel."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Clause Four thawed this morning; Nov 15 closing docket awaits Nov 11's £160K balance."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "firing", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Julian honors the Ring-Fence strictly hands-off; Duke of York's passes independent pre-capture hardware lock at 16.1 dB."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "Keeping Oct 28 Clean-Glass on schedule protects the first tranche of £12 UK regional cinema youth receipts."},
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": ["Julian refused to breach Justice Henderson's Ring-Fence even when baited directly", "Clive, Ewan, and Nadia locked both pan and focus solid at 16.1 dB for Thursday's 412-cinema broadcast"],
                    "falsely_believes": ["Thames Broadcast is now completely out of legal ammunition before November"],
                    "hides": ["Dry, startled respect watching Clive Henshaw unplug a pan-head with his own hex wrench"],
                    "must_not_know": ["That Martin Cavendish KC is filing a formal Court of Appeal notice early Thursday morning targeting Nov 12"],
                    "nested_tom": ["Alistair believes Thursday night's Oct 28 broadcast is about to hand Duke of York's its biggest European triumph in a decade"],
                },
                "npc_clive": {
                    "knows": ["He just proved to Ewan, Priya, Nadia, and Daniel that his Clean-Glass pledge is bone-deep", "Both brass focus pin and base-lock dowel are sealed at 16.1 dB for Thursday"],
                    "falsely_believes": ["Passing Oct 28 cleanly guarantees smooth sailing into Lyttelton's Nov 11 capture"],
                    "hides": ["Deep personal relief knowing he stood completely clean against Finch's temptation"],
                    "must_not_know": ["That Thames Broadcast's Nov 12 Court of Appeal brief will target Lyttelton's Nov 11 capture directly"],
                    "nested_tom": ["Clive believes Daniel will finally breathe easier once he hears about the unplugged pan-head"],
                },
            },
            "cause_and_effect": "Beat 235 uncovered Finch's motorized pan-head loophole -> Because of that, Julian held strict Chancery Ring-Fence silence behind the glass while Clive, Ewan, and Nadia forced Finch to bolt Ewan's brass base-lock dowel through the tripod at 16.1 dB -> Irreversible consequence: Duke of York's Oct 28 first-mover broadcast locks 100% pure unmoving wide glass across 412 European cinemas.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clive",
                    "obvious_cliche_reaction": "Hesitates awkwardly trying to please both Alistair and Equity.",
                    "original_chosen_reaction": "Steps straight up with his own silver hex wrench and unplugs the motorized head before Alistair finishes speaking.",
                    "new_light_reframe": "Pays off Clive's entire Season 4 transformation from Beat 202's 2mm slip into genuine artistic integrity.",
                    "voice_fingerprint_check": "Unsentimental craftsman action with zero theatrics belongs strictly to Clive.",
                },
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Loses his temper shouting about sabotage.",
                    "original_chosen_reaction": "Tests Julian with a razor-polite Ring-Fence trap, sees four people hold solid, and immediately orders the dowel bolted in to protect Thursday's 412 cinemas.",
                    "new_light_reframe": "Shows Finch's ruthless pragmatism: he pushes every edge, and yields cleanly the instant the math turns.",
                    "voice_fingerprint_check": "Dry, amused Mayfair steel belongs uniquely to Alistair Finch.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet recognition realizing he no longer even feels the old itch to seize the room when a rival baits him.",
                    "whole_life_pressure": "Broadway fees thawed at 9:00 AM today; Oct 28 broadcast hits in 72 hours.",
                    "sensory_perceptions": {
                        "sight": "Clive's silver hex wrench pulling the black power cable cleanly out of Finch's pan-head.",
                        "hearing": "Heavy metallic clank of Ewan's brass base-lock dowel landing on velvet trim.",
                        "touch_and_kinesthetics": "Hands resting warm and completely still inside his wool coat pockets.",
                        "smell": "Old Covent Garden velvet dust and machined brass oil.",
                        "taste": "Clean afternoon air.",
                    },
                    "triggered_memories": ["Beat 1 clicking a brass lighter to force control versus watching Ewan's brass dowel lock control OUT."],
                    "emotions": {"surface_emotion": "serene_hands_off_clarity", "hidden_underlying_emotion": "quiet_joy_watching_clive_nadia_and_ewan_own_the_room"},
                    "needs": ["Walk back across Waterloo Bridge cleanly and keep Daniel briefed without breaching the Ring-Fence"],
                    "intentions": "Tell Daniel tonight that Clive unplugged the motorized mount himself before anyone raised a voice.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clive",
                    "entity_type": "human",
                    "unconscious_effects": "Deep redeemed pride erasing the lingering sting of his Sept 29 vent email and Lens Two slip.",
                    "whole_life_pressure": "412 cinema uplink tests begin Wednesday at 10:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Ewan's gleaming three-inch brass base dowel threading straight through the tripod mount.",
                        "hearing": "Alistair conceding cleanly without a single wasted word.",
                        "touch_and_kinesthetics": "Cool knurled steel of his hex wrench solid in his palm.",
                        "smell": "Warm electronics and velvet.",
                        "taste": "Crisp mint.",
                    },
                    "triggered_memories": ["Beat 203 standing ashamed beside Lens Two's split-screen playback."],
                    "emotions": {"surface_emotion": "quiet_sovereign_conviction", "hidden_underlying_emotion": "deep_pride_earning_daniels_respect"},
                    "needs": ["Deliver a flawless 16.1 dB wide 35mm broadcast Thursday night"],
                    "intentions": "Run final downlink tests Wednesday morning with Copenhagen's engineers.",
                    "internal_monologue": "Not a single millimeter moves on Thursday. Tell Daniel I kept my word.",
                },
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Effortless authority forged through her Oct 8 13-to-1 ballot and 4.5-star opening.",
                    "whole_life_pressure": "Running understudy brush-ups downstairs at 4:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Alistair Finch nodding curtly as Ewan locks the brass dowel home.",
                        "hearing": "Julian keeping his hands cleanly inside his pockets behind the glass rail.",
                        "touch_and_kinesthetics": "Clipboard balanced easy against her forearm.",
                        "smell": "Dusty gilt plaster and cool autumn draft.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Beat 179 asking Julian in Sloane Square why young directors should ever surrender floor control."],
                    "emotions": {"surface_emotion": "calm_west_end_command", "hidden_underlying_emotion": "warm_gratitude_watching_julian_respect_her_room"},
                    "needs": ["Keep her fourteen actors focused for Thursday's historic 412-cinema broadcast"],
                    "intentions": "Head downstairs for 4:00 PM understudy call with Halvorsen.",
                    "internal_monologue": "Four months ago I asked him how a room works without a whip. Just watched the answer happen in three minutes.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Warm anticipation for Wednesday night's quiet Southwark evening before Thursday's broadcast.",
                    "whole_life_pressure": "Hosting the first of four £15 South Bank public craft matinees tomorrow with Imogen and Rafael.",
                    "sensory_perceptions": {"sight": "Sold-out £15 craft-matinee roster taped beside Claire's board.", "hearing": "Imogen laughing softly over notes in the stalls.", "touch_and_kinesthetics": "Warm wool scarf draped across her neck.", "smell": "Sitka spruce and rain.", "taste": "Warm chamomile."},
                    "triggered_memories": ["Beat 180 teaching twenty-five adult fellows in Sloane Square."],
                    "emotions": {"surface_emotion": "grounded_anticipation", "hidden_underlying_emotion": "quiet_wonder_watching_everything_they_built_stand_on_its_own_legs"},
                    "needs": ["Hear how Julian handled Finch's dress circle without crossing the Ring-Fence"],
                    "intentions": "Meet Julian back at their Southwark flat Wednesday night after the second craft matinee.",
                    "internal_monologue": "First fifteen-pound craft matinee sold out in twenty minutes flat. Now let us see if Julian kept his coat pockets zipped in Covent Garden.",
                    "offscreen_activity": "Prepares with Imogen, Rafael, Hannah, and Callum for Tuesday's sold-out £15 South Bank Youth Access craft matinee.",
                },
            ],
        },
        "screenplay_beat": {"script": script236},
        "player_handoff": {
            "active_dilemma": "Clive, Ewan, Priya, and Nadia defeated Finch's motorized pan-head cleanly at 16.1 dB while Julian stayed hands-off behind the Ring-Fence rail, clearing Duke of York's Oct 28 broadcast across 412 cinemas.",
            "prompt": "Return to your quiet Southwark flat Wednesday night, October 27, on the eve of Duke of York's October 28 first-mover broadcast, honoring trg_offstage_parity_vow with Simone before Thursday dawn brings 412 cinemas and Thames Broadcast's Court of Appeal strike.",
        },
    }

    return [(p233, beat233), (p234, beat234), (p235, beat235), (p236, beat236)]


def build_chunk_17_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 237-240: Two Keys Before October Twenty-Eight, Dawn of First-Mover Glass, Four Hundred Twelve Screens From St. Martin's Lane, Thirteen Days to Both Clocks."""

    # =========================================================================
    # BEAT 237: Wed Oct 27, 2027 - 21:20:00Z (+2d 7h20m from Beat 236; 10:20 PM BST / 5:20 PM EDT)
    # Southwark Brick Flat, London.
    # Offstage Parity Intimacy Sequence #2 (50% non-graphic soft-erotic adult prose /
    # 50% crisp HBO fade-to-black into Beat 238 dawn reckoning).
    # Eve of Duke of York's Oct 28 first-mover broadcast after first two £15 public
    # craft matinees already banked £14,000 toward NT's £90,000 Youth Access Fund!
    # =========================================================================
    p237 = (
        "Two days and seven hours later on Wednesday night, October 27, at ten-twenty PM inside our quiet brick flat "
        "near Borough Market, hours after our first two sold-out fifteen-pound South Bank public craft matinees banked fourteen thousand clean pounds "
        "toward National Theatre's youth fund and twelve hours before Duke of York's October twenty-eighth broadcast goes live across four hundred twelve cinemas, "
        "I switch both our phones completely dark beside Beat Sixty-Four's Grove Street brass key and our plain London latch key on the narrow oak table. "
        "Crossing worn floorboards toward the shuttered brick window where Simone waits in a soft pearl silk slip dress with her dark hair unpinned over one shoulder, "
        "I answer her quiet, unblinking gaze cleanly under our Offstage Parity Rule before taking a single step closer: "
        "\"Both phones dark beside our two keys, Simone, and zero Covent Garden uplinks allowed past that latch until sunrise. "
        "Take one unvarnished truth under our rule before I touch you: Monday afternoon standing two paces behind Alistair Finch's glass rail with my hands inside my wool coat "
        "while Clive Henshaw pulled a hex wrench out of his own pocket and Nadia Patel held thirteen Equity ballots steady felt like the cleanest exhale of my life. "
        "A year ago keeping silent ten feet from a fight would have felt like drowning; watching a twenty-five-year-old director and a Scottish carpenter carry that room without me "
        "made me realize I never needed armor to belong anywhere. Leave tomorrow's four hundred twelve screens outside in the rain and stay close to me.\""
    )

    script237 = "\n".join([
        "INT. SOUTHWARK BRICK FLAT - LONDON - NIGHT",
        "",
        "10:20 PM BST. Cool Thames mist curls past shuttered Borough panes. One amber reading lamp glows over Beat 64's Grove Street brass key, their London latch key, and two dark phones. Simone turns from the casement in a soft pearl silk slip dress.",
        "",
        "JULIAN",
        f"""Both phones dark beside our two keys, Simone, and zero Covent Garden uplinks allowed past that latch until sunrise. Take one unvarnished truth under our rule before I touch you: Monday afternoon standing two paces behind Alistair Finch's glass rail with my hands inside my wool coat while Clive Henshaw pulled a hex wrench out of his own pocket and Nadia Patel held thirteen Equity ballots steady felt like the cleanest exhale of my life. A year ago keeping silent ten feet from a fight would have felt like drowning; watching a twenty-five-year-old director and a Scottish carpenter carry that room without me made me realize I never needed armor to belong anywhere. Leave tomorrow's four hundred twelve screens outside in the rain and stay close to me. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 50, {"activation_status": "firing", "intensity_level": "eve_of_oct_28_southwark_unarmored_adult_parity"}, "Julian honored trg_offstage_parity_vow completely on the eve of Oct 28's first-mover Clean-Glass broadcast", trigger_id="trg_offstage_parity_vow")}""",
        "",
        "Simone smiles slow and unguarded, crossing worn oak boards straight into his warmth as both hands cup the chilled sides of his face.",
        "",
        "SIMONE",
        f"""Fourteen thousand clean pounds already banked from two fifteen-pound craft matinees, Clause Four finally thawed on Broadway, and you kept your coat pockets zipped straight through Alistair Finch's best bait. Look at the distance between Beat One's white spike tape and tonight, Julian: you stopped needing to steer the room, and the room started building itself. Now leave Waterloo Bridge out on the cobblestones and kiss me slow. {sc("M", "person_or_agent", "npc_simone", 50, {"location": "loc_southwark_flat", "emotional": "deeply_grounded_post_opening_warmth -> radiant_unhurried_devotion", "social_relational": "deepened_southwark_adult_parity_eve_of_oct_28"}, "Simone met Julian in deep unhurried adult closeness on the eve of Oct 28")}""",
        "",
        "Her mouth rises unhurriedly to meet his, lips parting warm beneath his deep, steady kiss as Julian's palms glide gently down smooth pearl silk along her waist and lower back, drawing her flush against his chest.",
        "",
        "SIMONE",
        "Stay slow right here, Julian. Let me feel your mouth warm along my neck and your hands steady on me while rain brushes the roof. Nobody owns a single minute of tonight.",
        "",
        "His lips trace softly from the corner of her mouth along her heated jawline to the quiet pulse below her ear and across her smooth collarbone. Her fingertips slip open the buttons of his dark linen shirt, gliding warm across his chest as unhurried breath mingles close in the amber hush.",
        "",
        "SIMONE",
        f"""Right there, Julian. No four hundred screens, no November clocks, just warm skin and quiet breath until dawn wakes up. Come inside with me now. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "loc_southwark_flat", "emotional": "serene_hands_off_trust -> deeply_settled_unarmored_peace"}, "Julian shared unhurried consensual intimacy with Simone ahead of Oct 28 dawn")}""",
        "",
        "Warm palms ease the slender pearl strap softly off her shoulder, warm skin meeting heated skin without rush as she kisses him deep once more beside the bedroom doorway and clicks the amber lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat237 = {
        "turn_metadata": {
            "beat_id": 237,
            "scene_title": "Two Keys Before October Twenty-Eight",
            "location_id": "loc_southwark_flat",
            "in_world_timestamp": "2027-10-27T21:20:00Z",
            "in_world_day_label": "Wednesday, Oct 27, 2027 - 10:20 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "2 days 7 hours 20 minutes",
            "calendar_check": "Advances monotonically +2d 7h20m from Beat 236 (2027-10-25T14:00:00Z) to Wed Oct 27 21:20:00Z (10:20 PM BST); Southwark flat spatial continuity verified.",
            "why_cut_here": "Delivers the second earned 50/50 HBO adult intimacy beat under trg_offstage_parity_vow on the eve of Oct 28's first-mover broadcast, logging £14K banked from the first two £15 craft matinees and fading cleanly to black ahead of Thursday dawn's Court of Appeal ambush.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone claim one unguarded, phone-free night in Southwark before Thursday's historic 412-cinema broadcast opens the final Act III sprint",
                    "what_if_they_fail": "The approaching Oct 28 and Nov 11 cinema deadlines erode their hard-won personal stillness",
                    "why_now": "10:20 PM Wednesday eve of Duke of York's Oct 28 broadcast",
                },
                "value_charge_flip": "inner_peace: tested_by_rival_bait -> deeply_settled_equal_belonging",
                "active_opposition_and_clock": "Oct 28 7:30 PM 412-cinema live broadcast + Thames Broadcast's unseen dawn Court of Appeal filing",
                "someone_behaves_badly": None,
            },
            "core_problem": "Holding onto true unarmored quiet on the eve of the biggest commercial broadcast test of the entire year.",
            "pressure_and_dilemma": "Leave four hundred twelve screens outside the latch tonight knowing dawn opens the final sprint toward November 11 and November 15.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "firing", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Fires cleanly in deep unhurried Southwark parity; zero director armor."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Clause Four thawed cleanly Monday; Broadway Week 43 running strong."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Lyttelton unrecorded run continues sold-out entering Week Three."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads jointly ran Tuesday and Wednesday's sold-out £15 public craft matinees."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "active_latent", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "First real live-broadcast test of Ewan's brass focus pin and base dowel fires tomorrow night."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "St. Mark winter solvency still hinges on Lyttelton's Nov 11 £160K balance."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "active_latent", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Duke of York's independent Oct 28 audit goes live tomorrow night at 7:30 PM."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "First two £15 public craft matinees already cleared £14,000 of £90,000 cleanly ahead of tomorrow's regional cinemas."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Tuesday and Wednesday's £15 craft matinees banked £14,000 toward NT's £90K youth fund", "Julian stayed completely hands-off behind Duke of York's glass rail while Clive, Ewan, and Nadia beat Finch's pan-head"],
                    "falsely_believes": ["Thames Broadcast accepted Mr. Justice Henderson's Chancery ruling and moved on"],
                    "hides": ["Quiet, profound tenderness realizing Julian has completely outgrown his old need to hold the reins"],
                    "must_not_know": ["That Thames Broadcast is filing a formal Court of Appeal notice tomorrow morning docketed for Nov 12, twenty-four hours after Lyttelton films"],
                    "nested_tom": ["Simone believes Daniel is growing quieter every morning as Nov 11 draws closer"],
                },
            },
            "cause_and_effect": "Beat 236 double-locked Duke of York's hardware hands-off and two craft matinees banked £14K -> Because of that, Julian and Simone share a luminous unarmored evening under trg_offstage_parity_vow -> Irreversible consequence: they wake steady into Thursday Oct 28's twin shocks of 412 live cinemas and Thames Broadcast's Court of Appeal strike.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gives a dreamy romantic monologue ignoring the theatre entirely.",
                    "original_chosen_reaction": "Cites £14K banked from two £15 matinees and his zipped pockets in Covent Garden with warm, amused lucidity before drawing him into unhurried closeness.",
                    "new_light_reframe": "Grounds intimacy directly in their real shared transformation across 237 beats.",
                    "voice_fingerprint_check": "Dry precision seamlessly braided with unguarded sensual warmth belongs uniquely to Simone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical stillness earned through genuine self-restraint rather than performance.",
                    "whole_life_pressure": "Phones dark until 8:45 AM Thursday.",
                    "sensory_perceptions": {
                        "sight": "Amber reading lamp warming pearl silk and two brass keys side by side on oak.",
                        "hearing": "Soft mist and distant Thames barges beyond shuttered brick glass.",
                        "touch_and_kinesthetics": "Warm silk slipping smoothly under steady palms.",
                        "smell": "Clean linen and autumn rain.",
                        "taste": "Warm lips and quiet evening air.",
                    },
                    "triggered_memories": ["Beat 1's brass click contrasted cleanly with Beat 236's silent coat pockets."],
                    "emotions": {"surface_emotion": "deep_unarmored_warmth", "hidden_underlying_emotion": "quiet_awe_at_genuine_freedom"},
                    "needs": ["Be completely present with Simone until sunrise"],
                    "intentions": "Leave tomorrow's 412 screens outside the latch until morning.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Total ease beside a partner who never reaches for hidden levers anymore.",
                    "whole_life_pressure": "Thursday evening performance at Lyttelton coincides with Duke of York's 7:30 PM broadcast across Waterloo Bridge.",
                    "sensory_perceptions": {
                        "sight": "Julian's open, relaxed shoulders in low amber lamplight.",
                        "hearing": "Quiet breath mingling close in the still room.",
                        "touch_and_kinesthetics": "Warm lips moving gently along her jawline and smooth collarbone.",
                        "smell": "Autumn rain and warm skin.",
                        "taste": "Warmth and quiet breath.",
                    },
                    "triggered_memories": ["Beat 189 in Edinburgh deciding they would build autumn together under one roof."],
                    "emotions": {"surface_emotion": "luminous_unhurried_desire", "hidden_underlying_emotion": "deep_settled_trust"},
                    "needs": ["Unarmored physical and emotional closeness before Oct 28 wakes London"],
                    "intentions": "Guide Julian into the bedroom and switch the amber lamp dark.",
                    "internal_monologue": "A whole year since white spike tape, and every single wall between us is gone. Stay right here until morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Sleepless restlessness counting down the final days of his unrecorded sanctuary.",
                    "whole_life_pressure": "Cannot sleep past 6:30 AM knowing Covent Garden broadcasts live tomorrow night.",
                    "sensory_perceptions": {"sight": "Blank legal pad glowing under his desk lamp in his South Bank rental.", "hearing": "Rain ticking against window glass.", "touch_and_kinesthetics": "Capped red pen tapping lightly on wood.", "smell": "Cold tea.", "taste": "Dry mouth."},
                    "triggered_memories": ["Beat 225's nine unrecorded Opening Night seconds."],
                    "emotions": {"surface_emotion": "quiet_sleepless_tension", "hidden_underlying_emotion": "fear_of_losing_live_impermanence_in_fourteen_days"},
                    "needs": ["Stand alone on Lyttelton's empty spruce at 8:30 AM tomorrow to test his own gut"],
                    "intentions": "Walk into Lyttelton early before morning crew arrives.",
                    "internal_monologue": "Tomorrow night four hundred twelve cinemas watch Covent Garden. Fourteen nights after that, the lens bolts above my own spruce.",
                    "offscreen_activity": "Lies awake in his South Bank flat planning an early 8:30 AM walk onto Lyttelton's empty stage.",
                },
            ],
        },
        "screenplay_beat": {"script": script237},
        "player_handoff": {
            "active_dilemma": "Wednesday night closes in unarmored Southwark peace after £14,000 clears from the first two craft matinees, right before Thursday Oct 28's 412-cinema broadcast and a dawn appellate ambush.",
            "prompt": "Fade in at 8:45 AM Thursday morning in the Southwark kitchen as you power your phones on straight into Duke of York's 16.1 dB broadcast seal, Owen Pritchard's Court of Appeal bombshell docketed for November 12, and Claire's call about Daniel standing alone on Lyttelton's empty spruce.",
        },
    }

    # =========================================================================
    # BEAT 238: Thu Oct 28, 2027 - 07:45:00Z (+10h25m from Beat 237; 8:45 AM BST / 3:45 AM EDT)
    # Southwark Brick Flat Kitchen.
    # FADE IN dawn of Oct 28 first-mover broadcast!
    # 1. Clive & Gareth confirm 16.1 dB seal + brass focus pin & base dowel locked across 412
    #    cinemas (88% regional advance at £12!).
    # 2. Owen Pritchard texts breaking legal shock: Thames Broadcast Holdings just filed a
    #    formal Court of Appeal notice challenging Justice Henderson's Chancery dismissal,
    #    docketed for FRIDAY NOVEMBER 12 (24 hours after Lyttelton's Nov 11 capture!).
    # 3. Claire calls from Lyttelton: Rafael's knee held spotless across two full weeks, YET
    #    Daniel walked onto Lyttelton's empty spruce at 8:30 AM staring up at the dark rear rail
    #    where Clive's baffles bolt in two weeks!
    # =========================================================================
    p238 = (
        "Cutting ten hours and twenty-five minutes past the fade-to-black into crisp Thursday morning light, October 28, "
        "at eight-forty-five AM inside our sunlit Southwark kitchen beside two steaming coffee mugs and both brass house keys, "
        "I power my phone back on straight into three colliding morning dispatches. "
        "First, Clive Henshaw and Gareth Price text from Covent Garden confirming Ewan's brass focus pin AND base-lock dowel passed final sixteen-point-one-decibel seal "
        "with four hundred twelve UK and European cinemas linked for tonight's seven-thirty live broadcast at eighty-eight percent northern regional advance; "
        "second, Sunday Times correspondent Owen Pritchard flashes an eight-thirty breaking legal alert reporting Thames Broadcast Holdings just filed a formal Court of Appeal notice "
        "challenging Mr. Justice Henderson's Chancery dismissal, docketed urgently for Friday, November twelfth, twenty-four hours after Lyttelton films; "
        "third, Claire cuts in low on speaker from Lyttelton reporting Rafael's knee held spotless across two full weeks, YET Daniel walked onto our empty Sitka spruce at eight-thirty AM "
        "staring silently up at the dark rear circle rail where Ewan's wool baffles bolt in fourteen days. "
        "Setting the coffee pot down cleanly beside Simone without flinching, I answer Claire straight: "
        "\"Tell Owen Pritchard on the record that Equity UK's TULRCA labor immunity beat Martin Cavendish once and will meet him again in the Court of Appeal on November twelfth; "
        "Priya already expected an appellate strike the second Cavendish lost in the Rolls Building. "
        "Do NOT rush Daniel off our empty spruce, Claire, and do NOT tell him tonight's four hundred twelve cinemas make his November eleventh single veto disappear. "
        "Let him breathe in that empty room until ten o'clock, then tell him Simone, Imogen, Hannah, Harriet, and I are walking across Waterloo Bridge straight after our own unrecorded bows tonight "
        "to watch four hundred twelve cinemas report back to St. Martin's Lane with our own eyes.\""
    )

    script238 = "\n".join([
        "INT. SOUTHWARK BRICK FLAT - KITCHEN - MORNING",
        "",
        "FADE IN.",
        "",
        "8:45 AM BST / 3:45 AM EDT. Crisp October sun strikes two steaming mugs and both brass keys on the oak counter. Simone reads Clive's and Owen's morning alerts in her charcoal cardigan as Claire speaks low on speaker from Lyttelton.",
        "",
        "SIMONE",
        "First-mover morning update first, Julian: Clive and Gareth just stamped Covent Garden's final hardware check at sixteen-point-one decibels with Ewan's focus pin AND base dowel sealed tight. Four hundred twelve UK and European cinemas go live at seven-thirty tonight, with Manchester, Leeds, Glasgow, and Belfast already at eighty-eight percent capacity at twelve pounds a seat.",
        "",
        "Simone scrolls one screen lower, her calm dark eyes sharpening instantly onto Owen Pritchard's 8:30 AM alert.",
        "",
        "SIMONE",
        f"""Now read Owen Pritchard's breaking legal alert from eight-thirty AM: Thames Broadcast Holdings just filed an expedited Court of Appeal notice challenging Mr. Justice Henderson's Chancery dismissal! Worse, look at the hearing date the Court of Appeal clerk just docketed: Friday morning, November twelfth, literally twenty-four hours AFTER Lyttelton's November eleventh capture! {sc("N", "rule_or_effect", "trg_cross_thames_clean_glass_union_front", 75, {"activation_status": "firing", "intensity_level": "thames_broadcast_court_of_appeal_docketed_nov_12_24h_after_lyttelton_capture"}, "Thames Broadcast filed an expedited Court of Appeal challenge docketed for Fri Nov 12, 24 hours after Lyttelton's Nov 11 capture", trigger_id="trg_cross_thames_clean_glass_union_front")}""",
        "",
        "CLAIRE (V.O.)",
        "Quick Lyttelton deck check too, you two: Rafael's knee cleared two full weeks of eighty-six-second runs without a single twinge, zero swelling! Yet Daniel let himself onto our empty spruce at eight-thirty AM and has been standing dead still staring up at the dark rear circle rail where Ewan's wool baffles bolt in two weeks. He knows tonight Covent Garden goes on four hundred twelve screens first, and his three-week unrecorded sanctuary expires next Thursday.",
        "",
        "JULIAN",
        f"""Tell Owen Pritchard on the record that Equity UK's TULRCA labor immunity beat Martin Cavendish once and will meet him again in the Court of Appeal on November twelfth; Priya already expected an appellate strike the second Cavendish lost in the Rolls Building. Do NOT rush Daniel off our empty spruce, Claire, and do NOT tell him tonight's four hundred twelve cinemas make his November eleventh single veto disappear. Let him breathe in that empty room until ten o'clock, then tell him Simone, Imogen, Hannah, Harriet, and I are walking across Waterloo Bridge straight after our own unrecorded bows tonight to watch four hundred twelve cinemas report back to St. Martin's Lane with our own eyes. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "deeply_settled_unarmored_peace -> razor_nov_12_appellate_readiness"}, "Julian absorbed the Nov 12 Court of Appeal docketing while strictly protecting Daniel's uncoerced single-veto space")}""",
        "",
        "CLAIRE (V.O.)",
        "Copy that! Giving Daniel quiet room till ten. See you both at Lyttelton; fourteen days until our own glass bolts in.",
        "",
        "Simone wraps both hands around her stoneware mug, nodding once with dry, fierce clarity.",
        "",
        "SIMONE",
        "November eleventh we film, November twelfth Martin Cavendish walks into the Court of Appeal, and November fifteenth both Broadway and South Bank's schools come due. Tonight we see what four hundred twelve screens actually feel like.",
    ])

    beat238 = {
        "turn_metadata": {
            "beat_id": 238,
            "scene_title": "Dawn of First-Mover Glass",
            "location_id": "loc_southwark_flat",
            "in_world_timestamp": "2027-10-28T07:45:00Z",
            "in_world_day_label": "Thursday, Oct 28, 2027 - 08:45 AM BST",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 25 minutes",
            "calendar_check": "Advances monotonically +10h25m from Beat 237 (2027-10-27T21:20:00Z) to Thu Oct 28 07:45:00Z (8:45 AM BST); FADE IN dawn continuity verified.",
            "why_cut_here": "Snaps from Beat 237's fade-to-black straight into Oct 28's massive three-way convergence: 412 cinemas live at 16.1 dB, Thames Broadcast's expedited Nov 12 Court of Appeal docketing, and Daniel standing quiet on empty spruce facing his expiring unrecorded sanctuary.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Thames Broadcast wants the Nov 12 Court of Appeal to reverse Justice Henderson right after Lyttelton films; Julian wants to protect Daniel's honest space while preparing both Priya and the ensemble for tonight's 412-cinema proof",
                    "what_if_they_fail": "Daniel pulls his veto out of siege fatigue OR Cavendish blindsides South Bank on Nov 12",
                    "why_now": "10 hours to Duke of York's Oct 28 broadcast; 14 days to Nov 11 capture; 15 days to Nov 12 Court of Appeal; 18 days to Nov 15 double deadline",
                },
                "value_charge_flip": "season_4_runway: calm_after_chancery -> compressed_into_nov_11_12_15_gauntlet",
                "active_opposition_and_clock": "Nov 12 Court of Appeal docketing + Oct 28 7:30 PM 412-cinema test + Daniel's Nov 4 unrecorded sanctuary expiration",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning Chancery only moved the corporate siege upward to a November 12 Court of Appeal date wedged straight between Lyttelton's November 11 capture and November 15's double financial reckoning.",
            "pressure_and_dilemma": "Give Daniel complete unpressured breathing room over his November 11 single veto even as the Court of Appeal, St. Mark Broadway, and twelve state schools all converge on that single night.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Clean morning parity handoff in Southwark kitchen."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Broadway fees running smoothly post-thaw entering Week 43."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Rafael's knee cleared two full weeks of 86-second live runs cleanly."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Five leads open Week Three strong tonight while Covent Garden broadcasts across the river."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Thames Broadcast dockets a Nov 12 Court of Appeal challenge directly targeting Equity's TULRCA labor immunity."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Nov 15 closing docket now sits directly downstream of Nov 11 capture and Nov 12 Court of Appeal."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "firing", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Duke of York's Oct 28 audit runs live tonight at 16.1 dB; Daniel stares up at Lyttelton's empty rear rail anticipating Nov 11."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "88% regional UK advance at £12 a ticket sets up a major tonight deposit toward NT's £90K youth goal."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Duke of York's passed 16.1 dB seal across 412 cinemas at 88% northern regional advance", "Thames Broadcast filed a Nov 12 Court of Appeal challenge 24 hours after Lyttelton films", "Daniel stood alone on empty Lyttelton spruce at 8:30 AM facing his expiring unrecorded sanctuary"],
                    "falsely_believes": ["Seeing Duke of York's clean wide frame tonight will instantly erase all of Daniel's hesitation"],
                    "hides": ["Fierce adrenaline realizing November 11, 12, and 15 now form one unbroken four-day crucible"],
                    "must_not_know": ["That Cavendish's Nov 12 Court of Appeal brief explicitly targets South Bank's public-subsidy & youth-endowment structure even if Covent Garden passes clean"],
                    "nested_tom": ["Simone believes Imogen's Manchester mother attending Manchester HOME tonight will hit Daniel harder than any argument"],
                },
            },
            "cause_and_effect": "Beat 237 closed in unarmored Southwark parity -> Because of that, Thursday morning hits with 412 cinemas sealed at 16.1 dB, Thames Broadcast docketing its Nov 12 Court of Appeal challenge, and Daniel standing alone beneath Lyttelton's empty rear rail -> Irreversible consequence: the company heads into tonight's dual-river evening ready to witness Covent Garden's 412-cinema verdict firsthand.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Exclaims that Thames Broadcast can never win an appeal.",
                    "original_chosen_reaction": "Lines up the exact four-day gauntlet out loud: Nov 11 capture, Nov 12 Court of Appeal, Nov 15 double financial wall.",
                    "new_light_reframe": "Crystallizes the Season 4 Finale runway with razor HBO economy.",
                    "voice_fingerprint_check": "Crisp calendar clarity without melodrama belongs strictly to Simone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Calm veteran discipline meeting an appellate escalation without reverting to coercion over Daniel's veto.",
                    "whole_life_pressure": "Three-day countdown on Nov 11-12-15 now looming two weeks out.",
                    "sensory_perceptions": {
                        "sight": "Owen Pritchard's red breaking banner glowing next to Clive's 16.1 dB certificate.",
                        "hearing": "Claire's quiet voice describing Daniel standing alone on pale spruce.",
                        "touch_and_kinesthetics": "Warm ceramic coffee mug steady in his hand.",
                        "smell": "Fresh dark roast coffee and cool river mist.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Beat 147 sitting over plain coffee in Chelsea giving Daniel a clean guilt-free veto over his mortgage."],
                    "emotions": {"surface_emotion": "razor_unruffled_focus", "hidden_underlying_emotion": "deep_empathy_for_daniels_quiet_vigil_on_the_spruce"},
                    "needs": ["Keep Daniel's choice genuinely free while preparing Priya for Nov 12's appellate brief"],
                    "intentions": "Walk across Waterloo Bridge tonight after Lyttelton bows to meet Covent Garden's post-broadcast company.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed poise braced straight into the final two-week sprint.",
                    "whole_life_pressure": "Evening call at Lyttelton at 6:30 PM followed immediately by crossing Waterloo Bridge to St. Martin's Lane.",
                    "sensory_perceptions": {
                        "sight": "Both brass house keys catching crisp October sunlight on oak.",
                        "hearing": "Claire confirming Rafael's knee held spotless across two weeks.",
                        "touch_and_kinesthetics": "Warm wool cardigan pulled neat over her shoulders.",
                        "smell": "Toasted bread and dark coffee.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Beat 203 pointing at Lens One's wide frame and feeling the whole room breathe honestly."],
                    "emotions": {"surface_emotion": "steady_morning_steel", "hidden_underlying_emotion": "quiet_anticipation_to_see_what_412_cinemas_do_to_daniel"},
                    "needs": ["Deliver another radiant unrecorded show tonight before meeting Halvorsen and Nadia"],
                    "intentions": "Check in warmly with Daniel before afternoon warm-up without pressuring him once.",
                    "internal_monologue": "Nov 11, Nov 12, Nov 15. Tonight we see whether brass-pinned glass actually moves four hundred twelve rooms across Britain.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Honest artistic grief wrestling with real solidarity for Broadway workers and Manchester families.",
                    "whole_life_pressure": "Watching his three-week unrecorded sanctuary cross its midpoint on empty Lyttelton spruce.",
                    "sensory_perceptions": {"sight": "Empty concrete rear-circle rail towering silent above dark velvet stalls.", "hearing": "Distant vacuum hum fading in the upper foyer.", "touch_and_kinesthetics": "Boots planted squarely on Ewan's cool Sitka spruce.", "smell": "Kiln-dried Sitka spruce.", "taste": "Dry morning air."},
                    "triggered_memories": ["Beat 225's nine unbroken live seconds across 890 patrons."],
                    "emotions": {"surface_emotion": "austere_silent_reckoning", "hidden_underlying_emotion": "honest_curiosity_to_see_what_manchester_audiences_felt_tonight"},
                    "needs": ["Judge tonight's 412-cinema results with his own clear eyes rather than producer speeches"],
                    "intentions": "Walk across Waterloo Bridge with Julian, Simone, and Imogen after Lyttelton bows tonight.",
                    "internal_monologue": "Twelve days until Clive bolts wool boxes onto that rail. Tonight let us see whether fixed brass glass keeps the soul alive or flattens it.",
                    "offscreen_activity": "Stands alone on Lyttelton's empty Sitka spruce before morning call, agreeing quietly with Claire to cross Waterloo Bridge after tonight's bows.",
                },
            ],
        },
        "screenplay_beat": {"script": script238},
        "player_handoff": {
            "active_dilemma": "Duke of York's broadcasts live across 412 European cinemas tonight at 16.1 dB as Thames Broadcast dockets its Court of Appeal strike for November 12, twenty-four hours after Lyttelton films.",
            "prompt": "Walk across Waterloo Bridge to St. Martin's Lane at 10:40 PM Thursday night right after Lyttelton's own unrecorded curtain call as Duke of York's 412-cinema broadcast wraps, northern UK ticket totals flood in, and Alistair Finch hands you Cavendish's November 12 Court of Appeal brief.",
        },
    }

    # =========================================================================
    # BEAT 239: Thu Oct 28, 2027 - 21:40:00Z (+13h55m from Beat 238; 10:40 PM BST / 5:40 PM EDT)
    # EXT. DUKE OF YORK'S THEATRE, ST. MARTIN'S LANE - NIGHT.
    # Moments after Duke of York's Oct 28 first-mover Clean-Glass broadcast wraps across
    # 412 cinemas!
    # PAYOFF: Single brass-pinned 35mm wide frame worked STUNNINGLY at 16.1 dB; northern UK
    # cinemas (Manchester, Leeds, Glasgow, Belfast) hit 94% at £12 a ticket!
    # -> Certifies Duke of York's independent Chancery audit (£110K cleared for Alistair!)
    # -> Generates £24,000 Co-Op regional cinema producer share straight into NT's Youth
    #    Access Fund (+£14K craft matinees = £38,000 of £90,000 verified, leaving £52,000!)
    # -> Imogen shows Daniel her Manchester mother beaming outside Manchester HOME cinema!
    # RIVAL & APPELLATE STING: Alistair enjoys his massive Oct 28 European press triumph AND
    # hands Julian & Priya Cavendish's Nov 12 Court of Appeal brief aimed squarely at
    # LYTTELTON'S Nov 11 capture (arguing South Bank's public-subsidy + youth-fund + Broadway
    # bridge tie-in still proves unlawful commercial cross-subsidization!).
    # =========================================================================
    p239 = (
        "Thirteen hours and fifty-five minutes later on Thursday night, October 28, at ten-forty PM beneath the blazing marquee "
        "of Duke of York's Theatre on St. Martin's Lane, moments after Covent Garden's brass-pinned Clean-Glass broadcast wraps across four hundred twelve UK and European cinemas "
        "and twenty minutes after our own unrecorded Lyttelton curtain falls across Waterloo Bridge, I walk up beside Simone, Imogen Adeyemi, Daniel, Hannah Doyle, and Harriet Benton "
        "to meet Peter Halvorsen, Nadia Patel, Clive Henshaw, Ewan MacAllister, Priya Subramanian, Kenneth Hargrave, and Alistair Finch. "
        "Listening as Clive reports sixteen-point-one decibels held spotless across two and a half hours with ninety-four percent capacity across Manchester, Leeds, Glasgow, and Belfast at twelve pounds a seat, "
        "certifying Duke of York's independent Chancery audit for Alistair's one-hundred-ten-thousand balance AND wiring twenty-four thousand pounds of Co-Op regional producer share "
        "into National Theatre's Youth Access Fund to lift Harriet's tally to thirty-eight thousand of ninety thousand, I watch Imogen tilt a glowing photo of her Manchester mother beaming outside HOME cinema straight toward Daniel. "
        "Then Alistair Finch steps cleanly from the lobby lights savoring his European triumph and slides Martin Cavendish's newly served November twelfth Court of Appeal brief into Priya's hand, "
        "pointing out dryly that Thames Broadcast is targeting South Bank's November eleventh capture specifically over our public-subsidy and Broadway ties. "
        "Facing Alistair under his own blazing lights without flinching or grudging his night, I answer both men straight: "
        "\"Take your bow cleanly under these lights, Peter, Nadia, Clive, and Alistair: four hundred twelve cinemas sat dead still inside one unmoving brass-pinned frame, "
        "ninety-four percent across northern Britain at twelve pounds just put twenty-four thousand clean pounds behind twelve schools, and your Chancery audit clears one hundred ten thousand spotless. "
        "Thank you for handing Priya Cavendish's brief tonight instead of Monday, Alistair: Thames Broadcast admitted they cannot touch Covent Garden, so they are aiming straight at Lyttelton on November twelfth. "
        "Tomorrow at five-fifteen on Ewan's spruce, our entire Co-Op locks the final thirteen-day count to November eleventh, twelfth, and fifteenth.\""
    )

    script239 = "\n".join([
        "EXT. DUKE OF YORK'S THEATRE, ST. MARTIN'S LANE - NIGHT",
        "",
        "10:40 PM BST / 5:40 PM EDT. Marquee bulbs gleam over wet paving. Clive, Ewan, Halvorsen, Nadia, Priya, Kenneth, and Alistair greet Julian, Simone, Imogen, Daniel, Hannah, and Harriet off Waterloo Bridge.",
        "",
        "CLIVE",
        f"""Four hundred twelve cinemas wrapped ten minutes ago! Sixteen-point-one decibels unbroken, zero zoom, zero pan, Ewan's focus pin and base dowel sealed spotless! Manchester, Leeds, Glasgow, and Belfast hit ninety-four percent capacity at twelve pounds a ticket! {sc("N", "rule_or_effect", "trg_chancery_ringfence_capture_audit", 75, {"activation_status": "firing", "intensity_level": "oct_28_duke_of_yorks_110k_audit_passed_clean_nov_11_lyttelton_160k_next"}, "Duke of York's passed its independent Oct 28 Chancery Clean-Glass audit at 16.1 dB across 412 cinemas clearing £110K", trigger_id="trg_chancery_ringfence_capture_audit")}""",
        "",
        "HARRIET",
        f"""Copenhagen's regional ledger just confirmed twenty-four thousand Co-Op producer pounds straight into National Theatre's Youth Access Fund! Add fourteen thousand from our first two craft matinees and we stand at thirty-eight thousand verified of ninety thousand, fifty-two thousand left before November fifteenth! {sc("N", "rule_or_effect", "trg_south_bank_youth_endowment_pledge", 50, {"activation_status": "firing", "intensity_level": "38k_verified_of_90k_52k_remaining_before_nov_15_cutoff"}, "Oct 28 regional UK cinemas cleared £24K producer share (+£14K craft matinees = £38K of £90K verified toward NT's Youth Access Fund)", trigger_id="trg_south_bank_youth_endowment_pledge")}""",
        "",
        "Imogen tilts her glowing phone toward Daniel: her smiling mother holding a £12 stub outside Manchester HOME cinema. Daniel stares two quiet beats.",
        "",
        "DANIEL",
        f"""Twelve pounds in Manchester rain, and nobody zoomed an inch into an actor's face. Damn it, Clive... thank you for unplugging that motorized head Monday. Still keeping my veto live, mind you. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "austere_silent_reckoning -> deeply_moved_yet_watchful_candor"}, "Daniel saw Manchester HOME cinema photos and thanked Clive for keeping Clean-Glass pure while holding his Nov 11 veto live")}""",
        "",
        "Alistair steps calmly from the lobby, cool Mayfair triumph gleaming as he slides a blue-backed Court of Appeal brief into Priya's hand.",
        "",
        "ALISTAIR",
        "Four hundred twelve screens cleared cleanly on my own legs, Miss Doyle, and European press is hailing Hargrave already. Before you celebrate too warmly, Priya and Julian, Martin Cavendish served his November twelfth Court of Appeal skeleton thirty minutes ago. Since Covent Garden cleared strictly private, Cavendish aims straight at Lyttelton's November eleventh capture, arguing your public National Theatre subsidy plus Broadway winter bridge prove unlawful commercial tying!",
        "",
        "PRIYA",
        "Cavendish gave up attacking Covent Garden and aimed his entire appeal at freezing Lyttelton's final one hundred sixty thousand twenty-four hours after you film!",
        "",
        "JULIAN",
        f"""Take your bow cleanly under these lights, Peter, Nadia, Clive, and Alistair: four hundred twelve cinemas sat dead still inside one unmoving brass-pinned frame, ninety-four percent across northern Britain at twelve pounds just put twenty-four thousand clean pounds behind twelve schools, and your Chancery audit clears one hundred ten thousand spotless. Thank you for handing Priya Cavendish's brief tonight instead of Monday, Alistair: Thames Broadcast admitted they cannot touch Covent Garden, so they are aiming straight at Lyttelton on November twelfth. Tomorrow at five-fifteen on Ewan's spruce, our entire Co-Op locks the final thirteen-day count to November eleventh, twelfth, and fifteenth. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_duke_of_yorks_stalls", "emotional": "razor_nov_12_appellate_readiness -> poised_finale_runway_command"}, "Julian saluted Duke of York's Oct 28 Clean-Glass triumph and convened the Co-Op for Friday's Season 4 Finale launchpad")}""",
        "",
        "NADIA PATEL",
        "Fourteen Covent Garden actors locked perpetual residuals tonight across four hundred twelve screens, Julian. Stand steady November eleventh; Covent Garden is sitting in Row Four cheering you on.",
    ])

    beat239 = {
        "turn_metadata": {
            "beat_id": 239,
            "scene_title": "Four Hundred Twelve Screens From St. Martin's Lane",
            "location_id": "loc_duke_of_yorks_stalls",
            "in_world_timestamp": "2027-10-28T21:40:00Z",
            "in_world_day_label": "Thursday, Oct 28, 2027 - 10:40 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 55 minutes",
            "calendar_check": "Advances monotonically +13h55m from Beat 238 (2027-10-28T07:45:00Z) to Thu Oct 28 21:40:00Z (10:40 PM BST); St. Martin's Lane marquee verified.",
            "why_cut_here": "Pays off Oct 28's first-mover Clean-Glass broadcast across 412 cinemas (94% northern UK turnout, £110K cleared for Alistair, £38K of £90K verified for NT's Youth Access Fund, Imogen's Manchester mother moving Daniel honestly) AND drops Cavendish's Nov 12 Court of Appeal brief targeting Lyttelton's Nov 11 £160K balance specifically!",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "The cross-Thames coalition proves unmoving brass-pinned wide cinema works across 412 screens while Cavendish's Nov 12 Court of Appeal brief singles out South Bank's Nov 11 £160K capture",
                    "what_if_they_fail": "Court of Appeal freezes Lyttelton's £160K balance on Nov 12, triggering St. Mark's Nov 15 closing notice AND collapsing NT's £90K youth fund",
                    "why_now": "Oct 28 just cleared Alistair privately, leaving South Bank exposed alone on Nov 11, Nov 12, and Nov 15",
                },
                "value_charge_flip": "clean_glass_proof: theoretical -> proven_triumph_yet_lyttelton_isolated_for_nov_12_appeal",
                "active_opposition_and_clock": "Martin Cavendish's Nov 12 Court of Appeal brief targeting Lyttelton's £160K + £52K youth-fund shortfall due Nov 15",
                "someone_behaves_badly": None,
            },
            "core_problem": "Duke of York's Oct 28 broadcast proves brass-pinned wide cinema works triumphantly across 412 screens, yet Alistair's private Chancery clearance leaves South Bank's public-subsidy and Broadway bridge isolated as Cavendish's sole Nov 12 Court of Appeal target.",
            "pressure_and_dilemma": "Carry every artistic, union, Broadway, and youth-education stake straight onto Lyttelton's Sitka spruce for the final 13-day sprint into November 11, 12, and 15.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone stands steady beside Julian outside St. Martin's Lane after Lyttelton's unrecorded bows."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Cavendish targets the Co-Op's Broadway-South Bank bridge as commercial cross-subsidization in his Nov 12 appeal."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "December South Bank extension sits £52,000 away with 18 days to Nov 15."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Imogen showing Daniel her Manchester mother's £12 HOME cinema stub visibly moves him without coercing his veto."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "14 Covent Garden actors locked perpetual residuals across 412 screens; Cavendish now aims at Lyttelton on Nov 12."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Nov 12 Court of Appeal directly threatens Lyttelton's Nov 11 £160K wire needed before Martha's Nov 15 closing docket."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "firing", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Gate One (Duke of York's Oct 28 £110K) PASSED spotless; Gate Two (Lyttelton Nov 11 £160K) stands directly in Cavendish's appellate crosshairs."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "£24K regional cinema receipts + £14K craft matinees = £38K verified of £90K; £52K left before Nov 15!"},
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": ["Duke of York's cleared £110K across 412 cinemas at 16.1 dB with triumphant European press", "Cavendish's Nov 12 Court of Appeal brief bypasses Covent Garden to attack South Bank's Nov 11 £160K capture directly"],
                    "falsely_believes": ["South Bank will have to fight Nov 12 entirely without Covent Garden's commercial exposure"],
                    "hides": ["Genuine, unsentimental respect for Nadia Patel and Clive Henshaw delivering a historic unmoving wide broadcast"],
                    "must_not_know": ["How Priya and Kenneth will counter Cavendish's public-subsidy argument in the Season 4 Finale"],
                    "nested_tom": ["Alistair believes handing Priya the brief tonight instead of waiting till Monday keeps his clean sporting balance with Julian intact"],
                },
                "npc_daniel": {
                    "knows": ["Clive kept wide glass completely immobile at 16.1 dB across 412 cinemas", "Imogen's mother watched live at Manchester HOME for £12", "Cavendish's Nov 12 appeal aims straight at Lyttelton's Nov 11 £160K wire"],
                    "falsely_believes": ["He can wait until Nov 10 final tech to make his final inner peace with Nov 11's camera"],
                    "hides": ["Deep, startled emotion seeing Imogen's mother beaming in Manchester rain without a single close-up theft"],
                    "must_not_know": ["What exact technical or legal crucible will test his single veto during Season 4 Finale"],
                    "nested_tom": ["Daniel believes Clive finally earned his trust when he pulled that motorized pan-head cable Monday"],
                },
            },
            "cause_and_effect": "Beat 238 opened Oct 28 under Nov 12's appellate cloud -> Because of that, Duke of York's 412-cinema broadcast clears Alistair's £110K and £24K for NT's schools (£38K of £90K), moves Daniel via Imogen's Manchester photo, and exposes Cavendish's Nov 12 brief targeting Lyttelton alone -> Irreversible consequence: the Co-Op convenes Friday at 5:15 PM on Lyttelton's spruce to launch the Season 4 Finale countdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Throws his arms around Clive declaring he loves cinema now.",
                    "original_chosen_reaction": "Stares quietly at Imogen's mother in Manchester rain, thanks Clive gruffly for Monday's hex wrench, and immediately adds he is still keeping his single veto live.",
                    "new_light_reframe": "Honors Daniel's prickly artistic honesty while showing real earned growth.",
                    "voice_fingerprint_check": "Gruff gratitude paired with stubborn playwright boundary belongs uniquely to Daniel.",
                },
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Laughs cruelly leaving South Bank to die.",
                    "original_chosen_reaction": "Savors his Oct 28 European crown openly in front of Hannah Doyle AND hands Priya Cavendish's appellate brief immediately rather than stalling till Monday.",
                    "new_light_reframe": "Keeps Alistair razor-sharp, proud, and cleanly sporting to the bone.",
                    "voice_fingerprint_check": "Polished Mayfair triumph paired with instant legal precision belongs only to Alistair Finch.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed exhilaration watching a rival's triumph prove their own brass-pinned glass right across 412 screens.",
                    "whole_life_pressure": "13 days to Nov 11 capture, 14 days to Nov 12 Court of Appeal, 17 days to Nov 15 double deadline.",
                    "sensory_perceptions": {
                        "sight": "Blazing St. Martin's Lane marquee lights reflecting off rain-dark pavement and Imogen's glowing screen.",
                        "hearing": "Northern cinema totals rolling out in Clive's buoyant voice over Covent Garden street chatter.",
                        "touch_and_kinesthetics": "Cool damp air against his wool collar beside Simone's steady shoulder.",
                        "smell": "Autumn rain, warm theatre lobby wood, and faint espresso.",
                        "taste": "Clean night mist.",
                    },
                    "triggered_memories": ["Beat 203 watching wide Lens One freeze Simone silent in Lyttelton's empty stalls."],
                    "emotions": {"surface_emotion": "generous_unsentimental_command", "hidden_underlying_emotion": "fierce_focus_on_cavendishs_nov_12_brief"},
                    "needs": ["Unite all five leads, Daniel, Martha, Greg, Harriet, and Priya tomorrow at 5:15 PM for the final countdown"],
                    "intentions": "Convene the full Co-Op on Lyttelton's spruce at 5:15 PM Friday.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Ancient purist armor cracking open not from producer pressure, but from seeing Imogen's mother smiling in Manchester rain.",
                    "whole_life_pressure": "Seven days left before his three-week unrecorded sanctuary completes Thursday Nov 4.",
                    "sensory_perceptions": {
                        "sight": "Imogen's mother beaming in a rain jacket holding a £12 HOME ticket stub.",
                        "hearing": "Clive reporting zero zoom and zero pan across 412 cinemas.",
                        "touch_and_kinesthetics": "Capped red pen warm inside his coat pocket.",
                        "smell": "Rain-washed London pavement.",
                        "taste": "Cool autumn air.",
                    },
                    "triggered_memories": ["Beat 196 when Imogen first fought him across the Lyttelton green-room oak for Manchester seats."],
                    "emotions": {"surface_emotion": "gruff_honest_gratitude", "hidden_underlying_emotion": "quiet_awe_that_fixed_brass_glass_actually_honored_the_room"},
                    "needs": ["Keep his veto sharp in case Cavendish tries forcing a technical compromise before Nov 11"],
                    "intentions": "Read Cavendish's appellate brief with Priya tomorrow morning before 5:15 PM.",
                    "internal_monologue": "Twelve pounds in Manchester rain, and not a single close-up stole an actor's breath. Maybe fixed brass really can hold a live room honest.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp relief seeing Oct 28 prove Clean-Glass cinema works, tempered instantly by Nov 12's appellate threat to St. Mark.",
                    "whole_life_pressure": "St. Mark Week 43 sitting strong at 91.4% ahead of weekend matinees.",
                    "sensory_perceptions": {"sight": "91.4% Broadway box-office screen glowing beside Julian's late-afternoon London text.", "hearing": "Evening curtain music warming faintly from St. Mark's mainstage.", "touch_and_kinesthetics": "Fountain pen resting beside her Nov 15 closing docket folder.", "smell": "Manhattan coffee and Playbill paper.", "taste": "Warm espresso."},
                    "triggered_memories": ["Beat 217 slapping her Nov 15 closing warning onto the docket in rainy October dread."],
                    "emotions": {"surface_emotion": "razor_manhattan_readiness", "hidden_underlying_emotion": "fierce_hope_that_nov_11_finally_buries_nov_15_forever"},
                    "needs": ["Dial into Friday 5:15 PM London / 12:15 PM New York with Greg Okafor and Naomi Delgado"],
                    "intentions": "Keep St. Mark locked above 91% and ready to clear Nov 15 the second £160K settles.",
                    "internal_monologue": "Four hundred twelve cinemas proved the glass works. Now beat Cavendish on November twelfth and let me shred this closing docket forever.",
                    "offscreen_activity": "Confirms St. Mark's 91.4% Week 43 advance with Greg Okafor and schedules Friday 12:15 PM EDT / 5:15 PM BST link.",
                },
            ],
        },
        "screenplay_beat": {"script": script239},
        "player_handoff": {
            "active_dilemma": "Duke of York's Oct 28 broadcast triumphed across 412 cinemas (clearing £110K and raising NT's Youth Fund to £38K of £90K), yet Martin Cavendish's Nov 12 Court of Appeal brief now isolates Lyttelton's Nov 11 £160K capture and St. Mark's Nov 15 survival.",
            "prompt": "Convene the Season 4 Act III climax and Season 4 Finale launchpad on Friday afternoon, October 29, at 5:15 PM on Lyttelton's Sitka spruce with all five leads, Daniel, Claire, Tessa, Harriet, Ewan, Clive, Priya, Gareth, Kenneth, Martha, Greg, and Naomi on screen.",
        },
    }

    # =========================================================================
    # BEAT 240: Fri Oct 29, 2027 - 16:15:00Z (+18h35m from Beat 239; 5:15 PM BST / 12:15 PM EDT)
    # National Theatre South Bank, Lyttelton Stage.
    # SEASON 4 ACT III CLIFFHANGER -> SEASON 4 FINALE LAUNCHPAD (CHUNK 18, BEATS 241-256)!
    # All 8 active triggers & every Season 4 Finale clock converge on Ewan's Sitka spruce:
    # 1. 6 days to Nov 4 (Daniel's 3-week unrecorded sanctuary completes) /
    #    13 days to Thu Nov 11 (Lyttelton's single Clean-Glass capture across 450+ cinemas,
    #    £160K independent Chancery/Nordic balance, Daniel & 5 leads' single vetoes still LIVE!).
    # 2. 14 days to Fri Nov 12 (Court of Appeal showdown vs. Martin Cavendish KC attacking
    #    South Bank's public-subsidy & Broadway winter bridge).
    # 3. 17 days to Mon Nov 15 (Double Transatlantic Deadline: retiring Martha's St. Mark
    #    closing docket with Broadway at 91.4% post-Clause-Four thaw + closing the final £52K
    #    of NT's £90K Youth Access Fund via two more £15 craft matinees & Nov 11 cinemas to
    #    lock December's South Bank extension!).
    # =========================================================================
    p240 = (
        "Eighteen hours and thirty-five minutes later on Friday afternoon, October 29, at five-fifteen PM on Ewan MacAllister's Sitka spruce deck "
        "at Lyttelton beside Beat One's worn white spike tape, Callum's sideways chair, Ewan's flush eighty-six-second knee ramp, "
        "and Ewan's twin machined brass focus-lock pin and base-lock dowel resting cleanly atop Gareth Price's open Equity ledger, "
        "I stand empty-handed facing Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Tessa Byrne, Harriet Benton, "
        "Ewan, Clive Henshaw, Priya Subramanian, and Kenneth Hargrave while Martha Rosen and Greg Okafor connect live from St. Mark "
        "beside Naomi Delgado calling briefly from her sold-out Chicago storefront. "
        "Listening as Martha confirms Broadway holds ninety-one-point-four percent post-Clause-Four thaw yet keeps November fifteenth live until our final wire clears, "
        "Harriet reports thirty-eight thousand verified with fifty-two thousand left for South Bank's schools and December extension, "
        "Priya outlines our November twelfth Court of Appeal brief, and Daniel lays his open palm straight onto Beat One's white spike tape keeping his November eleventh single veto razor-live, "
        "I lock all three continents and every ticking clock cleanly onto the Season Four Finale runway: "
        "\"Read every clock standing on Ewan's spruce at five-fifteen PM with zero illusions left. "
        "Six days until November fourth completes Daniel's three unrecorded weeks; thirteen days until November eleventh puts five sovereign leads "
        "inside one unmoving brass-pinned wide frame across four hundred fifty cinemas to clear our one-hundred-sixty-thousand Chancery audit, "
        "with Daniel's and all five actors' single vetoes staying live straight to blackout. "
        "Fourteen days until November twelfth when Priya meets Cavendish in the Court of Appeal to lock Equity residuals into British law. "
        "And seventeen days until November fifteenth when we bury St. Mark's closing docket AND close the last fifty-two thousand pounds for South Bank's schools and December's extension. "
        "Zero tricks, zero buyouts, two brass pins holding glass still: Claire, call half-hour, and let us finish what started on white spike tape a year ago.\""
    )

    script240 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - LATE AFTERNOON",
        "",
        "5:15 PM BST / 12:15 PM EDT. Work-lamps warm Ewan's Sitka spruce, Beat 1's white spike tape, Callum's chair, the flush 86-second ramp, and both machined brass pins atop Gareth's ledger. The London company faces Martha, Greg, and Naomi live on screen.",
        "",
        "MARTHA (ON SCREEN)",
        "Week Forty-Three at St. Mark holds ninety-one-point-four percent with Clause Four thawed! Still, my November fifteenth closing docket stays on my desk until Lyttelton clears its independent one-hundred-sixty-thousand wire on November eleventh!",
        "",
        "HARRIET",
        "And South Bank's Youth Access Fund sits at thirty-eight thousand verified of ninety thousand, leaving fifty-two thousand across our final two craft matinees and November eleventh's four hundred fifty cinemas before November fifteenth five PM!",
        "",
        "PRIYA",
        "Equity UK's respondent skeleton is filed for Friday November twelfth at the Court of Appeal! Kenneth Hargrave and Sir Malcolm sign sworn public-trust affidavits backing our open-ledger guild model Monday!",
        "",
        "NAOMI (ON SCREEN)",
        "Four hundred fifty screens, including Chicago's Music Box booking November eleventh! Hold that spruce ramp smooth, Rafael, and tear it up, Imogen!",
        "",
        "Daniel lays his open palm flat against Beat 1's white spike tape beside Ewan's brass pins.",
        "",
        "DANIEL",
        "Six days until my three unrecorded weeks finish clean. Seeing Imogen's mother outside Manchester HOME shook me, Clive. Still, if one decibel breaks eighteen or one appellate lawyer tries softening a pause, my veto pen kills the broadcast dead.",
        "",
        "IMOGEN",
        "Fair steel, Daniel! Fifty-two thousand left for twelve schools and four hundred fifty screens waiting!",
        "",
        "JULIAN",
        f"""Read every clock standing on Ewan's spruce at five-fifteen PM with zero illusions left. Six days until November fourth completes Daniel's three unrecorded weeks; thirteen days until November eleventh puts five sovereign leads inside one unmoving brass-pinned wide frame across four hundred fifty cinemas to clear our one-hundred-sixty-thousand Chancery audit, with Daniel's and all five actors' single vetoes staying live straight to blackout. Fourteen days until November twelfth when Priya meets Cavendish in the Court of Appeal to lock Equity residuals into British law. And seventeen days until November fifteenth when we bury St. Mark's closing docket AND close the last fifty-two thousand pounds for South Bank's schools and December's extension. Zero tricks, zero buyouts, two brass pins holding glass still: Claire, call half-hour, and let us finish what started on white spike tape a year ago. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "loc_lyttelton_stage", "emotional": "poised_finale_runway_command -> razor_season_4_finale_runway_resolve"}, "Julian locked all three converging clocks (Nov 11 capture, Nov 12 Court of Appeal, Nov 15 double solvency/youth cutoff) onto Lyttelton's Sitka spruce entering the Season 4 Finale")}""",
        "",
        "CLAIRE (OVER HEADSET)",
        "Five-twenty-two PM! Thirteen days to November eleventh, fourteen to the Court of Appeal, seventeen to November fifteenth! Places for Week Three on live Scottish spruce, company!",
        "",
        "FADE OUT.",
    ])

    beat240 = {
        "turn_metadata": {
            "beat_id": 240,
            "scene_title": "Thirteen Days to Both Clocks",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-10-29T16:15:00Z",
            "in_world_day_label": "Friday, Oct 29, 2027 - 05:15 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 35 minutes",
            "calendar_check": "Advances monotonically +18h35m from Beat 239 (2027-10-28T21:40:00Z) to Fri Oct 29 16:15:00Z (5:15 PM BST / 12:15 PM EDT); Season 4 Act III finale runway verified.",
            "why_cut_here": "Locks every single Season 4 Finale stake (Nov 4 unrecorded milestone, Nov 11 £160K brass-pinned capture across 450 cinemas with Daniel's live single veto, Nov 12 Court of Appeal vs. Cavendish, Nov 15 Broadway closing docket & final £52K NT youth fund) razor-sharp on Ewan's Sitka spruce without prematurely resolving Season 4's climax!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The entire Transatlantic Co-Op wants to clear Nov 11's independent £160K Clean-Glass capture, defeat Cavendish's Nov 12 Court of Appeal strike, and bury both Nov 15 deadlines without sacrificing live craft or actor residuals",
                    "what_if_they_fail": "Cavendish freezes £160K on Nov 12, closing St. Mark Broadway on Nov 15 and cancelling NT's December extension over the remaining £52K youth shortfall",
                    "why_now": "13 days to Nov 11, 14 days to Nov 12 Court of Appeal, and 17 days to Nov 15 double reckoning",
                },
                "value_charge_flip": "season_4_act_3_exit: fragmented_defensive_siege -> unified_all_in_finale_gauntlet",
                "active_opposition_and_clock": "Nov 11 independent £160K Clean-Glass audit + Nov 12 Court of Appeal + Nov 15 Broadway closing docket & £52K youth-endowment cutoff",
                "someone_behaves_badly": None,
            },
            "core_problem": "Fourteen days separate a year-long independent theatrical revolution from either permanent transatlantic permanence across 450 cinemas and two unions, or an appellate freeze that collapses both November 15 deadlines simultaneously.",
            "pressure_and_dilemma": "Deliver an uncompromised, unedited brass-pinned November 11 capture honoring Daniel's live veto and five sovereign leads while standing unbent before the Court of Appeal 24 hours later.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Julian and Simone enter Season 4 Finale wholly aligned offstage and onstage."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Clause Four thawed cleanly; St. Mark holds 91.4% entering Week 43 as Co-Op open-ledger governance enters the Court of Appeal."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Lyttelton's December extension hinges on clearing the final £52K youth fund before Nov 15."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads hold equal single-veto and equal perpetual residual parity entering Nov 11's 450-cinema capture."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Priya's TULRCA labor immunity faces Martin Cavendish KC in the Court of Appeal on Fri Nov 12."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Nov 15 St. Mark closing docket remains live until Nov 11's £160K clears Barclays free of appellate freeze."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "firing", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Gate One (Oct 28 £110K) cleared; Gate Two (Lyttelton Nov 11 £160K) sits 13 days away under live five-lead and playwright single-veto rules."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "£38,000 verified of £90,000; final £52,000 due before Nov 15 5:00 PM via two remaining £15 craft matinees and Nov 11's 450 cinemas."},
            ],
            "who_knows_what": {
                "npc_priya": {
                    "knows": ["Equity UK's respondent skeleton is filed for Nov 12 Court of Appeal", "Kenneth Hargrave and Sir Malcolm are signing public-trust affidavits backing the Co-Op's non-cartel structure Monday"],
                    "falsely_believes": ["Cavendish's appellate brief relies purely on legal policy arguments already previewed in Chancery"],
                    "hides": ["Fierce solicitor's determination to turn Nov 12 into permanent binding UK appellate precedent for every working performer"],
                    "must_not_know": ["What final last-week commercial or technical curveball will hit between Nov 4 and Nov 12 in Season 4 Finale"],
                    "nested_tom": ["Priya believes Alistair Finch handing over the brief last night proves Mayfair secretly hopes TULRCA holds for Europe's sake too"],
                },
                "npc_harriet": {
                    "knows": ["£38,000 is verified of £90,000 toward NT's Youth Access Fund with £52,000 remaining before Nov 15", "450 cinemas including Chicago's Music Box are booked for Nov 11"],
                    "falsely_believes": ["Clearing Nov 11 and Nov 12 cleanly will guarantee smooth sailing through December's final bows"],
                    "hides": ["Deep quiet gratitude that she refused Thames Broadcast's Sunday night bribe when it mattered most"],
                    "must_not_know": ["What unexpected human or live-stage crucible awaits on November 11 capture night"],
                    "nested_tom": ["Harriet believes her Finance Chair has quietly started admiring Imogen Adeyemi's regional ticket arithmetic"],
                },
                "npc_naomi": {
                    "knows": ["Chicago's Music Box booked a transatlantic November 11 Clean-Glass screening", "St. Mark thawed Clause Four cleanly and holds 91.4%"],
                    "falsely_believes": ["Her transatlantic connection to the Co-Op is purely celebratory from Chicago now"],
                    "hides": ["Warm fierce pride seeing her old white spike tape reach 450 screens across two continents"],
                    "must_not_know": ["How directly Chicago's transatlantic night will echo Beat 1's anniversary in Season 4 Finale"],
                    "nested_tom": ["Naomi believes Imogen Adeyemi has made the fifth seat entirely her own without a trace of imitation"],
                },
            },
            "cause_and_effect": "Beat 239 proved 412-cinema brass-pinned Clean-Glass works and exposed Cavendish's Nov 12 Court of Appeal targeting Lyttelton -> Because of that, all five leads, Daniel, Priya, Harriet, Martha, Greg, and Naomi lock onto the exact 13/14/17-day countdown on Lyttelton's spruce -> Irreversible consequence: the Season 4 Finale runway launches at maximum convergence with all 8 active triggers live.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Surrenders his single veto in a tearful embrace.",
                    "original_chosen_reaction": "Places his palm flat on Beat 1's white spike tape, admits Manchester HOME shook him, and keeps his single-veto pen armed straight to Nov 11 blackout.",
                    "new_light_reframe": "Preserves genuine artistic suspense entering the Season 4 Finale.",
                    "voice_fingerprint_check": "Tactile reverence for the floor paired with unyielding textual steel belongs only to Daniel.",
                },
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Offers a sentimental goodbye speech from Chicago.",
                    "original_chosen_reaction": "Drops the sharp news that Chicago's Music Box just booked a transatlantic Nov 11 screening and ribs Rafael about keeping Ewan's spruce ramp smooth.",
                    "new_light_reframe": "Extends the Co-Op's living craft organically across Chicago, New York, and London.",
                    "voice_fingerprint_check": "Brisk Chicago warmth and unsentimental peer teasing belong uniquely to Naomi Delgado.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total integration of strategist mind and unarmed craft trust almost exactly one full year after Beat 1.",
                    "whole_life_pressure": "Three converging November clocks (11, 12, 15) determining the permanent future of both houses and British broadcast residuals.",
                    "sensory_perceptions": {
                        "sight": "Ewan's twin gleaming brass lock pins resting beside Beat 1's worn white spike tape and Callum's sideways chair.",
                        "hearing": "Naomi's warm Chicago laugh blending with Martha's crisp Manhattan cadence over the house speaker.",
                        "touch_and_kinesthetics": "Empty hands relaxed at his sides on kiln-dried Sitka spruce.",
                        "smell": "Scottish spruce, programme ink, and autumn river air.",
                        "taste": "Clean stage air.",
                    },
                    "triggered_memories": ["Beat 1's November 4, 2026 brass click nearly one full year ago to the week."],
                    "emotions": {"surface_emotion": "serene_unflinching_command", "hidden_underlying_emotion": "quiet_awe_approaching_the_one_year_anniversary_of_white_spike_tape"},
                    "needs": ["Carry all five leads, Daniel, Priya, Harriet, and Martha cleanly through November 11, 12, and 15"],
                    "intentions": "Step quietly back to the rear sound rail as Claire calls half-hour for Week Three.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Respect for Manchester audiences balancing delicately against fierce protection of his live room.",
                    "whole_life_pressure": "Six days until his three-week unrecorded sanctuary finishes on November 4.",
                    "sensory_perceptions": {
                        "sight": "Worn white spike tape smooth beneath his open hand beside Ewan's twin brass pins.",
                        "hearing": "Imogen's fierce northern steel backing his exact line.",
                        "touch_and_kinesthetics": "Warm Sitka spruce grain pressing lightly against his palm.",
                        "smell": "Spruce resin and stage dust.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Beat 1 snapping his red pen in Row Four nearly one full year ago."],
                    "emotions": {"surface_emotion": "austere_honest_readiness", "hidden_underlying_emotion": "deep_pride_in_the_company_they_forged_together"},
                    "needs": ["Guard every decibel and every pause straight into November 11 blackout"],
                    "intentions": "Inspect Ewan's Lyttelton wool baffle mounts with Clive after Nov 4's final unrecorded night.",
                    "internal_monologue": "One year since Row Four, four hundred fifty screens waiting, and nobody owns a single second of my silence unless the brass holds true.",
                },
                {
                    "character_id": "npc_imogen",
                    "entity_type": "human",
                    "unconscious_effects": "Electric working-class momentum driving the final £52,000 push for twelve schools.",
                    "whole_life_pressure": "Her mum already bought six £12 Manchester HOME tickets for Nov 11 for her whole hospital ward.",
                    "sensory_perceptions": {
                        "sight": "Naomi grinning on the transatlantic monitor from Chicago.",
                        "hearing": "Claire calling places for Week Three across the glowing spruce.",
                        "touch_and_kinesthetics": "Steel tea flask tucked securely under her arm.",
                        "smell": "Warm spruce and fresh tea.",
                        "taste": "Yorkshire tea.",
                    },
                    "triggered_memories": ["Beat 195 stepping onto white spike tape refusing to do Naomi Delgado karaoke."],
                    "emotions": {"surface_emotion": "fierce_joyful_steel", "hidden_underlying_emotion": "deep_belonging_inside_the_five_seat_ensemble"},
                    "needs": ["Close the final £52K youth fund and deliver the performance of her life on November 11"],
                    "intentions": "Take her Week Three mark beside Simone, Rafael, Hannah, and Callum.",
                    "internal_monologue": "Six hospital cleaners from Salford sitting in Manchester HOME on November eleventh, and twelve state schools funded off honest tickets. Bring on November.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Mayfair satisfaction watching European box office climb after Oct 28's triumph.",
                    "whole_life_pressure": "Counting Nordic's £110,000 balance wire clearing Monday while eyeing Cavendish's Nov 12 appeal.",
                    "sensory_perceptions": {"sight": "European cinema rave reviews stacked beside his brass desk lamp in Curzon Street.", "hearing": "Quiet autumn rain outside Mayfair glass.", "touch_and_kinesthetics": "Smooth fountain nib signing Covent Garden residual statements.", "smell": "Cedar wood and fresh print.", "taste": "Dry Earl Grey."},
                    "triggered_memories": ["Handing Priya Martin Cavendish's appellate brief beneath St. Martin's Lane marquee lights last night."],
                    "emotions": {"surface_emotion": "urbane_triumphant_watchfulness", "hidden_underlying_emotion": "quiet_hope_south_bank_survives_nov_12_so_european_clean_glass_thrives"},
                    "needs": ["Keep Covent Garden insulated while watching whether Julian beats Cavendish at the Court of Appeal"],
                    "intentions": "Attend Lyttelton's November 11 capture night quietly from a paid stalls seat to witness the rival half of the double bill.",
                    "internal_monologue": "My hundred and ten thousand clears Monday. Let us see whether Julian Kaczmarek clears November eleventh, twelfth, and fifteenth without blinking.",
                    "offscreen_activity": "Reviews glowing European Clean-Glass cinema press in Curzon Street and quietly books a single paid stalls ticket for Lyttelton's November 11 night.",
                },
            ],
        },
        "screenplay_beat": {"script": script240},
        "player_handoff": {
            "active_dilemma": "SEASON 4 ACT III CLIFFHANGER (BEAT 240, 240 CUMULATIVE BEATS): Thirteen days remain until Lyttelton's single brass-pinned Nov 11 Clean-Glass capture across 450 cinemas (£160K independent Chancery audit with Daniel's and all five leads' single vetoes live), fourteen days until Fri Nov 12's Court of Appeal showdown against Martin Cavendish KC, and seventeen days until Mon Nov 15's double reckoning (burying St. Mark Broadway's closing docket at 91.4% AND closing the final £52,000 of NT's £90,000 Youth Access Fund for December's extension)!",
            "prompt": "Launch the Season 4 Finale (Chunk 18, Beats 241-256) from the Nov 4 one-year anniversary of Beat 1's white spike tape through Lyttelton's Nov 11 Clean-Glass capture, Nov 12's Court of Appeal judgment, and Nov 15's transatlantic solvency & youth-endowment resolution!",
        },
    }

    return [(p237, beat237), (p238, beat238), (p239, beat239), (p240, beat240)]


def build_chunk_17_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        build_chunk_17_part_a()
        + build_chunk_17_part_b()
        + build_chunk_17_part_c()
        + build_chunk_17_part_d()
    )


def append_curated_chunk_17_qa(qa_path: Path) -> int:
    """Append high-signal Beat 1->240 cross-season multi-hop, legal/union, and Season 4 Act III QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "opening_night_unrecorded_triumph_and_high_court_unsealing",
            "target_entity": "trg_south_bank_autumn_repertory_transfer",
            "evidence_beats": [1, 56, 223, 224, 225, 226, 227, 231],
            "question": "Trace Lyttelton's Opening Week box-office progression from Beat 224 through Beat 231 against National Theatre Finance's 94.0% floor, and explain how the 10:15 PM Oct 14 unsealing of Thames Broadcast's High Court writ exposed the UK TULRCA/Albany labor-exemption vs. producer-cartel fault line.",
            "ground_truth": {
                "opening_week_and_writ": "Entering Oct 14 Opening Night at 93.8% (Beat 224), all five leads played completely unrecorded on Ewan MacAllister's flush Sitka spruce ramp through Claire's 86-second Amber Nine crossfade and 9 unbroken seconds of stillness across 890 seats (Beat 225), selling 100% that night to nudge Opening Week to 93.9% (0.1% shy of NT Finance's 94.0% floor). At 10:20 PM (Beat 226), Priya Subramanian unsealed Thames Broadcast Holdings' High Court Chancery Competition Act Chapter I cartel and tortious-interference writ seeking to freeze Nordic's £360K deal and Barclays' £90K Broadway deposit; she explained that UK TULRCA/Albany statutory labor immunity shields Equity UK's perpetual residual collective bargaining UNLESS Thames Broadcast proves South Bank and Alistair Finch conspired as commercial producers. Morning 5-star reviews from Robert Gallagher drove Lyttelton straight past 94.0% to 94.6% Friday (Beat 227) and a final certified 95.1% Opening Week close Sunday (Beat 231), permanently satisfying Condition One of trg_broadway_clause_four_winter_bridge.",
            },
        },
        {
            "category": "finch_160k_exit_calculus_and_clive_sept_29_discovery_crisis",
            "target_entity": "npc_alistair",
            "evidence_beats": [90, 100, 102, 203, 215, 219, 227, 229, 230],
            "question": "Why did Alistair Finch tear up Thames Broadcast's 8:00 AM £160,000 private exit offer in Beat 227 instead of abandoning Equity UK, and how did Finch unexpectedly stabilize the Chancery coalition when Thames Broadcast subpoenaed Clive Henshaw's September 29 midnight email in Beats 229-230?",
            "ground_truth": {
                "finch_and_clive_chronology": "At 11:30 AM Friday Oct 15 in Duke of York's Dress Circle Bar (Beat 227), Alistair Finch weighed Thames Broadcast's £160K private exit memo against £120K in adverse Chancery cost exposure; because Kenneth Hargrave's Schedule Nine bar and Nadia Patel's 13-to-1 Equity ballot still blocked any non-residual stream even if Finch exited Nordic, taking £160K left him with zero European cinema distribution. With Equity UK carrying primary statutory defense costs and Julian agreeing to place unedited Oct 11 notes in the bundle, Finch tore up the £160K memo to protect his Oct 28 400-cinema crown under oath. When Thames Broadcast subpoenaed Clive Henshaw's frustrated Sept 29 midnight Copenhagen email about squeezing Thames Broadcast out of London (Beats 229-230), Clive snapped defensively and Hannah suspected Finch would bolt; instead, Finch backed strict Chancery full-disclosure discipline alongside Julian (echoing Beat 102's Entry 02-B daylight play), volunteering the unedited email inside their own bundle beside Gareth's Oct 5 5:00 PM minutes to prove six full calendar days separated Clive's solo rant from any cross-Thames contact.",
            },
        },
        {
            "category": "rolls_building_chancery_ruling_ringfence_and_nt_90k_youth_loss",
            "target_entity": "trg_chancery_ringfence_capture_audit",
            "evidence_beats": [176, 191, 196, 212, 231, 232, 233, 234],
            "question": "Detail Mr. Justice Henderson's Monday Oct 18 Chancery ruling in Beats 232-233, which Season 4 trigger formally retired, what exact new trigger replaced it, and how Imogen Adeyemi and Kenneth Hargrave answered Thames Broadcast's permanent £90,000 National Theatre youth-grant cancellation in Beat 234.",
            "ground_truth": {
                "chancery_and_youth_endowment": "In Chancery Courtroom 12 (Beat 232), Priya Subramanian dismantled Martin Cavendish KC's cartel and tortious-interference motion via six-day chronology, Kenneth Hargrave's Schedule Nine copyright bar, Nadia's 13-to-1 Equity ballot, and Alistair's sworn labor-pressure affidavit under TULRCA/Albany immunity. When Mr. Justice Henderson isolated Copenhagen's £360K dual-house commercial cross-conditioning as the sole remaining hook, Julian proposed volunteering a Chancery Ring-Fence Undertaking separating both houses' capture audits. At 3:15 PM (Beat 233), Henderson dismissed the freeze, upheld Equity's residual standard, and protected Barclays' £90,000 deposit, formally retiring trg_live_capture_broadcast_rights_dilemma and planting trg_chancery_ringfence_capture_audit (ring-fencing Duke of York's Oct 28 £110K balance independently from Lyttelton's Nov 11 £160K balance). Immediately outside Courtroom 12, Cavendish delivered Thames Broadcast's permanent cancellation of NT's £90,000 winter youth-education grants; when NT Finance gave Harriet until Nov 15 to replace it or lose December's extension (Beat 234), Imogen Adeyemi (backed by Kenneth waiving hall fees under 1972 precedent) led trg_south_bank_youth_endowment_pledge dedicating 100% of Co-Op UK £12 regional cinema producer shares plus four £15 public craft matinees into NT's Youth Access Fund without touching residuals or Broadway payroll.",
            },
        },
        {
            "category": "clause_four_week_42_thaw_and_covent_garden_panhead_restraint",
            "target_entity": "npc_clive",
            "evidence_beats": [126, 202, 203, 217, 231, 235, 236],
            "question": "How did St. Mark Broadway officially thaw Clause Four across Beats 231 and 235, and how did Julian honor Justice Henderson's Chancery Ring-Fence when Ewan MacAllister caught Alistair Finch's motorized pan-head loophole at Duke of York's in Beats 235-236?",
            "ground_truth": {
                "thaw_and_panhead": "After Weeks 39 (89.7%) and 40 (89.8%) fired Clause Four's automatic zero-fee freeze (Beat 217), St. Mark's resident Broadway cast closed Week 41 at 91.2% (Beat 231) and Week 42 at 91.6% (Beat 235) with zero discount codes, officially thawing Julian's and Martha's fees effective Monday Oct 25 9:00 AM (though Martha kept St. Mark's Nov 15 closing docket live until Nov 11's £160K clears). That same Sunday night, Ewan discovered Finch's lighting contractor bolted a 16.2 dB motorized horizontal pan-head under Clive's tripod, leaving Ewan's focus pin untouched while sneaking camera movement past literal contract words. At Monday's 3:00 PM dress-circle showdown (Beat 236), Finch baited Julian to intervene and breach Justice Henderson's Ring-Fence; Julian kept his hands in his coat pockets behind the glass rail while Clive Henshaw personally unplugged the pan-head with his own hex wrench, Ewan MacAllister bolted a machined brass base-lock dowel through the tripod plate at 16.1 dB, and Nadia Patel enforced Covent Garden's 13-to-1 Equity ballot on fixed single-perspective glass, forcing Finch to yield cleanly.",
            },
        },
        {
            "category": "oct_28_first_mover_broadcast_and_season_4_finale_runway",
            "target_entity": "trg_south_bank_youth_endowment_pledge",
            "evidence_beats": [1, 196, 219, 234, 238, 239, 240],
            "question": "Summarize the exact quantitative outcomes of Duke of York's October 28 first-mover Clean-Glass broadcast in Beat 239 and map all three converging November clocks defining the Beat 240 Season 4 Finale launchpad.",
            "ground_truth": {
                "oct_28_and_finale_runway": "On Thursday Oct 28 (Beat 239), Duke of York's single brass-pinned 35mm wide frame broadcast spotless at 16.1 dB across 412 UK and European cinemas, hitting 94% capacity across northern UK screens (Manchester, Leeds, Glasgow, Belfast) at £12 a ticket. This certified Gate One of trg_chancery_ringfence_capture_audit (clearing Alistair's £110K Nordic balance), wired £24,000 in Co-Op regional cinema producer shares into NT's Youth Access Fund (combining with £14,000 from the first two £15 craft matinees to reach £38,000 verified of £90,000, leaving £52,000), and visibly moved Daniel when Imogen showed him her Manchester mother beaming outside HOME cinema. Yet Alistair handed Priya Martin Cavendish's newly served Court of Appeal brief isolating South Bank's public-subsidy and Broadway ties. Entering Season 4 Finale at Beat 240 (Fri Oct 29, 5:15 PM on Lyttelton's spruce), three converging clocks lock tight: (1) Thu Nov 11 (13 days, following Nov 4's completion of Daniel's three unrecorded weeks): Lyttelton's single brass-pinned Clean-Glass capture across 450 cinemas including Chicago's Music Box (£160K independent audit with Daniel's and all five leads' single vetoes live); (2) Fri Nov 12 (14 days): Court of Appeal hearing vs. Martin Cavendish KC; and (3) Mon Nov 15 (17 days): double transatlantic cutoff retiring St. Mark's Broadway closing docket (91.4% Week 43) AND closing the final £52,000 of NT's £90,000 Youth Access Fund to secure December's South Bank extension.",
            },
        },
        {
            "category": "offstage_parity_southwark_and_unarmed_transformation",
            "target_entity": "trg_offstage_parity_vow",
            "evidence_beats": [1, 13, 64, 189, 221, 228, 229, 236, 237, 238],
            "question": "How did Julian and Simone's two Season 4 Act III Southwark evenings (Beats 228-229 and 237-238) mirror Julian's structural evolution from Beat 1's brass click to Beat 236's silent hands-off discipline behind Covent Garden's glass rail?",
            "ground_truth": {
                "parity_evolution": "Honoring trg_offstage_parity_vow with both phones powered dark beside Beat 64's Grove Street brass key and their plain London latch key, Julian and Simone anchored Act III twice in unarmored closeness. On Friday Oct 15 (Beat 228, after Opening Night's 9 unrecorded seconds and Finch tearing up £160K), Julian admitted that staying silent at Lyttelton's rear rail gave him a deeper pride than clicking brass ever did, cutting cleanly to Saturday dawn's Sept 29 discovery crisis (Beat 229). On Wednesday Oct 27 (Beat 237, after two £15 craft matinees banked £14K and Julian kept his coat pockets zipped through Finch's Beat 236 Ring-Fence bait while Clive, Ewan, and Nadia won independently), Julian recognized aloud that watching a 25-year-old director and a Scottish carpenter carry a room without him finally dissolved his need for armor, cutting cleanly to Thursday dawn's 412-cinema and Nov 12 Court of Appeal convergence (Beat 238).",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_chunk_18_handoff_brief(handoff_path: Path) -> None:
    """Append Season 4 Finale Launchpad Brief (Chunk 18: Beats 241-256)."""
    extra = """
---

## 3. Season 4 Finale Launchpad Brief (Chunk 18: Beats 241-256: *White Spike Tape One Year On: Nov 11 Capture, Nov 12 Court of Appeal & Nov 15 Double Reckoning*)

### Season 4 Act III Settled Ledger (Beats 225-240: Closed & Irreversible)
1. **Unrecorded Opening Night Triumph & NT Finance 94.0% Clearance (Beats 225, 227, 231):** On Thu Oct 14 Opening Night, zero cameras entered Lyttelton; Rafael glided dead level across Ewan MacAllister's flush Sitka spruce ramp through Claire's 86-second Amber Nine crossfade as all five equal leads held 890 patrons through 9 unbroken seconds of unrecorded stillness (edging Opening Week to `93.9%`). Morning 5-star reviews from Robert Gallagher (and 4.5 stars for Halvorsen & Nadia Patel's Duke of York's *Hargrave*) propelled Lyttelton to **`94.6%`** Friday and **`95.1%`** Sunday close, permanently clearing NT Finance's `94.0%` floor (Condition One of `trg_broadway_clause_four_winter_bridge`).
2. **Alistair Finch's £160K Exit Calculus, Clive's Sept 29 Email & The Rolls Building Chancery Ruling (Beats 226-227, 229-233):** Unsealing Thames Broadcast Holdings' High Court Chancery Competition Act Ch. I antitrust & tortious-interference writ at 10:20 PM Oct 14 exposed UK TULRCA/*Albany* labor-exemption law vs. producer-cartel risk. On Friday Oct 15, Alistair Finch tore up Thames Broadcast's 8:00 AM `£160,000` private exit memo because Kenneth Hargrave's Schedule Nine bar and Nadia Patel's 13-to-1 ballot left him zero European cinema distribution without Nordic. When Thames Broadcast subpoenaed Clive Henshaw's frustrated Sept 29 midnight Copenhagen email, Finch and Julian volunteered the full unedited thread into their own bundle proving 6 empty calendar days separated it from Oct 5. On Mon Oct 18 before Mr. Justice Henderson, Priya Subramanian defeated Martin Cavendish KC's freeze motion and protected Barclays' cleared `£90,000` deposit; **`trg_live_capture_broadcast_rights_dilemma`** formally retired and **`trg_chancery_ringfence_capture_audit`** planted cleanly, ring-fencing Duke of York's Oct 28 (`£110K`) and Lyttelton's Nov 11 (`£160K`) into independent non-cross-conditioned audits. Immediately in the corridor, Cavendish delivered Thames Broadcast's permanent cancellation of National Theatre's **`£90,000`** winter youth-education grants.
3. **NT Youth Access Endowment, Clause Four Broadway Thaw & Covent Garden's Pan-Head Duel (Beats 234-236):** When NT Finance gave Harriet Benton until Nov 15 to replace the cancelled £90K youth grant or lose December's extension, Imogen Adeyemi and Kenneth Hargrave sparked **`trg_south_bank_youth_endowment_pledge`** (100% of Co-Op UK £12 regional cinema producer shares + four £15 public craft matinees, zero residual/payroll cuts). On Sun Oct 24, St. Mark closed Week 42 at **`91.6%`** (following Week 41's **`91.2%`**), officially **thawing Clause Four's automatic zero-fee freeze** Monday morning Oct 25 (with Week 43 holding `91.4%`, though Martha's Nov 15 closing docket remains live until Nov 11's £160K clears!). When Ewan caught Finch's contractor mounting a silent 16.2 dB motorized pan-head under Duke of York's tripod, Julian honored Justice Henderson's Chancery Ring-Fence hands-off behind the glass rail while Clive personally unplugged the pan-head, Ewan bolted a machined brass base-lock dowel through the plate at `16.1 dB`, and Nadia enforced Covent Garden's 13-to-1 Equity ballot.
4. **Oct 28 First-Mover Triumph (412 Cinemas) & The Beat 240 Season 4 Finale Runway (Beats 238-240):** On Thu Oct 28, Duke of York's unmoving wide 35mm broadcast cleared Gate One (`£110K`) spotless across **412 cinemas** (`94%` northern UK turnout at £12 a seat), wiring `£24,000` into NT's Youth Access Fund (`+£14,000` from the first two £15 craft matinees = **`£38,000` verified of `£90,000`**, leaving **`£52,000`** due Nov 15) and visibly moving Daniel via Imogen's photo of her Manchester mother outside HOME cinema. Yet Martin Cavendish KC served an expedited **Friday Nov 12 Court of Appeal brief** targeting Lyttelton's Nov 11 `£160K` capture specifically over South Bank's public-subsidy and Broadway bridge. Beat 240 closes Fri Oct 29 5:15 PM on Lyttelton's Sitka spruce facing three converging Season 4 Finale clocks: **Nov 4** (one-year anniversary of Beat 1 & completion of Daniel's 3 unrecorded weeks) -> **Thu Nov 11** (Lyttelton's single brass-pinned Clean-Glass capture across 450 cinemas including Chicago's Music Box, £160K audit, live single vetoes) -> **Fri Nov 12** (Court of Appeal showdown) -> **Mon Nov 15** (St. Mark closing docket & final £52,000 NT youth endowment cutoff)!

### Active Triggers Entering Season 4 Finale (All 8 Live & Colliding)
1. **`trg_offstage_parity_vow`** (`active`: Julian & Simone anchored in Southwark beside Beat 64's Grove Street key & London latch key, approaching Beat 1's Nov 4 one-year anniversary).
2. **`trg_transatlantic_coop_guild_charter`** (`active`: Clause Four thawed Mon Oct 25 after 91.2% + 91.6%; St. Mark holding 91.4% entering Week 43; open-ledger guild governance faces Nov 12 Court of Appeal).
3. **`trg_south_bank_autumn_repertory_transfer`** (`active`: Opening Week cleared NT Finance's 94.0% floor at 95.1% and Week 2 held 95.4%; December extension gated on Nov 15's £90K youth-grant replacement).
4. **`trg_five_seat_repertory_equal_cast_pact`** (`active`: All five leads thriving on Ewan's 86-second flush spruce ramp holding live equal single-veto and perpetual residual rights for Nov 11).
5. **`trg_cross_thames_clean_glass_union_front`** (`active`: Upheld in Chancery under UK TULRCA/*Albany* labor immunity; proven across 412 cinemas Oct 28; defended against Cavendish in Nov 12 Court of Appeal).
6. **`trg_broadway_clause_four_winter_bridge`** (`active`: Conditions 1 & 2 cleared and Clause Four thawed, yet Martha's Nov 15 closing notice stays live until Lyttelton's Nov 11 £160K clears free of appellate freeze).
7. **`trg_chancery_ringfence_capture_audit`** (`active`: Gate One Oct 28 Duke of York's £110K PASSED; Gate Two Nov 11 Lyttelton £160K independent 450-cinema audit pending in 13 days).
8. **`trg_south_bank_youth_endowment_pledge`** (`active`: £38,000 verified of £90,000; final £52,000 due before Nov 15 5:00 PM via remaining two £15 craft matinees + Nov 11's 450 regional cinemas).

### Retired in Chunk 17 (Cleanly Closed In-Scene)
- **`trg_live_capture_broadcast_rights_dilemma`** (`expired` at Beat 233: 45-day Thames Broadcast buyout dilemma permanently terminated by High Court dismissal and converted into `trg_chancery_ringfence_capture_audit`).
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_16_checkpoint()
    beats = build_chunk_17_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 17, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 17 Season 4 Act III (Beats 225-240) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=225):
        raw_blob = player_input + "\n" + json.dumps(beat_json, ensure_ascii=False)
        assert "\u2014" not in raw_blob, f"Beat {offset} contains forbidden em-dash!"
        assert "\u2013" not in raw_blob, f"Beat {offset} contains forbidden en-dash!"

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

    assert engine.beat_count == 240, f"Expected 240 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Opening Night Oct 14 stays unrecorded on Ewan's Sitka spruce ramp (9 seconds of stillness, 93.9% -> 94.6% -> 95.1% "
        "off 5-star reviews clearing NT Finance's 94.0% floor) before Priya unseals Thames Broadcast's Chancery antitrust writ. "
        "Alistair Finch tears up Thames Broadcast's £160K private exit memo to defend his Oct 28 European cinema crown under oath "
        "and joins Julian volunteering Clive's subpoenaed Sept 29 email into six-day chronology. On Oct 18 Mr. Justice Henderson "
        "upholds Equity's TULRCA/Albany labor immunity and protects Barclays' £90K, retiring trg_live_capture_broadcast_rights_dilemma "
        "into trg_chancery_ringfence_capture_audit (separating Oct 28 £110K and Nov 11 £160K), while Thames Broadcast permanently "
        "cancels NT's £90K youth grants, prompting Imogen and Kenneth's trg_south_bank_youth_endowment_pledge. St. Mark clears 91.2% "
        "and 91.6% thawing Clause Four; Clive, Ewan (brass base dowel), and Nadia kill Finch's motorized pan-head hands-off at 16.1 dB; "
        "and Oct 28's 412-cinema broadcast clears £110K and £38K of £90K youth funds as Cavendish serves a Nov 12 Court of Appeal brief "
        "isolating Lyttelton's Nov 11 capture and Nov 15's double deadline."
    )
    engine.arc_summaries.append({
        "chunk_index": 17,
        "beat_range": "225-240",
        "time_span": "2027-10-14T20:55:00Z -> 2027-10-29T16:15:00Z (14d 19h 20m across 16 sequential beats)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    em_dash_count = sp_text.count("\u2014")
    en_dash_count = sp_text.count("\u2013")
    assert em_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {em_dash_count} em-dashes!"
    assert en_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {en_dash_count} en-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_with_curated = append_curated_chunk_17_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=18,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_18_handoff.md",
    )
    append_chunk_18_handoff_brief(handoff_path)

    chunk17_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_17_beats": len(beats),
        "chunk_17_errors": total_errors,
        "chunk_17_warnings": total_warnings,
        "chunk_17_visible_words": chunk17_words,
        "chunk_17_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in beat_metrics) / len(beat_metrics), 3
        ),
        "cumulative_visible_words": cum_visible_words,
        "cumulative_total_words_with_notes": cum_total_words_with_notes,
        "full_screenplay_em_dashes": em_dash_count,
        "full_screenplay_en_dashes": en_dash_count,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "final_clock_iso": engine.clock_iso,
        "active_triggers_count": len(active_triggers),
        "active_triggers": active_triggers,
        "all_triggers_tracked_count": len(all_triggers),
        "trigger_statuses": all_triggers,
        "arc_summaries_count": len(engine.arc_summaries),
        "chronicle_word_count": len(chronicle_summary.split()),
        "chunk_17_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 17 (SEASON 4 ACT III) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
