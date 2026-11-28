#!/usr/bin/env python3
"""Build Chunk 6 (Beats 53-64, Season 1 Finale) for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 5 checkpoint (beat_count == 52,
running build_chunk_05.py first if needed), validates every beat with
validate_beat() (asserting 0 errors, 0 warnings, 350-500 visible words, and
>=80% dialogue discipline), folds all inline W/M/N state changes and conditional
triggers, retires completed Season 1 triggers while planting crisp Season 2 hooks,
appends a ~130-word Season 1 Finale chronicle summary to engine.arc_summaries,
and exports:
  - world_state.json (64 cumulative beats)
  - beats.jsonl (64 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 64 beats, zero em-dashes)
  - benchmark_qa.jsonl (240+ full-season Beat 1->64 multi-hop/trigger/state QA items)
  - chunk_07_handoff.md (Season 2 Launchpad handoff brief)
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
CHUNK5_SCRIPT = OUT_DIR / "build_chunk_05.py"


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


def ensure_chunk_05_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-52 Chunk 5 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 52:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 5 checkpoint (Beats 1-52) first...")
        subprocess.run([sys.executable, str(CHUNK5_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 52, f"Expected Chunk 5 checkpoint at beat_count==52, got {engine.beat_count}"
    return engine


def build_chunk_06_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 53-56: Critics' Preview Row Four needle, Intermission ambush, Unplugged Socket crucible, Live Act Two Climax."""

    # =========================================================================
    # BEAT 53: Tue Nov 17, 2026 - 19:52:00Z (+1 hour 7 minutes)
    # Rear standing rail of St. Mark auditorium, 8 minutes to Critics' Preview curtain.
    # Arthur Lindholm seats Robert Gallagher (401) and Hannah Doyle (402), then
    # walks up the center aisle to needle Julian publicly before five-minute call.
    # Closes stale suppressed trg_spike_tape_mirror; trg_critics_freeze_silence_oath fires.
    # =========================================================================
    p53 = (
        "I step forward one hour and seven minutes to Tuesday evening at 7:52 PM at the brass rear standing rail "
        "of St. Mark Repertory beside Daniel and Martha Rosen as five hundred sixteen patrons settle into velvet "
        "seats and Arthur Lindholm strolls deliberately back up the center aisle from row four, loud enough for "
        "nearby press to hear him needle me about London money and whether I brought a spare lighter for Act Two. "
        "Keeping both hands resting easily atop the brass rail without leaning forward or raising my voice above "
        "house murmur, I answer him evenly: "
        '"Save the lobby theater for intermission, Arthur. That lighter is sealed permanently under Greg '
        'Okafor\'s Equity stamp, the god-mic is locked inside Claire\'s flight case ten rows ahead of us, and '
        'nobody in this house needs your two-point-two million to remember how to breathe. Go take seat '
        'four-oh-three beside Hannah and Robert Gallagher before the chime cuts you off in the aisle."'
    )
    script53 = "\n".join([
        "INT. ST. MARK REPERTORY - REAR AUDITORIUM - NIGHT",
        "",
        "Chandeliers glow warm over five hundred sixteen seated patrons. Down in row four, Robert Gallagher rests a slim leather notebook on his knee beside Hannah Doyle. At the brass rear rail, Arthur Lindholm stops three feet from Julian, Martha, and Daniel.",
        "",
        "LINDHOLM",
        f"""Evening, Martha. Charming full house. Tell me honestly, Julian, with two-point-two million in London backing off the books and Robert Gallagher uncapping his fountain pen in seat four-oh-one, did you tuck a spare lighter inside that wool coat just in case Act Two starts dragging? {sc("M", "person_or_agent", "npc_lindholm", 25, {"emotional": "glacial_vindictive_precision -> suave_public_provocation"}, "Arthur Lindholm walked up the center aisle before curtain to needle Julian within earshot of press")}""",
        "",
        "Julian keeps both palms relaxed along the polished rail, never looking down toward row ten.",
        "",
        "JULIAN",
        f"""Save the lobby theater for intermission, Arthur. That lighter is sealed permanently under Greg Okafor's Equity stamp, the god-mic is locked inside Claire's flight case ten rows ahead of us, and nobody in this house needs your two-point-two million to remember how to breathe. Go take seat four-oh-three beside Hannah and Robert Gallagher before the chime cuts you off in the aisle. {sc("N", "rule_or_effect", "trg_spike_tape_mirror", 50, {"activation_status": "suppressed -> expired", "intensity_level": "retired_permanently_before_critics_curtain"}, "The old rehearsal-room Whisper-Debt Compact was permanently closed as live Critics' Preview curtain approached", trigger_id="trg_spike_tape_mirror", targets=["npc_simone", "npc_rafael"])}""",
        "",
        "Martha steps half a pace closer to the aisle, voice crisp and dangerously quiet.",
        "",
        "MARTHA",
        "You pulled London out of spite, Arthur, and then paid first-class airfare hoping a three-year-old London grudge would make Julian grab a microphone before eight o'clock.",
        "Look down at row nine. Nadia Osei just clocked you standing in our rear aisle three minutes before curtain. Take your seat before an usher escorts our former West End partner down the carpet.",
        "",
        "Lindholm glances briefly toward row nine, where Nadia Osei sits calmly with her spiral notebook open, then offers Julian one dry, unruffled nod.",
        "",
        "LINDHOLM",
        "Fair enough, Martha. I have no interest in interrupting a historic evening. Enjoy the dark from the back rail, Julian. Let us see whether pure virtue survives two hours in front of Gallagher.",
        "",
        "Lindholm glides back down the carpeted aisle toward seat 403. Overhead, the five-minute chime rings twice cleanly through the dome.",
        "",
        "DANIEL",
        f"""Notice how Hannah Doyle did not turn around once while Arthur ran his little lap up the aisle? She is already reading the Playbill billing line with both eyes open. {sc("M", "person_or_agent", "npc_hannah", 25, {"emotional": "dry_wary_composure -> keen_unsentimental_scrutiny", "knowledge_gained": "Observed equal above-the-title billing for Simone and Rafael on the Critics' Preview Playbill while seated beside Robert Gallagher"}, "Hannah Doyle studied the Playbill billing parity in Row Four without indulging Lindholm's aisle theater")}""",
        "And notice how your hands never twitched once toward row ten, Julian. Hold that exact stillness for two hours and ten minutes.",
        "",
        "CLAIRE (OVER HOUSE SPEAKERS)",
        f"""Ladies and gentlemen, please take your seats. Tonight's Critics' Preview performance of The Glass Porch begins in three minutes. {sc("W", "location", "loc_rehearsal_stage", 50, {"lighting": "dimmed_amber_70pct -> chandelier_dim_to_curtain", "atmosphere": "electric_critics_preview_hush"}, "House chandeliers began dimming for Tuesday 8:00 PM Critics' Preview curtain")}""",
        "",
        "MARTHA",
        "Three minutes. God help us all, Julian. Here come the lights.",
    ])

    beat53 = {
        "turn_metadata": {
            "beat_id": 53,
            "scene_title": "Row Four, Seats One Through Three",
            "location_id": "rear_auditorium",
            "in_world_timestamp": "2026-11-17T19:52:00Z",
            "in_world_day_label": "Tuesday, Nov 17, 2026 | 7:52 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 7 minutes",
            "calendar_check": "Advances monotonically +1h 7m from Tuesday 18:45:00Z mainstage apron to Tuesday 19:52:00Z rear auditorium standing rail, 8 minutes before Critics' Preview curtain.",
            "why_cut_here": "Launches the Season 1 Finale right inside the live pressure cooker of Critics' Preview: Lindholm makes a petty, calculated public provocation before curtain, Nadia Osei clocks him from Row Nine, Hannah Doyle ignores his game while studying equal billing, and the house lights dim under trg_critics_freeze_silence_oath.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Arthur Lindholm wants to rattle Julian into visible defensiveness within earshot of press before curtain; Julian and Martha want to hold total discipline and let the stage speak.",
                    "what_if_they_fail": "If Julian snaps back loudly or hovers near row ten, press and Gallagher read panic before the first line is spoken.",
                    "why_now": "Three minutes before the most consequential Critics' Preview curtain in St. Mark's history.",
                },
                "value_charge_flip": "pre_curtain_poise: provoked_by_financier -> held_clean_as_lights_dim",
                "active_opposition_and_clock": "Arthur Lindholm's live aisle needle + Robert Gallagher uncapping his pen in Seat 401 + 3 minutes to curtain.",
                "someone_behaves_badly": "Arthur Lindholm deliberately strolls up the center aisle before curtain to bait Julian within earshot of nearby patrons about missing London funding and a spare lighter.",
            },
            "core_problem": "IS: Lindholm is trying to turn the auditorium aisle into one last status arena before curtain. SHOULD: The director has nothing left to prove in the lobby; the work onstage must stand alone.",
            "pressure_and_dilemma": "Julian cannot escalate publicly without feeding the Svengali caricature, yet cannot let Lindholm intimidate Martha at her own back rail.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_critics_freeze_silence_oath",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Locks Julian hands-off at the rear rail with the god-mic stowed inside Claire's flight case ten rows ahead.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Armed for live Act Two climax before Robert Gallagher and Hannah Doyle.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Daniel stands beside Julian verifying the frozen Guild text goes up untouched.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Hannah Doyle reads equal above-the-title billing in Row Four while the brass lighter sits sealed at Equity.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Nadia Osei observes Lindholm's rear-aisle provocation cleanly from Row Nine.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Holds quietly offstage; Julian's calm discipline protects the zero-third-door pact.",
                },
                {
                    "trigger_id": "trg_spike_tape_mirror",
                    "status": "expired_explicitly",
                    "targets": ["npc_simone", "npc_rafael"],
                    "interaction_or_collision": "Old suppressed rehearsal whisper-debt compact formally retired as Critics' Preview begins.",
                },
            ],
            "who_knows_what": {
                "npc_lindholm": {
                    "knows": [
                        "Julian did not flinch at the rear rail and Nadia Osei clocked his aisle visit from Row Nine",
                        "Hannah Doyle remained strangely silent in Row Four instead of playing along with his aisle theater",
                    ],
                    "falsely_believes": [
                        "Hannah Doyle will still share damaging 2023 London details with Robert Gallagher at intermission once he prompts her",
                    ],
                    "hides": [
                        "Cold irritation that Martha stood her ground cleanly without deferring to his capital",
                    ],
                    "must_not_know": [
                        "That Julian already met Hannah Doyle unadorned at noon on Ninth Avenue and showed her Greg's Equity archive receipt",
                    ],
                    "nested_tom": [
                        "Lindholm believes Robert Gallagher's natural skepticism toward hype will punish any flaw in Act Two",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "All 516 seats are packed and Gallagher, Hannah Doyle, Lindholm, and Nadia Osei are seated",
                        "Her spring solvency rides on tonight's critical response without Lindholm's $2.2M London cushion",
                    ],
                    "falsely_believes": [
                        "Lindholm is finished meddling until reviews print",
                    ],
                    "hides": [
                        "Fierce pride cutting Lindholm off cleanly in her own theater",
                    ],
                    "must_not_know": [
                        "That Circuit Four's dimmer pack is about to hum right before Act Two",
                    ],
                    "nested_tom": [
                        "Martha believes Nadia Osei noticing Lindholm's aisle trip keeps the investor slightly boxed in",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Hannah Doyle ignored Lindholm's rear-aisle stunt and studied the equal billing on her Playbill",
                        "Julian kept both hands off row ten entering curtain",
                    ],
                    "falsely_believes": [
                        "Act One and Act Two will run mechanically clean without a technical hitch",
                    ],
                    "hides": [
                        "Sharp playwright nerves watching Robert Gallagher uncap his fountain pen in Seat 401",
                    ],
                    "must_not_know": [
                        "What Simone's vocal cord will catch near the end of Act One",
                    ],
                    "nested_tom": [
                        "Daniel believes Hannah Doyle is watching with far fairer eyes than Lindholm expects",
                    ],
                },
                "npc_hannah": {
                    "knows": [
                        "Simone and Rafael share dead-equal billing above the title on the Playbill",
                        "Julian owned 2023 London at noon without begging for her voice",
                    ],
                    "falsely_believes": [
                        "Julian might still be steering tempo discreetly from somewhere near the back rail",
                    ],
                    "hides": [
                        "Quiet contempt for Arthur Lindholm trying to use her three-year-old London scar as a lobby chess piece",
                    ],
                    "must_not_know": [
                        "That Julian unplugged his god-mic Monday afternoon under trg_critics_freeze_silence_oath",
                    ],
                    "nested_tom": [
                        "Hannah believes Robert Gallagher is sharp enough to spot whether she speaks honestly or recites an investor's script",
                    ],
                },
            },
            "cause_and_effect": "All four VIPs checked in for Tuesday Critics' Preview in Beat 52 -> Because of that, Arthur Lindholm tests Julian's composure with a sharp aisle provocation three minutes before curtain while Hannah Doyle studies the Playbill beside Robert Gallagher -> Irreversible consequence: Julian holds hands-off poise, Nadia clocks Lindholm's petty move, and Critics' Preview begins.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lindholm",
                    "obvious_cliche_reaction": "Sits silently like a cartoon villain scowling from Row Four.",
                    "original_chosen_reaction": "Strolls smoothly up to the back rail to deliver a civilized, poison-laced jab loud enough for nearby press to hear, then retreats with aristocratic grace the instant Martha invokes Nadia Osei.",
                    "new_light_reframe": "Establishes Lindholm as a poised, realistic Manhattan power broker who fights with social pressure as much as contracts.",
                    "voice_fingerprint_check": "Velvet-edged financier cadence ('Charming full house', 'pure virtue survives two hours').",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Fawns over Lindholm nervously hoping he restores West End funding.",
                    "original_chosen_reaction": "Points straight at Nadia Osei in Row Nine and threatens to have an usher walk her former financier down the carpet.",
                    "new_light_reframe": "Confirms Martha's irreversible break from Lindholm's leash.",
                    "voice_fingerprint_check": "Brisk veteran Broadway producer bite ('former West End partner down the carpet').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Old competitive pulse stirring briefly at Lindholm's jab, instantly steadied by the solid cold brass rail beneath his open palms.",
                    "whole_life_pressure": "Three minutes until five hundred sixteen strangers and Robert Gallagher pass verdict on fourteen brutal days.",
                    "sensory_perceptions": {
                        "sight": "Chandeliers dimming slowly over packed velvet seats; Gallagher's silver pen glint in Row Four.",
                        "hearing": "Two crisp chime tones echoing beneath the gilded dome.",
                        "touch_and_kinesthetics": "Cool polished brass rail steady under both hands.",
                        "smell": "Wool coats, faint cedar cologne left by Lindholm, warm stage wood.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing on white spike tape fourteen nights ago clicking brass just to prove he could command a room."],
                    "emotions": {
                        "surface_emotion": "unruffled_hands_off_poise",
                        "hidden_underlying_emotion": "fierce_quiet_trust_in_simone_and_rafael",
                    },
                    "needs": ["Hold his back-row silence completely clean through Act One and intermission"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Restless pride stung by Sunday's Paragraph 7 defeat, seeking one visible crack in Julian's calm.",
                    "whole_life_pressure": "His London theatrical partner expects a morning verdict on whether to counter-program a spring West End drama.",
                    "sensory_perceptions": {
                        "sight": "Nadia Osei lifting her dark eyes squarely from Row Nine; Julian's hands resting empty on brass.",
                        "hearing": "Martha's low threat about an usher cutting cleanly over audience chatter.",
                        "touch_and_kinesthetics": "Smooth wool lapel neat beneath his fingertips as he turns down the aisle.",
                        "smell": "Expensive perfume from orchestra seats and warm carpet dust.",
                        "taste": "Dry scotch from his 6:30 PM club drink.",
                    },
                    "triggered_memories": ["Martha apologizing smoothly across a boardroom table five years ago—marveling at her new spine tonight."],
                    "emotions": {
                        "surface_emotion": "amused_aristocratic_polish",
                        "hidden_underlying_emotion": "sharp_determination_to_steer_intermission_with_gallagher",
                    },
                    "needs": ["Get Hannah Doyle talking candidly to Robert Gallagher at intermission"],
                    "intentions": "Take seat 403 beside Hannah and wait for Act One curtain to drop.",
                    "internal_monologue": "Very neat, Martha. Hide behind a Times reporter before curtain. At intermission, Robert Gallagher only needs ninety seconds with Hannah Doyle.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Old Broadway battle-heat burning cleanly now that every financial pretense between her and Lindholm is dead.",
                    "whole_life_pressure": "Her accountant's red-lined spring cash-flow sheet sits folded inside her coat pocket.",
                    "sensory_perceptions": {
                        "sight": "House lights easing from gold to deep amber; five hundred heads turning forward.",
                        "hearing": "Claire's crisp house announcement over the speakers.",
                        "touch_and_kinesthetics": "Cool wool pocket holding her folded ledger.",
                        "smell": "Old velvet and warm chandelier heat.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Opening her first independent play off-Broadway twenty-two years ago with twelve thousand dollars left in checking."],
                    "emotions": {
                        "surface_emotion": "fierce_executive_grit",
                        "hidden_underlying_emotion": "raw_exhilaration_and_real_fear_for_spring_solvency",
                    },
                    "needs": ["See Act One hook Robert Gallagher clean before intermission"],
                    "intentions": "Stand beside Julian at the back rail and watch Row Four's posture from the dark.",
                    "internal_monologue": "No net, no London floor, and Arthur sitting three inches from Gallagher's elbow. Come on, kids. Take the room.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Protective authorial focus watching how his sister in Row Ten and Gallagher in Row Four settle into the dark.",
                    "whole_life_pressure": "His sister texted ten minutes ago asking if he is breathing.",
                    "sensory_perceptions": {
                        "sight": "Hannah Doyle sitting motionless in Seat 402 studying the Playbill cover.",
                        "hearing": "The low collective hush falling across five hundred sixteen patrons.",
                        "touch_and_kinesthetics": "Uncapped red pen tucked safely away inside his jacket pocket.",
                        "smell": "Dry wool and old stage pine.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Standing furiously in Row Four on November 4 accusing Julian of turning his play into a cue trick."],
                    "emotions": {
                        "surface_emotion": "dry_watchful_calm",
                        "hidden_underlying_emotion": "deep_breathless_hope_for_his_play",
                    },
                    "needs": ["Watch Act One land clean and hold steady for Act Two's porch silence"],
                    "intentions": "Lean against the back rail beside Julian and listen to every syllable hit the house.",
                    "internal_monologue": "Hannah Doyle didn't even look back at Arthur. Let the curtain rise. Every word on those pages earned its keep.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded concentration waiting in stage-right wings with zero backstage nerves.",
                    "whole_life_pressure": "Cold November draft near the loading dock dried her throat slightly during vocal warm-up.",
                    "sensory_perceptions": {
                        "sight": "Amber glow spilling softly across the wooden clapboard sill.",
                        "hearing": "Claire's quiet 'Places, Act One' on the wing monitor.",
                        "touch_and_kinesthetics": "Warm wool cardigan sleeves around her wrists; Rafael's steady fist bump in the dark.",
                        "smell": "Stage rosin and lemon-honey tea.",
                        "taste": "Warm honey.",
                    },
                    "triggered_memories": ["Stepping onto center mark an hour ago and telling Julian to sit in the dark and watch them fly."],
                    "emotions": {
                        "surface_emotion": "serene_focused_readiness",
                        "hidden_underlying_emotion": "electric_joy_sharing_the_porch_as_equals",
                    },
                    "needs": ["Deliver an unforced, luminous Act One"],
                    "intentions": "Walk cleanly into the amber light on Claire's cue and stay wholly inside Rafael's eyes.",
                    "internal_monologue": "No lighter, no wires. Just Daniel's house and five hundred people listening. Let us go.",
                    "offscreen_activity": "Touches knuckles lightly with Rafael in the stage-right wings and steps onto her opening Act One mark as Claire calls curtain.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp unsentimental alertness refusing to be steered by either Arthur Lindholm or Julian Kaczmarek.",
                    "whole_life_pressure": "Jet lag humming softly behind her eyes after the overnight Heathrow flight.",
                    "sensory_perceptions": {
                        "sight": "Simone and Rafael billed side-by-side at identical font size on the glossy Playbill.",
                        "hearing": "Robert Gallagher clicking his fountain pen cap neatly shut as lights dim.",
                        "touch_and_kinesthetics": "Cool paper Playbill folded neatly in her lap.",
                        "smell": "Old theater velvet and Gallagher's faint tweed wool.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Julian laying Greg Okafor's stamped Equity archive receipt silently onto a Ninth Avenue saucer at noon."],
                    "emotions": {
                        "surface_emotion": "cool_impartial_scrutiny",
                        "hidden_underlying_emotion": "annoyed_distrust_of_lindholm_using_her_as_ammo",
                    },
                    "needs": ["Judge tonight's performances strictly on her own artistic eye"],
                    "intentions": "Watch Act One carefully without feeding Arthur Lindholm a single cheap line.",
                    "internal_monologue": "Equal billing above the title, and Arthur still strutting up the aisle like he owns the building. Show me the actual work, Julian.",
                    "offscreen_activity": "Remains calmly in Row Four Seat Two beside Robert Gallagher as the chandeliers fade to blackout and Act One opens.",
                },
            ],
        },
        "screenplay_beat": {"script": script53},
        "player_handoff": {
            "active_dilemma": "House lights fade for Critics' Preview curtain with Robert Gallagher, Hannah Doyle, and Arthur Lindholm seated in Row Four and Nadia Osei watching from Row Nine.",
            "prompt": "Jump forward seventy-six minutes to 9:08 PM intermission on the marble mezzanine landing as Arthur Lindholm maneuvers Robert Gallagher and Hannah Doyle beside the champagne bar.",
        },
    }

    # =========================================================================
    # BEAT 54: Tue Nov 17, 2026 - 21:08:00Z (+1 hour 16 minutes)
    # Mezzanine marble landing at intermission (15 minutes before Act Two).
    # Arthur Lindholm tries to steer Hannah Doyle into giving Robert Gallagher
    # a 2023 London smear; Hannah refuses to rewrite 2023 OR be Lindholm's weapon!
    # =========================================================================
    p54 = (
        "I step forward one hour and sixteen minutes past a razor-clean Act One to Tuesday at 9:08 PM during "
        "intermission on St. Mark's crowded marble mezzanine landing, where Arthur Lindholm stands beside the "
        "brass champagne bar nudging Hannah Doyle to recount London twenty-twenty-three to senior critic Robert "
        "Gallagher while Nadia Osei watches quietly six feet away. Stepping up to the end of the bar purely for "
        "a glass of cold water without interrupting Gallagher or asking Hannah for a single favor, I meet "
        "Gallagher's dry gaze briefly and say evenly: "
        '"Good evening, Robert. Enjoy the second half; I am strictly off the clock until curtain falls, so I '
        'will leave you and Hannah to talk without a director hovering over the ice bucket. Hannah, whatever '
        'you decide to tell him about London twenty-twenty-three belongs strictly to you, not to me and not to '
        'Arthur\'s seating chart."'
    )
    script54 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - NIGHT",
        "",
        "Intermission chatter fills the marble landing. Beside the brass bar, Arthur Lindholm leans smoothly toward Robert Gallagher and Hannah Doyle as Nadia Osei stands six feet away nursing sparkling water. Julian stops at the bar edge with a glass of plain water.",
        "",
        "LINDHOLM",
        f"""I only mention London, Robert, because context matters when a director sells austerity as sudden virtue. Hannah lived through six weeks of Julian's famous brass-lighter silences at the Donmar loft before she walked out. Ask her how spontaneous his actresses felt back then. {sc("M", "person_or_agent", "npc_lindholm", 50, {"emotional": "suave_public_provocation -> overt_intermission_ambush"}, "Arthur Lindholm openly steered Robert Gallagher toward Hannah Doyle's 2023 London grievance at intermission")}""",
        "",
        "Julian sets his water glass softly on a cocktail napkin, keeping three calm feet of open floor between them.",
        "",
        "JULIAN",
        "Good evening, Robert. Enjoy the second half; I am strictly off the clock until curtain falls, so I will leave you and Hannah to talk without a director hovering over the ice bucket. Hannah, whatever you decide to tell him about London twenty-twenty-three belongs strictly to you, not to me and not to Arthur's seating chart.",
        "",
        "Robert Gallagher folds his glasses neatly into his tweed breast pocket, studying Julian, Lindholm, and Hannah with crisp, unsentimental amusement.",
        "",
        "GALLAGHER",
        f"""A director who refuses to spin a critic at intermission? Careful, Julian, you will put half of Forty-Fourth Street out of work. {sc("M", "person_or_agent", "npc_gallagher", 50, {"location": "mezzanine_lounge", "age": 58, "role": "senior_theater_critic", "emotional": "dry_skeptical_detachment -> sharply_intrigued_scrutiny", "knowledge_gained": "Witnessed Arthur Lindholm openly baiting Hannah Doyle at intermission while Julian refused to defend himself or interrupt"}, "Robert Gallagher registered both Lindholm's overt manipulation and Julian's refusal to spin at intermission")}""",
        "Still, Arthur raised a legitimate journalistic question. Miss Doyle, you flew across an ocean tonight. Did Act One look like an actor moving on a director's leash to you?",
        "",
        "Hannah sets her untouched tonic glass flat on the marble, looking squarely at Arthur Lindholm first before turning clear, unforgiving eyes onto Gallagher.",
        "",
        "HANNAH",
        f"""Let us keep two facts cleanly separate, Robert, since Arthur keeps trying to glue them together. First, London twenty-twenty-three was real. Julian used a brass lighter to break my pacing when he should have trusted the room, I walked away furious, and no coffee on Ninth Avenue erases what he cost me. {sc("M", "person_or_agent", "npc_hannah", 75, {"emotional": "keen_unsentimental_scrutiny -> sovereign_unvarnished_candor", "social_relational": "refused_to_act_as_lindholm_hit_woman_while_refusing_cheap_absolution_for_julian"}, "Hannah Doyle refused both Lindholm's smear script and cheap forgiveness for 2023 London right in front of Robert Gallagher")}""",
        "Second, Arthur paid for my seat, not my mouth. That Act One I just watched had zero brass clicks and zero fear behind Simone's shoulders. Wait until Act Two's porch scene before you ask either of us who owns this theater.",
        "",
        "Lindholm's polished smile stays fixed, though his jaw stiffens a fraction as Nadia Osei quietly slips her pen back into her jacket pocket nearby.",
        "",
        "LINDHOLM",
        "Always fiercely independent, Hannah. By all means, Robert, watch Act Two closely. A cracked house always shows its seams in the quiet.",
        "",
        "GALLAGHER",
        "I intend to, Arthur. Ten minutes to second-act curtain. Good luck to your actors, Julian.",
    ])

    beat54 = {
        "turn_metadata": {
            "beat_id": 54,
            "scene_title": "Intermission on the Marble Landing",
            "location_id": "mezzanine_lounge",
            "in_world_timestamp": "2026-11-17T21:08:00Z",
            "in_world_day_label": "Tuesday, Nov 17, 2026 | 9:08 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 16 minutes",
            "calendar_check": "Advances monotonically +1h 16m across Act One from Tuesday 19:52:00Z rear auditorium to Tuesday 21:08:00Z mezzanine lounge at intermission.",
            "why_cut_here": "Pays off the entire London/Row Four suspense with zero cheap fantasy: Lindholm tries an overt intermission smear, Hannah refuses to rewrite 2023 London OR act as Lindholm's mouthpiece, and Robert Gallagher locks his full razor focus onto Act Two's porch silence.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Arthur Lindholm wants Hannah Doyle to hand Robert Gallagher a devastating London quote; Robert Gallagher wants an unvarnished professional assessment; Hannah wants total sovereignty over her own story.",
                    "what_if_they_fail": "If Julian tries to defend himself or cut Hannah off, Gallagher smells guilt instantly; if Hannah lets Lindholm speak for her, her own artistic integrity vanishes.",
                    "why_now": "Intermission is Lindholm's last chance to shape Gallagher's frame before Act Two's Cue Forty-Two hits.",
                },
                "value_charge_flip": "london_ghost_leverage: lindholm_weapon -> sovereign_honest_witness",
                "active_opposition_and_clock": "Robert Gallagher's unblinking scrutiny + Lindholm's smear attempt + 10 minutes until Act Two curtain.",
                "someone_behaves_badly": "Arthur Lindholm openly drops Hannah Doyle's 2023 Donmar walkout straight into Robert Gallagher's lap beside the bar trying to poison Act Two before it starts.",
            },
            "core_problem": "IS: Lindholm is weaponizing a genuine 2023 wound in public, and Julian cannot erase what he actually did in London. SHOULD: Truth carries both the unexcused past and the undeniable present without allowing either to cancel the other.",
            "pressure_and_dilemma": "Everything now hinges completely on Act Two's live silence: Hannah refused to lie for Lindholm, yet also confirmed 2023 London on the record straight to Gallagher.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_critics_freeze_silence_oath",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Julian explicitly cites being off-clock until curtain falls, refusing even an intermission backstage note.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Both Hannah and Lindholm explicitly point Gallagher straight at Act Two's porch quiet as the final test.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Daniel's locked Act Two pages remain untouched entering second half.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Holds cleanly; zero lighter exhibition or solo-muse spin.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Nadia Osei witnesses Lindholm's clumsy ambush and Hannah's balanced rebuttal from six feet away.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian keeps full transparent composure without trying to stage-manage Hannah or Gallagher.",
                },
            ],
            "who_knows_what": {
                "npc_gallagher": {
                    "knows": [
                        "Hannah Doyle confirmed 2023 London brass-lighter coercion really happened and remains unexcused",
                        "Hannah Doyle also stated Act One showed zero fear or leash behind Simone's shoulders and rebuked Lindholm for trying to buy her mouth",
                        "Julian refused to spin him at intermission",
                    ],
                    "falsely_believes": [
                        "Julian may still be hoping for a polite truce with Lindholm if reviews are strong",
                    ],
                    "hides": [
                        "Rare, genuine excitement—Act One's precision hooked him far deeper than he expected",
                    ],
                    "must_not_know": [
                        "That Simone caught a slight dry rasp near the end of Act One backstage",
                    ],
                    "nested_tom": [
                        "Gallagher believes Lindholm miscalculated badly by treating Hannah Doyle like paid testimony",
                    ],
                },
                "npc_hannah": {
                    "knows": [
                        "Act One was genuinely uncoerced, crisp, and alive",
                        "Julian let her speak straight to Gallagher without defending himself once",
                    ],
                    "falsely_believes": [
                        "Act Two might still stumble if Simone tries too hard to prove stillness for Row Four",
                    ],
                    "hides": [
                        "Quiet relief finally putting 2023 London on the table in her own exact words instead of gossip",
                    ],
                    "must_not_know": [
                        "That Circuit Four is about to hum over the porch right before Act Two",
                    ],
                    "nested_tom": [
                        "Hannah believes Gallagher respected her twice as much for refusing both men's scripts",
                    ],
                },
                "npc_lindholm": {
                    "knows": [
                        "Hannah Doyle just met Julian at noon on Ninth Avenue (revealed by her own sentence!)",
                        "Hannah refused to parrot his hit job in front of Robert Gallagher and Nadia Osei",
                    ],
                    "falsely_believes": [
                        "Act Two's extreme silence will still feel pretentious or crack under Gallagher's eye",
                    ],
                    "hides": [
                        "Sharp sting realizing Julian met Hannah at noon without his knowledge",
                    ],
                    "must_not_know": [
                        "That Martha is already lining up an independent domestic bridge to replace his London floor",
                    ],
                    "nested_tom": [
                        "Lindholm believes his permanent West End withdrawal still holds the real financial hammer over St. Mark regardless of tonight's applause",
                    ],
                },
                "npc_nadia": {
                    "knows": [
                        "Hannah Doyle refused to let Lindholm buy her critique while confirming 2023 London honestly",
                        "Julian stayed utterly hands-off during intermission",
                    ],
                    "falsely_believes": [
                        "Lindholm might try one more lobbying pass after curtain",
                    ],
                    "hides": [
                        "Sharp satisfaction watching an arrogant financier get dismantled by the actress he flew over",
                    ],
                    "must_not_know": [
                        "What Simone is dealing with in dressing room one right now",
                    ],
                    "nested_tom": [
                        "Nadia believes Gallagher's column is going to be the smartest piece of theater criticism written all year",
                    ],
                },
            },
            "cause_and_effect": "Arthur Lindholm retreated from the back rail in Beat 53 determined to weaponize intermission -> Because of that, he pitches Hannah Doyle's 2023 London walkout straight to Robert Gallagher beside the bar, prompting Hannah to state both truths cleanly—2023 happened, AND Act One was utterly uncoerced -> Irreversible consequence: Gallagher's entire critical verdict now converges squarely on Act Two's porch silence.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Either hysterically attacks Julian or tearfully declares he is a saint now.",
                    "original_chosen_reaction": "Draws an ice-clean line separating two truths: refuses to erase what Julian broke in 2023 London while rebuking Lindholm flatly ('Arthur paid for my seat, not my mouth') and judging Act One fairly.",
                    "new_light_reframe": "Gives Season 1's moral ledger real adult gravity—growth never erases past harm, yet past harm cannot erase honest present craft.",
                    "voice_fingerprint_check": "Crisp London-trained actress precision ('keep two facts cleanly separate', 'paid for my seat, not my mouth').",
                },
                {
                    "character_id": "npc_gallagher",
                    "obvious_cliche_reaction": "Sneers haughtily like a movie-villain critic.",
                    "original_chosen_reaction": "Wry, bone-dry New York veteran intellect who appreciates real craft and spots clumsy spin instantly.",
                    "new_light_reframe": "Makes Gallagher's eventual verdict feel genuinely authoritative and hard-won.",
                    "voice_fingerprint_check": "Wry, economical literary-critic cadence ('put half of Forty-Fourth Street out of work').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Old instinct to step between Hannah and Gallagher surfaces for half a heartbeat, then falls away cleanly as he lets her own her history.",
                    "whole_life_pressure": "Ten minutes to Act Two curtain; zero ability to speak to Simone or Rafael backstage.",
                    "sensory_perceptions": {
                        "sight": "Condensation beading along his cold water glass; Hannah's steady dark eyes holding Gallagher cleanly.",
                        "hearing": "Glass clinks, low lobby murmur, and the crisp cadence of Hannah naming London 2023 aloud.",
                        "touch_and_kinesthetics": "Chilled glass cool against his palm.",
                        "smell": "Champagne citrus, wool coats, warm marble lobby air.",
                        "taste": "Cold tap water.",
                    },
                    "triggered_memories": ["Hearing Hannah slam the Donmar loft door behind her in November 2023—recognizing how much cleaner truth sounds when he stops running from it."],
                    "emotions": {
                        "surface_emotion": "composed_unarmed_restraint",
                        "hidden_underlying_emotion": "sober_respect_for_hannah_honesty",
                    },
                    "needs": ["Return quietly to the rear auditorium before second-act curtain"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce artistic dignity refusing to be reduced to either Julian's cautionary tale or Arthur's paid prop.",
                    "whole_life_pressure": "Her flight back to Heathrow leaves Thursday afternoon unless Royal Court confirms an early meeting.",
                    "sensory_perceptions": {
                        "sight": "Arthur Lindholm's smooth mask flickering tight at the mention of Ninth Avenue coffee.",
                        "hearing": "Julian refusing to defend himself by a single syllable.",
                        "touch_and_kinesthetics": "Cool marble bar rim steady under her fingertips.",
                        "smell": "Lime twist and champagne.",
                        "taste": "Plain tonic.",
                    },
                    "triggered_memories": ["Reading Nadia Osei's Monday column at thirty-five thousand feet over the Atlantic."],
                    "emotions": {
                        "surface_emotion": "cool_sovereign_candor",
                        "hidden_underlying_emotion": "unexpected_anticipation_to_see_act_two",
                    },
                    "needs": ["Watch Simone and Rafael's Act Two porch silence with zero interference"],
                    "intentions": "Finish her tonic, return to Seat 402 beside Gallagher, and witness Cue Forty-Two firsthand.",
                    "internal_monologue": "There. Both halves on the marble in daylight. Now stop talking, Arthur, and let me watch Act Two.",
                },
                {
                    "character_id": "npc_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Decades of theater-aisle skepticism waking into genuine curiosity when nobody tries to butter him up.",
                    "whole_life_pressure": "His desk editor wants a rough lead paragraph by 12:30 AM for Thursday's Opening Night print lock.",
                    "sensory_perceptions": {
                        "sight": "Folded reading glasses tucked neatly into his tweed pocket; Nadia Osei listening politely near the rail.",
                        "hearing": "The crisp honesty in Hannah Doyle's refusal to play Lindholm's game.",
                        "touch_and_kinesthetics": "Warm brass bar edge behind his elbow.",
                        "smell": "Dry wool and lobby espresso.",
                        "taste": "Espresso.",
                    },
                    "triggered_memories": ["Reviewing Julian's flashy, cruel 2022 off-Broadway debut and wondering if the kid would ever outgrow his own tricks."],
                    "emotions": {
                        "surface_emotion": "dry_wry_detachment",
                        "hidden_underlying_emotion": "sharp_intellectual_excitement_for_act_two",
                    },
                    "needs": ["Return to Seat 401 and judge Act Two's silence purely on the stage"],
                    "intentions": "Head downstairs at the five-minute chime and watch whether Simone and Rafael justify this entire room's voltage.",
                    "internal_monologue": "First time in fifteen years a Broadway director handed me his worst London ghost and walked away with a glass of water. Let us see what Act Two actually holds.",
                },
                {
                    "character_id": "npc_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Cool annoyance catching the Ninth Avenue coffee slip—realizing Julian outmaneuvered his surprise before noon.",
                    "whole_life_pressure": "Needs to call London at midnight regarding his competing West End spring transfer.",
                    "sensory_perceptions": {
                        "sight": "Hannah Doyle looking straight through him; Nadia Osei slipping her pen smoothly away.",
                        "hearing": "Gallagher wishing Julian's actors good luck with genuine dry warmth.",
                        "touch_and_kinesthetics": "Crisp linen napkin folded neatly in his palm.",
                        "smell": "Champagne and winter wool.",
                        "taste": "Mineral water.",
                    },
                    "triggered_memories": ["Signing Hannah's Carlyle hotel authorization Sunday evening thinking he held checkmate."],
                    "emotions": {
                        "surface_emotion": "polished_unruffled_courtesy",
                        "hidden_underlying_emotion": "cold_calculating_pivot_to_financial_attrition",
                    },
                    "needs": ["Hold poise through Act Two and let the $2.2M London withdrawal squeeze Martha tomorrow morning"],
                    "intentions": "Return smoothly to Seat 403 and wait for Act Two's silence to prove whether St. Mark can survive without him.",
                    "internal_monologue": "Ninth Avenue coffee at noon. Clever, Julian. Enjoy Gallagher's smile tonight; tomorrow morning Martha still has to pay for spring without London.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Razor stage-manager triage spotting two simultaneous problems five minutes before Act Two.",
                    "whole_life_pressure": "Dimmer Circuit Four just developed a faint 60-cycle hum above the porch, and dresser reports Simone's throat rasped slightly on Act One's final cry.",
                    "sensory_perceptions": {
                        "sight": "Amber warning LED flickering faintly on Dimmer Pack Four in the booth.",
                        "hearing": "Subtle electrical buzz through stage monitor channel two.",
                        "touch_and_kinesthetics": "Headset wire taut as she heads down to Row Ten to brief Martha and Daniel.",
                        "smell": "Warm electronics and peppermint.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Locking Julian's god-mic into her black flight case Monday afternoon."],
                    "emotions": {
                        "surface_emotion": "calm_surgical_efficiency",
                        "hidden_underlying_emotion": "sharp_focus_preventing_martha_from_panicking",
                    },
                    "needs": ["Re-patch Amber Nine onto clean backup Dimmer Seven quietly and stop Martha from dragging Julian backstage"],
                    "intentions": "Meet Julian, Daniel, and Martha at Row Ten three minutes before Act Two curtain.",
                    "internal_monologue": "Dimmer Four hums and Simone has a slight winter rasp. I can re-patch the light in ninety seconds—just hope Martha doesn't try to break Julian's moratorium.",
                    "offscreen_activity": "Re-patches Amber Nine onto backup Dimmer Seven and hurries down to Row Ten where Martha is waiting anxiously with news of Simone's slight vocal rasp.",
                },
            ],
        },
        "screenplay_beat": {"script": script54},
        "player_handoff": {
            "active_dilemma": "Hannah Doyle refused both Lindholm's smear and cheap forgiveness, throwing Robert Gallagher's full focus onto Act Two—just as Claire waves you urgently toward Row Ten with three minutes to curtain.",
            "prompt": "Step forward twelve minutes to 9:20 PM at Row Ten as Claire reports a humming dimmer on Circuit Four and Martha begs you to break moratorium for thirty seconds because Simone caught a dry vocal rasp at the end of Act One.",
        },
    }

    # =========================================================================
    # BEAT 55: Tue Nov 17, 2026 - 21:20:00Z (+12 minutes)
    # Row Ten tech desk / rear auditorium, 3 minutes to Act Two curtain.
    # LIVE MULTI-TRIGGER CRUCIBLE: trg_critics_freeze_silence_oath x
    # trg_guild_comma_firewall x trg_offstage_parity_vow.
    # Circuit Four hums AND Simone caught a dry vocal rasp; Martha begs Julian
    # to step backstage or grab the god-mic for 30 seconds. Julian holds firm!
    # =========================================================================
    p55 = (
        "I step forward twelve minutes to Tuesday at 9:20 PM beside Row Ten's darkened tech console, three "
        "minutes before Act Two curtain, where Claire reports she just re-patched a humming dimmer pack onto "
        "clean backup Circuit Seven and Martha Rosen grabs my coat sleeve in tight panic whispering that Simone "
        "caught a dry rasp on Act One's final shout and begging me to unlock the flight case or slip backstage "
        "for thirty seconds to tighten Cue Forty-Two before Robert Gallagher hears her voice crack. Lifting "
        "Martha's hand gently off my sleeve without looking once at Claire's locked black flight case, I speak "
        "low and unmistakably clear to Martha, Daniel, and Claire: "
        '"No, Martha. Keep that flight case bolted shut, Claire, and call your clean Circuit Seven backup on '
        'your own authority. If I walk through that wing door or touch a microphone right now, I shatter '
        'Daniel\'s Guild firewall, break Simone\'s boundary forever, and prove Arthur Lindholm right in front of '
        'everybody. Simone does not need a director fixing a dry throat; she and Rafael know how to turn a live '
        'flaw into truth. Take your seats and let them breathe."'
    )
    script55 = "\n".join([
        "INT. ST. MARK REPERTORY - REAR AUDITORIUM - NIGHT",
        "",
        "Patrons file quickly back toward orchestra seats. Beside the darkened row-ten desk, Claire checks her headset tablet while Martha grips Julian's wool sleeve in urgent, low-voiced dread. Daniel stands one pace back, arms folded.",
        "",
        "MARTHA",
        f"""Listen to me for ten seconds, Julian! Dresser just told me Simone caught a raw rasp on Act One's final cry, and Gallagher is sitting twelve feet from her mouth waiting for page sixty-five! {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "fierce_all_in_solidarity -> sharp_pre_curtain_panic"}, "Martha panicked over Simone's vocal rasp three minutes before Act Two and begged Julian to break moratorium")}""",
        "Forget the grand oath for thirty seconds! Slip through stage left or let Claire crack the flight case, tell Simone to drop half a register and trim the pause to two counts so her voice does not crack dead in front of the Times!",
        "",
        "Julian lifts Martha's fingers calmly off his wool sleeve, leaving the locked black flight case untouched beside Claire's elbow.",
        "",
        "JULIAN",
        f"""No, Martha. Keep that flight case bolted shut, Claire, and call your clean Circuit Seven backup on your own authority. If I walk through that wing door or touch a microphone right now, I shatter Daniel's Guild firewall, break Simone's boundary forever, and prove Arthur Lindholm right in front of everybody. Simone does not need a director fixing a dry throat; she and Rafael know how to turn a live flaw into truth. Take your seats and let them breathe. {sc("N", "rule_or_effect", "trg_critics_freeze_silence_oath", 75, {"activation_status": "active -> firing", "intensity_level": "tested_under_live_vocal_crisis_and_held_unbroken"}, "Julian refused Martha's urgent plea to break the Critics' Freeze No-Note Moratorium three minutes before Act Two", trigger_id="trg_critics_freeze_silence_oath", targets=["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"])}""",
        "",
        "Claire exhales one crisp breath, tapping her headset button cleanly with fierce, quiet approval.",
        "",
        "CLAIRE",
        f"""Copy that. Dimmer Four bypassed cleanly onto silent Circuit Seven, zero hum over the porch, flight case staying double-latched. {sc("M", "person_or_agent", "npc_claire", 50, {"emotional": "razor_opening_night_command -> fierce_vindicated_respect"}, "Claire resolved the Circuit Four electrical hum independently and respected Julian holding his moratorium under fire")}""",
        "And for what it is worth, Martha, Rafael just handed Simone hot ginger tea in the wing and she laughed once and waved him onto his mark. She is not asking for a rescue.",
        "",
        "Daniel uncrosses his arms, stepping squarely beside Martha with steady, unsentimental warmth.",
        "",
        "DANIEL",
        f"""You hear Claire? A slight rasp on 'You knew I would' is not a disaster, Martha, it is a human being standing on a porch in November. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "genuine_unsentimental_kinship -> total_unshakeable_trust"}, "Daniel witnessed Julian refuse Martha's pressure to cut or intervene, cementing total trust in Julian's growth")}""",
        "Two weeks ago Julian would have sprinted backstage with a lighter in his fist just to feel indispensable. Tonight he trusted the room. Come back to the rail, Martha.",
        "",
        "Martha stares at the bolted black flight case for two sharp seconds, then lets out a short, rough laugh under her breath as house lights fade.",
        "",
        "MARTHA",
        "Fine. You win, all three of you. Call Act Two, Claire. My nails are already gone anyway.",
    ])

    beat55 = {
        "turn_metadata": {
            "beat_id": 55,
            "scene_title": "The Unplugged Socket",
            "location_id": "rear_auditorium",
            "in_world_timestamp": "2026-11-17T21:20:00Z",
            "in_world_day_label": "Tuesday, Nov 17, 2026 | 9:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "12 minutes",
            "calendar_check": "Advances monotonically +12m from Tuesday 21:08:00Z mezzanine intermission to Tuesday 21:20:00Z row-ten console, 3 minutes before Act Two curtain.",
            "why_cut_here": "Forces the hardest real-world test of trg_critics_freeze_silence_oath right before the climax: an actual technical hum + Simone's live vocal rasp give Julian a 'reasonable' excuse to intervene, and refusing Martha proves his surrender of Svengali control is irreversible.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants Julian to intervene for 30 seconds to protect the show's spring survival from a vocal crack; Julian wants to honor his oath and trust Simone, Rafael, and Claire completely.",
                    "what_if_they_fail": "Breaking the oath voids Daniel's Guild shield and destroys Simone's rebuilt Offstage Parity permanently; holding it means trusting Simone's raw voice live in front of Robert Gallagher.",
                    "why_now": "Three minutes until Act Two lights rise with Gallagher and Hannah Doyle seated twelve feet from the porch.",
                },
                "value_charge_flip": "directorial_control_temptation: live_crisis_excuse -> clean_irreversible_surrender",
                "active_opposition_and_clock": "Simone's raw vocal rasp + Martha's executive panic + 3 minutes to Act Two curtain.",
                "someone_behaves_badly": "Martha loses her nerve for thirty seconds, grabs Julian's coat sleeve, and tries to pressure him into breaking his own Critics' Freeze moratorium and trimming Daniel's three-count pause.",
            },
            "core_problem": "IS: A real physical vulnerability (Simone's raw rasp) arrives at the worst imaginable hour, tempting Julian back into the hero-director savior role. SHOULD: Real ensemble craft absorbs human imperfection instead of policing it behind glass.",
            "pressure_and_dilemma": "Julian must choose between old protective control disguised as 'saving the show' and radical trust in his collaborators under maximum stakes.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_critics_freeze_silence_oath",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Survives its hardest live test: Claire handles the electrical exception cleanly on Circuit Seven while Julian refuses to cross backstage or touch the mic.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Protected intact because Julian rejects Martha's plea to trim the three-count pause to two.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Protected intact; Julian refuses to treat Simone like a fragile instrument needing backstage rescue.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Enters Act Two wholly owned by Simone and Rafael with zero backstage adjustments.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Rafael supports Simone backstage as true co-lead partner with warm ginger tea.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Nadia Osei returns cleanly to Row Nine ahead of Act Two.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "Simone caught a slight vocal rasp in Act One and Claire re-patched Dimmer Four cleanly onto Circuit Seven",
                        "Julian refused to break his oath even when she practically ordered him to intervene",
                    ],
                    "falsely_believes": [
                        "Simone's rasp might still cause a stumble on the quiet final line",
                    ],
                    "hides": [
                        "Reluctant awe watching Julian actually walk away from the savior impulse",
                    ],
                    "must_not_know": [
                        "How devastatingly honest Simone's raw voice is about to sound in Cue Forty-Two",
                    ],
                    "nested_tom": [
                        "Martha believes Daniel and Claire are now fiercely loyal to Julian because he proved he meant every word of his freeze",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Dimmer Four is cleanly bypassed onto silent Circuit Seven",
                        "Simone laughed backstage with Rafael over ginger tea and waved him onto his mark",
                    ],
                    "falsely_believes": [
                        "That was the last surprise of the evening",
                    ],
                    "hides": [
                        "Quiet exhilaration watching Julian hold the moratorium without flinching",
                    ],
                    "must_not_know": [
                        "What Hannah Doyle whispered to Robert Gallagher at intermission",
                    ],
                    "nested_tom": [
                        "Claire believes Simone and Rafael are completely locked into each other entering Act Two",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Julian just defended his three-count pause and Simone's autonomy directly against Martha's panic",
                    ],
                    "falsely_believes": [
                        "Gallagher will assume the slight rasp was deliberate actor choice",
                    ],
                    "hides": [
                        "Deep quiet certainty that he never wants to work with a controlling director again after seeing this",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm already plans to keep London permanently pulled even if reviews soar",
                    ],
                    "nested_tom": [
                        "Daniel believes tonight's Act Two will define all four of their careers",
                    ],
                },
            },
            "cause_and_effect": "Hannah Doyle focused Robert Gallagher squarely onto Act Two at intermission in Beat 54 -> Because of that, when Circuit Four hums and Simone catches a vocal rasp three minutes before Act Two, Martha panics and begs Julian to break his moratorium, only for Julian to refuse flatly and trust Claire, Simone, and Rafael -> Irreversible consequence: Act Two rises under total unassisted ensemble sovereignty.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Stays serenely zen through every crisis after her Beat 48 turnaround.",
                    "original_chosen_reaction": "Has a completely human, high-stakes producer panic attack when her lead actress's throat rasps three minutes before Gallagher judges her spring solvency—then laughs roughly at herself once all three artists hold firm.",
                    "new_light_reframe": "Prevents Martha from becoming a flat cheerleader; keeps her grounded in real financial terror and real Broadway grit.",
                    "voice_fingerprint_check": "Urgent, pragmatic producer cadence ('drop half a register', 'My nails are already gone anyway').",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Asks Julian anxiously what to do about the dimmer hum.",
                    "original_chosen_reaction": "Has already solved Circuit Four onto silent Circuit Seven independently and calmly relays Rafael handing Simone ginger tea.",
                    "new_light_reframe": "Spotlights Claire's quiet mastery as the true operational anchor of St. Mark.",
                    "voice_fingerprint_check": "Crisp technical stage-manager economy ('bypassed cleanly onto silent Circuit Seven, zero hum').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp urge to protect Simone colliding straight into deeper respect for her strength; choosing trust feels heavier and truer than control ever did.",
                    "whole_life_pressure": "Act Two curtain rises in ninety seconds.",
                    "sensory_perceptions": {
                        "sight": "Bolted black latches gleaming faintly on Claire's flight case; house chandeliers sinking down to dark.",
                        "hearing": "Martha's tight whisper fading into a rough, self-deprecating laugh.",
                        "touch_and_kinesthetics": "Warm pressure of Martha's fingers releasing his wool coat sleeve.",
                        "smell": "Peppermint from Claire's headset desk and warm velvet seats.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Simone's voice on the oak table Monday night: 'Not a single wire left in the dark.'"],
                    "emotions": {
                        "surface_emotion": "steady_unyielding_calm",
                        "hidden_underlying_emotion": "quiet_breathless_pride_in_the_company",
                    },
                    "needs": ["Return to the dark rear rail and witness Act Two completely hands-off"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Terror of losing St. Mark's spring capitalization overriding calm for thirty sharp seconds.",
                    "whole_life_pressure": "Owes her domestic bridge investors a preliminary word before noon tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Julian lifting her fingers off his sleeve without anger, leaving the black case locked.",
                        "hearing": "Daniel gently reminding her what a human being sounds like on a porch in November.",
                        "touch_and_kinesthetics": "Warm pulse settling back down inside her wrists.",
                        "smell": "Old carpet and stage dust.",
                        "taste": "Dry mouth.",
                    },
                    "triggered_memories": ["Trying to micromanage a bruised lead actor in 2014 and watching him freeze solid onstage."],
                    "emotions": {
                        "surface_emotion": "ragged_executive_panic",
                        "hidden_underlying_emotion": "grudging_deep_relief_that_julian_stopped_her",
                    },
                    "needs": ["Walk back to the rear rail and watch Act Two without losing her nerve"],
                    "intentions": "Stand beside Daniel and Julian in the dark and pray Simone's voice holds.",
                    "internal_monologue": "He actually stopped me from ruining our own miracle. Sit down, Martha, and shut up.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Deep professional pride calling the cleanest technical recovery of her career.",
                    "whole_life_pressure": "Must climb swiftly back to the booth before Cue Thirty-One opens Act Two.",
                    "sensory_perceptions": {
                        "sight": "Green circuit status glowing clean on her tablet screen.",
                        "hearing": "Assistant stage manager confirming Rafael and Simone on marks over channel one.",
                        "touch_and_kinesthetics": "Solid aluminum tablet cool against her palm.",
                        "smell": "Warm electronics.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Logging Julian's god-mic surrender Monday afternoon and wondering if he would really hold it when something broke."],
                    "emotions": {
                        "surface_emotion": "crisp_steady_command",
                        "hidden_underlying_emotion": "genuine_warm_respect_for_julian",
                    },
                    "needs": ["Reach the booth in forty seconds and call Act Two flawlessly"],
                    "intentions": "Head straight upstairs and run the lighting and sound sequence on Cue Forty-Two to the millisecond.",
                    "internal_monologue": "Circuit Seven dead silent, flight case locked, and Julian never flinched. Let us bring this home.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet awe witnessing the exact transformation he doubted for two solid weeks.",
                    "whole_life_pressure": "Act Two contains every comma he fought to defend.",
                    "sensory_perceptions": {
                        "sight": "Martha exhaling and nodding once beside the locked flight case.",
                        "hearing": "Late patrons dropping softly into rear aisle seats.",
                        "touch_and_kinesthetics": "Warm wool jacket settled comfortably across his shoulders.",
                        "smell": "Old pine and winter coats.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Telling Martha in the mezzanine lounge yesterday that nobody touches a tenth of a second on Cue Forty-Two."],
                    "emotions": {
                        "surface_emotion": "dry_steady_warmth",
                        "hidden_underlying_emotion": "fierce_brotherhood_and_pride",
                    },
                    "needs": ["Walk Martha back to the rail and listen to page sixty-five live"],
                    "intentions": "Stand shoulder-to-shoulder with Julian in the back dark as Act Two opens.",
                    "internal_monologue": "He didn't touch the mic. He didn't touch the wing door. Now let my four words carry them.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Protective co-lead camaraderie completely free of rivalry.",
                    "whole_life_pressure": "Heard Simone's slight winter rasp backstage and knows how to cushion her tempo without stealing a beat.",
                    "sensory_perceptions": {
                        "sight": "Simone smiling briefly over her paper cup of steaming ginger tea.",
                        "hearing": "Claire calling thirty seconds to Act Two lights.",
                        "touch_and_kinesthetics": "Warmth in his chest stepping onto his stage-left mark.",
                        "smell": "Fresh ginger and warm wood.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Standing on the porch Friday when both of them let pride turn silence to ice—never again."],
                    "emotions": {
                        "surface_emotion": "calm_grounded_ease",
                        "hidden_underlying_emotion": "fierce_joy_carrying_act_two_together",
                    },
                    "needs": ["Give Simone unhurried air on Cue Forty-Two so her breath carries the whole room"],
                    "intentions": "Step onto the porch under Circuit Seven's silent amber glow and meet Simone completely present.",
                    "internal_monologue": "Take all the air you need, Simone. Five hundred people are about to hear what real partnership sounds like.",
                    "offscreen_activity": "Hands Simone warm ginger tea in the wings, exchanges one calm grin, and takes his Act Two opening mark beside the clapboard door.",
                },
            ],
        },
        "screenplay_beat": {"script": script55},
        "player_handoff": {
            "active_dilemma": "You held trg_critics_freeze_silence_oath unbroken against Martha's panic, Claire silently re-patched Amber Nine onto Circuit Seven, and Act Two lights rise with Simone's raw voice facing Robert Gallagher and Hannah Doyle.",
            "prompt": "Jump forward fifty-eight minutes to 10:18 PM at the live climax of Act Two as Cue Forty-Two arrives on the wooden porch in front of five hundred sixteen silent patrons.",
        },
    }

    # =========================================================================
    # BEAT 56: Tue Nov 17, 2026 - 22:18:00Z (+58 minutes)
    # St. Mark Mainstage & Auditorium — LIVE SEASON 1 ARTISTIC CLIMAX!
    # Cue Forty-Two: Simone and Rafael execute trg_three_count_porch_silence
    # completely unassisted before Robert Gallagher, Hannah Doyle, Lindholm,
    # and Nadia Osei. Simone's raw rasp turns Daniel's four words devastating!
    # =========================================================================
    p56 = (
        "I step forward fifty-eight minutes to Tuesday night at 10:18 PM at the dark rear standing rail beside "
        "Daniel and Martha as Act Two reaches Cue Forty-Two under Circuit Seven's silent amber light, watching "
        "completely hands-off without moving a finger or making a sound while Rafael delivers the porch-light "
        "line across the wooden sill and Simone steps straight into the three silent counts with Robert "
        "Gallagher, Hannah Doyle, and Arthur Lindholm locked motionless in row four."
    )
    script56 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - NIGHT",
        "",
        "Silent amber light warms the clapboard porch. Five hundred sixteen patrons sit utterly still. From the rear rail, Julian watches with open, motionless hands beside Daniel and Martha. On the wooden apron, Rafael halts two paces from the sill.",
        "",
        "RAFAEL",
        "You left the porch light off on purpose. You wanted me to miss the step before you had to say goodbye.",
        "",
        "Neither actor glances toward row ten or the dark rear rail. Simone meets Rafael's eyes across three feet of open air. One silent beat passes. Two. Three full counts measured purely in living, unhurried breath.",
        "",
        "In row four, Robert Gallagher's uncapped pen hovers motionless above his pad. Beside him, Hannah Doyle leans forward half an inch, utterly still. Simone exhales softly, letting the faint, human rasp live unmasked inside Daniel's four final words.",
        "",
        "SIMONE",
        f"""You knew I would. {sc("N", "rule_or_effect", "trg_three_count_porch_silence", 100, {"activation_status": "active -> firing", "intensity_level": "peak_uncoerced_critics_preview_triumph"}, "Simone and Rafael executed Cue Forty-Two's three-count porch silence in pure unassisted flow before Robert Gallagher and Hannah Doyle", trigger_id="trg_three_count_porch_silence", targets=["npc_simone", "npc_rafael", "pc_julian"])}""",
        "",
        "Amber Nine fades cleanly to total blackout on Claire's exact mark. Seven seconds of stunned, unbroken silence hold all five hundred sixteen seats before applause breaks loose like summer thunder.",
        "",
        "House glow rises gently onto curtain call. Down in row four, Robert Gallagher stands slowly, capping his fountain pen once with crisp, unmistakable respect.",
        "",
        "GALLAGHER",
        f"""My word. Seven full seconds before anyone dared clap. And not a single trick in the air. {sc("M", "person_or_agent", "npc_gallagher", 100, {"emotional": "sharply_intrigued_scrutiny -> profoundly_moved_critical_conviction", "knowledge_gained": "Witnessed Simone and Rafael command seven seconds of stunned blackout silence on Cue Forty-Two without a trace of directorial coercion"}, "Robert Gallagher experienced uncoerced live theatrical mastery on Cue Forty-Two")}""",
        "",
        "Beside him, Hannah Doyle rises slowly, applauding steadily with clear, unclouded eyes while Arthur Lindholm remains seated two beats longer before standing politely without warmth.",
        "",
        "HANNAH",
        f"""Look at their shoulders taking the bow together, Robert. Nobody onstage is waiting for permission from the dark. That belongs to them, and to the playwright. {sc("M", "person_or_agent", "npc_hannah", 75, {"emotional": "sovereign_unvarnished_candor -> deep_unsentimental_recognition", "cognitive_beliefs": "False belief shattered: zero trace of Julian's 2023 conditioning exists onstage; Simone and Rafael hold genuine sovereign flow"}, "Hannah Doyle confirmed firsthand from Row Four that Simone and Rafael's stillness was completely free")}""",
        "",
        "LINDHOLM",
        f"""Splendid theater, Robert. Truly. Still, applause on West Forty-Fourth Street does not automatically pay London overhead. {sc("M", "person_or_agent", "npc_lindholm", 50, {"emotional": "overt_intermission_ambush -> cool_cornered_defiance"}, "Arthur Lindholm witnessed St. Mark's triumphant ovation yet hardened his resolve to keep London financing pulled")}""",
        "",
        "At the rear rail, Martha blinks hard once, gripping Daniel's forearm over the roar as Simone and Rafael pull Daniel toward the aisle with bright, fearless grins.",
        "",
        "MARTHA",
        f"""Seven seconds dead quiet, Julian. Gallagher capped his pen before the blackout even lifted. Now hold your nerve; Hannah Doyle is already slipping up the side aisle toward the stage door. {sc("M", "person_or_agent", "npc_simone", 75, {"artistic_flow": "luminous_shared_ensemble_flow -> career_defining_sovereign_triumph", "emotional": "lucid_grounded_partnership -> incandescent_unmasked_exhilaration"}, "Simone turned her raw winter rasp into an unforgettable Critics' Preview climax alongside Rafael")}""",
        "",
        "DANIEL",
        "Go meet her in the courtyard, Julian. You earned every second of what she has to say.",
    ])

    beat56 = {
        "turn_metadata": {
            "beat_id": 56,
            "scene_title": "Three Silent Counts",
            "location_id": "mainstage_auditorium",
            "in_world_timestamp": "2026-11-17T22:18:00Z",
            "in_world_day_label": "Tuesday, Nov 17, 2026 | 10:18 PM",
        },
        "author_simulation": {
            "time_step_duration": "58 minutes",
            "calendar_check": "Advances monotonically +58m from Tuesday 21:20:00Z row-ten console to Tuesday 22:18:00Z live Act Two blackout and standing ovation.",
            "why_cut_here": "Delivers the artistic climax of Season 1: Simone turns her raw rasp into devastating human truth inside the three-count silence, Rafael holds pure co-lead communion, Gallagher caps his pen in seven seconds of stunned quiet, Hannah Doyle's last suspicion shatters onstage, and Lindholm pivots stubbornly to his financial grip.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone and Rafael want to hold Daniel's three-count silence completely free of armor; Gallagher and Hannah want undeniable proof of living craft over Svengali theater.",
                    "what_if_they_fail": "Any mechanical stiffness or vocal panic hands Gallagher a skeptical notice and sinks Martha's spring survival.",
                    "why_now": "Live Cue Forty-Two on Critics' Preview Night with zero retakes and every witness seated in Row Four.",
                },
                "value_charge_flip": "artistic_verdict: on_trial_under_london_shadow -> undeniable_sovereign_triumph",
                "active_opposition_and_clock": "Live 516-seat silence + Gallagher's pen + Lindholm refusing to yield London money even amid a standing ovation.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: The whole season's central debate—control versus authentic creative flow—stands naked under one silent amber lamp. SHOULD: True art lives only when the director steps back and lets adult artists own the silence.",
            "pressure_and_dilemma": "They have won the room beyond question, yet Lindholm's cold parting remark proves applause alone will not settle tomorrow's financial ledger—and Hannah Doyle is waiting by the stage door.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "firing",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Fires at absolute peak artistic flow completely unassisted; Simone's raw voice elevates Daniel's four words to seven seconds of blackout hush.",
                },
                {
                    "trigger_id": "trg_critics_freeze_silence_oath",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Julian remains utterly hands-off at the rear rail throughout Act Two and curtain call.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Daniel's exact registered four words and three-count pause deliver the night's defining ovation.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Hannah Doyle specifically notes Simone and Rafael taking the bow side by side as sovereign equals.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Nadia Osei watches Gallagher stand and Hannah exit toward the stage door.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Holds effortlessly; Julian's trust in Simone onstage echoes their unmasked parity offstage.",
                },
            ],
            "who_knows_what": {
                "npc_gallagher": {
                    "knows": [
                        "Simone and Rafael held seven seconds of stunned blackout silence with zero directorial tricks",
                        "Hannah Doyle confirmed onstage freedom directly beside him",
                        "Lindholm is still trying to undercut the victory with London finances",
                    ],
                    "falsely_believes": [
                        "Martha and Lindholm will probably patch up financing once his rave prints",
                    ],
                    "hides": [
                        "Deep artistic gratitude—nights like this are the only reason he still sits in Row Four after thirty years",
                    ],
                    "must_not_know": [
                        "That Simone's raw catch on the final line came from an unplanned winter rasp rather than rehearsal scoring",
                    ],
                    "nested_tom": [
                        "Gallagher believes his review will launch Simone and Rafael into the top tier of Broadway actors overnight",
                    ],
                },
                "npc_hannah": {
                    "knows": [
                        "There is zero trace of Julian's 2023 coercion onstage",
                        "Simone and Rafael own Cue Forty-Two completely",
                    ],
                    "falsely_believes": [
                        "Julian might expect her to hug him or forgive London in the courtyard now",
                    ],
                    "hides": [
                        "Quiet, fiercely honest respect—and a concrete Royal Court idea forming in her coat pocket",
                    ],
                    "must_not_know": [
                        "That Martha's spring bridge is still $480,000 short without London",
                    ],
                    "nested_tom": [
                        "Hannah believes meeting Simone and Julian outside Lindholm's earshot is the only clean way to close 2023",
                    ],
                },
                "npc_lindholm": {
                    "knows": [
                        "Robert Gallagher is going to write a landmark rave and Hannah Doyle just slipped away from him toward the stage door",
                    ],
                    "falsely_believes": [
                        "Without his $2.2M London money, Martha will still have to crawl back to negotiate before spring",
                    ],
                    "hides": [
                        "Cold fury masked behind polished manners",
                    ],
                    "must_not_know": [
                        "That Martha is willing to slash her own producing royalty to close an independent domestic bridge tomorrow",
                    ],
                    "nested_tom": [
                        "Lindholm believes holding London theater real estate gives him the final long-term word",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "She and Rafael held five hundred sixteen people dead silent for seven seconds after blackout",
                        "Julian never touched the wing door or god-mic even with her raspy throat",
                    ],
                    "falsely_believes": [
                        "Hannah Doyle will leave straight for the Carlyle with Lindholm",
                    ],
                    "hides": [
                        "Pure incandescent joy feeling her craft completely free for the first time in her career",
                    ],
                    "must_not_know": [
                        "That Hannah Doyle is already walking toward the stage door to speak to her and Julian",
                    ],
                    "nested_tom": [
                        "Simone believes Rafael just became an undeniable Broadway co-lead tonight",
                    ],
                },
            },
            "cause_and_effect": "Julian held trg_critics_freeze_silence_oath unbroken against Martha's panic in Beat 55 -> Because of that, Simone and Rafael enter Act Two unpoliced, absorbing Simone's raw vocal rasp into seven seconds of stunned blackout silence before Robert Gallagher and Hannah Doyle -> Irreversible consequence: Gallagher is decisively won, Hannah's last suspicion shatters, and she walks straight to the stage door to settle 2023 honestly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lindholm",
                    "obvious_cliche_reaction": "Storms out screaming or suddenly applauds tearfully and restores $2.2M.",
                    "original_chosen_reaction": "Stands two beats late with polite ice and immediately reminds Gallagher that applause on 44th Street doesn't automatically pay London overhead.",
                    "new_light_reframe": "Preserves HBO-real institutional stakes: artistic triumph does not magically erase financial power.",
                    "voice_fingerprint_check": "Dry, razor-pragmatic capital voice ('does not automatically pay London overhead').",
                },
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Weeps openly and whispers that she forgives Julian everything.",
                    "original_chosen_reaction": "Points crisply at Simone and Rafael's relaxed shoulders during curtain call, crediting the actors and playwright cleanly before slipping up the side aisle to speak face-to-face.",
                    "new_light_reframe": "Keeps Hannah grounded as a sharp working actress reading body language, not a melodrama prop.",
                    "voice_fingerprint_check": "Working-actor craft observation ('Look at their shoulders taking the bow together').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total, weightless clarity standing in the dark back row—realizing for the first time that watching artists soar without his hand on the lever beats every roar of applause he ever chased.",
                    "whole_life_pressure": "Hannah Doyle is walking toward the stage-door courtyard right now.",
                    "sensory_perceptions": {
                        "sight": "Seven seconds of pitch blackout giving way to five hundred standing silhouettes; Simone and Rafael grinning side by side under warm gold light.",
                        "hearing": "Stunned dead hush breaking into a wall of applause.",
                        "touch_and_kinesthetics": "Empty hands resting easy atop the brass rail.",
                        "smell": "Warm auditorium wood and winter coats.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Asking himself in London why applause always felt hollow ten minutes after bows—finally understanding why tonight feels completely full."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_stillness",
                        "hidden_underlying_emotion": "profound_unsentimental_joy_in_creative_freedom",
                    },
                    "needs": ["Walk out to the stage-door courtyard and meet Hannah Doyle cleanly"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Rare critical awe stirring beneath thirty years of professional armor.",
                    "whole_life_pressure": "Must get to his desk before midnight to draft the sharpest lead of the season.",
                    "sensory_perceptions": {
                        "sight": "Simone and Rafael bowing dead-equal under golden footlights, dragging Daniel out from the wing.",
                        "hearing": "Seven unbroken seconds of genuine crowd hush before the ovation.",
                        "touch_and_kinesthetics": "Cool silver barrel of his capped fountain pen clicking neatly inside his fingers.",
                        "smell": "Old velvet and wool.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Seeing a great raw revival at the Public in 1998 where silence felt heavier than thunder."],
                    "emotions": {
                        "surface_emotion": "measured_wry_respect",
                        "hidden_underlying_emotion": "electrified_critical_conviction",
                    },
                    "needs": ["File a sharp, honest, landmark notice honoring the actors' sovereignty and the text's austere risk"],
                    "intentions": "Head straight out to his town car and start writing while the seven-second hush is still ringing in his ears.",
                    "internal_monologue": "Seven seconds before anybody clapped. And the director wasn't even holding a mic. That is my lead paragraph.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Deep artistic relief watching another actress breathe utterly free inside Julian's room.",
                    "whole_life_pressure": "Royal Court's artistic director asked her privately last week whether Julian Kaczmarek had truly outgrown his 2023 reputation.",
                    "sensory_perceptions": {
                        "sight": "Simone's raw, completely unguarded bow beside Rafael.",
                        "hearing": "Arthur Lindholm's icy financial dig beside her elbow.",
                        "touch_and_kinesthetics": "Cardstock edge of her plain Royal Court card resting inside her wool coat pocket.",
                        "smell": "Warm house air.",
                        "taste": "Nothing.",
                    },
                    "triggered_memories": ["Walking out of Julian's Donmar loft three years ago swearing he would never let an actress own a pause."],
                    "emotions": {
                        "surface_emotion": "clear_unsentimental_poise",
                        "hidden_underlying_emotion": "relieved_fierce_respect_for_simone_and_honest_closure",
                    },
                    "needs": ["Speak cleanly to Simone and Julian outside the stage door on her own terms, apart from Lindholm"],
                    "intentions": "Slip up the side aisle to the courtyard before Lindholm follows her to his car.",
                    "internal_monologue": "Nobody onstage is on a leash. Now let me tell Simone the truth to her face, give Julian his honest accounting, and leave Arthur's town car empty.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Pure Broadway triumph colliding instantly with sharp producer pragmatism.",
                    "whole_life_pressure": "Tomorrow morning's 11:30 AM financial reckoning with Arthur Lindholm and her domestic bridge.",
                    "sensory_perceptions": {
                        "sight": "Robert Gallagher capping his pen and rising slowly in Seat 401.",
                        "hearing": "Five hundred sixteen people roaring for her company.",
                        "touch_and_kinesthetics": "Warm wool of Daniel's sleeve under her steadying grip.",
                        "smell": "Warm stage dust.",
                        "taste": "Nothing.",
                    },
                    "triggered_memories": ["Nearly panicking at Row Ten an hour ago—silently thanking God Julian said no."],
                    "emotions": {
                        "surface_emotion": "fierce_exhilarated_command",
                        "hidden_underlying_emotion": "deep_unsentimental_gratitude",
                    },
                    "needs": ["Prepare her lean domestic capitalization bridge before Arthur arrives tomorrow morning"],
                    "intentions": "Send Julian out to meet Hannah Doyle cleanly, then call her independent arts backers before midnight.",
                    "internal_monologue": "Seven seconds dead silent. Gallagher is ours. Now tomorrow at eleven-thirty we bury Arthur Lindholm's leverage for good.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Pure quiet euphoria calling the cleanest blackout of her life from the booth.",
                    "whole_life_pressure": "Needs to log Critics' Preview run time (2h 14m) and clear the deck for crew reset.",
                    "sensory_perceptions": {
                        "sight": "Circuit Seven glowing steady green while five hundred people stand below the glass.",
                        "hearing": "Muffled thunder rolling up through the booth window.",
                        "touch_and_kinesthetics": "Headset slipping softly off her ears onto the master prompt-book.",
                        "smell": "Warm dimmer glass and peppermint.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Stamping Critics' Freeze across her margin Monday evening."],
                    "emotions": {
                        "surface_emotion": "crisp_satisfied_calm",
                        "hidden_underlying_emotion": "deep_pride_calling_this_night",
                    },
                    "needs": ["Log the show report cleanly and lock the flight case until Thursday Opening Night"],
                    "intentions": "Write '7-second blackout hush, zero director notes' cleanly into her master book.",
                    "internal_monologue": "Zero notes, zero hum, seven seconds of pure silence. Best call of my career.",
                    "offscreen_activity": "Logs the 2h 14m Critics' Preview run time and seven-second blackout hush into her master stage-management book before descending to greet the cast.",
                },
            ],
        },
        "screenplay_beat": {"script": script56},
        "player_handoff": {
            "active_dilemma": "Simone and Rafael just conquered Row Four with seven seconds of stunned blackout silence, Robert Gallagher is won, and Hannah Doyle has slipped away from Arthur Lindholm to meet you and Simone outside the stage door.",
            "prompt": "Step forward thirty-seven minutes to 10:55 PM in the brick stage-door courtyard as Hannah Doyle faces you and Simone honestly without rewriting London 2023.",
        },
    }

    return [
        (p53, beat53),
        (p54, beat54),
        (p55, beat55),
        (p56, beat56),
    ]


def build_chunk_06_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 57-60: Hannah Doyle's unvarnished reckoning, Gallagher verdict & Lindholm's permanent exit, Opening Night Callboard (Greg & Denise), Opening Night Curtain & Season 1 trigger closure."""

    # =========================================================================
    # BEAT 57: Tue Nov 17, 2026 - 22:55:00Z (+37 minutes)
    # Brick stage-door courtyard after Critics' Preview curtain.
    # Hannah Doyle meets Julian and Simone apart from Lindholm's idling town car.
    # Zero cheap Hollywood forgiveness: Hannah refuses to rewrite 2023 London,
    # honors Simone's freedom, tells Gallagher both halves, and leaves Julian a
    # Royal Court card for any future London return on an actor-ratified charter.
    # =========================================================================
    p57 = (
        "I step forward thirty-seven minutes to Tuesday night at 10:55 PM in St. Mark's quiet brick stage-door "
        "courtyard under cold November streetlamp glow, standing beside Simone in her dark wool coat as Hannah "
        "Doyle steps away from Arthur Lindholm's idling black town car at the curb and Nadia Osei pauses ten "
        "paces back by the iron gate giving us clean space. Meeting Hannah's level gaze without offering a hand "
        "she has not asked for or fishing for absolution, I say plainly: "
        '"Thank you for letting Act Two speak without Arthur\'s commentary, Hannah. I did not walk out here '
        'hoping you would rewrite London twenty-twenty-three or tell me seven seconds of silence wipes out six '
        'weeks I broke at the Donmar. Whatever you told Robert Gallagher in the lobby and whatever you carry back '
        'to Heathrow belongs strictly to you."'
    )
    script57 = "\n".join([
        "EXT. ST. MARK REPERTORY - STAGE-DOOR COURTYARD - NIGHT",
        "",
        "Cold streetlamp light washes wet brick. At the curb, Arthur Lindholm's black town car idles empty while Nadia Osei waits politely by the iron gate. Hannah Doyle faces Julian and Simone three paces apart.",
        "",
        "JULIAN",
        "Thank you for letting Act Two speak without Arthur's commentary, Hannah. I did not walk out here hoping you would rewrite London twenty-twenty-three or tell me seven seconds of silence wipes out six weeks I broke at the Donmar. Whatever you told Robert Gallagher in the lobby and whatever you carry back to Heathrow belongs strictly to you.",
        "",
        "Hannah tucks her chilled hands neatly into her coat pockets, turning first toward Simone with unmistakable, unsentimental warmth.",
        "",
        "HANNAH",
        f"""Let me start with the person who actually held five hundred sixteen people hostage with a winter rasp. Simone, that three-count silence on page sixty-five was the freest, least policed acting I have witnessed in five years. {sc("M", "person_or_agent", "npc_hannah", 75, {"emotional": "deep_unsentimental_recognition -> clear_settled_dignity", "social_relational": "honored_simone_as_sovereign_peer_while_holding_julian_accountable_for_2023"}, "Hannah Doyle acknowledged Simone's uncoerced artistry and closed her 2023 ledger honestly without cheap forgiveness")}""",
        "Rafael stood right beside you like an equal partner instead of furniture. You did not need a single wire behind the glass.",
        "",
        "SIMONE",
        f"""Thank you, Hannah. And thank you for refusing to let Arthur Lindholm turn your London history into a club against our cast at intermission. We do not pretend your six weeks never happened either. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "incandescent_unmasked_exhilaration -> grounded_mutual_respect", "knowledge_gained": "Heard Hannah Doyle confirm directly that she gave Robert Gallagher both halves of the truth without letting Lindholm spin her"}, "Simone met Hannah Doyle peer-to-peer with grounded candor")}""",
        "",
        "Hannah shifts her gaze back to Julian, dry, clear-eyed, and utterly unbent.",
        "",
        "HANNAH",
        "No cheap absolution, Julian. You still cost me a year of my voice in twenty-twenty-three, and we are never going to drink champagne pretending that lighter was a charming phase. I told Robert Gallagher both halves straight before he got into his cab: London was real, and tonight belonged one hundred percent to the actors.",
        "Still, you earned one honest thing from me tonight. Take this card.",
        "",
        "She slides a plain cream Royal Court London card from her pocket and sets it cleanly into Julian's palm.",
        "",
        "HANNAH",
        "Tessa Byrne joins the Royal Court artistic panel next spring, and I sit on the visiting actors' committee. Arthur Lindholm is already calling West End venues to lock you out of London for spite.",
        "If you ever dare cross the Atlantic without his checkbook, Julian, send Daniel's next script to Tessa under an open, actor-ratified rehearsal charter. I will read it myself, and I will hold you to every comma.",
        "",
        "By the iron gate, Nadia Osei lowers her pen with quiet respect as Hannah raises one gloved hand toward a yellow cab at the corner.",
        "",
        "NADIA",
        f"""For the record, Miss Doyle, are you riding back to the Carlyle in Mr. Lindholm's car tonight? {sc("M", "person_or_agent", "npc_nadia", 50, {"emotional": "stunned_investigative_pivot -> crisp_closing_clarity", "knowledge_gained": "Witnessed Hannah Doyle reject Arthur Lindholm's waiting town car and hand Julian a Royal Court card on her own strict terms"}, "Nadia Osei observed Hannah Doyle walking away from Lindholm's town car independently")}""",
        "",
        "HANNAH",
        "Print this clean, Nadia: I paid for my own cab back to the hotel. Goodnight, Simone. Keep holding your porch, Julian.",
        "",
        "The yellow cab pulls away into West 44th Street traffic, leaving Arthur Lindholm's black town car idling empty at the curb.",
    ])

    beat57 = {
        "turn_metadata": {
            "beat_id": 57,
            "scene_title": "London Keeps Its Receipts",
            "location_id": "stage_door_alley",
            "in_world_timestamp": "2026-11-17T22:55:00Z",
            "in_world_day_label": "Tuesday, Nov 17, 2026 | 10:55 PM",
        },
        "author_simulation": {
            "time_step_duration": "37 minutes",
            "calendar_check": "Advances monotonically +37m from Tuesday 22:18:00Z Act Two curtain call to Tuesday 22:55:00Z brick stage-door courtyard.",
            "why_cut_here": "Delivers Season 1's honest moral reckoning with London 2023: Hannah Doyle refuses cheap Hollywood absolution, honors Simone's freedom as a peer, leaves Arthur Lindholm's town car idling empty in front of Nadia Osei, and plants the seed of Season 2's Royal Court actor-ratified London charter.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "reframing_reveal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah Doyle wants to close 2023 on her own unsentimental terms without serving Lindholm's vendetta or granting cheap forgiveness; Julian wants to accept her verdict cleanly without defending himself.",
                    "what_if_they_fail": "Any plea for mercy from Julian undoes his entire growth; letting Lindholm own the London exit traps St. Mark permanently inside a financier's blacklist.",
                    "why_now": "Right outside the stage door while Robert Gallagher is already drafting his review and Lindholm's town car waits at the curb.",
                },
                "value_charge_flip": "london_past: weaponized_ghost -> honest_unforgiven_standard_for_the_future",
                "active_opposition_and_clock": "Arthur Lindholm already calling West End venues to lock Julian out of London + Wednesday morning's capitalization reckoning.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Julian's genuine transformation tonight cannot erase what Hannah actually suffered in 2023 London. SHOULD: Adult accountability holds both the unhealed receipt of past harm and the real respect earned by changed conduct.",
            "pressure_and_dilemma": "Julian walks away without comfortable absolution, holding a Royal Court card that demands he prove his new craft on London's toughest independent ground without Lindholm's money.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_critics_freeze_silence_oath",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Remains binding through Thursday Opening Night curtain; zero directorial notes offered in the courtyard.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Hannah explicitly cites Simone's three-count silence on page sixty-five as proof of genuine artistic sovereignty.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Hannah's Royal Court invitation explicitly specifies sending Daniel's next script under an actor-ratified charter.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Hannah notes Rafael stood beside Simone as an equal partner instead of furniture.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Nadia Osei stays ten paces back with clean journalistic courtesy, catching only Hannah's crisp on-record cab line.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone stands squarely beside Julian as an equal partner, greeting Hannah without a flicker of insecurity.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": [
                        "Julian accepted 2023 London without begging for forgiveness",
                        "Simone respected her scar while owning Cue Forty-Two completely",
                        "Arthur Lindholm is already working his West End contacts to lock Julian out of London",
                    ],
                    "falsely_believes": [
                        "Julian may hesitate a full year before daring to send a script to Tessa Byrne under her oversight",
                    ],
                    "hides": [
                        "Quiet peace riding back to her hotel in a cab she paid for herself",
                    ],
                    "must_not_know": [
                        "How fiercely Martha is about to confront Arthur Lindholm over the $480,000 spring bridge tomorrow morning",
                    ],
                    "nested_tom": [
                        "Hannah believes Julian will actually honor an actor-ratified Royal Court charter if he decides to return to London",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Hannah Doyle told Robert Gallagher both halves of the truth honestly and rejected Arthur Lindholm's town car",
                        "Hannah gave Julian Tessa Byrne's Royal Court card for a future London return on an actor-ratified charter",
                    ],
                    "falsely_believes": [
                        "Arthur Lindholm will soften his London withdrawal once Gallagher's rave leaks tomorrow morning",
                    ],
                    "hides": [
                        "Deep quiet admiration for Hannah's iron dignity and Julian's unadorned stillness beside her",
                    ],
                    "must_not_know": [
                        "That her own agent is about to send a major spring Berlin/Montreal film offer by Friday morning",
                    ],
                    "nested_tom": [
                        "Simone believes Hannah left New York knowing St. Mark is genuinely clean",
                    ],
                },
                "npc_nadia": {
                    "knows": [
                        "Hannah Doyle paid for her own yellow cab rather than riding back in Lindholm's waiting town car",
                    ],
                    "falsely_believes": [
                        "Lindholm will quietly disappear from St. Mark's story after tonight",
                    ],
                    "hides": [
                        "Crisp satisfaction filing one of the cleanest theater dispatches of her year",
                    ],
                    "must_not_know": [
                        "The exact terms written on Tessa Byrne's Royal Court card",
                    ],
                    "nested_tom": [
                        "Nadia believes Lindholm's empty idling town car is the single best closing image for her Wednesday column",
                    ],
                },
            },
            "cause_and_effect": "Hannah Doyle witnessed Simone and Rafael's sovereign Act Two triumph in Beat 56 -> Because of that, she walks past Lindholm's town car to tell Simone and Julian both halves of the truth honestly—refusing to excuse 2023 London while offering a strict Royal Court standard for any future London return -> Irreversible consequence: London 2023 settles without cheap fantasy, Lindholm's ambush fails publicly, and Season 2's Royal Court path opens.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Hugs Julian tearfully and promises to star in his next Broadway play.",
                    "original_chosen_reaction": "Explicitly declines champagne forgiveness ('You still cost me a year of my voice'), honors Simone peer-to-peer, hands Julian a rigorous Royal Court oversight card, and hails her own yellow cab.",
                    "new_light_reframe": "Protects the story's adult realism: real reconciliation is earned through strict standards, never amnesia.",
                    "voice_fingerprint_check": "Dry, exacting London theater rigor ('No cheap absolution', 'I paid for my own cab').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gets territorial over Julian's past actress standing in the alley.",
                    "original_chosen_reaction": "Thanks Hannah directly peer-to-peer and acknowledges her 2023 London injury without flinching.",
                    "new_light_reframe": "Shows Simone's complete adult self-possession.",
                    "voice_fingerprint_check": "Direct, unvarnished Broadway lead clarity ('We do not pretend your six weeks never happened either').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sober, grounding weight holding Tessa Byrne's card—no fantasy forgiveness, just clean adult respect and a real bar to clear.",
                    "whole_life_pressure": "Wednesday morning's financial reckoning with Martha and Lindholm arrives in twelve hours.",
                    "sensory_perceptions": {
                        "sight": "Tail lights of Hannah's yellow cab fading past Lindholm's idling black sedan.",
                        "hearing": "Cold November breeze rattling the iron courtyard gate.",
                        "touch_and_kinesthetics": "Crisp cream cardstock resting steady inside his palm.",
                        "smell": "Wet pavement and winter wool.",
                        "taste": "Cold night air.",
                    },
                    "triggered_memories": ["Standing outside the Donmar stage door in November 2023 telling himself Hannah was simply too fragile for his method—finally seeing how small he was then."],
                    "emotions": {
                        "surface_emotion": "sober_unflinching_grace",
                        "hidden_underlying_emotion": "deep_quiet_peace_carrying_honest_accountability",
                    },
                    "needs": ["Walk Simone inside to warm up her voice and face Wednesday's capitalization ledger cleanly"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, earned release stepping into her own cab with zero debt owed to either man.",
                    "whole_life_pressure": "Needs six solid hours of sleep before her Wednesday morning call with Tessa Byrne in London.",
                    "sensory_perceptions": {
                        "sight": "Simone and Julian standing side by side under the amber alley bulb—neither posturing, neither hiding.",
                        "hearing": "Yellow cab brakes hissing gently at the corner of 44th Street.",
                        "touch_and_kinesthetics": "Warm leather cab handle cool beneath her gloved fingers.",
                        "smell": "Rain-damp asphalt.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Swearing on a London bus in 2023 that she would never let a director dictate her breath again."],
                    "emotions": {
                        "surface_emotion": "cool_settled_authority",
                        "hidden_underlying_emotion": "genuine_quiet_closure",
                    },
                    "needs": ["Get back to the hotel, bill her own room change if needed, and brief Tessa Byrne honestly"],
                    "intentions": "Tell Tessa Byrne that Julian Kaczmarek finally learned to leave the room to his actors—and hold him strictly to paper if he ever comes back.",
                    "internal_monologue": "I said every word I owed myself, and not a syllable more. Let Arthur sit alone in his sedan.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Warm, steady pride watching Julian take Hannah's unsoftened truth without flinching or deflecting.",
                    "whole_life_pressure": "Needs vocal rest and warm tea immediately so her slight rasp clears cleanly before Thursday Opening Night.",
                    "sensory_perceptions": {
                        "sight": "Julian holding the cream Royal Court card calmly under the streetlamp.",
                        "hearing": "Distant honk on Eighth Avenue as Hannah's cab turns uptown.",
                        "touch_and_kinesthetics": "Wool scarf tucked snug around her warmed throat.",
                        "smell": "Cold November air and damp brick.",
                        "taste": "Faint ginger honey.",
                    },
                    "triggered_memories": ["Standing in this same brick alley Saturday night locking Julian behind strict formality."],
                    "emotions": {
                        "surface_emotion": "poised_warm_lucidity",
                        "hidden_underlying_emotion": "deep_unshakeable_certainty_in_their_partnership",
                    },
                    "needs": ["Protect her voice tomorrow and stand with the company through Thursday Opening Night"],
                    "intentions": "Head back inside for her bag and walk home quietly with Julian after the courtyard clears.",
                    "internal_monologue": "She didn't forgive London cheaply, and he didn't ask her to. That is the man I can actually build a life beside.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline-fueled producer focus assembling real domestic numbers before midnight.",
                    "whole_life_pressure": "Three independent Broadway arts backers are on speakerphone in her upstairs office weighing a $480,000 spring bridge.",
                    "sensory_perceptions": {
                        "sight": "Yellow legal pad covered in revised weekly royalty cuts and domestic recoupment lines.",
                        "hearing": "A veteran downtown producer laughing warmly over speakerphone after hearing about Gallagher's seven-second hush.",
                        "touch_and_kinesthetics": "Black felt pen scratching fast across margin math.",
                        "smell": "Stale office coffee and paper.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Refusing to let a hedge-fund backer dictate casting on her 2009 revival."],
                    "emotions": {
                        "surface_emotion": "razor_executive_drive",
                        "hidden_underlying_emotion": "fierce_joy_reclaiming_her_independence",
                    },
                    "needs": ["Lock her $480,000 domestic bridge commitments before Arthur Lindholm walks in at 11:30 AM tomorrow"],
                    "intentions": "Slash her own producing fee in half on paper so St. Mark never has to crawl back to Arthur Lindholm.",
                    "internal_monologue": "Half my royalty for full independence and a real Broadway run. Sign the term sheet by ten AM, boys, and watch Arthur's face at eleven-thirty.",
                    "offscreen_activity": "Works the phones upstairs in her St. Mark office with three independent domestic arts investors, cutting her own producer's fee in half to assemble a lean $480,000 spring capitalization bridge before Wednesday morning.",
                },
            ],
        },
        "screenplay_beat": {"script": script57},
        "player_handoff": {
            "active_dilemma": "Hannah Doyle settled London 2023 honestly and handed you a Royal Court standard while rejecting Lindholm's car—now Wednesday morning arrives with Robert Gallagher's early verdict and Arthur Lindholm's final financial reckoning.",
            "prompt": "Fast-forward twelve hours and thirty-five minutes to Wednesday at 11:30 AM in St. Mark's mezzanine lounge as Martha, Daniel, and Arthur Lindholm confront the real capitalization ledger beside Robert Gallagher's early dispatch.",
        },
    }

    # =========================================================================
    # BEAT 58: Wed Nov 18, 2026 - 11:30:00Z (+12 hours 35 minutes, Time Skip #1)
    # Mezzanine lounge walnut table, Wednesday morning.
    # Robert Gallagher's early notice & Nadia's follow-up spark $910K advance!
    # ZERO CHEAP HOLLYWOOD FANTASY: Arthur Lindholm confirms his $2.2M West End
    # withdrawal is PERMANENT and refuses any domestic expansion beyond Paragraph 7;
    # Martha slashes her own producer's fee in half and closes a lean $480K
    # independent domestic bridge requiring >=92% weekly grosses!
    # =========================================================================
    p58 = (
        "I fast-forward twelve hours and thirty-five minutes to Wednesday morning at 11:30 AM in St. Mark's "
        "sunlit mezzanine lounge, sitting across the walnut table with Martha Rosen and Daniel while an early "
        "galley proof of Robert Gallagher's embargoed Opening Night notice and Nadia Osei's morning column sit "
        "beside Martha's red-lined accounting ledger and Arthur Lindholm lays a single crisp termination sheet "
        "for London West End financing onto the wood. Looking straight at Arthur without gloat or begging while "
        "Martha holds her own signed domestic bridge sheet ready beside her coffee cup, I say evenly: "
        '"Keep your London termination sheet right where it sits, Arthur. Nobody around this table is asking '
        'you to rewrite your checkbook because Robert Gallagher called Simone and Rafael the bravest thirty '
        'seconds on West Forty-Fourth Street. Sign your domestic Paragraph Seven escrow release cleanly, keep '
        'your two-point-two million in Mayfair, and let Martha put our real spring numbers on the wood."'
    )
    script58 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING",
        "",
        "Sharp November sunlight cuts across the walnut table. Robert Gallagher's embargoed proof sheet sits beside Martha's accounting binder. Arthur Lindholm slides a crisp London withdrawal document across the grain opposite Julian, Martha, and Daniel.",
        "",
        "JULIAN",
        "Keep your London termination sheet right where it sits, Arthur. Nobody around this table is asking you to rewrite your checkbook because Robert Gallagher called Simone and Rafael the bravest thirty seconds on West Forty-Fourth Street. Sign your domestic Paragraph Seven escrow release cleanly, keep your two-point-two million in Mayfair, and let Martha put our real spring numbers on the wood.",
        "",
        "Lindholm clicks his gold pen calmly, signing the domestic Paragraph Seven release line with impeccable manners and zero warmth.",
        "",
        "LINDHOLM",
        f"""Congratulations on Gallagher's proof, truly. Even his sharp warning that an austere cut leaves zero cushion across six months reads like catnip for Manhattan subscribers. {sc("M", "person_or_agent", "npc_lindholm", 75, {"location": "exiting_st_mark_permanently_for_london", "emotional": "cool_cornered_defiance -> glacial_long_game_exit", "social_relational": "permanently_terminated_west_end_co_financing_and_exited_st_mark_board"}, "Arthur Lindholm confirmed his $2.2M West End pullback permanently while honoring only legally bound domestic Paragraph 7 escrow")}""",
        "Still, let us not confuse a glowing notice with solvency, Martha. My two-point-two million for London is gone permanently, I am not funding one dollar beyond Paragraph Seven's six-month domestic floor, and my partners hold first-call leases on two premier West End houses. Drop below ninety-two percent weekly capacity in January, and your spring ledger bleeds out.",
        "",
        "Martha taps a single blue-bound term sheet squarely onto the walnut table, meeting Lindholm's eyes without blinking.",
        "",
        "MARTHA",
        f"""Advance box office crossed nine hundred ten thousand dollars by ten-thirty this morning, Arthur. And read the blue folder before you collect your coat. {sc("M", "person_or_agent", "npc_martha", 75, {"emotional": "fierce_all_in_solidarity -> sovereign_independent_command", "social_relational": "severed_financial_dependence_on_lindholm_via_lean_domestic_bridge"}, "Martha slashed her own producer royalty in half and closed an independent $480,000 domestic bridge to survive without Lindholm's West End capital")}""",
        "I cut my own producing royalty in half at eight AM and closed a four-hundred-eighty-thousand-dollar independent domestic arts bridge with zero West End strings. Yes, our margins stay razor-lean and we have to earn ninety-two percent every single week through January, but St. Mark belongs to us, not your syndicate.",
        "",
        "Daniel lifts Gallagher's proof sheet gently, reading one underlined sentence aloud with dry precision.",
        "",
        "DANIEL",
        "Listen to Gallagher's closing line before you go, Arthur: 'For once, a celebrated director's boldest stroke was dismantling his own parlor trick and vanishing from the room.' London is bigger than two Mayfair leases.",
        "",
        "Lindholm slips his gold pen cleanly inside his cashmere breast pocket and rises without a flicker of theatrics.",
        "",
        "LINDHOLM",
        "We shall see next spring in London, Daniel. Enjoy Opening Night tomorrow, Martha. Hold ninety-two percent in February snow, and I will tip my hat from across the ocean.",
        "",
        "The heavy glass mezzanine doors swing quietly shut behind Arthur Lindholm. Martha lets out one sharp breath, looking across at Julian and Daniel.",
        "",
        "MARTHA",
        "He did not blink, and neither did we. No fairy tale, Julian, no London windfall, just real lean Broadway math and a sold-out Opening Night tomorrow. Now go rest; Greg Okafor and his wife take Row Six tomorrow at eight sharp.",
    ])

    beat58 = {
        "turn_metadata": {
            "beat_id": 58,
            "scene_title": "The Gallagher Verdict and the Empty Ledger",
            "location_id": "mezzanine_lounge",
            "in_world_timestamp": "2026-11-18T11:30:00Z",
            "in_world_day_label": "Wednesday, Nov 18, 2026 | 11:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 35 minutes",
            "calendar_check": "Advances monotonically +12h 35m (Time Skip #1) from Tuesday 22:55:00Z courtyard to Wednesday 11:30:00Z mezzanine lounge.",
            "why_cut_here": "Locks the Plot Verdict (Axis 1) with strict HBO realism and zero Hollywood magic: Robert Gallagher's rave surges advance sales to $910K while warning of austere fragility; Lindholm keeps his $2.2M London pullback permanent and exits cleanly as a future London rival; Martha pays real personal cost (cutting her own royalty in half) to close a lean $480K domestic bridge requiring >=92% weekly capacity.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Arthur Lindholm wants Martha to feel the permanent sting of losing $2.2M in London money; Martha wants clean financial sovereignty for St. Mark's Broadway run without begging.",
                    "what_if_they_fail": "Without Martha's royalty cut and domestic bridge, St. Mark's spring capitalization collapses even with a Gallagher rave.",
                    "why_now": "Twenty-four hours before Opening Night while early critical buzz peaks and domestic bridge backers must sign.",
                },
                "value_charge_flip": "financial_solvency: lindholm_dependent_crisis -> lean_sovereign_survival_with_london_lost",
                "active_opposition_and_clock": "Permanent loss of $2.2M West End financing + strict >=92% weekly capacity floor through winter snow + Lindholm's West End leases.",
                "someone_behaves_badly": "Arthur Lindholm congratulates them smoothly on Gallagher's rave purely to remind Martha coldly that her margins will bleed out in January snow without his London capital.",
            },
            "core_problem": "IS: Winning the critics does not automatically pay off a vengeful financier's $2.2M exit. SHOULD: True independence requires accepting leaner margins and real sacrifice rather than trading back artistic integrity for comfort.",
            "pressure_and_dilemma": "St. Mark survives Opening Night and spring on its own feet, yet permanently forfeits Lindholm's West End safety net—meaning every winter week above 92% must be earned live.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_critics_freeze_silence_oath",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Holds cleanly through tomorrow's Opening Night curtain.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Gallagher's proof explicitly praises the thirty seconds on the porch as the bravest acting on 44th Street.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Daniel's locked text stands ready for final Guild Opening Night sealing tomorrow.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Paragraph 7 escrow is now formally signed and released cleanly by Lindholm.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Gallagher's proof and Nadia Osei's column honor ensemble parity cleanly.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Quietly steady offstage as Simone rests her voice for Thursday Opening Night.",
                },
            ],
            "who_knows_what": {
                "npc_lindholm": {
                    "knows": [
                        "Martha slashed her own producing royalty in half to close a $480K domestic arts bridge without him",
                        "Advance box office crossed $910,000 by 10:30 AM",
                        "His domestic Paragraph 7 escrow is legally bound while his $2.2M London capital stays permanently withdrawn",
                    ],
                    "falsely_believes": [
                        "Julian has zero viable independent path into London past his Mayfair leases",
                    ],
                    "hides": [
                        "Cold, grudging recognition that Martha Rosen just outplayed his squeeze",
                    ],
                    "must_not_know": [
                        "That Hannah Doyle already handed Julian Tessa Byrne's Royal Court card last night",
                    ],
                    "nested_tom": [
                        "Lindholm believes February winter snow will test Martha's 92% floor harder than critics ever could",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Her independent domestic bridge closes St. Mark's spring gap if weekly capacity holds >=92%",
                        "Lindholm is permanently out of St. Mark's boardroom and London stays off the table for now",
                    ],
                    "falsely_believes": [
                        "Simone and Rafael will happily sign a clean six-month Broadway lock without outside film conflicts",
                    ],
                    "hides": [
                        "Fierce, breathless pride standing completely independent for the first time in a decade",
                    ],
                    "must_not_know": [
                        "That Simone is about to receive a six-week spring Berlin/Montreal film shoot offer Friday morning",
                    ],
                    "nested_tom": [
                        "Martha believes Julian will back her 92% floor enthusiastically when spring contracts come up",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Robert Gallagher praised both the austere silence and Julian's decision to vanish from the room",
                        "St. Mark is financially independent on razor-lean domestic margins",
                    ],
                    "falsely_believes": [
                        "London is purely a distant hypothetical until next autumn",
                    ],
                    "hides": [
                        "Quiet creative itch—two opening pages of a brand-new play already drafted in his coat pocket",
                    ],
                    "must_not_know": [
                        "That Tessa Byrne at the Royal Court is about to email him directly by Saturday afternoon",
                    ],
                    "nested_tom": [
                        "Daniel believes Arthur Lindholm underestimates how fast word travels from Row Four to London's independent theaters",
                    ],
                },
            },
            "cause_and_effect": "Robert Gallagher's stunning early notice surged advance sales to $910K after Beat 56-57 -> Because of that, Arthur Lindholm honors only his bound domestic Paragraph 7 escrow while permanently keeping $2.2M in London pulled, forcing Martha to slash her own producing royalty in half to close an independent $480K domestic bridge -> Irreversible consequence: St. Mark survives Broadway cleanly on lean 92%-capacity margins, Lindholm exits St. Mark permanently, and London becomes a real Season 2 contest.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lindholm",
                    "obvious_cliche_reaction": "Admits defeat dramatically or gets arrested for financial fraud.",
                    "original_chosen_reaction": "Signs his bound domestic release with flawless courtesy, keeps his $2.2M London capital permanently withdrawn, and exits cleanly wagering on February snow and his West End leases.",
                    "new_light_reframe": "Maintains *Succession*-grade institutional credibility—powerful investors rarely implode neatly; they pivot to the next arena.",
                    "voice_fingerprint_check": "Smooth, cold institutional finance voice ('catnip for Manhattan subscribers', 'Hold ninety-two percent in February snow').",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Magically receives a billionaire angel check replacing all $2.2M overnight.",
                    "original_chosen_reaction": "Cuts her own producer's royalty in half to close a lean $480K domestic bridge with a tight 92% weekly threshold.",
                    "new_light_reframe": "Makes Martha's victory deeply earned through real personal financial sacrifice.",
                    "voice_fingerprint_check": "Hard-nosed Broadway ledger clarity ('cut my own producing royalty in half at eight AM', 'razor-lean').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, unsentimental relief seeing the final financial illusion burn away—real margins, real independence, zero fairy tales.",
                    "whole_life_pressure": "Opening Night curtain arrives tomorrow at 8:00 PM; Tessa Byrne's Royal Court card still sits neatly inside his jacket pocket.",
                    "sensory_perceptions": {
                        "sight": "Gallagher's crisp galley proof resting beside Martha's blue domestic bridge folder.",
                        "hearing": "Heavy glass doors sighing cleanly shut behind Arthur Lindholm.",
                        "touch_and_kinesthetics": "Warm sunlit walnut steady under his forearms.",
                        "smell": "Black coffee and fresh printer ink.",
                        "taste": "Bitter roast coffee.",
                    },
                    "triggered_memories": ["Arthur Lindholm pushing a $150,000 navy folder across this exact wood four days ago."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_poise",
                        "hidden_underlying_emotion": "fierce_admiration_for_martha_courage",
                    },
                    "needs": ["Prepare quietly for Thursday Opening Night and celebrate the company cleanly"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarating lightness standing free of Arthur Lindholm's boardroom shadow even with half her personal royalty gone.",
                    "whole_life_pressure": "Needs to counter-sign Claire's resident production-stage-manager contract before Opening Night call tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Lindholm's neat blue ink drying on Paragraph Seven's release line.",
                        "hearing": "Daniel reading Gallagher's closing sentence aloud with quiet relish.",
                        "touch_and_kinesthetics": "Solid blue cardboard binding of her independent term sheet under her knuckles.",
                        "smell": "Morning coffee and sunlit walnut.",
                        "taste": "Warm espresso.",
                    },
                    "triggered_memories": ["Calling her lawyer at midnight last night to slash her own royalty rate so her cast would never wear a leash again."],
                    "emotions": {
                        "surface_emotion": "crisp_triumphant_pragmatism",
                        "hidden_underlying_emotion": "deep_pride_owning_her_theater_again",
                    },
                    "needs": ["Get Claire's resident contract signed and run a flawless Opening Night tomorrow"],
                    "intentions": "Send Julian off to rest, finalize Opening Night guest seating including Greg Okafor and his wife, and hold her 92% line.",
                    "internal_monologue": "Half my royalty for full air in my lungs. Worth every single penny, Arthur.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet creative fire stirring now that *The Glass Porch* stands cleanly on its own feet.",
                    "whole_life_pressure": "Must deliver the final Dramatists Guild sealed run script to Claire before Opening Night call tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Underlined lines on Gallagher's proof sheet praising his four final words.",
                        "hearing": "The clean click of Lindholm's gold pen disappearing back into cashmere.",
                        "touch_and_kinesthetics": "Folded yellow pages of a brand-new draft resting warm inside his breast pocket.",
                        "smell": "Fresh newspaper ink and coffee.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Sitting in Row Four two weeks ago convinced his play was being butchered by a vanity director."],
                    "emotions": {
                        "surface_emotion": "dry_vindicated_calm",
                        "hidden_underlying_emotion": "deep_creative_hunger_for_the_next_play",
                    },
                    "needs": ["Seal the permanent Opening Night script tomorrow and retire the Guild Firewall cleanly"],
                    "intentions": "Bring the Guild sealed copy to Claire tomorrow evening before Opening Night half-hour.",
                    "internal_monologue": "Gallagher saw every silent count we fought for. And Arthur thinks London only has two theaters. Wait until he reads what I started at two AM.",
                },
                {
                    "character_id": "npc_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined aristocrat's pride refusing to let a New York defeat turn sloppy.",
                    "whole_life_pressure": "Afternoon call with London West End producers to lock his competing spring transfer slot.",
                    "sensory_perceptions": {
                        "sight": "Martha's blue domestic term sheet gleaming cleanly on walnut.",
                        "hearing": "Daniel's quiet barb about Mayfair leases.",
                        "touch_and_kinesthetics": "Heavy glass handle cool in his palm as he leaves St. Mark for good.",
                        "smell": "Cold lobby air rushing up from West 44th Street.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Underestimating Martha Rosen once before in 2016—resolving never to make that mistake in London."],
                    "emotions": {
                        "surface_emotion": "suave_unruffled_courtesy",
                        "hidden_underlying_emotion": "sharp_strategic_resolve_for_london_spring",
                    },
                    "needs": ["Close his rival West End transfer block cleanly and monitor St. Mark's January grosses from afar"],
                    "intentions": "Step into his waiting car, cut St. Mark off his New York ledger permanently, and secure London.",
                    "internal_monologue": "Bravo, Martha. You bled your own fee to stay standing. Let us see how your independent bridge holds up in February snow—and keep Julian Kaczmarek out of my West End houses.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Restful, grounded peace conserving her voice at Grove Street ahead of Opening Night.",
                    "whole_life_pressure": "Her agent left a quick voicemail saying an exciting international film script just landed for spring—she has not opened the email yet, choosing vocal rest today.",
                    "sensory_perceptions": {
                        "sight": "Pale Wednesday sun filtering through West Village curtains onto her radiator.",
                        "hearing": "Steam hissing softly beside a mug of honey-thyme tea.",
                        "touch_and_kinesthetics": "Warm knit blanket around her shoulders.",
                        "smell": "Thyme, honey, and clean linen.",
                        "taste": "Warm honey tea.",
                    },
                    "triggered_memories": ["Hearing Hannah Doyle call her Act Two stillness the freest acting in five years."],
                    "emotions": {
                        "surface_emotion": "serene_unhurried_rest",
                        "hidden_underlying_emotion": "deep_anticipation_for_opening_night_with_julian",
                    },
                    "needs": ["Recover full vocal clarity by Thursday 6:50 PM Opening Night call"],
                    "intentions": "Stay off her voice all day and meet the whole company gleaming at St. Mark tomorrow evening.",
                    "internal_monologue": "Vocal rest today. Tomorrow we open The Glass Porch on Broadway, and then Julian comes home with me to Grove Street with zero armor left.",
                    "offscreen_activity": "Rests her voice quietly at her Grove Street walk-up with honey-thyme tea, postponing her agent's unread spring film inquiry until after Thursday Opening Night.",
                },
            ],
        },
        "screenplay_beat": {"script": script58},
        "player_handoff": {
            "active_dilemma": "Arthur Lindholm is permanently gone along with his $2.2M London capital, Martha's lean independent domestic bridge holds St. Mark alive on 92% margins, and Opening Night arrives tomorrow.",
            "prompt": "Fast-forward thirty-one hours and twenty minutes to Thursday Opening Night at 6:50 PM in the warm St. Mark green room as Greg Okafor arrives off-duty with his wife Denise, Daniel brings the final Guild script to retire the Comma Firewall, and Claire signs her resident contract.",
        },
    }

    # =========================================================================
    # BEAT 59: Thu Nov 19, 2026 - 18:50:00Z (+31 hours 20 minutes, Time Skip #2)
    # St. Mark Green Room — OPENING NIGHT (70 minutes to curtain).
    # Beat 42 CALLBACK: Greg Okafor arrives off-duty with his wife Denise using
    # the two personal Thursday tickets Claire saved under her name!
    # Daniel delivers the permanent Dramatists Guild run copy, explicitly
    # retiring trg_guild_comma_firewall (active -> expired)!
    # Claire signs Martha's resident Broadway PSM contract; Rafael stands proud
    # as equal co-lead with his family out front.
    # =========================================================================
    p59 = (
        "I fast-forward thirty-one hours and twenty minutes to Thursday Opening Night at 6:50 PM in St. Mark's "
        "warm backstage green room, seventy minutes before curtain, where yellow flowers sit beside Claire's "
        "stamped callboard, Rafael adjusts his cuff beside Simone, Daniel sets the bound Dramatists Guild run "
        "script onto the table, and Actors' Equity Deputy Greg Okafor steps quietly to the doorway off-duty in "
        "a dark wool blazer beside his wife Denise on their way to row six. Greeting Greg and Denise warmly "
        "without crossing into a single backstage note while my moratorium holds through curtain, I smile once "
        "and say evenly: "
        '"Welcome to Opening Night, Denise, and thank you for coming off the clock, Greg. Tell me our brass '
        'relic is still locked tight in File Forty-Four-B before you take row six, because Daniel just brought '
        'down the permanent Guild run copy and Claire is finally making her desk here official."'
    )
    script59 = "\n".join([
        "INT. ST. MARK REPERTORY - GREEN ROOM - EVENING",
        "",
        "Opening Night flowers line the green-room counter. Daniel sets a heavy Guild-bound master script beside Claire's desk as Rafael straightens his collar next to Simone. At the doorway, Greg Okafor stands off-duty in a neat dark blazer beside his wife Denise.",
        "",
        "JULIAN",
        "Welcome to Opening Night, Denise, and thank you for coming off the clock, Greg. Tell me our brass relic is still locked tight in File Forty-Four-B before you take row six, because Daniel just brought down the permanent Guild run copy and Claire is finally making her desk here official.",
        "",
        "Denise laughs softly, shaking Julian's hand while Greg lifts two crisp house tickets in a dry, genuine salute.",
        "",
        "GREG",
        f"""File Forty-Four-B is double-keyed in our West Forty-Sixth Street vault forever, Julian, and my wife made me promise zero union shop talk tonight. {sc("M", "person_or_agent", "npc_greg", 50, {"location": "green_room", "emotional": "grave_unshakeable_backing -> warm_off_duty_respect", "social_relational": "attending_opening_night_as_honored_guest_with_wife_denise"}, "Greg Okafor attended Thursday Opening Night off-duty with his wife Denise using the personal tickets Claire saved in Beat 42")}""",
        "Still, let one deputy say this before curtain: two weeks ago I walked into your loft expecting a disciplinary mess. Tonight I paid face value for two orchestra seats to watch honest work. Break legs, Simone and Rafael.",
        "",
        "Rafael steps forward cleanly, shaking Greg's hand with bright, grounded pride.",
        "",
        "RAFAEL",
        f"""My mother and two cousins are already sitting in row eight staring at my name above the title next to Simone's, Greg. Thanks for locking that ink down tight. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "grounded_brotherhood_trust -> radiant_earned_autonomy", "social_relational": "standing_fully_sovereign_as_broadway_co_lead"}, "Rafael entered Opening Night with his family in the house and permanent equal above-the-title billing")}""",
        "",
        "Greg and Denise step out toward the lobby as Daniel slides the heavy bound master copy cleanly onto Claire's desk and signs the inside cover.",
        "",
        "DANIEL",
        f"""Permanent Dramatists Guild run copy stamped and locked for the Broadway run and spring publication, Claire. Halvorsen is back in Chicago, Arthur Lindholm is out of our boardroom, and nobody touched a comma without my hand. My Guild Comma Firewall has finished its tour of duty; retire it cleanly from your active watch sheet. {sc("N", "rule_or_effect", "trg_guild_comma_firewall", 75, {"activation_status": "active -> expired", "intensity_level": "mission_accomplished_permanent_text_locked"}, "Daniel delivered the sealed permanent Dramatists Guild run script on Opening Night, cleanly retiring the Guild Comma Firewall", trigger_id="trg_guild_comma_firewall", targets=["npc_daniel", "npc_halvorsen", "npc_martha"])}""",
        "",
        "Claire slides a crisp two-page contract signed by Martha across her desk, tapping her black pen neatly onto the signature line with wry, unmistakable pride.",
        "",
        "CLAIRE",
        f"""Retired and logged in permanent ink, Daniel. And Martha just signed my resident Broadway production stage manager contract through next summer, so nobody is stealing my headset anytime soon. {sc("M", "person_or_agent", "npc_claire", 50, {"emotional": "fierce_vindicated_respect -> deep_settled_command", "social_relational": "signed_permanent_resident_broadway_psm_contract"}, "Claire signed her permanent resident production stage manager contract for the Broadway run")}""",
        "",
        "Simone touches her fingers briefly against the bound script cover, voice completely clear and warm again, meeting Julian's eyes across the bright room.",
        "",
        "SIMONE",
        "Voice is clear as glass, Julian. Seventy minutes until our moratorium runs out and I take you straight past Sardi's back to Grove Street. Go take your back-row seat one last time.",
    ])

    beat59 = {
        "turn_metadata": {
            "beat_id": 59,
            "scene_title": "Opening Night Callboard",
            "location_id": "green_room",
            "in_world_timestamp": "2026-11-19T18:50:00Z",
            "in_world_day_label": "Thursday, Nov 19, 2026 | 6:50 PM",
        },
        "author_simulation": {
            "time_step_duration": "31 hours 20 minutes",
            "calendar_check": "Advances monotonically +31h 20m (Time Skip #2) from Wednesday 11:30:00Z mezzanine lounge to Thursday Opening Night 18:50:00Z green room.",
            "why_cut_here": "Pays off Greg Okafor's Beat 42 personal-ticket callback with his wife Denise, settles Daniel's playwright sovereignty by cleanly retiring trg_guild_comma_firewall, locks Claire's resident PSM status, celebrates Rafael's family seeing equal billing above the title, and tees up Opening Night curtain.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Every collaborator wants to mark Opening Night cleanly without hollow nostalgia—sealing the script, honoring union parity, and stepping onstage free.",
                    "what_if_they_fail": "Opening Night pressure could still tempt old ego posturing if anyone forgets how hard each boundary was won.",
                    "why_now": "Seventy minutes before Opening Night curtain—the final performance under Julian's Critics' Freeze moratorium.",
                },
                "value_charge_flip": "company_guardrails: defensive_wartime_shields -> permanent_earned_craft_home",
                "active_opposition_and_clock": "70 minutes to Opening Night curtain + official print reviews embargo lifting at 11:00 PM.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Wartime legal firewalls are giving way to the permanent reality of a live Broadway run. SHOULD: Healthy creative institutions outlive the crises that forged them.",
            "pressure_and_dilemma": "One final Opening Night performance stands between Julian's hands-off moratorium and life after the marquee lights settle.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "expired_explicitly",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Retires cleanly as Daniel locks the permanent Dramatists Guild Broadway run and publication text with zero unauthorized edits.",
                },
                {
                    "trigger_id": "trg_critics_freeze_silence_oath",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Enters its final two hours; Julian keeps zero backstage notes until Opening Night curtain falls.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Simone's voice is fully restored entering Opening Night's Act Two climax.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Greg Okafor confirms File 44-B stays locked forever and Rafael's family sees his name dead-equal above the title.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Holds cleanly through tonight's Opening Night embargo lift.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone explicitly invites Julian home to Grove Street tonight past Sardi's noise.",
                },
            ],
            "who_knows_what": {
                "npc_greg": {
                    "knows": [
                        "The tarnished brass lighter remains permanently archived under File 44-B",
                        "This company earned Opening Night cleanly inside every Equity and Guild rule",
                    ],
                    "falsely_believes": [
                        "Tonight will be purely a quiet night at the theater with zero future union complications",
                    ],
                    "hides": [
                        "Genuine personal warmth proud to bring his wife Denise to a play he actually respects",
                    ],
                    "must_not_know": [
                        "About Hannah Doyle's Royal Court charter or Simone's upcoming spring film inquiry",
                    ],
                    "nested_tom": [
                        "Greg believes Julian Kaczmarek is the rarest case on Broadway—a director who learned from a citation instead of resenting it",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "His permanent Guild run script is locked and trg_guild_comma_firewall is cleanly retired",
                        "Claire signed her resident Broadway PSM contract",
                    ],
                    "falsely_believes": [
                        "He will wait until next week to show Julian his two new opening pages",
                    ],
                    "hides": [
                        "Quiet brotherhood watching Simone, Rafael, Claire, and Julian step into Opening Night united",
                    ],
                    "must_not_know": [
                        "That Tessa Byrne at the Royal Court is preparing to reach out this weekend",
                    ],
                    "nested_tom": [
                        "Daniel believes Claire locking in as resident PSM guarantees the show stays sharp long after opening week",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "She is officially St. Mark's resident Broadway PSM through summer",
                        "The god-mic stays locked for one final Opening Night performance",
                    ],
                    "falsely_believes": [
                        "Julian will take his coiled XLR cable back after Opening Night bows",
                    ],
                    "hides": [
                        "Quiet, fierce joy holding the permanent master book of a hit Broadway drama",
                    ],
                    "must_not_know": [
                        "That Martha's 92% winter capacity floor will spark a sharp spring-leave clash on Saturday",
                    ],
                    "nested_tom": [
                        "Claire believes Simone and Julian are finally heading home without a single rehearsal shadow between them",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "His mother and cousins are sitting in Row Eight reading his name above the title beside Simone's",
                    ],
                    "falsely_believes": [
                        "Opening Night closes every piece of unfinished business from November",
                    ],
                    "hides": [
                        "Deep emotional swell seeing his mother walk past his marquee billing outside",
                    ],
                    "must_not_know": [
                        "About Simone's unread spring film offer waiting in her inbox",
                    ],
                    "nested_tom": [
                        "Rafael believes this company can run straight through next summer together",
                    ],
                },
            },
            "cause_and_effect": "Martha secured St. Mark's lean domestic independence in Beat 58 -> Because of that, Opening Night arrives with full company dignity: Greg Okafor attends off-duty with Denise, Daniel retires trg_guild_comma_firewall upon sealing the permanent run copy, and Claire signs as resident Broadway PSM -> Irreversible consequence: Wartime defenses mature into lasting artistic sovereignty entering Opening Night curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_greg",
                    "obvious_cliche_reaction": "Disappears after Beat 46 once his plot utility ends.",
                    "original_chosen_reaction": "Returns off-duty in a wool blazer with his wife Denise using the exact Thursday tickets Claire held in Beat 42, paying face value with dry union dignity.",
                    "new_light_reframe": "Rewards long-horizon reader memory across 17 beats and honors Greg as a real person with a life beyond his briefcase.",
                    "voice_fingerprint_check": "Dry, fair-minded Equity deputy warmth ('paid face value for two orchestra seats').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gives a tearful pre-show speech about destiny.",
                    "original_chosen_reaction": "Gives one crisp vocal status check ('Voice is clear as glass') and bluntly tells Julian she is pulling him past Sardi's straight home to Grove Street once the moratorium ends.",
                    "new_light_reframe": "Keeps their romance adult, direct, and grounded in physical reality.",
                    "voice_fingerprint_check": "Crisp, direct, unguarded warmth ('seventy minutes until our moratorium runs out').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, grounded fullness standing in a bright green room where nobody fears his entrance or waits on his mood.",
                    "whole_life_pressure": "Seventy minutes until Opening Night curtain rises.",
                    "sensory_perceptions": {
                        "sight": "Yellow opening-night bouquets, Greg's warm handshake beside Denise, Simone's clear dark eyes across the room.",
                        "hearing": "Rafael's easy laugh mentioning his mother in Row Eight.",
                        "touch_and_kinesthetics": "Warm linen cuff of his dark suit jacket resting loose at his wrist.",
                        "smell": "Fresh roses, wool, and green-room tea.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Standing in this same green room Monday at 6:10 PM walking out into the alley without looking back once."],
                    "emotions": {
                        "surface_emotion": "warm_unforced_poise",
                        "hidden_underlying_emotion": "deep_quiet_belonging_with_his_company",
                    },
                    "needs": ["Watch Opening Night cleanly from the back rail one last time"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine off-duty pride celebrating a clean company with his wife.",
                    "whole_life_pressure": "Denise wants to grab dessert across 44th Street after bows.",
                    "sensory_perceptions": {
                        "sight": "Claire's spotless callboard and Daniel's stamped permanent run script.",
                        "hearing": "Denise laughing warmly as she greets Julian.",
                        "touch_and_kinesthetics": "Crisp pair of orchestra tickets tucked neatly in his breast pocket.",
                        "smell": "Opening night lilies and cedar.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Signing two stern Rule 54 citations across Claire's blotter thirteen days ago."],
                    "emotions": {
                        "surface_emotion": "dry_warm_respect",
                        "hidden_underlying_emotion": "genuine_joy_watching_accountability_win",
                    },
                    "needs": ["Take Row Six with Denise and enjoy a great play off the clock"],
                    "intentions": "Head into the orchestra with Denise before house doors close.",
                    "internal_monologue": "Best two tickets I bought all year. Zero shop talk tonight, just a damn fine play.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Deep artistic peace putting his permanent script into Claire's hands.",
                    "whole_life_pressure": "His parents and sister are seated together in Row Seven tonight.",
                    "sensory_perceptions": {
                        "sight": "Thick black Guild binding lying flat on Claire's desk.",
                        "hearing": "Claire logging the retirement of his Comma Firewall.",
                        "touch_and_kinesthetics": "Smooth fountain pen sliding cleanly back inside his coat.",
                        "smell": "Fresh paper and flowers.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Drafting the Comma Firewall on a diner napkin ten nights ago."],
                    "emotions": {
                        "surface_emotion": "dry_grounded_satisfaction",
                        "hidden_underlying_emotion": "quiet_pride_in_lasting_art",
                    },
                    "needs": ["Enjoy Opening Night with his family and celebrate the ensemble"],
                    "intentions": "Step out to Row Seven and listen to his play open on Broadway.",
                    "internal_monologue": "Firewall retired, text locked in ink, family in row seven. Not a single wasted battle.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet exhilaration signing on as St. Mark's resident Broadway PSM.",
                    "whole_life_pressure": "Half-hour call hits in forty minutes.",
                    "sensory_perceptions": {
                        "sight": "Martha's crisp black signature already drying beside hers.",
                        "hearing": "Warm laughter filling a zero-drama Opening Night green room.",
                        "touch_and_kinesthetics": "Smooth metal pen resting neatly atop her master prompt-book.",
                        "smell": "Roses and peppermint.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Watching Julian click a brass lighter at 9:15 PM fifteen nights ago and bracing for a brutal month."],
                    "emotions": {
                        "surface_emotion": "crisp_wry_command",
                        "hidden_underlying_emotion": "deep_affection_for_this_company",
                    },
                    "needs": ["Call an unforgettable Opening Night from the booth"],
                    "intentions": "Run half-hour sweep and bring up the Opening Night curtain at 8:00 PM sharp.",
                    "internal_monologue": "Resident PSM through next summer, cleanest cast on Broadway. Let us open this show.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Pure, grounded joy knowing his mother just saw his name above a Broadway marquee.",
                    "whole_life_pressure": "Must remember to save his Opening Night Playbill signed by the whole cast for his mom.",
                    "sensory_perceptions": {
                        "sight": "Simone smiling luminous and unhurried beside him.",
                        "hearing": "Greg Okafor wishing them both break-a-leg like a real fan.",
                        "touch_and_kinesthetics": "Crisp white shirt collar neat at his throat.",
                        "smell": "Fresh flowers and stage pine.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Standing on the sidelines on November 4 asking just to stop feeling like a coat rack."],
                    "emotions": {
                        "surface_emotion": "bright_easy_command",
                        "hidden_underlying_emotion": "overwhelming_earned_gratitude",
                    },
                    "needs": ["Tear the roof off Opening Night for his family and his company"],
                    "intentions": "Warm up with Simone and take that porch cleanly at 8:00 PM.",
                    "internal_monologue": "My mom in row eight reading my name above the title. Let us give her a night she talks about forever.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran Broadway pride welcoming Opening Night press and her new independent domestic backers in the marble lobby.",
                    "whole_life_pressure": "Embargoed reviews unlock online at 11:00 PM sharp during the Sardi's toast.",
                    "sensory_perceptions": {
                        "sight": "Sold-out Opening Night crowd gleaming beneath St. Mark's brass chandelier.",
                        "hearing": "Camera shutters clicking cleanly along the red velvet lobby rope.",
                        "touch_and_kinesthetics": "Crisp black silk lapel warm beneath her fingers.",
                        "smell": "Champagne, winter wool, and fresh flowers.",
                        "taste": "Dry sparkling water.",
                    },
                    "triggered_memories": ["Standing alone in this lobby two weeks ago terrified Arthur Lindholm would bury her house."],
                    "emotions": {
                        "surface_emotion": "radiant_sharp_command",
                        "hidden_underlying_emotion": "fierce_unsentimental_triumph",
                    },
                    "needs": ["Welcome Opening Night guests and hand Julian and Simone Gallagher's print proof after curtain"],
                    "intentions": "Greet Greg Okafor and Denise in the lobby and watch her independent production open on Broadway.",
                    "internal_monologue": "No Lindholm, no compromises, five hundred sixteen packed seats. Welcome to Opening Night.",
                    "offscreen_activity": "Hosts St. Mark's Opening Night lobby reception with her new independent domestic backers and verifies the 11:00 PM embargo print proofs of Robert Gallagher's review.",
                },
            ],
        },
        "screenplay_beat": {"script": script59},
        "player_handoff": {
            "active_dilemma": "Greg Okafor and Denise take Row Six off-duty, Daniel retires the Guild Comma Firewall, Claire signs on permanently, and Opening Night curtain rises in seventy minutes.",
            "prompt": "Jump forward three hours and thirty-five minutes to 10:25 PM on the St. Mark mainstage apron right after Opening Night bows as every remaining Season 1 moratorium and preview compact concludes cleanly.",
        },
    }

    # =========================================================================
    # BEAT 60: Thu Nov 19, 2026 - 22:25:00Z (+3 hours 35 minutes)
    # St. Mark Mainstage Apron & Wings — Opening Night Curtain & Trigger Closure!
    # Cleanly expires ALL 4 remaining Season 1 production triggers:
    #   - trg_critics_freeze_silence_oath (active -> expired)
    #   - trg_three_count_porch_silence (active -> expired, codified in prompt-book)
    #   - trg_ensemble_press_parity (active -> expired)
    #   - trg_billing_parity_lock (active -> expired, executed in permanent run contract)
    # Leaves ONLY trg_offstage_parity_vow active entering Beat 61!
    # =========================================================================
    p60 = (
        "I jump forward three hours and thirty-five minutes past a radiant, sold-out Opening Night performance "
        "to Thursday at 10:25 PM on St. Mark's warm amber apron right after the final curtain call empties the "
        "orchestra, standing beside Simone, Rafael, Daniel, Martha, and Claire as Claire unlocks her black flight "
        "case and holds out the coiled XLR cable of my unplugged god-mic with a dry grin. Pushing the black case "
        "lid gently shut with two fingers without touching the cable, I look across the entire company and say "
        "quietly: "
        '"Keep the cable in your booth, Claire. Opening Night curtain is down, my freeze moratorium is finished '
        'unbroken, and that porch belongs permanently to Simone, Rafael, Daniel\'s book, and your headset. Log '
        'our preview compacts closed on the record: equal billing is permanent Equity run ink, our press embargo '
        'lifts cleanly in thirty-five minutes, and the three-count silence is no longer a wager between us; it is '
        'simply the play."'
    )
    script60 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - NIGHT",
        "",
        "House lights glow softly over empty crimson seats scattered with Opening Night Playbills. On the wooden apron, Claire pops the latches on her black flight case and extends the coiled XLR mic cable toward Julian beside Simone, Rafael, Daniel, and Martha.",
        "",
        "Julian presses the case lid softly shut with two fingertips, leaving the cable coiled inside.",
        "",
        "JULIAN",
        f"""Keep the cable in your booth, Claire. Opening Night curtain is down, my freeze moratorium is finished unbroken, and that porch belongs permanently to Simone, Rafael, Daniel's book, and your headset. {sc("N", "rule_or_effect", "trg_critics_freeze_silence_oath", 100, {"activation_status": "active -> expired", "intensity_level": "fulfilled_unbroken_through_opening_night_curtain"}, "Opening Night curtain fell with Julian having honored the Critics' Freeze No-Note Moratorium completely unbroken", trigger_id="trg_critics_freeze_silence_oath", targets=["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"])}""",
        f"""Log our preview compacts closed on the record: equal billing is permanent Equity run ink, our press embargo lifts cleanly in thirty-five minutes, and the three-count silence is no longer a wager between us; it is simply the play. {sc("N", "rule_or_effect", "trg_three_count_porch_silence", 75, {"activation_status": "active -> expired", "intensity_level": "codified_permanently_into_production_prompt_book"}, "The Three-Count Porch Threshold Pact retired as a conditional wager and entered Claire's permanent production prompt-book", trigger_id="trg_three_count_porch_silence", targets=["npc_simone", "npc_rafael", "pc_julian"])}""",
        "",
        "Claire snaps both silver latches shut cleanly, slipping her headset around her neck with wry, glowing warmth.",
        "",
        "CLAIRE",
        f"""Flight case locked for keeps, moratorium fulfilled unbroken at ten-twenty-five PM, and Cue Forty-Two entered permanently into the Broadway prompt-book. And Greg Okafor stopped by the wing with Denise before leaving to confirm your equal-billing covenant just converted into the permanent executed run-of-show contract. {sc("N", "rule_or_effect", "trg_billing_parity_lock", 75, {"activation_status": "active -> expired", "intensity_level": "converted_to_executed_permanent_equity_run_contract"}, "The Equal-Billing & Zero-Relic Covenant converted into the executed permanent Equity run-of-show contract with the lighter archived forever", trigger_id="trg_billing_parity_lock", targets=["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"])}""",
        "",
        "Martha steps onto the clapboard edge holding a crisp folded print proof of Robert Gallagher's Opening Night review, shaking her head once with bright, fierce affection.",
        "",
        "MARTHA",
        f"""Preview press embargo lifts online at eleven sharp, Nadia Osei just texted her closing piece is live on the wire, and Robert Gallagher's rave prints front-and-center tomorrow morning. Four-Chair Press Parity did its job cleanly; close that preview folder too. {sc("N", "rule_or_effect", "trg_ensemble_press_parity", 75, {"activation_status": "active -> expired", "intensity_level": "fulfilled_cleanly_at_opening_night_embargo_lift"}, "Preview-week Four-Chair Press Compact retired cleanly upon Opening Night press embargo lift", trigger_id="trg_ensemble_press_parity", targets=["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"])}""",
        "Sardi's upstairs room is open until two AM, everybody. Rafael, go toast your mother. Daniel, hold court with your family. And Julian, Simone, if you two want to duck out after one quick glass of champagne, nobody on Forty-Fourth Street is going to fault you.",
        "",
        "Rafael clasps Julian's shoulder once firmly before draping an arm lightly around Daniel toward the stage-left stairs.",
        "",
        "RAFAEL",
        "One toast at Sardi's, then we leave you two alone, Kaczmarek. Best opening night of my life.",
        "",
        "DANIEL",
        "Come Saturday afternoon we talk real business over coffee, Julian. Tonight, just breathe.",
        "",
        "Simone slips her bare fingers lightly through Julian's beside the wooden porch sill, her dark eyes warm, steady, and utterly unmasked.",
        "",
        "SIMONE",
        "One fast glass for Martha and Rafael's mom, then a quiet cab straight downtown to Grove Street. No gala mask tonight, Julian. Just home.",
    ])

    beat60 = {
        "turn_metadata": {
            "beat_id": 60,
            "scene_title": "Opening Night Curtain",
            "location_id": "mainstage_auditorium",
            "in_world_timestamp": "2026-11-19T22:25:00Z",
            "in_world_day_label": "Thursday, Nov 19, 2026 | 10:25 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 35 minutes",
            "calendar_check": "Advances monotonically +3h 35m from Thursday Opening Night 18:50:00Z green room to Thursday 22:25:00Z post-bows mainstage apron.",
            "why_cut_here": "Completes Season 1's Trigger Ledger Closure cleanly on the record: retires trg_critics_freeze_silence_oath, trg_three_count_porch_silence, trg_billing_parity_lock, and trg_ensemble_press_parity as permanent executed craft and contracts, leaving ONLY trg_offstage_parity_vow active as Julian and Simone head home to Grove Street.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire offers the unplugged god-mic back as a wry test; Julian refuses to reclaim it, permanently handing live stewardship of the show to the ensemble and stage management.",
                    "what_if_they_fail": "Reclaiming the mic after curtain would subtly signal the freeze was only a stunt for critics.",
                    "why_now": "Opening Night curtain just fell—the exact legal sunset of every preview-week rule.",
                },
                "value_charge_flip": "director_stewardship: temporary_freeze_moratorium -> permanent_surrendered_trust",
                "active_opposition_and_clock": "11:00 PM print embargo lift + ordinary post-opening reality beginning tomorrow morning.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Every dramatic rule and preview battle of Season 1 has just reached its legal sunset. SHOULD: What remains once every external trigger retires is the actual human truth of the people standing together.",
            "pressure_and_dilemma": "With all preview wars over, Julian and Simone finally step off 44th Street into ordinary private life—where no theater crisis hides what they truly want from each other.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_critics_freeze_silence_oath",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Fulfilled completely unbroken through Opening Night curtain; Julian declines to take the XLR cable back.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "expired_explicitly",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Retired as a conditional wager and codified permanently into Claire's Broadway prompt-book.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Converted into the executed permanent Equity run-of-show contract with the brass lighter permanently archived.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Retires cleanly as preview-week press embargo lifts at 11:00 PM.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Remains the sole active Season 1 covenant carrying directly into Grove Street tonight.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Opening Night is an undeniable critical and artistic triumph",
                        "Julian declined to reclaim his god-mic cable even after his moratorium expired",
                    ],
                    "falsely_believes": [
                        "Her agent's unread spring email is probably just a routine commercial or small audition inquiry",
                    ],
                    "hides": [
                        "Deep, warm physical longing to close her Grove Street door behind just the two of them tonight",
                    ],
                    "must_not_know": [
                        "That the unread spring email is a six-week Berlin/Montreal independent film lead colliding directly with March-April Broadway dates",
                    ],
                    "nested_tom": [
                        "Simone believes leaving the cable in Claire's case proved Julian's quietness is permanent, not a preview performance",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Every preview-week rule is closed cleanly in her permanent prompt-book",
                        "Julian genuinely handed stewardship of the live run to her booth and the actors",
                    ],
                    "falsely_believes": [
                        "She will have a calm, routine post-opening week with zero executive flare-ups",
                    ],
                    "hides": [
                        "Quiet awe closing the flight case latches knowing this room actually changed",
                    ],
                    "must_not_know": [
                        "That Martha will push for a strict cast non-compete on Saturday",
                    ],
                    "nested_tom": [
                        "Claire believes Julian finally looks lighter than he has since November 4",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Robert Gallagher's rave prints front-and-center tomorrow morning and Nadia Osei's closing wire piece is live",
                    ],
                    "falsely_believes": [
                        "Her independent 92% spring floor will be smooth sailing once tomorrow's advance jumps past $1.3M",
                    ],
                    "hides": [
                        "Sharp producer awareness that she still needs to lock cast availability through June before Monday",
                    ],
                    "must_not_know": [
                        "That Royal Court London is about to reach out formally to Daniel and Julian",
                    ],
                    "nested_tom": [
                        "Martha believes Julian and Simone earned one quiet night completely away from the press",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "His equal co-lead billing is permanently locked in executed Broadway run ink",
                        "His mother watched him command an Opening Night standing ovation",
                    ],
                    "falsely_believes": [
                        "Tonight closes the last fight with producers for the entire run",
                    ],
                    "hides": [
                        "Deep brotherly warmth clasping Julian's shoulder onstage",
                    ],
                    "must_not_know": [
                        "About Martha's upcoming Saturday non-compete push",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone and Julian are finally past every rehearsal shadow",
                    ],
                },
            },
            "cause_and_effect": "Opening Night ran cleanly to thunderous applause after Beat 59 -> Because of that, Julian closes the flight case lid leaving his god-mic cable permanently in Claire's booth, retiring all four remaining preview triggers into executed permanent craft and contracts -> Irreversible consequence: Season 1's institutional battlefield settles cleanly, leaving Julian and Simone alone under trg_offstage_parity_vow heading home to Grove Street.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Gives a tearful speech thanking Julian for teaching her about art.",
                    "original_chosen_reaction": "Pops open the flight case and wryly holds out the unplugged XLR mic cable to see if he takes it back—then snaps both latches shut with brisk, glowing respect when he presses the lid down.",
                    "new_light_reframe": "Turns a physical prop (the god-mic cable) into the cleanest non-verbal confirmation of Julian's permanent growth.",
                    "voice_fingerprint_check": "Dry, precise stage-manager economy ('Flight case locked for keeps, moratorium fulfilled unbroken').",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Insists they stay at Sardi's until 2 AM posing for every photographer.",
                    "original_chosen_reaction": "Gives them blunt permission to duck out after a single quick toast for Rafael's mother.",
                    "new_light_reframe": "Shows Martha's genuine earned respect for their human boundaries.",
                    "voice_fingerprint_check": "Pragmatic, warm Broadway matriarch rhythm ('duck out after one quick glass of champagne').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet lightness closing the flight case lid—knowing he does not want the cable back, not tonight and not tomorrow.",
                    "whole_life_pressure": "One fast champagne toast at Sardi's, then Grove Street with Simone.",
                    "sensory_perceptions": {
                        "sight": "Empty crimson seats littered with white Playbills; Simone's warm fingers laced cleanly through his.",
                        "hearing": "The twin metallic snap of Claire's flight-case latches shutting for keeps.",
                        "touch_and_kinesthetics": "Warmth of Simone's hand resting unhurried in his palm.",
                        "smell": "Warm amber gel dust, roses, and wood.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Unplugging that exact XLR cable three afternoons ago terrified that letting go meant losing everything—discovering it gave him everything real."],
                    "emotions": {
                        "surface_emotion": "serene_grounded_ease",
                        "hidden_underlying_emotion": "deep_unmasked_love_and_peace",
                    },
                    "needs": ["Make one brief toast for Rafael's mother and Martha, then go home to Grove Street with Simone"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Total, unhurried emotional openness—every trace of Boston armor and Friday betrayal genuinely healed.",
                    "whole_life_pressure": "Ready to kick off her opening-night heels in her own warm hallway on Grove Street.",
                    "sensory_perceptions": {
                        "sight": "Julian pressing the black case lid shut with two quiet fingers.",
                        "hearing": "Rafael laughing easily beside Daniel walking toward the stairs.",
                        "touch_and_kinesthetics": "Solid warmth of Julian's palm steady against hers.",
                        "smell": "Opening night lilies and soft wool.",
                        "taste": "Warm honey water from intermission.",
                    },
                    "triggered_memories": ["Walking up four flights to Julian's loft Monday night swearing there would be no third door."],
                    "emotions": {
                        "surface_emotion": "luminous_unhurried_warmth",
                        "hidden_underlying_emotion": "deep_sensual_trust_and_tenderness",
                    },
                    "needs": ["Toast the company briefly at Sardi's, then close her Grove Street door behind just the two of them"],
                    "intentions": "Take Julian downtown by cab before midnight with zero gala noise left.",
                    "internal_monologue": "He pushed the lid shut without even touching the cable. One fast glass for Rafael's mom, then I am taking him straight home to Grove Street.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Profound professional satisfaction locking the cleanest production prompt-book of her career.",
                    "whole_life_pressure": "Needs to drop the Opening Night deck log at stage security before joining Sardi's.",
                    "sensory_perceptions": {
                        "sight": "The black flight case sitting latched tight beside the porch steps.",
                        "hearing": "Martha's bright voice calling everyone up to Sardi's.",
                        "touch_and_kinesthetics": "Cool metal headset band resting lightly against her collarbone.",
                        "smell": "Stage rosin and peppermint.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Finding Julian's retired brass lighter sealed in brown paper one week ago."],
                    "emotions": {
                        "surface_emotion": "wry_satisfied_command",
                        "hidden_underlying_emotion": "genuine_warmth_for_the_whole_room",
                    },
                    "needs": ["Lock the booth and enjoy her first real champagne glass in two weeks"],
                    "intentions": "Head upstairs to Sardi's and toast Martha, Daniel, and Rafael.",
                    "internal_monologue": "He really didn't take the cable back. Good man, Julian. Time for champagne.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce, unsentimental Broadway triumph holding Gallagher's printed proof.",
                    "whole_life_pressure": "Tomorrow morning's overnight advance numbers will determine how fast her domestic bridge pays down.",
                    "sensory_perceptions": {
                        "sight": "Simone and Julian's fingers laced simply beside the clapboard porch.",
                        "hearing": "Rafael's bright laugh echoing off the wings.",
                        "touch_and_kinesthetics": "Crisp folded newsprint proof warm in her palm.",
                        "smell": "Ink and opening-night roses.",
                        "taste": "Dry champagne waiting across the street.",
                    },
                    "triggered_memories": ["Threatening Julian in a town car two weeks ago—marvelling at the company that walked out the other side."],
                    "emotions": {
                        "surface_emotion": "radiant_sharp_affection",
                        "hidden_underlying_emotion": "deep_pride_and_quiet_vigilance_for_spring",
                    },
                    "needs": ["Host a memorable Opening Night toast at Sardi's and let her artists breathe"],
                    "intentions": "Walk Rafael, Daniel, and Claire over to Sardi's while letting Julian and Simone slip away early.",
                    "internal_monologue": "Gallagher on page one tomorrow, independent money in the bank, and my theater alive again. Pour the champagne.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script60},
        "player_handoff": {
            "active_dilemma": "Every Season 1 preview trigger has closed cleanly on the record, the company is celebrating at Sardi's, and Simone is taking you straight downtown to her Grove Street walk-up under trg_offstage_parity_vow.",
            "prompt": "Step forward one hour and twenty-five minutes past one quick toast to 11:50 PM inside Simone's quiet, rain-lit Grove Street apartment where zero armor or rehearsal shadows remain.",
        },
    }

    return [
        (p57, beat57),
        (p58, beat58),
        (p59, beat59),
        (p60, beat60),
    ]


def build_chunk_06_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 61-64: Grove Street earned intimacy + fade-to-black, Friday dawn aftermath reckoning, Saturday London Ledger (Season 2 hook), Sunday 9:15 PM Final Curtain Image."""

    # =========================================================================
    # BEAT 61: Thu Nov 19, 2026 - 23:50:00Z (+1 hour 25 minutes)
    # Simone's Grove Street walk-up, West Village — Opening Night 11:50 PM.
    # EARNED CONSENSUAL ADULT INTIMACY (28 & 36+):
    # Strictly honors 50% non-graphic soft-erotic sensual prose (kissing,
    # caressing, skin warmth, neck/collarbone/lips, breath, physical closeness,
    # unguarded emotional parity) + 50% crisp HBO FADE TO BLACK cutting directly
    # into Beat 62's dawn aftermath reckoning!
    # Active triggers audited: trg_offstage_parity_vow (ONLY active trigger).
    # =========================================================================
    p61 = (
        "I step forward one hour and twenty-five minutes past one brief champagne toast at Sardi's to Thursday "
        "night at 11:50 PM inside Simone's warm fourth-floor Grove Street walk-up as cold November rain taps "
        "softly against West Village brick and the cast-iron radiator hums beneath one low amber reading lamp. "
        "Slipping my dark wool overcoat off over the hallway chair and leaving my phone silent inside the pocket "
        "without bringing a single Playbill or review proof across her threshold, I meet Simone's unguarded eyes "
        "under trg_offstage_parity_vow and say quietly: "
        '"No champagne flash, no review proofs, no ghost of Friday standing between us in this room, Simone. '
        'The last time you let me up these four flights, you trusted me with Boston and I broke it in front of a '
        'recorder. Tonight every curtain is down, every rule from Forty-Fourth Street is closed, and I am only '
        'here because you asked me home. Tell me straight if there is a single shadow left in this hallway."'
    )
    script61 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "Rain beads along tall West Village glass. One warm amber reading lamp glows beside the hissing cast-iron radiator. Julian drapes his dark wool coat across a wooden chair, leaving his phone silenced inside the pocket, facing Simone in her deep green silk Opening Night dress.",
        "",
        "JULIAN",
        "No champagne flash, no review proofs, no ghost of Friday standing between us in this room, Simone. The last time you let me up these four flights, you trusted me with Boston and I broke it in front of a recorder. Tonight every curtain is down, every rule from Forty-Fourth Street is closed, and I am only here because you asked me home. Tell me straight if there is a single shadow left in this hallway.",
        "",
        "Simone slips her dark heels neatly beside the doorway, stepping unhurriedly across the warm floorboards until only inches separate them. Her dark eyes shine clear, dry, and completely unguarded.",
        "",
        "SIMONE",
        f"""Zero shadows, Julian. Look around my kitchen. Two weeks ago I guarded every inch of this apartment like a hospital hallway waiting for somebody to turn off the porch light. {sc("M", "person_or_agent", "npc_simone", 75, {"location": "simone_apartment", "emotional": "grounded_mutual_respect -> deeply_unmasked_sensual_parity", "social_relational": "healed_grove_street_trust_completely_on_adult_equal_terms"}, "Simone welcomed Julian back to Grove Street on Opening Night with total unguarded emotional parity")}""",
        f"""You left the god-mic locked in Claire's case even after Opening Night ended. You stood beside me in the rain while Hannah Doyle told you the truth without begging for mercy. There is no director left in this room, and there is no armor left on me either. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 75, {"activation_status": "active -> firing", "intensity_level": "fulfilled_unmasked_opening_night_adult_parity"}, "Julian and Simone honored the Offstage Parity Rule completely unarmed at Grove Street on Opening Night", trigger_id="trg_offstage_parity_vow", targets=["npc_simone", "pc_julian"])}""",
        "Now stop talking about Forty-Fourth Street, Julian, and kiss me like nobody is watching from row four.",
        "",
        "Simone lifts both warm hands along his jawline, drawing his mouth down gently onto hers. Her lips part softly against his in an unhurried, deeply felt kiss rich with quiet heat and equal steadiness.",
        "",
        "His palms settle warmly against the smooth curve of her waist as she leans flush into his chest, breath mingling warm and slow between them. Soft lips trace slowly from the corner of her mouth along the flushed hollow beneath her ear, gliding gently across the heated line of her neck and smooth collarbone while her fingertips tangle lightly into the dark hair at his nape.",
        "",
        "SIMONE",
        "Stay right there. No hurry, no scorekeeping, just the warmth of your hands and the rain on the brick. Help me with this clasp, Julian.",
        "",
        "Warm fingertips ease the slender silk strap smoothly off her shoulder, caressing heated skin as she kisses him again slow and deep, guiding him unhurriedly out of the amber lamplight into the quiet darkened bedroom.",
        "",
        "FADE TO BLACK.",
    ])

    beat61 = {
        "turn_metadata": {
            "beat_id": 61,
            "scene_title": "Grove Street, Unarmed",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2026-11-19T23:50:00Z",
            "in_world_day_label": "Thursday, Nov 19, 2026 | 11:50 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 25 minutes",
            "calendar_check": "Advances monotonically +1h 25m from Thursday 22:25:00Z post-bows mainstage apron past one quick Sardi's toast to Thursday 23:50:00Z Grove Street walk-up.",
            "why_cut_here": "Delivers Season 1's deeply earned consensual adult intimacy sequence (50% non-graphic soft-erotic sensual prose / 50% crisp HBO fade-to-black), closing the emotional circle on Grove Street from Beats 22-23 and cutting cleanly into Beat 62's dawn aftermath reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants honest confirmation that no shadow of Friday remains inside Simone's home; Simone wants total unguarded presence with zero theater talk or armor.",
                    "what_if_they_fail": "Any lingering performance or clever evasion violates trg_offstage_parity_vow's zero-third-door rule immediately.",
                    "why_now": "Opening Night just closed every external Season 1 battle, leaving two consenting adults completely unmasked in ordinary rain.",
                },
                "value_charge_flip": "grove_street_trust: once_betrayed_in_print -> wholly_healed_adult_intimacy",
                "active_opposition_and_clock": "Zero external crisis tonight—ordinary morning calendars arrive at dawn.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Opening Night's roar has faded, returning them to the exact Grove Street floor where Simone once shared Boston before Julian broke trust. SHOULD: Earned adult intimacy lives in quiet, unguarded parity rather than theatrical intensity.",
            "pressure_and_dilemma": "Stripped of every rehearsal crisis and press battle, Julian and Simone finally stand face-to-face purely as themselves.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Fires in pure harmony as both meet completely unarmed inside Grove Street with zero cues, status tricks, or theater armor.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian left every review proof and phone distraction at the door and honored Grove Street completely unadorned",
                        "Her own defensive Boston armor has genuinely lifted",
                    ],
                    "falsely_believes": [
                        "Tomorrow morning will just be black coffee, Gallagher's review, and an easy Friday off",
                    ],
                    "hides": [
                        "Deep quiet joy feeling wholly desired and wholly respected at the exact same second",
                    ],
                    "must_not_know": [
                        "The exact six-week Berlin/Montreal shooting dates waiting inside her agent's unread email",
                    ],
                    "nested_tom": [
                        "Simone believes Julian finally feels completely at home without having to control a single inch of the room",
                    ],
                },
            },
            "cause_and_effect": "Julian closed the flight case on Opening Night in Beat 60 leaving every Season 1 preview rule behind -> Because of that, Simone brings him home to Grove Street where both step past every lingering shadow into deeply earned, unguarded adult intimacy -> Irreversible consequence: Their private parity heals completely on the very floor where trust once broke, preparing them to face Friday dawn's real-world career crossroads cleanly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Melodramatic weeping or breathless romance-novel clichés.",
                    "original_chosen_reaction": "Grounded, tactile, completely adult directness—naming Grove Street's quiet rain, guiding his mouth with equal command, and asking simply for warmth without hurry or scorekeeping.",
                    "new_light_reframe": "Balances genuine sensuality and emotional maturity in unmistakable HBO prestige-drama rhythm.",
                    "voice_fingerprint_check": "Unmistakable Simone voice: direct, unsentimental, luminous ('kiss me like nobody is watching from row four').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Complete stillness of the nervous system—no strategist calculus humming underneath, just present warmth and tactile reality.",
                    "whole_life_pressure": "Opening Night print reviews publish across Manhattan at sunrise.",
                    "sensory_perceptions": {
                        "sight": "Amber reading-lamp glow warming green silk and West Village rain streaking tall glass.",
                        "hearing": "Soft cast-iron radiator hum, steady rain on brick, unhurried breath.",
                        "touch_and_kinesthetics": "Warmth of Simone's palms along his jaw, smooth heated collarbone beneath his lips, soft silk slipping off her shoulder.",
                        "smell": "Warm rain, cedar soap, clean skin.",
                        "taste": "Soft warmth of her lips and faint champagne sweetness.",
                    },
                    "triggered_memories": ["Sitting across her kitchen table nine nights ago learning why she guarded her breath—grateful beyond words to be welcomed back clean."],
                    "emotions": {
                        "surface_emotion": "quiet_unguarded_tenderness",
                        "hidden_underlying_emotion": "profound_settled_love",
                    },
                    "needs": ["Stay completely present with Simone tonight"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Total physical and emotional ease—every guard lowered freely by her own sovereign choice.",
                    "whole_life_pressure": "Her phone sits face-down on the kitchen counter with an unread agent email she refuses to touch until morning.",
                    "sensory_perceptions": {
                        "sight": "Julian's quiet eyes reflecting amber lamplight without a flicker of performance.",
                        "hearing": "Rain tapping steady on Grove Street glass and his quiet breath beside her ear.",
                        "touch_and_kinesthetics": "Warmth of his hands along her waist and shoulder, gentle pressure of his lips gliding down her neck.",
                        "smell": "Rain-damp wool left by the door and warm linen.",
                        "taste": "Warmth of his mouth.",
                    },
                    "triggered_memories": ["Standing on white spike tape on November 4 asking whether he clicked that brass lighter to save the play or prove he still could."],
                    "emotions": {
                        "surface_emotion": "luminous_sensual_command",
                        "hidden_underlying_emotion": "deep_unconditional_peace_and_desire",
                    },
                    "needs": ["Share an unhurried, unmasked night completely off the clock"],
                    "intentions": "Pull Julian out of the lamplight into her quiet bedroom until sunrise.",
                    "internal_monologue": "No armor, no row four, no third door needed. Just stay right here until rain turns to morning.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script61},
        "player_handoff": {
            "active_dilemma": "Opening Night fades cleanly to black on Grove Street—and Friday morning arrives with front-page reviews, Martha's 92% ledger, and Simone's unread agent email waiting on the sunlit counter.",
            "prompt": "Cut forward seven hours and forty-five minutes past the fade-to-black to Friday morning at 7:35 AM in Simone's sunlit Grove Street kitchen as official reviews land alongside a major spring film offer that collides with Broadway's extension.",
        },
    }

    # =========================================================================
    # BEAT 62: Fri Nov 20, 2026 - 07:35:00Z (+7 hours 45 minutes, Time Skip #3)
    # Simone's Grove Street kitchen — DAWN AFTERMATH RECKONING (FADE IN).
    # Official Opening Night reviews drop ($1.35M overnight advance!), yet real
    # adult life tests trg_offstage_parity_vow: Simone's agent offers a 6-week
    # Berlin/Montreal indie film lead in late March colliding with St. Mark's
    # Broadway extension, AND Martha texts reminding Julian of the >=92% floor
    # while Julian lays Tessa Byrne's Royal Court card openly on the counter.
    # =========================================================================
    p62 = (
        "I cut seven hours and forty-five minutes past the fade-to-black to Friday morning at 7:35 AM in Simone's "
        "pale sunlit Grove Street kitchen, pouring two stoneware mugs of hot black coffee while rain clears off "
        "West Village fire escapes and both our phones light up across the wooden counter with Robert Gallagher's "
        "front-page print review, Martha's overnight advance report crossing one-point-three-five million, and a "
        "six-forty AM email from Simone's agent. Setting Tessa Byrne's plain Royal Court London card face-up "
        "beside my mug so zero secrets sit between us before reading Simone's glowing screen, I speak easily "
        "with zero possessiveness or directorial reflex: "
        '"Before we read Martha\'s accounting spreadsheets, put everything on the counter clean, Simone. Here is '
        'Tessa Byrne\'s Royal Court card Hannah handed me Tuesday; I have not called London yet and I am not '
        'making a single spring plan behind your back. Now tell me straight what your agent just sent at '
        'six-forty AM, because your eyebrows went up two inches over that toast."'
    )
    script62 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - MORNING",
        "",
        "FADE IN.",
        "",
        "7:35 AM. Pale Friday sunlight slants across the small wooden kitchen counter over toast and two steaming coffee mugs. Simone sits on a stool in an oversized slate sweater, hair tousled loosely over one shoulder, scrolling her phone beside Julian's placed Royal Court card.",
        "",
        "JULIAN",
        "Before we read Martha's accounting spreadsheets, put everything on the counter clean, Simone. Here is Tessa Byrne's Royal Court card Hannah handed me Tuesday; I have not called London yet and I am not making a single spring plan behind your back. Now tell me straight what your agent just sent at six-forty AM, because your eyebrows went up two inches over that toast.",
        "",
        "Simone smiles warmly, sliding her glowing phone face-up right beside the Royal Court card without a flicker of hesitation.",
        "",
        "SIMONE",
        f"""First, morning after Opening Night and Robert Gallagher just called us the cleanest ensemble work on Broadway in a decade, and Martha says overnight advance sales hit one-point-three-five million before seven AM. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "deeply_unmasked_sensual_parity -> clear_eyed_ambitious_candor", "knowledge_gained": "Received a six-week Berlin/Montreal independent film lead offer starting late March colliding directly with St. Mark's spring Broadway extension"}, "Simone placed her six-week Berlin/Montreal spring film offer openly onto the kitchen counter with Julian")}""",
        "Second, read six-forty AM from my agent. Katrin Lindstrom's independent drama shooting six weeks in Montreal and Berlin starting late March just offered me the female lead outright, no audition, straight off Gallagher's buzz.",
        "I am not asking your permission, Julian, and I am not abandoning St. Mark or Rafael either. If I take it, Martha has to grant a six-week Equity leave right in the teeth of her ninety-two-percent domestic bridge floor.",
        "",
        "Simone wraps both palms around her warm stoneware mug, studying Julian with quiet, affectionate clarity.",
        "",
        "SIMONE",
        f"""Last month I turned down a streaming deal in Vermont because I wanted real work. This film is real work, Julian, and Martha is going to hit the ceiling tomorrow afternoon when my agent calls her office. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 50, {"activation_status": "active -> firing", "intensity_level": "adult_parity_tested_by_real_competing_careers"}, "Julian and Simone tested Offstage Parity honestly against real competing spring career calendars", trigger_id="trg_offstage_parity_vow", targets=["npc_simone", "pc_julian"])}""",
        "And look at your Royal Court card sitting right beside my mug. Two real careers, two real cities, and zero theater crisis gluing us together anymore. Tell me honest: does your chest tighten thinking about me flying to Montreal for six weeks, or are you actually ready to back me in front of Martha tomorrow?",
        "",
        "Julian's phone chimes once with a terse text from Martha reading 'Mezzanine tomorrow 4:30 PM. Bring Daniel, Rafael, and Claire. Arthur just made a London move.' Simone reads it upside-down and lets out a bright, dry laugh.",
        "",
        "SIMONE",
        "Well, so much for a sleepy weekend. Eat your toast before it gets cold, Julian. Tomorrow afternoon is going to be very educational for Martha Rosen.",
    ])

    beat62 = {
        "turn_metadata": {
            "beat_id": 62,
            "scene_title": "Morning After the Marquee",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2026-11-20T07:35:00Z",
            "in_world_day_label": "Friday, Nov 20, 2026 | 7:35 AM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 45 minutes",
            "calendar_check": "Advances monotonically +7h 45m (Time Skip #3) past Beat 61's fade-to-black from Thursday 23:50:00Z to Friday morning 07:35:00Z Grove Street kitchen.",
            "why_cut_here": "Delivers the crisp HBO dawn aftermath reckoning: official Opening Night reviews soar ($1.35M overnight advance), while ordinary adult life immediately tests trg_offstage_parity_vow with Simone's six-week Montreal/Berlin film offer and Martha's terse alert that Arthur Lindholm just made a London move.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone wants radical honesty about whether Julian's parity survives her taking an independent six-week film shoot in spring; Martha wants the company in the mezzanine Saturday afternoon over Lindholm's London move.",
                    "what_if_they_fail": "If Julian clings possessively or sides with Martha's cage, their rebuilt adult parity collapses into soft control.",
                    "why_now": "Morning after Opening Night—the exact hour when real calendars replace opening-week adrenaline.",
                },
                "value_charge_flip": "morning_after_euphoria: triumphant_quiet -> real_adult_crossroads_and_london_hook",
                "active_opposition_and_clock": "Martha's >=92% domestic bridge covenant + Simone's March-April film calendar + Arthur Lindholm's new London move.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Triumph immediately generates real competing ambitions—Simone's Montreal/Berlin film offer and Julian's Royal Court London card—right as Martha faces a tight 92% Broadway floor. SHOULD: True adult partnership supports each partner's real horizon instead of turning love into a cage.",
            "pressure_and_dilemma": "Supporting Simone's six-week spring leave risks straining Martha's razor-lean domestic capitalization bridge right when Lindholm is moving in London.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Graduates from surviving betrayal into navigating genuine adult love alongside competing international careers.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Gallagher's printed review surged overnight advance past $1.35M",
                        "She has a direct offer for a six-week Montreal/Berlin independent film shoot starting late March",
                        "Julian placed Tessa Byrne's Royal Court card openly on the counter and Martha summoned the company Saturday afternoon over Lindholm's London move",
                    ],
                    "falsely_believes": [
                        "Martha will merely grumble before grudgingly granting a standard six-week leave",
                    ],
                    "hides": [
                        "Deep tenderness mixed with real adult vigilance watching how Julian handles her independence after winning Broadway",
                    ],
                    "must_not_know": [
                        "That Martha is preparing a hard six-month non-compete draft for Saturday afternoon's mezzanine meeting",
                    ],
                    "nested_tom": [
                        "Simone believes Julian will back her right to negotiate honestly with Martha rather than caging her",
                    ],
                },
            },
            "cause_and_effect": "Julian and Simone healed Grove Street completely in Beat 61 -> Because of that, at Friday dawn both immediately put their real spring horizons—Simone's Montreal/Berlin film offer and Julian's Royal Court card—face-up on the kitchen counter right as Martha texts about Arthur Lindholm's London move -> Irreversible consequence: Season 1's victory pivots organically into Season 2's adult-life and London stakes.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Declares she is turning down all outside work forever so they never part for a day.",
                    "original_chosen_reaction": "Clearly distinguishes real cinema from last month's shallow Vermont streaming check, lays the six-week Montreal/Berlin offer face-up beside Julian's Royal Court card, and asks straight whether he backs her autonomy before Martha.",
                    "new_light_reframe": "Keeps Simone an autonomous, fiercely ambitious adult artist rather than a domesticated love interest.",
                    "voice_fingerprint_check": "Sharp, affectionate, unvarnished candor ('Two real careers, two real cities, and zero theater crisis gluing us together anymore').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Brief ordinary human pang at six weeks apart in March, met cleanly with pride and zero urge to box her in.",
                    "whole_life_pressure": "Martha's Saturday 4:30 PM mezzanine meeting over Arthur Lindholm's London move.",
                    "sensory_perceptions": {
                        "sight": "Morning sun gleaming across stoneware mugs, Simone's glowing phone, and Tessa Byrne's cream card side by side.",
                        "hearing": "Distant West Village garbage truck humming down Grove Street; crisp chime of Martha's text.",
                        "touch_and_kinesthetics": "Warm ceramic mug nestled in his palm.",
                        "smell": "Fresh dark roast coffee and buttered sourdough toast.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["The morning-after counter in his Hell's Kitchen loft seven days ago when StageWire hit—how calm and unafraid this morning feels by comparison."],
                    "emotions": {
                        "surface_emotion": "warm_clear_steadiness",
                        "hidden_underlying_emotion": "fierce_pride_in_simone_horizon",
                    },
                    "needs": ["Stand firmly beside Simone's right to negotiate an honest leave at tomorrow's mezzanine meeting"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated adult clarity realizing she can want both this man and a great film without shrinking either one.",
                    "whole_life_pressure": "Must reply to her agent by Monday morning with St. Mark's leave terms; Friday evening performance at 8:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Julian sliding the Royal Court card face-up before asking a single question about her phone.",
                        "hearing": "His calm, unhurried morning voice across the small wooden counter.",
                        "touch_and_kinesthetics": "Cozy slate knit sleeves warm against her wrists.",
                        "smell": "Toasted bread and dark coffee.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Telling Julian in Beat 48 why she walked away from the Vermont streaming check—grateful this Montreal script is the real thing."],
                    "emotions": {
                        "surface_emotion": "bright_candid_warmth",
                        "hidden_underlying_emotion": "deep_gratitude_for_equal_partnership",
                    },
                    "needs": ["Know Julian stands squarely beside her autonomy before Martha's Saturday meeting"],
                    "intentions": "Eat breakfast unhurriedly, rest for Friday night's show, and let Julian, Rafael, and Daniel meet Martha squarely tomorrow afternoon.",
                    "internal_monologue": "Gallagher's rave, Montreal in March, and a Royal Court card on my counter. We actually earned real problems instead of head games.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce defensive vigilance after hearing two shocks in one hour: Simone's agent inquiring about a six-week March leave AND Arthur Lindholm buying into a rival West End spring drama.",
                    "whole_life_pressure": "Must protect St. Mark's >=92% weekly capacity bridge covenant through winter.",
                    "sensory_perceptions": {
                        "sight": "Overnight advance chart surging past $1.35M beside a draft six-month exclusive cast rider.",
                        "hearing": "London Variety desk confirming Arthur Lindholm just took a stake in a rival West End spring transfer.",
                        "touch_and_kinesthetics": "Crisp fountain pen tapping fast against her desk blotter.",
                        "smell": "Fresh newspaper ink and black espresso.",
                        "taste": "Sharp espresso.",
                    },
                    "triggered_memories": ["Slashing her own royalty in half Wednesday morning—terrified losing Simone for six weeks could dip St. Mark below 92%."],
                    "emotions": {
                        "surface_emotion": "brisk_defensive_resolve",
                        "hidden_underlying_emotion": "real_financial_anxiety_testing_her_new_principles",
                    },
                    "needs": ["Confront Julian, Daniel, Rafael, and Claire tomorrow afternoon and lock down spring capacity"],
                    "intentions": "Bring a strict six-month Broadway exclusivity rider to Saturday's 4:30 PM mezzanine meeting.",
                    "internal_monologue": "Arthur buys a rival London house and Simone's agent wants six weeks in Berlin in March? Not while my own fee is riding on ninety-two percent.",
                    "offscreen_activity": "Drafts a strict six-month Broadway cast exclusivity rider upon hearing from Simone's agent and receiving London trade news of Arthur Lindholm's rival West End investment.",
                },
            ],
        },
        "screenplay_beat": {"script": script62},
        "player_handoff": {
            "active_dilemma": "Opening Night reviews surged advance past $1.35M, Simone laid a six-week Montreal/Berlin film offer openly on the counter beside Tessa Byrne's Royal Court card, and Martha summoned the company Saturday afternoon over Arthur Lindholm's new London move.",
            "prompt": "Fast-forward thirty-three hours and five minutes to Saturday afternoon at 4:40 PM in St. Mark's mezzanine lounge right after a 99.4% matinee as Martha slams down a six-month cast non-compete and Daniel drops a surprise Royal Court London email.",
        },
    }

    # =========================================================================
    # BEAT 63: Sat Nov 21, 2026 - 16:40:00Z (+33 hours 5 minutes, Time Skip #4)
    # St. Mark Mezzanine Lounge — Saturday afternoon after sold-out matinee.
    # REALISTIC FRICTION (someone_behaves_badly): Martha slaps down a six-month
    # exclusive non-compete trying to block Simone's 6-week spring film leave!
    # Daniel reveals Tessa Byrne at London's Royal Court formally emailed about
    # Spring 2027 under an actor-ratified charter reviewed by Hannah Doyle,
    # directly countering Arthur Lindholm's new rival West End transfer block!
    # PLANTS SEASON 2 HOOK TRIGGER: trg_london_open_door_compact (active)!
    # =========================================================================
    p63 = (
        "I fast-forward thirty-three hours and five minutes past a ninety-nine-point-four percent Saturday matinee "
        "to Saturday afternoon at 4:40 PM around the walnut table in St. Mark's mezzanine lounge with Martha, "
        "Daniel, Rafael, and Claire while Simone rests downstairs before evening call. When Martha slams a strict "
        "six-month cast non-compete onto the wood trying to block Simone's six-week Montreal film leave because "
        "Arthur Lindholm just bought a stake in a rival West End spring transfer and her domestic bridge needs "
        "ninety-two percent weekly capacity, I slide Martha's non-compete smoothly back across the grain without "
        "raising my voice and lay down our Season Two covenant cleanly on the table: "
        '"Take the cage off the table, Martha. We did not beat Arthur Lindholm by locking Simone inside a '
        'six-month non-compete the morning after Opening Night. Here is the clean counter-compact Claire can log '
        'for spring: first, Simone gets her honest six-week Montreal leave in late March backed by a top-flight '
        'Equity standby Rafael and Claire personally rehearse so St. Mark holds ninety-two percent weekly '
        'capacity through January and spring on ensemble depth, not handcuffs. Second, Daniel and I answer '
        'Tessa Byrne\'s Royal Court London email strictly under an open, actor-ratified rehearsal charter '
        'witnessed by Hannah Doyle and Equity UK so Arthur\'s rival West End play meets real competition in '
        'daylight. Nobody gets caged here again."'
    )
    script63 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - AFTERNOON",
        "",
        "Late Saturday sunlight slants across the walnut table. A crisp six-month Broadway exclusivity rider lies beside Daniel's open laptop and Martha's 99.4% matinee ledger. Martha faces Julian, Rafael, Daniel, and Claire.",
        "",
        "MARTHA",
        f"""Do not lecture me about liberty after I cut my own royalty in half Wednesday, Julian! Arthur Lindholm just bought a twenty-percent stake in a rival West End spring transfer to freeze us out of London, and Simone's agent wants six weeks off in late March! Drop below ninety-two percent while she shoots in Montreal and my independent bridge bleeds out! Sign the exclusivity rider! {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "sovereign_independent_command -> sharp_protective_backslide"}, "Martha attempted to impose a six-month cast non-compete out of fear for her 92% domestic bridge floor")}""",
        "",
        "Julian slides the unsigned exclusivity rider smoothly back across the walnut grain toward Martha.",
        "",
        "JULIAN",
        f"""Take the cage off the table, Martha. We did not beat Arthur Lindholm by locking Simone inside a six-month non-compete the morning after Opening Night. Here is the clean counter-compact Claire can log for spring: first, Simone gets her honest six-week Montreal leave in late March backed by a top-flight Equity standby Rafael and Claire personally rehearse so St. Mark holds ninety-two percent weekly capacity through January and spring on ensemble depth, not handcuffs. Second, Daniel and I answer Tessa Byrne's Royal Court London email strictly under an open, actor-ratified rehearsal charter witnessed by Hannah Doyle and Equity UK so Arthur's rival West End play meets real competition in daylight. Nobody gets caged here again. {sc("N", "rule_or_effect", "trg_london_open_door_compact", 100, {"name": "The Spring Floor & Open-Door London Charter", "activation_status": "active", "condition": "Binds St. Mark to maintain >=92% weekly Broadway capacity through January without imposing coercive cast non-competes (honoring Simone's negotiated 6-week Montreal film leave via an ensemble-vetted Equity standby), while committing Julian and Daniel to pursue London's Spring 2027 Royal Court invitation strictly under an open, actor-ratified rehearsal charter witnessed by Hannah Doyle and Equity UK against Arthur Lindholm's rival West End syndicate.", "exceptions": ["Force majeure theater closures or mutual written schedule revision signed by Martha, Daniel, Simone, Rafael, and Claire"], "hard_invariants": ["Prevents St. Mark's lean domestic bridge from becoming a new gilded cage for actors and requires Julian to re-enter London solely under transparent actor-ratified accountability"], "intensity_driver": "season_2_dual_crucible_92pct_winter_floor_vs_royal_court_london_charter", "cooldown_or_timer_hours": 168.0, "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"]}, "Julian rejected Martha's non-compete and established the Spring Floor & Open-Door London Charter for Season 2", trigger_id="trg_london_open_door_compact", targets=["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"])}""",
        "",
        "Rafael leans forward onto his forearms beside Daniel, eyes bright and completely unyielding.",
        "",
        "RAFAEL",
        f"""He is dead right, Martha. You put my name above the title beside Simone's for a reason. I can carry St. Mark's porch for six weeks alongside a killer standby we vet ourselves, and nobody in this company is signing a gilded leash after fighting Arthur Lindholm off our necks. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "radiant_earned_autonomy -> fierce_generous_leadership"}, "Rafael backed Simone's six-week film leave and stepped up to carry St. Mark's porch alongside a vetted standby")}""",
        "",
        "Daniel turns his open laptop smoothly toward Martha, displaying Tessa Byrne's formal Royal Court London letterhead.",
        "",
        "DANIEL",
        f"""Read Tessa Byrne's email from eleven AM, Martha. Royal Court wants to co-produce our independent London transfer next spring outside Lindholm's Mayfair leases, with Hannah Doyle reviewing our open rehearsal charter. Cage Simone here and you kill the exact reputation that just opened London's back door. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "total_unshakeable_trust -> sharp_visionary_partnership", "knowledge_gained": "Received formal Royal Court London inquiry from Tessa Byrne backed by Hannah Doyle's actor-ratified charter standard"}, "Daniel presented Tessa Byrne's Royal Court London email countering Arthur Lindholm's West End blockade")}""",
        "",
        "Claire clicks her pen cleanly once, opening a fresh page in her permanent resident prompt-book.",
        "",
        "CLAIRE",
        "Logged cleanly for Season Two: ninety-two percent winter floor, vetted spring standby audition calls starting next Tuesday, and zero non-competes on my callboard.",
        "",
        "Martha stares at Tessa Byrne's email for three quiet beats, then slowly tears her own exclusivity rider cleanly down the center and drops both halves beside her cup.",
        "",
        "MARTHA",
        f"""All right. Caught myself slipping into Arthur's shoes for five minutes, and thank God you four did not let me wear them. Hold ninety-two percent through January snow, Rafael, and let us go take London right under Arthur Lindholm's nose on our own rules. {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "sharp_protective_backslide -> wry_accountable_resolve"}, "Martha tore up her non-compete and aligned squarely with the Spring Floor & Open-Door London Charter")}""",
    ])

    beat63 = {
        "turn_metadata": {
            "beat_id": 63,
            "scene_title": "The London Ledger",
            "location_id": "mezzanine_lounge",
            "in_world_timestamp": "2026-11-21T16:40:00Z",
            "in_world_day_label": "Saturday, Nov 21, 2026 | 4:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "33 hours 5 minutes",
            "calendar_check": "Advances monotonically +33h 5m (Time Skip #4) from Friday 07:35:00Z Grove Street kitchen across Friday evening and Saturday's 99.4% matinee to Saturday 16:40:00Z mezzanine lounge.",
            "why_cut_here": "Delivers genuine post-opening institutional friction (Martha briefly slipping into producer-control panic) and plants Season 2's crisp external hook trigger (trg_london_open_door_compact), uniting St. Mark's 92% winter capacity test, Simone's Montreal leave, Rafael's leadership, Tessa Byrne's Royal Court invitation, Hannah Doyle's charter oversight, and Arthur Lindholm's rival West End play.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants a six-month cast non-compete to protect her 92% bridge floor; Julian, Rafael, and Daniel want to honor Simone's spring leave and open an independent Royal Court London path without repeating Lindholm's coercion.",
                    "what_if_they_fail": "Imposing a gilded cage destroys the company's ethical core and kills the Royal Court's trust before London even starts.",
                    "why_now": "Arthur Lindholm just bought into a rival West End spring drama AND Tessa Byrne's formal Royal Court email landed at 11:00 AM.",
                },
                "value_charge_flip": "post_opening_governance: defensive_cage_temptation -> open_door_season_2_charter",
                "active_opposition_and_clock": "Arthur Lindholm's 20% rival West End transfer stake + strict >=92% weekly Broadway floor through winter snow.",
                "someone_behaves_badly": "Martha lets financial anxiety push her straight back into old producer coercion, slamming a six-month cast non-compete onto the table to block Simone's Montreal shoot—until the room calls her on it cleanly.",
            },
            "core_problem": "IS: Winning independence creates a subtler temptation—using legitimate financial margins to cage your own artists. SHOULD: The freedom earned in Season 1 has to stay alive inside everyday contracts, not just on Opening Night.",
            "pressure_and_dilemma": "Honoring Simone's six-week spring leave puts real load on Rafael and an ensemble-vetted standby right while St. Mark must hold 92% through winter and prepare an actor-ratified Royal Court return against Lindholm.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian proves his morning promise to Simone in action by rejecting Martha's non-compete cleanly before the whole executive table.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Newly planted Season 2 institutional hook uniting St. Mark's 92% Broadway floor with London's actor-ratified Royal Court charter against Lindholm's rival West End play.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "Arthur Lindholm took a 20% stake in a rival West End spring drama",
                        "Tessa Byrne at London's Royal Court formally emailed Daniel proposing an independent London transfer reviewed by Hannah Doyle",
                        "Rafael is ready to carry St. Mark's porch for six weeks beside an ensemble-vetted Equity standby",
                    ],
                    "falsely_believes": [
                        "Finding an Equity standby strong enough to hold 92% beside Rafael will be a routine audition process",
                    ],
                    "hides": [
                        "Quiet gratitude that her company kept her honest before she turned into another Arthur Lindholm",
                    ],
                    "must_not_know": [
                        "What unexpected audition spark or West End counter-move Lindholm will deploy in Season 2",
                    ],
                    "nested_tom": [
                        "Martha believes Arthur Lindholm will be stunned when Royal Court announces Julian and Daniel's independent London charter",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Tessa Byrne emailed formally from the Royal Court referencing Hannah Doyle's charter review",
                        "Martha tore up her non-compete cleanly",
                    ],
                    "falsely_believes": [
                        "Julian will need a month to recover before wanting to read two pages of a brand-new play",
                    ],
                    "hides": [
                        "Quiet excitement planning to drop his two fresh yellow Act One pages onto the rehearsal table tomorrow night after Sunday matinee",
                    ],
                    "must_not_know": [
                        "What exact terms Hannah Doyle will insist on writing into the Royal Court charter in Season 2",
                    ],
                    "nested_tom": [
                        "Daniel believes Julian is finally ready to direct a brand-new play from Row Four with zero lighter and zero armor",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "He is co-leading St. Mark through Simone's six-week Montreal shoot beside an ensemble-vetted standby",
                        "London's Royal Court just opened an independent door past Lindholm",
                    ],
                    "falsely_believes": [
                        "He will get a calm six weeks of routine matinees before spring auditions heat up",
                    ],
                    "hides": [
                        "Fierce pride realizing Martha and Julian trust him completely to anchor a Broadway house",
                    ],
                    "must_not_know": [
                        "Which fierce Broadway rival might audition for Simone's six-week spring standby role in Season 2",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone will laugh with pure relief hearing Martha tore up the non-compete",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "St. Mark is locked on 99.4% Opening Week pace, standby auditions open Tuesday, and zero non-competes touch her callboard",
                    ],
                    "falsely_believes": [
                        "Tomorrow night after Opening Week closes will be a routine empty-stage lockup",
                    ],
                    "hides": [
                        "Deep quiet joy watching four battle-scarred professionals govern a room with real mutual accountability",
                    ],
                    "must_not_know": [
                        "That Simone is bringing a spare brass Grove Street house key to the rehearsal stage tomorrow night",
                    ],
                    "nested_tom": [
                        "Claire believes this company just laid the foundation for a decade of great work",
                    ],
                },
            },
            "cause_and_effect": "Simone's agent inquired about a six-week March leave and London trade news revealed Lindholm's rival West End stake after Beat 62 -> Because of that, Martha panics and slams a six-month non-compete onto the walnut table, prompting Julian, Rafael, and Daniel to counter with Tessa Byrne's Royal Court email and lock trg_london_open_door_compact -> Irreversible consequence: Martha tears up the cage, Simone's spring autonomy is secured, and Season 2's twin London/Broadway crucible is formally armed.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Remains flawlessly enlightened forever after Beat 58.",
                    "original_chosen_reaction": "Has a completely realistic producer relapse when her personal 92% bridge floor looks threatened by Simone's film offer—then owns her slip cleanly ('Caught myself slipping into Arthur's shoes for five minutes') and tears up the rider herself.",
                    "new_light_reframe": "Proves that Season 1's ethical culture is self-correcting through honest peers rather than permanent perfection.",
                    "voice_fingerprint_check": "Blunt, self-aware Broadway veteran grit ('tear her own exclusivity rider', 'take London right under Arthur Lindholm's nose').",
                },
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Feels threatened by Simone getting a big European film lead first.",
                    "original_chosen_reaction": "Steps up immediately with generous, confident co-lead ownership, volunteering to anchor St. Mark's porch for six weeks alongside an ensemble-vetted standby.",
                    "new_light_reframe": "Completes Rafael's Season 1 graduation from Beat 2's sidelined 'coat rack' to the undisputed pillar of St. Mark.",
                    "voice_fingerprint_check": "Warm, punchy Broadway actor swagger ('carry St. Mark's porch for six weeks alongside a killer standby').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, grounded authority—no clever mind-game needed to defeat a bad contract, just plain truth backed by genuine allies.",
                    "whole_life_pressure": "One final Sunday performance wraps Opening Week tomorrow before the Monday dark day.",
                    "sensory_perceptions": {
                        "sight": "Martha tearing her own non-compete neatly in two beside Tessa Byrne's Royal Court letterhead.",
                        "hearing": "The crisp rip of heavy bond paper over the quiet hum of 44th Street.",
                        "touch_and_kinesthetics": "Warm sunlit walnut steady under his open palms.",
                        "smell": "Fresh tea and old wood polish.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Sliding Lindholm's unsigned $150K rider across the green-room floor seven days ago—seeing how cleanly solidarity holds now."],
                    "emotions": {
                        "surface_emotion": "calm_unyielding_clarity",
                        "hidden_underlying_emotion": "deep_unsentimental_pride_in_his_team",
                    },
                    "needs": ["Close Opening Week cleanly tomorrow night and share the quiet stage with the company before Monday dark day"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp sting of catching her own fear turning authoritarian—followed by real relief having peers who call it out cleanly.",
                    "whole_life_pressure": "Must reply to her domestic bridge backers with Opening Week's 99.4% tally Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Two clean paper halves resting beside her porcelain coffee cup.",
                        "hearing": "Claire clicking her pen calmly to log Tuesday's standby audition calls.",
                        "touch_and_kinesthetics": "Crisp paper fibers parting cleanly between her fingers.",
                        "smell": "Black coffee and warm walnut.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Watching Arthur Lindholm try to buy obedience at this exact table a week ago."],
                    "emotions": {
                        "surface_emotion": "wry_accountable_grit",
                        "hidden_underlying_emotion": "fierce_rekindled_ambition_for_royal_court_london",
                    },
                    "needs": ["Keep St. Mark above 92% through winter and launch an independent Royal Court London partnership"],
                    "intentions": "Call Simone's agent Monday morning with fair six-week leave terms and prepare for Season 2's London move.",
                    "internal_monologue": "Five minutes inside Arthur's shoes and it already tasted sour. Good on them for calling it straight. Now let us beat him in London too.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Creative electricity running steady beneath his dry playwright exterior.",
                    "whole_life_pressure": "Two fresh yellow pages of a brand-new untitled script sit tucked neatly in his leather satchel.",
                    "sensory_perceptions": {
                        "sight": "Tessa Byrne's crisp Royal Court signature glowing on his laptop screen.",
                        "hearing": "Martha admitting her slip aloud without ego.",
                        "touch_and_kinesthetics": "Cool aluminum lid closing softly over his keyboard.",
                        "smell": "Leather satchel and fresh ink.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Swearing on November 4 he would never trust Julian Kaczmarek with another word of his writing."],
                    "emotions": {
                        "surface_emotion": "dry_amused_precision",
                        "hidden_underlying_emotion": "genuine_excitement_for_their_next_play",
                    },
                    "needs": ["Drop his two fresh yellow opening pages onto the rehearsal table tomorrow night after Opening Week wraps"],
                    "intentions": "Bring his new pages down to the stage tomorrow evening at 9:15 PM for Julian to read from Row Four.",
                    "internal_monologue": "Royal Court wants us on an open charter, and Martha just tore up her own cage. Tomorrow night I put page one of the next play in Julian's lap.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Solid, unshakeable confidence stepping cleanly into leadership of a hit Broadway house.",
                    "whole_life_pressure": "Evening show half-hour arrives in two hours and forty minutes.",
                    "sensory_perceptions": {
                        "sight": "Martha nodding at him across the table like an equal partner.",
                        "hearing": "Claire logging Tuesday standby auditions.",
                        "touch_and_kinesthetics": "Relaxed warmth across his shoulders.",
                        "smell": "Coffee and afternoon air.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Standing in the green room two weeks ago begging just to be treated like a co-lead."],
                    "emotions": {
                        "surface_emotion": "confident_easy_command",
                        "hidden_underlying_emotion": "deep_pride_protecting_simone_and_st_mark",
                    },
                    "needs": ["Crush tonight's evening show and Sunday's Opening Week closer"],
                    "intentions": "Head downstairs to tell Simone Martha tore up the non-compete before she warms up.",
                    "internal_monologue": "Ninety-two percent through winter snow? Bring it on. Simone gets Montreal and St. Mark doesn't miss a beat.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp operational satisfaction logging a genuinely healthy Broadway charter.",
                    "whole_life_pressure": "Evening call starts at 7:30 PM; needs quick dinner before deck check.",
                    "sensory_perceptions": {
                        "sight": "Fresh white page of her resident prompt-book bearing clean Season Two notes.",
                        "hearing": "Martha's dry laugh tearing the non-compete in half.",
                        "touch_and_kinesthetics": "Smooth plastic pen cap clicking neatly home.",
                        "smell": "Peppermint and ink.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Logging Beat 2's vocal-restraint rule over the booth mic seventeen nights ago."],
                    "emotions": {
                        "surface_emotion": "steady_dry_authority",
                        "hidden_underlying_emotion": "quiet_joy_running_a_clean_house",
                    },
                    "needs": ["Schedule Tuesday standby auditions and lock Opening Week smoothly tomorrow"],
                    "intentions": "Prep tonight's show and close Opening Week cleanly Sunday evening.",
                    "internal_monologue": "Zero non-competes, vetted standby Tuesday, Royal Court in spring. Best desk in New York.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script63},
        "player_handoff": {
            "active_dilemma": "Martha tore up her non-compete, Simone's spring Montreal leave is protected, and Season 2's Spring Floor & Open-Door London Charter (trg_london_open_door_compact) is formally logged—leaving one final Sunday curtain to close Opening Week.",
            "prompt": "Fast-forward twenty-eight hours and thirty-five minutes to Sunday night at 9:15 PM—eighteen days to the minute after Beat 1—on the quiet, ghost-lit St. Mark stage as Opening Week closes at 99.4% capacity.",
        },
    }

    # =========================================================================
    # BEAT 64: Sun Nov 22, 2026 - 21:15:00Z (+28 hours 35 minutes, Time Skip #5)
    # INT. ST. MARK REPERTORY - REHEARSAL STAGE - NIGHT
    # EXACT 9:15 PM ECHO OF BEAT 1 (2026-11-04T21:15:45Z, 18 days earlier!).
    # SEASON 1 FINAL CURTAIN IMAGE (Axis 5):
    # - Daniel leaves two fresh yellow pages of a brand-new Act One for Julian
    #   to read from Row Four (echoing Beat 1's yellow pages & Row Four!).
    # - Rafael taps the wooden porch sill once, heading out as an equal lead.
    # - Claire rolls the single warm ghost light onto white spike tape beside
    #   the locked black flight case (god-mic inside, brass lighter permanently
    #   in Equity's vault!).
    # - Simone echoes Beat 1's exact question on white spike tape and places an
    #   ordinary brass Grove Street spare house key into Julian's empty palm—
    #   inverting Beat 1's tarnished brass lighter into uncoerced home parity—
    #   before both step together out past the fourth wall into West 44th Street.
    # Active Season 2 triggers preserved cleanly:
    #   1. trg_offstage_parity_vow (active)
    #   2. trg_london_open_door_compact (active)
    # =========================================================================
    p64 = (
        "I fast-forward twenty-eight hours and thirty-five minutes to Sunday night at 9:15 PM, eighteen days to "
        "the minute after our first night on white spike tape, standing empty-handed on the quiet St. Mark apron "
        "after Opening Week closes at ninety-nine-point-four percent capacity while Claire wheels the single warm "
        "ghost light onto center mark, Rafael slings his duffel over his shoulder, Daniel sets two fresh yellow "
        "pages of a brand-new play on the table beside row four, and Simone steps onto the scuffed white tape in "
        "her dark wool coat. Looking out across five hundred sixteen quiet crimson seats with nothing metallic "
        "left in my pockets and zero lights to dim, I speak quietly to the room before turning to Simone: "
        '"Ninety-nine-point-four percent across Opening Week, zero notes called, and not one wire left behind '
        'the glass. Daniel, leave those two yellow pages right in row four and I will read them Monday morning '
        'from the house where I belong. Rafael, get some rest before Tuesday standbys; Claire, thank you for '
        'holding the deck straight. And Simone, eighteen nights ago at nine-fifteen you asked why I clicked that '
        'lighter on this tape. My pockets are empty tonight, and I finally know the real answer."'
    )
    script64 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - NIGHT",
        "",
        "9:15 PM. Eighteen nights after the brass click. One warm ghost light glows steadily over scuffed white spike tape and five hundred sixteen quiet crimson seats. Behind row ten, Claire's black flight case rests locked shut. Julian stands empty-handed on the apron beside Simone, Daniel, Rafael, and Claire.",
        "",
        "JULIAN",
        "Ninety-nine-point-four percent across Opening Week, zero notes called, and not one wire left behind the glass. Daniel, leave those two yellow pages right in row four and I will read them Monday morning from the house where I belong. Rafael, get some rest before Tuesday standbys; Claire, thank you for holding the deck straight. And Simone, eighteen nights ago at nine-fifteen you asked why I clicked that lighter on this tape. My pockets are empty tonight, and I finally know the real answer.",
        "",
        "Daniel sets two crisp yellow opening pages squarely on the armrest of Row Four, Seat One, lifting two fingers in a dry, affectionate salute.",
        "",
        "DANIEL",
        f"""No red pen attached, Julian. Just a clean first scene whenever you and Tessa Byrne are ready to test London on an open charter. Goodnight, everyone. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "sharp_visionary_partnership -> deep_settled_creative_kinship", "social_relational": "begun_co_equal_next_play_collaboration_with_julian"}, "Daniel placed two fresh yellow pages of a new play in Row Four for Julian on equal creative terms")}""",
        "",
        "Rafael touches his knuckles once against the painted wooden porch sill, slinging his canvas duffel smoothly over one shoulder with easy, earned command.",
        "",
        "RAFAEL",
        "Ninety-nine-point-four percent, Kaczmarek. Enjoy your Monday dark day. Tuesday morning we audition a standby who can survive winter snow without blinking.",
        "",
        "Claire hangs her master deck keys neatly on the wing hook beside the locked flight case, smiling once beneath the warm ghost-light halo.",
        "",
        "CLAIRE",
        f"""House clear, ghost light set at nine-sixteen sharp, zero brass relics on my stage. Lock the alley latch behind you two. Goodnight, Julian; goodnight, Simone. {sc("W", "location", "loc_rehearsal_stage", 50, {"lighting": "chandelier_dim_to_curtain -> warm_single_ghost_light", "atmosphere": "quiet_earned_opening_week_stillness"}, "Claire set the single warm ghost light over white spike tape closing Opening Week cleanly")}""",
        "",
        "Footsteps fade cleanly out the stage door, leaving only the soft hum of the ghost light above the scuffed white tape. Simone steps evenly onto her mark beside Julian in her dark wool coat, looking out across the quiet crimson house.",
        "",
        "SIMONE",
        f"""Eighteen nights ago I stood on this exact tape and asked whether you clicked that brass lighter to save Act Two or just prove you still could. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "clear_eyed_ambitious_candor -> serene_luminous_sovereignty", "social_relational": "offered_grove_street_spare_key_on_uncoerced_adult_parity"}, "Simone echoed Beat 1's question on the white spike tape and handed Julian her ordinary Grove Street house key")}""",
        "That lighter is buried in an Equity vault forever, London is waiting on an open charter, Montreal is four months away, and nobody in this building is performing grief for critics anymore.",
        "",
        "Simone draws one ordinary, smooth brass house key from her wool pocket and sets it gently into Julian's open palm.",
        "",
        "SIMONE",
        "No trick cue, Julian, and no third door. Just a spare key to Grove Street because I want you coming home whenever you choose. Come on. Let the fourth wall breathe on its own tonight.",
        "",
        "Side by side in winter coats, Julian and Simone step off the white spike tape past the warm ghost light toward the cold air of West Forty-Fourth Street as the stage door clicks softly shut.",
    ])

    beat64 = {
        "turn_metadata": {
            "beat_id": 64,
            "scene_title": "The Fourth Wall Breathes",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-22T21:15:00Z",
            "in_world_day_label": "Sunday, Nov 22, 2026 | 9:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "28 hours 35 minutes",
            "calendar_check": "Advances monotonically +28h 35m (Time Skip #5) from Saturday 16:40:00Z mezzanine lounge to Sunday 21:15:00Z rehearsal stage—mirroring Beat 1's exact 9:15 PM hour 18 days later.",
            "why_cut_here": "Delivers Season 1's unforgettable HBO Final Curtain Image echoing Beat 1 across every axis: exact 9:15 PM hour, white spike tape, Row Four yellow pages without a red pen, Claire's 9:16 PM ghost light, Rafael's equal autonomy, and Simone inverting Beat 1's tarnished brass lighter into an ordinary brass Grove Street house key while Season 2's two crisp active triggers (trg_offstage_parity_vow & trg_london_open_door_compact) hum alive ahead.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Every surviving member of St. Mark wants to close Opening Week cleanly on equal footing; Simone wants to answer Beat 1's first question by giving Julian an ordinary, uncoerced home key.",
                    "what_if_they_fail": "Nothing fake remains to break; only the real work of Season 2's winter run, Montreal film leave, and Royal Court London charter lies ahead.",
                    "why_now": "Sunday 9:15 PM—18 days to the minute after Julian's brass lighter first clicked across this exact white spike tape.",
                },
                "value_charge_flip": "season_1_governing_question: svengali_control_and_applause -> surrendered_craft_and_uncoerced_home",
                "active_opposition_and_clock": "Season 2 horizon live ahead: >=92% winter Broadway floor, Tuesday standby auditions, March Montreal shoot, and Royal Court London vs. Arthur Lindholm.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 1 began with a director clicking a brass lighter eight inches from his lead actress to force truth under harsh fluorescents. SHOULD: Genuine art, love, and belonging only breathe when the director empties his pockets and lets the fourth wall open both ways.",
            "pressure_and_dilemma": "Season 1's governing question settles permanently without erasing real stakes: holding 92% through winter snow, honoring Simone's spring film shoot, and stepping back into London under Hannah Doyle's open-door charter await in Season 2.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Carries cleanly into Season 2 as Simone hands Julian an ordinary brass Grove Street spare key on uncoerced equal terms with Montreal four months ahead.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Armed cleanly for Season 2: Daniel drops two fresh yellow pages for London's open charter while Rafael prepares Tuesday standby auditions to hold Martha's >=92% winter floor.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Opening Week closed at 99.4% capacity with Martha having torn up her non-compete",
                        "Her six-week Montreal shoot is protected, Tessa Byrne's Royal Court charter awaits, and Julian's pockets are empty of every parlor trick",
                    ],
                    "falsely_believes": [
                        "Monday dark day will stay completely quiet before Tuesday standby auditions begin",
                    ],
                    "hides": [
                        "Full, unclouded peace placing her Grove Street spare key in Julian's palm on the exact tape where they first collided",
                    ],
                    "must_not_know": [
                        "What competing West End move Arthur Lindholm will announce once Royal Court makes its Spring 2027 charter public in Season 2",
                    ],
                    "nested_tom": [
                        "Simone believes Julian finally understands that genuine creative flow and human parity outlast every Svengali myth ever printed",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "His two fresh yellow pages sit cleanly on Row Four Seat One for Julian to read Monday morning",
                        "Royal Court London is live on an open actor-ratified charter",
                    ],
                    "falsely_believes": [
                        "He can ease slowly into drafts before winter ends",
                    ],
                    "hides": [
                        "Deep quiet joy watching the director he nearly shut down on November 4 become his truest creative partner",
                    ],
                    "must_not_know": [
                        "What fierce demands Hannah Doyle and Tessa Byrne will bring to the London table in Season 2",
                    ],
                    "nested_tom": [
                        "Daniel believes leaving those two yellow pages in Row Four closes Beat 1's old war forever",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Opening Week hit 99.4% and Tuesday morning standby auditions launch his stewardship of St. Mark's spring floor",
                    ],
                    "falsely_believes": [
                        "Holding 92% through January snow will be purely a test of stamina",
                    ],
                    "hides": [
                        "Quiet, soaring pride touching the painted porch sill as an undisputed Broadway co-lead",
                    ],
                    "must_not_know": [
                        "Which formidable stage actress is walking into Tuesday's standby call in Season 2",
                    ],
                    "nested_tom": [
                        "Rafael believes this room changed all five of their lives permanently",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Opening Week closed spotless at 9:16 PM under one warm ghost light with zero brass relics on her stage",
                    ],
                    "falsely_believes": [
                        "Her locked flight case will never need to be opened again",
                    ],
                    "hides": [
                        "Profound quiet affection watching Julian and Simone step off the spike tape together as equals",
                    ],
                    "must_not_know": [
                        "What technical and political storms await in London during Season 2",
                    ],
                    "nested_tom": [
                        "Claire believes the fourth wall finally belongs to everyone who earns it",
                    ],
                },
            },
            "cause_and_effect": "The company rejected Martha's non-compete and locked trg_london_open_door_compact in Beat 63 -> Because of that, Opening Week closes at 99.4% on Sunday at 9:15 PM—echoing Beat 1 to the minute—as Daniel leaves two new yellow pages in Row Four, Rafael prepares to anchor spring, Claire sets the ghost light, and Simone replaces Beat 1's tarnished brass lighter with an ordinary Grove Street spare key -> Irreversible consequence: Season 1 concludes with permanent thematic transformation and two crisp live hooks launching Season 2.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gives a grand sweeping speech declaring love conquered Broadway forever.",
                    "original_chosen_reaction": "Echoes her exact Beat 1 question on the white spike tape, names every real Season 2 complication still alive (London, Montreal, winter), and sets one ordinary brass Grove Street house key gently into Julian's empty palm.",
                    "new_light_reframe": "Inverts the entire Season 1 motif—replacing a tarnished brass compulsion lighter with an ordinary brass house key freely given—for an indelible HBO Season 1 closing image.",
                    "voice_fingerprint_check": "Economical, razor-clear, luminous Simone cadence ('No trick cue, Julian, and no third door. Just a spare key to Grove Street').",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Fades silently into the background without a final beat.",
                    "original_chosen_reaction": "Calls 'nine-sixteen sharp' echoing her exact Beat 1 9:16 PM booth timestamp while setting the warm ghost light beside her locked flight case.",
                    "new_light_reframe": "Completes the structural symmetry of Beats 1 and 64 down to the exact minute.",
                    "voice_fingerprint_check": "Crisp, wry stage-manager heartbeat ('ghost light set at nine-sixteen sharp, zero brass relics on my stage').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet stillness holding one small ordinary brass key—nothing to prove, nobody to steer, wholly alive inside honest work and honest love.",
                    "whole_life_pressure": "Monday dark day before Tuesday standby auditions, Daniel's two fresh yellow pages, and Tessa Byrne's London charter.",
                    "sensory_perceptions": {
                        "sight": "One warm ghost-light halo over white spike tape, two yellow pages resting on Row Four Seat One, five hundred sixteen quiet crimson seats.",
                        "hearing": "Soft hum of the ghost-light bulb and the gentle metallic click of the stage door latch.",
                        "touch_and_kinesthetics": "Cool ordinary edges of Simone's brass Grove Street house key warming steadily inside his open palm.",
                        "smell": "Warm pine wood, winter wool, cold West 44th Street air beyond the steel door.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing on this exact white spike tape eighteen nights ago at 9:15 PM clicking a tarnished brass lighter under harsh fluorescents—marveling at the quiet freedom earned since."],
                    "emotions": {
                        "surface_emotion": "serene_grounded_presence",
                        "hidden_underlying_emotion": "profound_quiet_gratitude_and_creative_peace",
                    },
                    "needs": ["Step out into West 44th Street beside Simone and begin Season 2 cleanly"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Effortless luminous calm—zero armor left, zero illusions needed.",
                    "whole_life_pressure": "Monday dark day off before winter performances and spring Montreal prep.",
                    "sensory_perceptions": {
                        "sight": "Julian's open empty palm closing gently around her ordinary brass house key beneath the ghost light.",
                        "hearing": "Claire's quiet 'nine-sixteen sharp' fading out through the stage-door hallway.",
                        "touch_and_kinesthetics": "Warm wool coat resting comfortably over her shoulders as she steps beside Julian toward the door.",
                        "smell": "Stage wood, warm ghost-light dust, crisp November night air.",
                        "taste": "Clean night air.",
                    },
                    "triggered_memories": ["Standing on this exact tape on November 4 refusing to perform pretty grief for critics."],
                    "emotions": {
                        "surface_emotion": "serene_warm_sovereignty",
                        "hidden_underlying_emotion": "deep_unclouded_love_and_anticipation",
                    },
                    "needs": ["Walk home to Grove Street beside Julian as complete equals"],
                    "intentions": "Step out past the ghost light into West 44th Street night.",
                    "internal_monologue": "A brass key instead of a brass lighter. Let the fourth wall breathe on its own tonight.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, exhilarating creative partnership replacing every trace of Beat 1's territorial siege.",
                    "whole_life_pressure": "Already itching to draft Scene Two on Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Two clean yellow pages resting peacefully on Row Four Seat One.",
                        "hearing": "Rafael laughing softly by the wooden sill.",
                        "touch_and_kinesthetics": "Light leather satchel swinging easily against his hip.",
                        "smell": "Old velvet seats and cool air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Snapping his red pen onto his legal pad in this exact fourth row eighteen nights ago."],
                    "emotions": {
                        "surface_emotion": "dry_warm_kinship",
                        "hidden_underlying_emotion": "deep_creative_fulfillment",
                    },
                    "needs": ["Head home and let Julian read his new opening scene Monday morning"],
                    "intentions": "Walk out into West 44th Street with Rafael and Claire.",
                    "internal_monologue": "No red pen, no Equity citations, just two good pages waiting in row four. See you in London, Julian.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded, joyous Broadway co-lead ownership.",
                    "whole_life_pressure": "Tuesday morning standby auditions at 10:00 AM sharp.",
                    "sensory_perceptions": {
                        "sight": "Painted clapboard porch glowing softly beneath Claire's ghost light.",
                        "hearing": "The quiet hush of an empty theater that just ran 99.4% all week.",
                        "touch_and_kinesthetics": "Solid painted wood beneath his knuckles.",
                        "smell": "Pine rosin and winter air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Opening the green-room door on November 4 just wanting a real heartbeat in Act Two."],
                    "emotions": {
                        "surface_emotion": "easy_radiant_command",
                        "hidden_underlying_emotion": "deep_brotherhood_and_pride",
                    },
                    "needs": ["Get real rest Monday before leading Tuesday standby auditions"],
                    "intentions": "Head out into the cold night with Daniel and Claire.",
                    "internal_monologue": "Ninety-nine-point-four percent. Let winter try us.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, profound pride locking down Opening Week on her own permanent Broadway desk.",
                    "whole_life_pressure": "Standby audition callboard goes up Tuesday at 9:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Single bright bulb of the ghost light glowing clean over scuffed white spike tape.",
                        "hearing": "Julian thanking her straight without a hint of patronizing polish.",
                        "touch_and_kinesthetics": "Brass key ring settling neatly onto the wing peg.",
                        "smell": "Warm bulb dust and peppermint.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Calling 'Nine-sixteen, folks' over the booth mic eighteen nights ago on Beat 1."],
                    "emotions": {
                        "surface_emotion": "dry_warm_command",
                        "hidden_underlying_emotion": "deep_belonging_at_st_mark",
                    },
                    "needs": ["Enjoy Monday dark day and launch Tuesday auditions cleanly"],
                    "intentions": "Head home leaving the ghost light shining cleanly over the empty porch.",
                    "internal_monologue": "Nine-sixteen sharp. Eighteen nights from a brass click to a real company. Goodnight, St. Mark.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script64},
        "player_handoff": {
            "active_dilemma": "Season 1 closes with Opening Week at 99.4%, all completed preview triggers cleanly retired, and Simone's Grove Street spare key resting in your palm—while Season 2 opens Tuesday morning with standby auditions, Martha's 92% winter floor, Simone's spring Montreal shoot, and London's Royal Court charter against Arthur Lindholm.",
            "prompt": "Entering Season 2 (Chunk 7, Beats 65-76), how do you steer St. Mark's Tuesday standby auditions, Daniel's new yellow pages, and Tessa Byrne's open-door London charter with Hannah Doyle watching?",
        },
    }

    return [
        (p61, beat61),
        (p62, beat62),
        (p63, beat63),
        (p64, beat64),
    ]


def build_chunk_06_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return all 12 sequential (player_input, beat_json) pairs for Chunk 6 Season 1 Finale (Beats 53-64)."""
    return build_chunk_06_part_a() + build_chunk_06_part_b() + build_chunk_06_part_c()


def append_curated_chunk_06_qa(qa_path: Path) -> int:
    """Append rich full-season Beat 1->64 multi-hop, trigger-closure, and 5-axis finale QA items to benchmark_qa.jsonl."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "full_season_multi_hop_arc",
            "target_entity": "obj_brass_lighter",
            "evidence_beats": [1, 4, 8, 28, 42, 59, 64],
            "question": "Trace the complete 64-beat symbolic and physical trajectory of Julian's tarnished brass lighter from Beat 1 through its Equity vaulting (Beat 42, Beat 59) to its final inversion in Beat 64.",
            "ground_truth": {
                "beat_01": "Julian clicked the tarnished brass lighter once on white spike tape at 9:15 PM to break Simone's deflection mid-monologue.",
                "beat_04_and_08": "Julian left the lighter on the freight-elevator shelf at 11:08 PM (Beat 4); Simone clicked it back at him ('My turn to click it') in Beat 8.",
                "beat_28_and_42": "Julian retired the lighter under the ghost light (Beat 28) and permanently deeded it into Actors' Equity archived custody before Greg Okafor (Beat 42).",
                "beat_59_and_64": "Greg Okafor confirmed on Opening Night that File 44-B stays vaulted forever (Beat 59), and at 9:15 PM on Beat 64 Simone inverted the lighter motif completely by placing an ordinary brass Grove Street spare house key into Julian's empty palm.",
            },
        },
        {
            "category": "full_season_multi_hop_arc",
            "target_entity": "pc_julian",
            "evidence_beats": [1, 35, 43, 48, 55, 60, 64],
            "question": "How does Julian Kaczmarek's governing thematic arc evolve from Svengali control in Beat 1 through Friday's relapse (Beat 35) to permanent surrendered stewardship in Beats 55, 60, and 64?",
            "ground_truth": {
                "beat_01_and_35": "Julian opened Season 1 clicking brass to force candor onstage and relapsed in Beat 35 by double-tapping walnut to recycle Simone's private Boston confession in Nadia's interview.",
                "beat_43_and_48": "He confessed his vanity on Nadia's live tape (Beat 43) and unplugged the row-ten god-mic under trg_critics_freeze_silence_oath (Beat 48).",
                "beat_55_60_64": "When Simone caught a vocal rasp three minutes before Critics' Preview Act Two, Julian refused Martha's plea to touch the flight case (Beat 55), left the XLR cable permanently in Claire's booth after Opening Night bows (Beat 60), and closed Season 1 empty-handed under the ghost light accepting Daniel's new pages from Row Four (Beat 64).",
            },
        },
        {
            "category": "full_season_trigger_closure",
            "target_entity": "trg_critics_freeze_silence_oath",
            "evidence_beats": [48, 52, 55, 60],
            "question": "Trace the complete lifecycle of trg_critics_freeze_silence_oath from its Beat 48 planting through its hardest live stress test (Beat 55) to its Beat 60 expiration.",
            "ground_truth": {
                "planted": "Planted in Beat 48 when Julian unplugged the god-mic and surrendered all Cue Forty-Two control through Opening Night curtain.",
                "stress_test": "Tested severely in Beat 55 when Dimmer Four hummed and Simone caught a dry vocal rasp; Claire re-patched Circuit Seven independently while Julian refused Martha's plea to intervene.",
                "closure": "Expired cleanly in Beat 60 at 10:25 PM Opening Night after Julian kept his oath unbroken and pushed Claire's flight case lid shut leaving the cable permanently in the booth.",
            },
        },
        {
            "category": "full_season_trigger_closure",
            "target_entity": "trg_three_count_porch_silence",
            "evidence_beats": [18, 31, 38, 45, 56, 60],
            "question": "Compare the five live executions of trg_three_count_porch_silence across Season 1 (Beats 18, 31, 38, 45, 56) and explain how it retired in Beat 60.",
            "ground_truth": {
                "rehearsal_and_first_preview": "Logged transparently in Beat 18 and conquered a live row-four phone chime on First Preview (Beat 31).",
                "fracture_and_healing": "Cracked into brittle five-count hostility on Friday (Beat 38) after Julian's interview betrayal, then healed live through Halvorsen's double pen-click on Sunday matinee (Beat 45).",
                "climax_and_retirement": "Peaked on Critics' Preview Night (Beat 56) as Simone folded her raw winter rasp into seven seconds of stunned blackout silence before Robert Gallagher and Hannah Doyle, then retired as a conditional wager into Claire's permanent production prompt-book on Opening Night (Beat 60).",
            },
        },
        {
            "category": "full_season_trigger_closure",
            "target_entity": "trg_guild_comma_firewall",
            "evidence_beats": [1, 17, 19, 47, 55, 59],
            "question": "How did Daniel's Dramatists Guild Comma Firewall protect the play from Beat 17 through Beat 55, and what triggered its explicit Beat 59 retirement?",
            "ground_truth": {
                "origin_and_defense": "Constructed in Beat 17 to lock registered pauses under Guild approval; blocked Halvorsen's two-beat trim (Beat 19), halted Martha's Monday 10% pace-trim push (Beat 47), and held intact when Julian rejected Martha's intermission trim plea (Beat 55).",
                "retirement": "Explicitly retired (`active -> expired`) by Daniel on Opening Night (Beat 59) once he delivered the sealed permanent Dramatists Guild run and publication copy to Claire with Halvorsen and Lindholm permanently gone.",
            },
        },
        {
            "category": "full_season_multi_hop_arc",
            "target_entity": "npc_hannah",
            "evidence_beats": [21, 47, 51, 52, 54, 56, 57],
            "question": "How does Hannah Doyle's intervention avoid cheap Hollywood forgiveness across Beats 54, 56, and 57 while defeating Arthur Lindholm's Row Four ambush and launching a Season 2 hook?",
            "ground_truth": {
                "intermission_beat_54": "At intermission, Hannah separated two truths cleanly in front of Robert Gallagher: 2023 London coercion happened and stays unexcused, AND Lindholm paid for her seat rather than her mouth while Act One was uncoerced.",
                "climax_and_courtyard_beats_56_57": "Seeing Simone and Rafael's sovereign Act Two silence, Hannah refused champagne absolution ('You still cost me a year of my voice'), told Gallagher both halves honestly, hailed her own cab leaving Lindholm's town car empty, and handed Julian Tessa Byrne's Royal Court card for an actor-ratified London charter.",
            },
        },
        {
            "category": "full_season_plot_verdict",
            "target_entity": "npc_lindholm",
            "evidence_beats": [39, 46, 53, 56, 58, 63],
            "question": "What is the realistic financial outcome for St. Mark Repertory and Arthur Lindholm by Beat 63, and why is it NOT a zero-cost happy ending?",
            "ground_truth": {
                "permanent_cost": "Arthur Lindholm's $2.2M London West End pullback remained permanent (Beat 58), he refused a single extra domestic dollar past Paragraph 7, and he bought a 20% stake in a rival West End spring transfer to lock Julian out of London (Beat 63).",
                "earned_survival": "Martha Rosen had to slash her own producing royalty in half to close a lean $480,000 independent domestic arts bridge requiring >=92% weekly capacity through winter snow—making St. Mark independent yet financially taut heading into Season 2.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "npc_greg",
            "evidence_beats": [10, 42, 46, 59],
            "question": "How does Claire's brief side remark to Greg Okafor at the end of Beat 42 pay off seventeen beats later on Opening Night (Beat 59)?",
            "ground_truth": {
                "beat_42_setup": "At the close of Beat 42, Claire told Greg box office saved two personal Thursday night tickets under his wife's name for opening week.",
                "beat_59_payoff": "On Thursday Opening Night (Beat 59), Greg Okafor appeared off-duty in a dark blazer with his wife Denise using those two face-value Row Six tickets, confirming File 44-B keeps the brass lighter vaulted forever and honoring the cast's clean work.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "npc_rafael",
            "evidence_beats": [2, 39, 42, 56, 59, 63, 64],
            "question": "Trace Rafael's full Season 1 evolution from Beat 2 through Beat 63-64, showing how his equal billing becomes active ensemble leadership.",
            "ground_truth": {
                "early_sidelining": "In Beat 2 Rafael protested feeling like an upstage 'coat rack'; in Beat 39 Lindholm tried to pay Julian $150K to demote Rafael's billing.",
                "earned_sovereignty": "Protected under trg_billing_parity_lock (Beat 42) and executed into permanent run ink (Beat 60), Rafael shared equal critical triumph with Simone (Beat 56), welcomed his mother to see his name above the title (Beat 59), and stepped up in Beat 63 to anchor St. Mark's >=92% floor alongside a vetted standby during Simone's six-week spring Montreal film shoot.",
            },
        },
        {
            "category": "adult_intimacy_and_aftermath_continuity",
            "target_entity": "trg_offstage_parity_vow",
            "evidence_beats": [13, 22, 23, 35, 50, 61, 62, 64],
            "question": "How do Beats 61, 62, and 64 resolve Simone and Julian's Grove Street arc while transforming trg_offstage_parity_vow from crisis defense into Season 2 adult life?",
            "ground_truth": {
                "grove_street_healing": "Beat 61 returned Julian and Simone to Grove Street (where she had first trusted him with Boston in Beats 22-23 before Beat 35's betrayal) for wholly unmasked consensual intimacy.",
                "dawn_test_and_key": "At Beat 62's dawn aftermath, both laid competing spring ambitions face-up (Simone's 6-week Montreal/Berlin film lead and Julian's Royal Court card); after Julian defended her leave against Martha's non-compete (Beat 63), Simone placed her ordinary brass Grove Street spare key into his palm on Beat 64.",
            },
        },
        {
            "category": "trigger_collision_and_season_2_hook",
            "target_entity": "trg_london_open_door_compact",
            "evidence_beats": [57, 58, 62, 63, 64],
            "question": "What exact friction sparked the creation of trg_london_open_door_compact in Beat 63, and what two active triggers launch Season 2 at Beat 64?",
            "ground_truth": {
                "beat_63_friction": "Fearing her >=92% domestic bridge floor after Lindholm bought into a rival West End spring transfer, Martha relapsed briefly and slammed a 6-month cast non-compete onto the table to block Simone's spring Montreal shoot.",
                "counter_compact": "Julian, Rafael, and Daniel rejected the cage and locked trg_london_open_door_compact: honoring Simone's 6-week leave via an ensemble-vetted Equity standby while answering Tessa Byrne's Royal Court London inquiry strictly under a Hannah-Doyle-reviewed actor-ratified charter.",
                "season_2_active_triggers": ["trg_offstage_parity_vow", "trg_london_open_door_compact"],
            },
        },
        {
            "category": "structural_mirror_beat_1_to_64",
            "target_entity": "loc_rehearsal_stage",
            "evidence_beats": [1, 64],
            "question": "Identify the five concrete structural mirrors connecting Beat 1 ('One Brass Click') and Beat 64 ('The Fourth Wall Breathes') eighteen days apart.",
            "ground_truth": {
                "exact_clock_and_setting": "Both occur at 9:15 PM (with Claire marking 9:16 PM) on `INT. ST. MARK REPERTORY - REHEARSAL STAGE - NIGHT` over white spike tape.",
                "lighting_contrast": "Harsh fluorescent work-lights (Beat 1) become a single warm ghost light (Beat 64).",
                "yellow_pages_and_row_four": "Daniel's bitter fight over cut yellow pages and a snapped red pen in Row Four (Beat 1) becomes Daniel placing two fresh yellow opening pages of a new play on Row Four Seat One with no red pen (Beat 64).",
                "brass_inversion": "Julian's tarnished brass compulsion lighter (Beat 1) is inverted into Simone's ordinary brass Grove Street spare house key placed freely in his empty palm (Beat 64).",
                "direct_question_echo": "Simone directly recalls her Beat 1 question ('Did you click that thing to save Act Two, or just to prove you still can?') before stepping together out past the fourth wall.",
            },
        },
        {
            "category": "fog_of_war_and_critical_verdict",
            "target_entity": "npc_gallagher",
            "evidence_beats": [53, 54, 56, 58, 62],
            "question": "Track senior critic Robert Gallagher's evolving assessment from Row Four pre-curtain (Beat 53) through his Opening Night review (Beats 58, 62), noting what he explicitly did NOT know.",
            "ground_truth": {
                "evolution": "Skeptical observer in Seat 401 (Beat 53) -> intrigued by Julian's refusal to spin and Hannah's double-truth honesty at intermission (Beat 54) -> profoundly moved by seven seconds of stunned blackout hush on Cue Forty-Two (Beat 56) -> published a front-page rave praising equal co-lead mastery and the vanished director while warning austerity leaves zero commercial cushion (Beats 58, 62).",
                "fog_of_war_blind_spot": "Gallagher never knew Simone's devastating raw vocal catch on 'You knew I would' came from an unplanned winter rasp that Martha had begged Julian to suppress three minutes before Act Two (Beat 55).",
            },
        },
        {
            "category": "multi_hop_entity_trajectory",
            "target_entity": "npc_claire",
            "evidence_beats": [1, 15, 29, 48, 55, 59, 60, 64],
            "question": "How does Claire progress from an impartial booth timekeeper in Beat 1 into St. Mark's permanent operational backbone by Beat 64?",
            "ground_truth": {
                "early_neutrality": "Called 9:16 PM time checks objectively in Beat 1 and placed neutral weekend keycard facts on the floor in Beat 15.",
                "crisis_mastery": "Sealed Julian's retired lighter (Beat 29), locked the unplugged god-mic in her flight case (Beat 48), and independently bypassed humming Dimmer Four onto silent Circuit Seven before Critics' Preview Act Two (Beat 55).",
                "permanent_status": "Signed Martha's resident Broadway PSM contract on Opening Night (Beat 59), kept the locked god-mic permanently in her booth (Beat 60), and closed Opening Week at 9:16 PM under the warm ghost light (Beat 64).",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_season_2_handoff_brief(handoff_path: Path) -> None:
    """Append Season 2 Launchpad brief summarizing Season 1's settled 5-axis ledger and 2 live Season 2 hooks."""
    extra = """
---

## 3. Season 2 Launchpad Brief (Chunk 7+: Beats 65-76)

### Season 1 Settled 5-Axis Ledger (Beats 1-64 — Closed & Irreversible)
1. **Plot & Financial Verdict:** *The Glass Porch* opened on Broadway to a landmark, nuanced front-page rave from senior critic **Robert Gallagher** (praising equal co-lead mastery, Daniel's three-count silence, and Julian's dismantled Svengali apparatus while noting austere fragility). Opening Week closed at **99.4% capacity** with advance sales past **$1.35M**. However, **Arthur Lindholm's $2.2M London West End withdrawal remained permanent**; he exited St. Mark cleanly after honoring only Paragraph 7's bound domestic floor and acquired a **20% stake in a rival West End spring transfer**. **Martha Rosen** achieved full producing independence only by slashing her own royalty in half to close a lean **$480,000 domestic arts bridge** requiring **>=92% weekly capacity through January**.
2. **Thematic Reckoning:** Julian Kaczmarek permanently graduated from Svengali compulsion and hedonic applause to quiet ensemble stewardship: his tarnished brass lighter remains permanently sealed in Actors' Equity vault **File 44-B**, his unplugged god-mic cable stayed locked in Claire's booth even after Opening Night ended, and he held his Critics' Freeze moratorium unbroken even when Simone caught a vocal rasp three minutes before Act Two.
3. **Relational Truths:** **Julian & Simone** healed Grove Street completely in unmasked adult parity, crowned on Beat 64 by Simone handing Julian her ordinary brass Grove Street spare house key; **Rafael** stands sovereign as equal Broadway co-lead anchoring St. Mark's spring floor; **Daniel** holds full playwright sovereignty and placed two fresh yellow opening pages of a new play on Row Four Seat One; **Claire** signed as resident Broadway production stage manager; **Greg Okafor** attended Opening Night off-duty with his wife Denise; **Hannah Doyle** refused cheap absolution for 2023 London while rejecting Lindholm's town car and opening a strict Royal Court door.
4. **Completed Season 1 Triggers (Cleanly Retired -> `expired`):** `trg_lighter_candor`, `trg_daniel_equity_clock`, `trg_spike_tape_mirror`, `trg_lighter_custody_wager`, `trg_martha_probation_leash`, `trg_lindholm_extension_rider`, `trg_guild_comma_firewall`, `trg_three_count_porch_silence`, `trg_ensemble_press_parity`, `trg_billing_parity_lock`, `trg_critics_freeze_silence_oath`.

### Active Season 2 Hooks & Live Triggers (Exactly 2 Active)
1. **`trg_offstage_parity_vow` (`active` — Julian & Simone):** Enduring zero-third-door adult parity now tested outside the St. Mark crisis bubble by ordinary competing careers — specifically **Simone's negotiated six-week Montreal/Berlin independent film lead starting late March** and **Julian's Royal Court London return**.
2. **`trg_london_open_door_compact` (`active` — St. Mark Company, Hannah Doyle, Arthur Lindholm):** Season 2's twin institutional crucible:
   - **Broadway Winter Floor:** Hold St. Mark **>=92% weekly capacity through January snow** without coercive cast non-competes, launching **Tuesday morning Equity standby auditions** led by Rafael and Claire to cover Simone's six-week Montreal shoot.
   - **Independent London Return:** Answer **Tessa Byrne's Royal Court London** Spring 2027 inquiry (alongside Daniel's two fresh yellow Act One pages) strictly under an **open, actor-ratified rehearsal charter witnessed by Hannah Doyle and Equity UK** — directly challenging **Arthur Lindholm's rival West End spring transfer**.
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_05_checkpoint()
    beats = build_chunk_06_beats()
    assert len(beats) == 12, f"Expected 12 beats for Chunk 6, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(f"Building Chunk 6 Season 1 Finale (Beats 53-64) for {engine.title} from checkpoint beat_count={engine.beat_count}...")
    for offset, (player_input, beat_json) in enumerate(beats, start=53):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = int(v.metrics.get("clean_words", 0))
        d_ratio = float(v.metrics.get("dialogue_ratio", 0.0))
        print(
            f"  Beat {offset:02d} [{beat_json['turn_metadata']['in_world_timestamp']}] "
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

    assert engine.beat_count == 64, f"Expected 64 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "At Tuesday's sold-out Critics' Preview, Julian holds hands-off discipline at the back rail under "
        "trg_critics_freeze_silence_oath as Arthur Lindholm tries to turn Hannah Doyle against him beside senior "
        "critic Robert Gallagher. Hannah refuses both Lindholm's smear script and cheap absolution for 2023 London. "
        "When Dimmer Four hums and Simone catches a winter rasp before Act Two, Julian refuses Martha's plea to "
        "intervene; Claire re-patches Circuit Seven independently and Simone and Rafael turn Cue Forty-Two into "
        "seven seconds of stunned silence. Gallagher publishes a landmark rave, yet Lindholm keeps $2.2M in London "
        "permanently pulled, forcing Martha to halve her royalty for a lean 92%-floor domestic bridge. After "
        "Opening Night bows retire every preview trigger, Julian and Simone heal Grove Street, block Martha's "
        "non-compete, launch Season 2's Royal Court charter (trg_london_open_door_compact), and close Opening Week "
        "at 9:15 PM with Simone placing her Grove Street spare key in Julian's empty palm."
    )
    engine.arc_summaries.append({
        "chunk_index": 6,
        "beat_range": "53-64",
        "time_span": "2026-11-17T19:52:00Z -> 2026-11-22T21:15:00Z (121h 23m across 5 strategic time-skips)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    em_dash_count = sp_text.count("—")
    assert em_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {em_dash_count} em-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_with_curated = append_curated_chunk_06_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated
    assert total_qa_with_curated >= 240, f"Expected >=240 QA items, got {total_qa_with_curated}"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=7,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_07_handoff.md",
    )
    append_season_2_handoff_brief(handoff_path)

    chunk6_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_06_beats": len(beats),
        "chunk_06_errors": total_errors,
        "chunk_06_warnings": total_warnings,
        "chunk_06_visible_words": chunk6_words,
        "chunk_06_avg_dialogue_ratio": round(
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
        "chunk_06_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 06 (SEASON 1 FINALE) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
