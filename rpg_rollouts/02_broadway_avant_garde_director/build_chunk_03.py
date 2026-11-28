#!/usr/bin/env python3
"""Build Chunk 3 (Beats 17-28) for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 2 checkpoint (beat_count == 16,
running build_chunk_02.py first if needed), validates every beat with
validate_beat() (asserting 0 errors, 0 warnings, 350-500 visible words, and
~80% dialogue discipline), folds all inline W/M/N state changes and conditional
triggers, appends a crisp ~120-word chronicle entry to engine.arc_summaries,
and exports:
  - world_state.json (28 cumulative beats)
  - beats.jsonl (28 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 28 beats)
  - benchmark_qa.jsonl
  - chunk_04_handoff.md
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
CHUNK2_SCRIPT = OUT_DIR / "build_chunk_02.py"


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


def ensure_chunk_02_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-16 Chunk 2 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 16:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 2 checkpoint (Beats 1-16) first...")
        subprocess.run([sys.executable, str(CHUNK2_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 16, f"Expected Chunk 2 checkpoint at beat_count==16, got {engine.beat_count}"
    return engine


def build_chunk_03_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 17-20: Monday meal-break Guild firewall, 9 PM pact run, Tuesday Halvorsen arrival & collision."""

    # =========================================================================
    # BEAT 17: Mon Nov 9, 2026 - 20:08:00Z (+16 minutes)
    # West 44th Street Diner booth off company property.
    # Plants NEW TRIGGER #1: trg_guild_comma_firewall.
    # =========================================================================
    p17 = (
        "Sixteen minutes into meal break, I slide into a vinyl back booth at the West 44th Street diner "
        "opposite Daniel and Rafael with three black coffees and no script pages open on the formica. "
        "Setting Daniel's Dramatists Guild membership card back beside his saucer after glancing at his "
        "open notebook, I say evenly: "
        '"Martha thinks Peter Halvorsen can step onto our porch set tomorrow at two-ten and trim pauses '
        'without touching your words, Daniel. Lock the exact count of Act Two into a signed Guild timing '
        'addendum before nine o\'clock tonight, and he cannot move a teacup without your ink. And Rafael, '
        'stop staring at your coffee like you are waiting for a pink slip; if you want that doorway at nine, '
        'tell me what two counts actually cost you on page sixty-four."'
    )
    script17 = "\n".join([
        "INT. WEST 44TH DINER - BACK BOOTH - NIGHT",
        "",
        "Rain beads the diner glass across from St. Mark's marquee. Steam rises from three heavy ceramic mugs between Julian, Daniel, and Rafael.",
        "",
        "JULIAN",
        "Martha thinks Peter Halvorsen can step onto our porch set tomorrow at two-ten and trim pauses without touching your words, Daniel. Lock the exact count of Act Two into a signed Guild timing addendum before nine o'clock tonight, and he cannot move a teacup without your ink. And Rafael, stop staring at your coffee like you are waiting for a pink slip; if you want that doorway at nine, tell me what two counts actually cost you on page sixty-four.",
        "",
        "Daniel pauses with his sugar packet pinched between two fingers, staring at Julian over the rim of his glasses.",
        "",
        "DANIEL",
        "Wait. You actually read Standard Production Contract Article Eight, Julian? Most directors think Dramatists Guild copyright stops at the quotation marks.",
        f'If I register the exact pause beats and stage directions on pages sixty-four and sixty-five with Guild counsel by nine tomorrow morning, Martha cannot let Halvorsen adjust a single silence without my counter-signature. {sc("M", "person_or_agent", "npc_daniel", 50, {"cognitive_beliefs": "Realized Dramatists Guild approval protects registered stage pauses and timing beats, not merely spoken lines", "emotional": "alarmed_protective_frustration -> sharp_strategic_resolve"}, "Julian pointed out that locked stage-direction timing falls under Dramatists Guild approval")}',
        f"""Fine. Consider the firewall armed. One note from Halvorsen that trims my porch silence without my signature, and I invoke a formal Guild freeze right across Martha's tech table. {sc("N", "rule_or_effect", "trg_guild_comma_firewall", 75, {"name": "The Dramatists Guild Comma Firewall", "activation_status": "active", "condition": "Whenever Peter Halvorsen proposes or imposes any blocking, pause, or timing change that alters Daniel's registered Act Two beats without Daniel's written counter-signature, Daniel invokes formal Dramatists Guild approval rights on the record, freezing tech until Martha withdraws the note.", "exceptions": ["Pure electrical, rigging, or physical safety stops called by stage manager Claire"], "hard_invariants": ["Daniel enforces this strictly to protect the authored play, never to shelter Julian; if Julian'smuggles an unapproved textual cut or offstage compulsion game, Daniel drops the shield immediately"], "intensity_driver": "Sharpens directly against Halvorsen's commercial pacing notes and collides with Martha's probation leverage", "cooldown_or_timer_hours": 48.0, "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"]}, "Daniel committed to filing a formal Dramatists Guild timing rider before Halvorsen arrives Tuesday", trigger_id="trg_guild_comma_firewall", targets=["npc_daniel", "npc_halvorsen", "npc_martha"])}""",
        "Just do not confuse an anti-Halvorsen treaty with absolution, Julian. You pull one sneaky cut or parlor trick yourself, and I fold that rider back into my briefcase.",
        "",
        "Rafael finally lifts his eyes from the chipped porcelain mug, knuckles resting flat against the table edge.",
        "",
        "RAFAEL",
        "You want the honest answer on page sixty-four, Julian? Those two missing counts did not ruin my breath.",
        f'What rattled me was walking down the stairs at nine this morning and seeing Simone laugh at something you said before Claire even called work-lights. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "raw_stripped_honesty -> grounded_self_possessed_hunger", "social_relational": "dropped_defensive_jealousy_to_reclaim_craft_partnership"}, "Rafael gave Julian the unvarnished reason behind his Cue Forty-Two stumble")}',
        "I know how a Broadway room works when the director and the lead start speaking in shorthand. The second guy in the doorway turns into furniture.",
        "If I cross that sill at nine o'clock tonight, I do not want mercy and I do not want your old whisper debt back. Give me an honest rule everybody in the house can see, and watch me hold center beside her.",
        "",
        "Daniel clicks his red pen once and slides a clean diner napkin under his wrist to draft the Guild clause.",
        "",
        "DANIEL",
        "Good. Because Simone just texted me from the green room that Martha already ordered coffee service for two chairs behind Claire's desk tomorrow afternoon.",
        "Halvorsen is not flying in to watch transitions from the balcony, Julian. He is planning to sit on your shoulder.",
    ])

    beat17 = {
        "turn_metadata": {
            "beat_id": 17,
            "scene_title": "The Comma Firewall",
            "location_id": "west_44th_diner",
            "in_world_timestamp": "2026-11-09T20:08:00Z",
            "in_world_day_label": "Monday, Nov 09, 2026 | 8:08 PM",
        },
        "author_simulation": {
            "time_step_duration": "16 minutes",
            "calendar_check": "Advances monotonically +16m from 2026-11-09T19:52:00Z to 20:08:00Z during the 68-minute Monday tech meal break, strictly off St. Mark property.",
            "why_cut_here": "Pays off Daniel's fury and Rafael's honesty in one taut diner booth, plants the Dramatists Guild Comma Firewall, and cuts right on Simone's text warning that Martha already reserved a second chair beside Claire's tech desk for Halvorsen.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants Daniel's legal copyright shield and Rafael's unforced commitment; Daniel wants ironclad protection for his text; Rafael wants honest stage parity instead of charity.",
                    "what_if_they_fail": "Halvorsen lands Tuesday at 2:10 PM with unchecked producer backing to rewrite Act Two transitions and sideline Rafael.",
                    "why_now": "Fifty-two minutes remain before the 9:00 PM clean run, and Daniel must file the Guild addendum before Halvorsen's flight lands Tuesday.",
                },
                "value_charge_flip": "company_coalition: splintered -> conditional_armed_truce",
                "active_opposition_and_clock": "52 minutes until the 9:00 PM run under Martha's gaze; Halvorsen landing Tuesday 2:10 PM with a chair already reserved beside Claire.",
                "someone_behaves_badly": "Daniel bluntly warns Julian that a joint defense against Halvorsen is not moral absolution, refusing sentimental bonding.",
            },
            "core_problem": "IS: Martha has already arranged a chair for Halvorsen directly at Julian's tech desk. SHOULD: Daniel and Rafael demand transparent craft rules that protect the play without letting Julian'slip back into private manipulation.",
            "pressure_and_dilemma": "Julian cannot use offstage psychological games to rally Rafael or Daniel—doing so violates Martha's leash and causes Daniel to drop the Guild firewall instantly. He must lead through visible structural fairness.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "active_latent",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Simone is absent in the St. Mark green room; lighter remains untouched in Julian's coat.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Meal break off company property with zero rehearsal compulsion falls cleanly inside the legal scope exception.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone is not present; Julian's restraint here avoids feeding offstage rumor.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Newly planted institutional counter-rule colliding directly with Martha's unilateral replacement leverage.",
                },
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": [
                        "Standard Production Contract approval protects registered timing beats and stage directions as well as dialogue",
                        "Martha already requested coffee service for two chairs behind Claire's tech desk Tuesday afternoon",
                        "Rafael stumbled over noticing Julian and Simone's morning shorthand, not over the two cut counts",
                    ],
                    "falsely_believes": [
                        "Martha has not yet forwarded the yellow cut pages to Peter Halvorsen in Chicago",
                    ],
                    "hides": [
                        "Grudging admiration for Julian refusing to humiliate Rafael at the diner table",
                    ],
                    "must_not_know": [
                        "What happened inside Julian's Hell's Kitchen loft Friday night beyond surface rumor",
                    ],
                    "nested_tom": [
                        "Daniel believes Martha assumes playwrights only police spoken words and never lock down silent counts in writing",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Julian did not freeze him out after his mainstage outburst",
                        "Daniel is locking Act Two's timing under a Dramatists Guild rider tomorrow morning",
                        "Halvorsen is getting a physical chair right behind Claire's desk Tuesday",
                    ],
                    "falsely_believes": [
                        "Simone is still angry enough at him to ice him out during the 9:00 PM run",
                    ],
                    "hides": [
                        "Sharp hunger to prove on the floor at 9:00 PM that his work stands beside Simone's without crutches",
                    ],
                    "must_not_know": [
                        "The exact terms of the Offstage Parity Rule between Julian and Simone",
                    ],
                    "nested_tom": [
                        "Rafael believes Julian wants an open onstage craft pact that Martha and Equity cannot touch",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Martha ordered two coffee setups behind Claire's tech table for Tuesday afternoon",
                        "Julian took Daniel and Rafael across the street for meal break",
                    ],
                    "falsely_believes": [
                        "Julian and Daniel are probably arguing over page sixty-five right now",
                    ],
                    "hides": [
                        "She quietly steamed Rafael's wool porch coat beside her own dress in the wardrobe room before call",
                    ],
                    "must_not_know": [
                        "That Daniel is drafting a Dramatists Guild timing firewall in the diner booth",
                    ],
                    "nested_tom": [
                        "Simone believes Rafael expects her to stay cold onstage at nine unless she meets him cleanly on the mark",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Halvorsen's car service picks him up at LaGuardia at 2:10 PM Tuesday",
                        "She emailed Halvorsen a watermarked PDF of the yellow cut pages ten minutes ago",
                    ],
                    "falsely_believes": [
                        "Daniel will stay quiet during tech transitions as long as nobody alters his spoken lines",
                    ],
                    "hides": [
                        "She also booked a late-night table at Sardi's Tuesday with outside entertainment counsel to check Julian's termination buyout clause",
                    ],
                    "must_not_know": [
                        "Daniel's plan to register the Act Two silent counts with Dramatists Guild counsel Tuesday morning",
                    ],
                    "nested_tom": [
                        "Martha believes Julian is spending meal break begging Daniel for support",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Lighting finished resetting Amber Nine for the 9:00 PM clean Act Two run",
                        "Martha requested a second chair behind the tech desk for Tuesday afternoon",
                    ],
                    "falsely_believes": [
                        "Halvorsen will politely observe from row ten without touching the calling desk",
                    ],
                    "hides": [
                        "Irritation at Martha ordering extra furniture in her sightline without asking stage management",
                    ],
                    "must_not_know": [
                        "Daniel's Guild timing rider until he logs it Tuesday",
                    ],
                    "nested_tom": [
                        "Claire believes Simone will arrive at 8:50 PM sharp ready to burn through Act Two",
                    ],
                },
                "npc_greg": {
                    "knows": [
                        "Wednesday 6:00 PM readiness inspection notice was delivered to Claire and Martha",
                    ],
                    "falsely_believes": [
                        "Tech week at St. Mark is running under a single director",
                    ],
                    "hides": [
                        "Intent to verify cast agency directly rather than relying on producer emails",
                    ],
                    "must_not_know": [
                        "Martha's decision to fly Peter Halvorsen in Tuesday afternoon",
                    ],
                    "nested_tom": [
                        "Greg believes Martha will keep union protocol immaculate ahead of Wednesday evening",
                    ],
                },
            },
            "cause_and_effect": "Martha announced Halvorsen's Tuesday arrival in Beat 16 -> Because of that, Julian meets Daniel and Rafael off company property to forge a legal Dramatists Guild timing firewall and clear the air with Rafael -> Irreversible consequence: Daniel commits to filing a binding Guild rider Tuesday morning while Simone warns that Halvorsen already has a chair ordered right behind the tech desk.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Enthusiastically shakes hands with Julian as newfound best friends.",
                    "original_chosen_reaction": "Seizes the Article Eight Guild weapon immediately while drawing a sharp moral boundary warning Julian he will drop the shield if Julian pulls a single trick.",
                    "new_light_reframe": "Turns their truce into an adult institutional pact with teeth on both sides.",
                    "voice_fingerprint_check": "Contractual playwright precision ('Standard Production Contract Article Eight', 'fold that rider back into my briefcase').",
                },
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Apologizes profusely and promises to obey Julian.",
                    "original_chosen_reaction": "Names the exact social trigger that rattled him without self-pity, rejects both charity and old whisper-debt games, and demands a transparent stage rule.",
                    "new_light_reframe": "Elevates Rafael from jealous rival to fierce, self-respecting co-lead.",
                    "voice_fingerprint_check": "Direct actor cadence ('turns into furniture', 'watch me hold center beside her').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Operating on clean strategic clarity without touching the brass lighter feels sharper and less feverish than his old backstage chess.",
                    "whole_life_pressure": "Three missed calls from his theatrical agent sit unread in his coat pocket.",
                    "sensory_perceptions": {
                        "sight": "Red pen moving briskly across a paper diner napkin; rain streaking neon onto wet asphalt outside.",
                        "hearing": "Espresso steamer hissing behind the counter; clink of ceramic mugs.",
                        "touch_and_kinesthetics": "Warmth of the black coffee mug against his palms; vinyl booth cold at his back.",
                        "smell": "Burnt diner coffee, toasted rye bread, wet wool coats.",
                        "taste": "Bitter dark roast.",
                    },
                    "triggered_memories": ["His old mentor telling him in London that producers fear contracts more than temper tantrums."],
                    "emotions": {
                        "surface_emotion": "measured_tactical_calm",
                        "hidden_underlying_emotion": "quiet_resolve_to_win_without_tricks",
                    },
                    "needs": ["Forge a visible onstage discipline for 9:00 PM that honors Rafael's demand and survives Equity scrutiny"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Protective territorial instinct over his play aligning cleanly with legal precision.",
                    "whole_life_pressure": "His sister texted twice asking whether she can invite two neighbors to Thursday's first preview.",
                    "sensory_perceptions": {
                        "sight": "Rafael's steady gaze across the table; Simone's message glowing on his phone beside the sugar bowl.",
                        "hearing": "Julian laying out Article Eight without a shred of self-pity.",
                        "touch_and_kinesthetics": "Plastic barrel of his red pen cool between thumb and forefinger.",
                        "smell": "Diner grease and strong coffee.",
                        "taste": "Dry tap water.",
                    },
                    "triggered_memories": ["Calling Dramatists Guild business affairs in 2021 when a regional theater tried to cut his second-act blackout."],
                    "emotions": {
                        "surface_emotion": "crisp_unsentimental_focus",
                        "hidden_underlying_emotion": "cold_relish_at_blindsiding_martha_and_halvorsen_legally",
                    },
                    "needs": ["Draft the timing rider tonight and email Guild counsel before 9:00 AM Tuesday"],
                    "intentions": "Lock the exact beats on pages 64-65 and verify whether Julian keeps his hands clean at the 9:00 PM run.",
                    "internal_monologue": "Two chairs behind Claire's desk. Martha actually thinks I am going to sit in row seven like an ornament while Halvorsen polishes my silence down to Broadway wallpaper. I will have Guild counsel stamp those pause counts before Peter clears Queens.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Shame from his Cue Forty-Two outburst transmuting into disciplined competitive hunger.",
                    "whole_life_pressure": "His cousin is driving in from Newark Thursday night expecting to see him hold his own opposite a Broadway lead.",
                    "sensory_perceptions": {
                        "sight": "Daniel scribbling legal clauses on a napkin; Julian listening without smirk or condescension.",
                        "hearing": "Rain drumming steady against the diner awning.",
                        "touch_and_kinesthetics": "Warm ceramic handle under his fingertips; shoulders finally unclenched.",
                        "smell": "Black coffee and grilled onions.",
                        "taste": "Plain coffee, no sugar.",
                    },
                    "triggered_memories": ["Watching an older actor get iced out of a rehearsal room in 2023 after losing his temper once."],
                    "emotions": {
                        "surface_emotion": "blunt_grounded_resolve",
                        "hidden_underlying_emotion": "relief_that_julian_met_him_like_an_equal",
                    },
                    "needs": ["Walk onto the mainstage at 9:00 PM with a clean, public, actor-owned standard that puts him on level ground with Simone"],
                    "intentions": "Eat fast, get back to St. Mark by 8:45 PM, and hold Cue Forty-Two without blinking.",
                    "internal_monologue": "Julian did not rub my nose in it and did not try to play therapist. Fine. Give me one clean rule on that porch sill at nine o'clock, and nobody in row six or Chicago is turning me into furniture.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Protective focus on the work mixed with quiet irritation at Martha's power play.",
                    "whole_life_pressure": "Needs to pick up dry cleaning before her West Village shop closes tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Two matching coffee carafes listed on Claire's Tuesday prep sheet.",
                        "hearing": "Steam iron hissing softly in the wardrobe alcove.",
                        "touch_and_kinesthetics": "Warm wool cuff of Rafael's stage coat.",
                        "smell": "Clean steam and laundry starch.",
                        "taste": "Herbal tea.",
                    },
                    "triggered_memories": ["Watching a producer try to spook her first off-Broadway director on tech day two."],
                    "emotions": {
                        "surface_emotion": "cool_readiness",
                        "hidden_underlying_emotion": "fierce_determination_to_make_nine_oclock_untouchable",
                    },
                    "needs": ["Keep her focus razor-clear for the 9:00 PM Act Two run"],
                    "intentions": "Warn Daniel about the second chair behind Claire's desk and stretch onstage at 8:50 PM.",
                    "internal_monologue": "Two chairs behind Claire's desk. Let Martha bring three directors if she wants. Nobody else knows how to breathe inside those four words.",
                    "offscreen_activity": "Steams both her dress and Rafael's porch coat in wardrobe, spots Martha's Tuesday tech-table catering order on the callboard, and texts Daniel immediately.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce asset protection over a $9.4 million Broadway capitalization.",
                    "whole_life_pressure": "Lead investor dinner tomorrow evening requires a solid ticket-readiness report.",
                    "sensory_perceptions": {
                        "sight": "Sent-mail confirmation showing Peter Halvorsen's watermarked yellow pages.",
                        "hearing": "Quiet clink of wine glasses in a 46th Street steakhouse.",
                        "touch_and_kinesthetics": "Phone warming against her palm.",
                        "smell": "Seared steak and lemon.",
                        "taste": "Dry white burgundy.",
                    },
                    "triggered_memories": ["Saving a faltering 2018 drama by bringing in a cool veteran director forty-eight hours before previews."],
                    "emotions": {
                        "surface_emotion": "composed_calculation",
                        "hidden_underlying_emotion": "impatience_for_nine_oclock",
                    },
                    "needs": ["Ensure Halvorsen lands prepared and hold maximum leverage over Julian"],
                    "intentions": "Return to row six by 8:55 PM sharp and judge Cue Forty-Two without sentiment.",
                    "internal_monologue": "Peter has the yellow pages on his tablet already. If Julian'stumbles at nine, tomorrow afternoon is a transition, not a consultation.",
                    "offscreen_activity": "Emails Peter Halvorsen a watermarked PDF of the yellow cut pages from dinner and confirms a Tuesday late-night table with entertainment counsel at Sardi's.",
                },
            ],
        },
        "screenplay_beat": {"script": script17},
        "player_handoff": {
            "active_dilemma": "Daniel has committed to filing the Dramatists Guild Comma Firewall by Tuesday morning, Rafael has asked for one visible, honest stage rule instead of old whisper games, and Simone just warned that Martha already reserved a chair for Halvorsen right behind Claire's desk.",
            "prompt": "How do you frame the 9:00 PM Act Two run in front of Martha and Claire?",
        },
    }

    # =========================================================================
    # BEAT 18: Mon Nov 9, 2026 - 21:14:00Z (+1 hour 6 minutes)
    # 9:00 PM clean Act Two run. Plants NEW TRIGGER #2: trg_three_count_porch_silence.
    # =========================================================================
    p18 = (
        "At 9:00 PM back on the St. Mark mainstage with Martha'seated in row six and Claire's logbook open "
        "beside me, I speak straight into the tech-table god-mic so every word hits the house clearly: "
        '"Log this openly, Claire. One transparent craft pact for Cue Forty-Two, strictly voluntary and onstage: '
        'after Rafael hits the porch-light line, neither actor glances at the booth or crosses the wooden sill '
        'for three full silent counts measured only by shared breath. Whoever breaks early hands tempo control '
        'of the final four words to the other. Simone, Rafael, if you both want that standard on the record, '
        'take your marks; if not, throw it out right now and play it straight."'
    )
    script18 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - NIGHT",
        "",
        "Amber Nine carves sharp shadows across the painted clapboard porch. At row ten, Julian'speaks cleanly into the tech-table god-mic with both hands visible beside Claire's headset.",
        "",
        "JULIAN (OVER MIC)",
        f"""Log this openly, Claire. One transparent craft pact for Cue Forty-Two, strictly voluntary and onstage: after Rafael hits the porch-light line, neither actor glances at the booth or crosses the wooden sill for three full silent counts measured only by shared breath. Whoever breaks early hands tempo control of the final four words to the other. Simone, Rafael, if you both want that standard on the record, take your marks; if not, throw it out right now and play it straight. {sc("N", "rule_or_effect", "trg_three_count_porch_silence", 75, {"name": "The Three-Count Porch Threshold Pact", "activation_status": "active", "condition": "On Cue Forty-Two, once Rafael delivers the porch-light line, neither actor may look toward the tech table, cross the wooden porch sill, or speak for three full silent counts measured purely by shared breath; whoever breaks early surrenders tempo control of Daniel's final four words ('You knew I would') to the other actor onstage.", "exceptions": ["Voided immediately if Claire calls a technical or safety hold, an Equity deputy interrupts, or an outsider disrupts the house mid-count"], "hard_invariants": ["Logged openly in Claire's stage-management book with explicit actor consent, ensuring zero coercion under Martha's probation leash while transferring live rhythmic authorship from Julian to the actors"], "intensity_driver": "Turns live stage terror and Halvorsen's looming presence into unforced collaborative flow", "cooldown_or_timer_hours": 12.0, "targets": ["npc_simone", "npc_rafael", "pc_julian"]}, "Julian proposed an open, logged, voluntary onstage rhythmic pact on Cue Forty-Two", trigger_id="trg_three_count_porch_silence", targets=["npc_simone", "npc_rafael", "pc_julian"])}""",
        "",
        "On the apron, Rafael glances across at Simone. Simone gives one crisp nod toward Claire's console.",
        "",
        "SIMONE",
        "Put my name next to it, Claire. Three silent counts, no glancing at row ten, no mercy for rushing. And Rafael, thanks for not hiding in the wings.",
        "",
        "RAFAEL",
        "Signed and witnessed, Claire. Roll Amber Nine. Let us see who blinks first on that porch.",
        "",
        "Claire jots both names into her laminated binder and keys the lighting board.",
        "",
        "CLAIRE (OVER HEADSET)",
        "Logged as consensual blocking discipline, nine-oh-two PM. Lights Forty-Two, go. Quiet in the house.",
        "",
        "Twelve minutes later, Act Two reaches the doorway. Rafael stops cleanly at the wooden sill, rain track humming low over the speakers.",
        "",
        "RAFAEL",
        f'You left the porch light off on purpose. You wanted me to miss the step before you had to say goodbye. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "grounded_self_possessed_hunger -> incandescent_steady_command", "social_relational": "matched_simone_on_equal_breath_without_flinching"}, "Rafael held his ground cleanly on Cue Forty-Two under the logged Three-Count Pact")}',
        "",
        "One. Two. Three. Dead stillness blankets five hundred empty velvet seats. Neither actor twitches toward the sill. Simone's voice cuts the dark dry and low.",
        "",
        "SIMONE",
        f'No. I turned the switch off because I could not stand watching you look back at the house like you were waiting to be forgiven. Stay out of the hallway. You knew I would. {sc("M", "person_or_agent", "npc_simone", 25, {"artistic_flow": "peak_unassisted_command -> shared_ensemble_stillness"}, "Simone and Rafael hit seamless unforced flow inside the three-count silence")}',
        "",
        "Claire waits four full seconds before bringing house work-lights up to fifty percent. In row seven, Daniel exhales quietly, red pen still. In row six, Martha Rosen rises slowly, buttoning her dark wool jacket.",
        "",
        "MARTHA",
        "Better. Actually electric, Julian. For ten minutes nobody in this house remembered to check their watch.",
        f"""And notice how cleanly you kept Claire writing every word down for Equity. Clever boy. {sc("M", "person_or_agent", "npc_martha", 25, {"emotional": "ruthless_contingency_command -> impressed_yet_unyielding_vigilance"}, "Martha acknowledged the run's live power while keeping Halvorsen on schedule")}""",
        "Do not celebrate yet. One clean Monday night does not insure a nine-million-dollar advance. Peter Halvorsen'still lands at two-ten tomorrow afternoon, and I expect a second chair set neatly beside Claire's desk by three.",
    ])

    beat18 = {
        "turn_metadata": {
            "beat_id": 18,
            "scene_title": "Three Counts on the Porch Sill",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-09T21:14:00Z",
            "in_world_day_label": "Monday, Nov 09, 2026 | 9:14 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 6 minutes",
            "calendar_check": "Advances monotonically +66m from 20:08:00Z through the 9:00 PM call and clean twelve-minute Act Two sequence to 21:14:00Z.",
            "why_cut_here": "Plants Julian's transparent onstage pact cleanly inside Martha's probation rules, delivers Rafael and Simone's electric unforced flow, and cuts on Martha refusing to cancel Halvorsen's Tuesday arrival.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants Martha to see the play needs no commercial rescue; Martha wants proof that brilliance survives outside pressure; Rafael wants to hold the porch mark as Simone's equal.",
                    "what_if_they_fail": "If Cue Forty-Two collapses again, Martha replaces Julian before Halvorsen even leaves O'Hare.",
                    "why_now": "Martha'set 9:00 PM as her live test of whether Monday tech survives.",
                },
                "value_charge_flip": "onstage_mastery: contested -> undeniable_yet_insufficient_to_cancel_halvorsen",
                "active_opposition_and_clock": "Martha refuses to wave off Halvorsen's 2:10 PM Tuesday flight despite an electric run; 18 hours until Halvorsen sits at the tech desk.",
                "someone_behaves_badly": "Martha patronizes Julian as 'Clever boy' immediately after admitting the scene made her forget her watch, refusing to concede a single inch of control.",
            },
            "core_problem": "IS: Pure transparent craft just made Act Two blaze without a single manipulative cue, yet commercial fear still puts Halvorsen on a plane tomorrow. SHOULD: Excellence ought to earn autonomy, not a second director breathing over Julian's desk.",
            "pressure_and_dilemma": "Julian'succeeded by letting go of hidden strings and giving Simone and Rafael live ownership of the three counts—yet tomorrow Halvorsen will try to pull Julian right back into an ego fight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "active_latent",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Untouched; Simone reached peak stillness without any conditioned prop cue.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Honored to the letter—Julian logged the pact aloud through Claire with zero coercion, leaving Martha zero procedural pretext tonight.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "On theater property; Julian maintained spotless onstage parity without private shorthand.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Armed for Daniel's Tuesday morning Guild filing, now explicitly anchored to the three-count silence just proven onstage.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "firing",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Planted and tested live on Cue Forty-Two; both actors held all three counts cleanly in unforced ensemble flow.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Rafael matched her breath on Cue Forty-Two without flinching or forcing",
                        "Martha'still insists Peter Halvorsen takes a chair beside Claire tomorrow at three",
                    ],
                    "falsely_believes": [
                        "Julian has no legal counter-move ready for Halvorsen yet beyond out-directing him",
                    ],
                    "hides": [
                        "Deep quiet joy at how clean the stage felt when nobody in the room was playing a hidden game",
                    ],
                    "must_not_know": [
                        "Daniel's exact Dramatists Guild timing rider being filed Tuesday morning",
                    ],
                    "nested_tom": [
                        "Simone believes Martha noticed the scene worked better than she expected and is bringing Halvorsen partly to keep Julian humbled",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "He held all three silent counts opposite Simone and heard Martha call it electric",
                        "Halvorsen is still arriving tomorrow afternoon",
                    ],
                    "falsely_believes": [
                        "Martha might actually pull Halvorsen back if Tuesday afternoon runs equally clean",
                    ],
                    "hides": [
                        "Fierce pride in earning Simone's nod without begging for forgiveness",
                    ],
                    "must_not_know": [
                        "That Martha already emailed Halvorsen the watermarked yellow pages at dinner",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone finally trusts him to share the porch sill under pressure",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "The three-count silence made his four restored words hit like a hammer",
                        "Martha'still refuses to cancel Halvorsen's flight",
                    ],
                    "falsely_believes": [
                        "Halvorsen will arrive cold Tuesday without having read the yellow cut pages beforehand",
                    ],
                    "hides": [
                        "Genuine awe at how cleanly Julian'stepped back and let the actors own the silence",
                    ],
                    "must_not_know": [
                        "Martha's planned Tuesday night Sardi's dinner with entertainment counsel",
                    ],
                    "nested_tom": [
                        "Daniel believes Martha thinks he has no legal say over stage pauses",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Act Two genuinely gripped the room without a single Equity violation",
                        "Julian logged the three-count pact openly to stay bulletproof under her probation",
                    ],
                    "falsely_believes": [
                        "Keeping Halvorsen physically at the tech desk Tuesday will squeeze even sharper discipline out of Julian without costing her Daniel's cooperation",
                    ],
                    "hides": [
                        "Respect for the sheer theatrical nerve of that three-second silence",
                    ],
                    "must_not_know": [
                        "Daniel is filing a formal Dramatists Guild timing addendum at 9:00 AM Tuesday",
                    ],
                    "nested_tom": [
                        "Martha believes Julian will eventually crack and pull an unlogged cue if Halvorsen crowds his elbow",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "The Three-Count Porch Threshold Pact is logged cleanly with both actors' verbal consent at 9:02 PM",
                        "She must set a second chair behind the tech desk by 3:00 PM Tuesday",
                    ],
                    "falsely_believes": [
                        "Monday night's clean run will keep Tuesday civil",
                    ],
                    "hides": [
                        "Quiet pleasure at logging an airtight, unassailable rehearsal entry for Greg Okafor's inspection",
                    ],
                    "must_not_know": [
                        "Daniel's Guild rider filing tomorrow morning",
                    ],
                    "nested_tom": [
                        "Claire believes Martha is testing Julian's temper more than his staging",
                    ],
                },
            },
            "cause_and_effect": "Rafael asked for an honest visible stage rule in Beat 17 -> Because of that, Julian logs the voluntary Three-Count Porch Threshold Pact aloud before Cue Forty-Two, unlocking electric ensemble flow -> Irreversible consequence: Martha acknowledges the fire yet still refuses to cancel Peter Halvorsen's Tuesday arrival at the tech desk.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Applauds warmly and cancels Halvorsen's flight on the spot.",
                    "original_chosen_reaction": "Admits the scene was genuinely electric, mocks Julian's legal precision as 'Clever boy', and doubles down on putting Halvorsen's chair beside Claire tomorrow.",
                    "new_light_reframe": "Proves institutional power never surrenders leverage after one good night.",
                    "voice_fingerprint_check": "Unsentimental producer calculus ('insure a nine-million-dollar advance', 'second chair set neatly').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Runs over to hug Rafael emotionally.",
                    "original_chosen_reaction": "Thanks Rafael dryly for not hiding in the wings and meets him with crisp artistic intensity on the mark.",
                    "new_light_reframe": "Keeps their bond forged in craft rather than cheap sentiment.",
                    "voice_fingerprint_check": "Dry, exacting actor shorthand ('no mercy for rushing', 'Put my name next to it').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Simone and Rafael ignite without his hands on a dimmer or lighter stirred an unfamiliar, clean artistic satisfaction.",
                    "whole_life_pressure": "Has slept less than nine hours since Friday night.",
                    "sensory_perceptions": {
                        "sight": "Three full counts of unblinking stillness under Amber Nine; Martha's tailored coat disappearing up the aisle.",
                        "hearing": "The low rain track humming behind Simone's last four words.",
                        "touch_and_kinesthetics": "Cool aluminum rim of the tech-table console beneath his wrists.",
                        "smell": "Warm tungsten dust and stale theater velvet.",
                        "taste": "Lingering diner coffee.",
                    },
                    "triggered_memories": ["The single rehearsal in Edinburgh eight years ago where he stopped talking and the play suddenly walked on its own."],
                    "emotions": {
                        "surface_emotion": "composed_focused_stillness",
                        "hidden_underlying_emotion": "fierce_clarity_bracing_for_halvorsen",
                    },
                    "needs": ["Prepare for Halvorsen's Tuesday afternoon arrival without taking ego bait"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep creative flow unburdened by defensive vigilance; noticing how effortlessly Julian relinquished unilateral control tonight.",
                    "whole_life_pressure": "Her mother left a ninety-second voicemail asking when Thursday's preview tickets arrive at the box office.",
                    "sensory_perceptions": {
                        "sight": "Rafael holding steady at the wooden doorframe; Martha's crisp posture in row six.",
                        "hearing": "Four unbroken seconds of complete room silence after her final word.",
                        "touch_and_kinesthetics": "Woodgrain cool through her thin-soled rehearsal boots.",
                        "smell": "Stage paint and warm dust.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on an empty stage at Juilliard when a scene finally stopped sounding memorized."],
                    "emotions": {
                        "surface_emotion": "cool_incandescent_poise",
                        "hidden_underlying_emotion": "fierce_protective_pride_in_the_company",
                    },
                    "needs": ["Hold this exact stillness when Halvorsen tries to meddle tomorrow afternoon"],
                    "intentions": "Collect her coat, thank Rafael cleanly at the stage door, and save her energy for Tuesday.",
                    "internal_monologue": "That was real. No dimmers, no brass lighter, no secret whispers, and Martha forgot to breathe in row six. Bring Peter Halvorsen in tomorrow; he is walking into a locked room.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated release of weeks of status anxiety replaced by earned craft authority.",
                    "whole_life_pressure": "Subway local train back to Washington Heights runs every twenty minutes after nine.",
                    "sensory_perceptions": {
                        "sight": "Simone's unwavering eyes across the wooden sill; Daniel sitting motionless in row seven.",
                        "hearing": "The quiet click of Claire's stopwatch stopping four seconds late.",
                        "touch_and_kinesthetics": "Steamed wool coat resting easy across his shoulders.",
                        "smell": "Clean steam starch and sawdust.",
                        "taste": "Crisp theater air.",
                    },
                    "triggered_memories": ["Landing his first Off-Broadway callback when he stopped trying to impress the table."],
                    "emotions": {
                        "surface_emotion": "steady_confident_edge",
                        "hidden_underlying_emotion": "deep_unforced_exhilaration",
                    },
                    "needs": ["Lock tonight's breath rhythm into muscle memory before Halvorsen shows up"],
                    "intentions": "Step off the apron, nod once to Daniel and Julian, and head home early to sleep.",
                    "internal_monologue": "Three full counts and neither of us flinched. Even Martha heard it. Tomorrow Halvorsen can sit wherever he wants; that porch sill is mine.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Creative vindication reinforcing his determination to protect every silent count legally.",
                    "whole_life_pressure": "Needs to email Guild business affairs tonight'so the stamped rider clears by 9:15 AM.",
                    "sensory_perceptions": {
                        "sight": "Martha's straight back marching toward the lobby doors.",
                        "hearing": "His own four restored words landing like granite after the silence.",
                        "touch_and_kinesthetics": "Diner napkin folded crisp inside his jacket pocket.",
                        "smell": "Old carpet and coffee.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["First night he wrote the Act Two draft alone in a Brooklyn studio wondering if any actors could survive the silence."],
                    "emotions": {
                        "surface_emotion": "guarded_satisfaction",
                        "hidden_underlying_emotion": "fierce_artistic_gratitude_and_legal_combat_readiness",
                    },
                    "needs": ["Get the Dramatists Guild rider stamped before 2:10 PM tomorrow"],
                    "intentions": "Go straight home, type the formal timing addendum, and walk into St. Mark armed tomorrow afternoon.",
                    "internal_monologue": "Those three counts just turned my four words into the spine of the play. Martha wants Halvorsen at the desk by three? Fine. Wait until she reads Article Eight stamped by Guild counsel.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Commercial discipline refusing to relax its grip even when moved aesthetically.",
                    "whole_life_pressure": "Two co-producers expect a midnight email confirming Halvorsen's arrival.",
                    "sensory_perceptions": {
                        "sight": "Julian keeping both hands cleanly visible beside Claire's desk.",
                        "hearing": "The dead quiet across five hundred seats during those three counts.",
                        "touch_and_kinesthetics": "Heavy brass lobby push-bar cold under her glove.",
                        "smell": "Perfume and rain outside the glass.",
                        "taste": "Dry burgundy.",
                    },
                    "triggered_memories": ["Every gifted director who delivered brilliance on Monday and imploded on Thursday preview."],
                    "emotions": {
                        "surface_emotion": "cool_executive_detachment",
                        "hidden_underlying_emotion": "sharp_curiosity_about_whether_julian_breaks_under_halvorsen",
                    },
                    "needs": ["Keep Halvorsen in the building through Wednesday's inspection as both insurance and stress test"],
                    "intentions": "Text Halvorsen's car service and sleep six hours before Tuesday tech.",
                    "internal_monologue": "Goddamn it, that silence actually worked. Still, one bright Monday does not pay back nine million dollars. Let Peter sit beside him tomorrow and see if Julian keeps his poise when another Tony nominee critiques his rhythm.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Stage-management satisfaction at witnessing genuine theatrical craft inside immaculate paperwork.",
                    "whole_life_pressure": "Needs to call her roommate before ten about the radiator leak.",
                    "sensory_perceptions": {
                        "sight": "Clean ink entry in her laminated Equity binder.",
                        "hearing": "Crew murmuring quiet approval over the intercom.",
                        "touch_and_kinesthetics": "Headset wire resting light on her collarbone.",
                        "smell": "Warm electronics.",
                        "taste": "Mint tea.",
                    },
                    "triggered_memories": ["The final tech dress of her favorite 2021 play when even the sound board op stopped breathing."],
                    "emotions": {
                        "surface_emotion": "crisp_professional_poise",
                        "hidden_underlying_emotion": "quiet_pride_in_the_room",
                    },
                    "needs": ["Wrap Monday tech cleanly before crew overtime hits at 9:30 PM"],
                    "intentions": "Call company dismissal cleanly and prep Tuesday's tech table.",
                    "internal_monologue": "Logged at nine-oh-two, both actors signed on the record, zero boundary noise, and even the follow-spot op forgot to cough. Good luck poking holes in that binder tomorrow, Peter.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script18},
        "player_handoff": {
            "active_dilemma": "Act Two landed with undeniable live force under your transparent Three-Count Pact, yet Martha'still refuses to cancel Peter Halvorsen's 2:10 PM flight and ordered a chair set right beside Claire's desk for Tuesday afternoon.",
            "prompt": "Fast-forward to Tuesday afternoon when Peter Halvorsen walks down the St. Mark center aisle, or make a prep move before he arrives?",
        },
    }

    # =========================================================================
    # BEAT 19: [TIME-SKIP #1: +18h 21m] Tue Nov 10, 2026 - 15:35:00Z
    # Peter Halvorsen arrives from Chicago with Martha & already holds yellow pages!
    # =========================================================================
    p19 = (
        "I fast-forward eighteen hours and twenty-one minutes to Tuesday afternoon at 3:35 PM during mainstage "
        "lighting transitions, letting Peter Halvorsen arrive off his LaGuardia cab without showing a flicker of "
        "territorial panic. When Martha escorts him down the center aisle toward the extra chair beside Claire's "
        "tech desk carrying a blue binder, I rise cleanly, offer one crisp handshake over the console, and say: "
        '"Welcome back from Chicago, Peter. Claire has the cue sheets synced on monitor two, and we are about '
        'to run the Act Two doorway transition under Amber Nine. Take the chair and tell me plainly what your '
        'eyes catch from row ten."'
    )
    script19 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - AFTERNOON",
        "",
        "Afternoon tech hums under half-work-lights. Martha Rosen walks briskly down the center aisle beside PETER HALVORSEN (49, tailored camel overcoat, rimless spectacles, slim cobalt binder tucked neatly under one arm). Julian rises smoothly behind the tech console, extending a steady hand.",
        "",
        "JULIAN",
        "Welcome back from Chicago, Peter. Claire has the cue sheets synced on monitor two, and we are about to run the Act Two doorway transition under Amber Nine. Take the chair and tell me plainly what your eyes catch from row ten.",
        "",
        "Halvorsen shakes Julian's hand with dry, unhurried warmth, setting his cobalt binder open beside Claire's stopwatch. Bright yellow script pages peek clearly from its rings.",
        "",
        "HALVORSEN",
        f"""Julian. Always a pleasure watching a room with real pulse. Thank you for the chair, Claire, and apologies for crowding your sightline. {sc("W", "person_or_agent", "npc_halvorsen", 50, {"location": "rehearsal_stage", "age": 49, "role": "visiting_director_consultant", "emotional": "velvet_tactical_composure"}, "Peter Halvorsen arrived from Chicago and took the second chair behind Claire's tech desk")}""",
        "Martha was kind enough to send the yellow revision pages over last night so I would not slow your crew down asking stale questions.",
        "",
        "Three rows ahead in row seven, Daniel turns slowly over his shoulder, eyes locking straight onto the bright yellow stack inside Halvorsen's cobalt binder.",
        "",
        "DANIEL",
        f"""Interesting. Nobody mentioned my revised Act Two pages were boarding flights out of O'Hare last night, Martha. {sc("M", "person_or_agent", "npc_daniel", 50, {"knowledge_gained": "Discovered Martha'sent his watermarked yellow cut pages to Halvorsen Monday night without telling him", "emotional": "guarded_satisfaction -> icy_prepared_fury"}, "Daniel spotted his yellow cut pages open inside Halvorsen's binder")}""",
        "",
        "MARTHA",
        "Standard producer distribution to a paid production consultant, Daniel. Let us not waste twenty-two union crew salaries debating email attachments. Run Cue Forty-Two, Claire.",
        "",
        "Halvorsen lifts one manicured hand lightly, smiling toward Simone and Rafael onstage with smooth, fatherly polish.",
        "",
        "HALVORSEN",
        "Before we roll, just one tiny observation from the pages and the transition I watched from the lobby doors. Simone, your stillness on the porch has gorgeous, almost fragile vulnerability.",
        f"""Where I worry for Row M balcony acoustics is that full three-second dead stop after the porch-light line. If we warm Amber Nine by fifteen percent on count two and trim two beats off the silence, Rafael becomes the real rhythmic engine carrying her cleanly across the threshold. {sc("M", "person_or_agent", "npc_halvorsen", 25, {"social_relational": "attempted_velvet_divide_and_conquer_between_simone_and_rafael"}, "Halvorsen praised Simone's fragility while flattering Rafael to split the cast and undercut the Three-Count Pact")}""",
        "Just a gentle subscriber adjustment, Julian. Nobody wants eight hundred paying patrons thinking an actor dropped a line on Thursday night.",
        "",
        "On the wooden porch sill, Simone does not raise her voice a decibel. She tilts her head once toward row ten.",
        "",
        "SIMONE",
        "Fragile vulnerability? You really have not changed your favorite adjective since that Lincoln Center audition, Peter.",
        "And I did not drop a line. I am holding three counts because the silence is the whole wound.",
        "",
        "MARTHA",
        "He is not asking you to rush, Simone. He is asking whether Broadway balcony seats can read a three-second vacuum. Julian, tell Claire whether we try Peter's two-beat trim right now.",
    ])

    beat19 = {
        "turn_metadata": {
            "beat_id": 19,
            "scene_title": "The Velvet Consultant",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-10T15:35:00Z",
            "in_world_day_label": "Tuesday, Nov 10, 2026 | 3:35 PM",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 21 minutes",
            "calendar_check": "Strategic Time-Skip #1: advances monotonically +18h 21m from Monday 2026-11-09T21:14:00Z to Tuesday 2026-11-10T15:35:00Z (after Peter Halvorsen's 2:10 PM flight from Chicago reaches 44th Street).",
            "why_cut_here": "Introduces Peter Halvorsen as a suave, genuinely dangerous institutional tactician, blows open the Fog-of-War reveal that Martha already sent him the yellow pages, and cuts right when Martha pressures Julian on the floor to accept Halvorsen's two-beat trim.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Halvorsen wants to seize rhythmic authorship softly and split Rafael from Simone; Martha wants Julian to bend or lose his temper; Julian wants Halvorsen's note on the formal record before springing the Guild trap.",
                    "what_if_they_fail": "If Julian yields two beats, Halvorsen owns Act Two's tempo; if Julian'snaps angrily, Martha triggers probation.",
                    "why_now": "Twenty-two union crew members are standing by on Cue Forty-Two as Martha demands an immediate answer.",
                },
                "value_charge_flip": "room_authority: julian_stable -> directly_challenged_by_halvorsen",
                "active_opposition_and_clock": "Halvorsen physically seated beside Claire's console with Martha's backing; Greg Okafor's inspection is 26 hours away.",
                "someone_behaves_badly": "Halvorsen patronizes Simone as 'almost fragile' while buttering up Rafael as the 'rhythmic engine' to split the cast in open rehearsal.",
            },
            "core_problem": "IS: Halvorsen attacks the exact Three-Count Porch Silence using polite commercial acoustics as a scalpel. SHOULD: Julian cannot fight him with anger without tripping Martha's probation leash.",
            "pressure_and_dilemma": "Accept the trim and watch his play turned into glossy Broadway wallpaper, OR refuse angrily and give Martha the temper-tantrum excuse she wants—unless Julian'springs Daniel's armed Dramatists Guild firewall cleanly.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "active_latent",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Untouched in Julian's coat; Simone pushed back against Halvorsen cleanly on her own pride.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Martha watches Julian closely for any emotional flare-up or unlogged resistance.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "On theater property during union tech; strictly professional distance maintained.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Daniel has his stamped 9:15 AM Dramatists Guild rider in his briefcase and is one question away from firing it directly into Halvorsen's two-beat cut.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Halvorsen's proposed two-beat cut directly targets and attempts to dismantle the logged Three-Count Pact.",
                },
            ],
            "who_knows_what": {
                "npc_halvorsen": {
                    "knows": [
                        "Martha'sent him the watermarked yellow pages Monday night and wants the show bulletproof for Thursday",
                        "Simone and Rafael have a three-second silence written into Cue Forty-Two",
                    ],
                    "falsely_believes": [
                        "Daniel has no legal instrument stopping a producer-approved consultant from tightening a stage pause, and Rafael is hungry enough to bite at flattery",
                    ],
                    "hides": [
                        "He already looked up two actors from Julian's 2022 London fringe production and knows about Julian's brass-lighter conditioning reputation",
                    ],
                    "must_not_know": [
                        "Daniel's stamped 9:15 AM Dramatists Guild timing rider sitting in row seven",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Julian thinks he is a crude commercial hack and will overreact emotionally to soft-spoken precision",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Martha leaked his yellow cut pages to Halvorsen without notifying him",
                        "His formal Dramatists Guild timing rider was counter-stamped by Guild business affairs at 9:15 AM today",
                    ],
                    "falsely_believes": [
                        "Martha probably only invited Halvorsen for lighting transitions until seeing the yellow pages in his binder",
                    ],
                    "hides": [
                        "The crisp folded Guild stamp sitting inside his jacket breast pocket, waiting for Julian to ask the exact procedural question",
                    ],
                    "must_not_know": [
                        "Martha's Sardi's dinner tonight with outside termination counsel",
                    ],
                    "nested_tom": [
                        "Daniel believes Halvorsen has zero clue that the three-count silence is now legally copyrighted text",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Halvorsen just tried to patronize her as fragile and flatter Rafael into cutting her silence",
                        "Martha already gave Halvorsen the yellow pages",
                    ],
                    "falsely_believes": [
                        "Rafael might hesitate for half a second under Halvorsen's Broadway-director praise",
                    ],
                    "hides": [
                        "Sharp anger at Halvorsen's condescension, held ice-cold so she does not feed Martha drama",
                    ],
                    "must_not_know": [
                        "That Halvorsen researched Julian's London brass-lighter history",
                    ],
                    "nested_tom": [
                        "Simone believes Julian is about to trap Halvorsen politely rather than argue aesthetics",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Halvorsen just dangled top-dog billing flattery right in front of him",
                        "Daniel already filed the Guild timing rider this morning",
                    ],
                    "falsely_believes": [
                        "Halvorsen actually respects his craft slightly more than Julian predicted",
                    ],
                    "hides": [
                        "Amused clarity recognizing Halvorsen's textbook divide-and-conquer play instantly",
                    ],
                    "must_not_know": [
                        "Martha's late-night Sardi's meeting with counsel tonight",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone is waiting to see whether he takes Halvorsen's shiny bait",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Halvorsen just framed the two-beat trim in polite commercial language Julian cannot easily attack as Philistine",
                    ],
                    "falsely_believes": [
                        "Julian has only two choices: accept Halvorsen's note or look petty in front of the crew",
                    ],
                    "hides": [
                        "She scheduled outside entertainment counsel for 9:30 PM at Sardi's to price Julian's severance buyout",
                    ],
                    "must_not_know": [
                        "Daniel registered the three-count pause with the Dramatists Guild six hours ago",
                    ],
                    "nested_tom": [
                        "Martha believes Daniel will stay quiet because Halvorsen praised the scene's acoustics rather than attacking the dialogue",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Daniel handed her a sealed copy of a Dramatists Guild timing addendum at 1:00 PM call and asked her to keep it logged in her master book",
                    ],
                    "falsely_believes": [
                        "Halvorsen will back off smoothly once he hears the Guild rider exists",
                    ],
                    "hides": [
                        "Quiet professional glee at watching two titans walk straight toward an airtight paper wall",
                    ],
                    "must_not_know": [
                        "Martha's buyout lawyer appointment tonight",
                    ],
                    "nested_tom": [
                        "Claire believes Julian already knows the rider is sitting under her left palm",
                    ],
                },
            },
            "cause_and_effect": "Martha kept Halvorsen on the 2:10 PM flight and emailed him the yellow pages Monday night -> Because of that, Halvorsen enters tech armed with velvet acoustics language and immediately targets the Three-Count Silence while flattering Rafael -> Irreversible consequence: Martha puts Julian on the spot in front of twenty-two crew members to accept or reject Halvorsen's two-beat trim.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Barks arrogant commands and insults Julian's directing loudly.",
                    "original_chosen_reaction": "Apologizes graciously for crowding Claire, praises Julian's pulse, and slides a lethal velvet knife under the Three-Count Pact dressed as concern for balcony patrons.",
                    "new_light_reframe": "Makes Halvorsen a genuinely formidable, cultured rival whose weapon is polite commercial reasonableness.",
                    "voice_fingerprint_check": "Velvet Broadway-institutional register ('Row M balcony acoustics', 'gentle subscriber adjustment').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Storms offstage refusing to work with Halvorsen.",
                    "original_chosen_reaction": "Stays planted on her mark and skewers his patronizing 'fragile' compliment in two dry, ice-clear sentences.",
                    "new_light_reframe": "Shows her unshakeable command over her own space.",
                    "voice_fingerprint_check": "Cutting, specific memory recall ('Lincoln Center audition', 'the silence is the whole wound').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Recognizing Halvorsen's silky divide-and-conquer rhythm triggers Julian's cool analytical chess mind without rattling his pulse.",
                    "whole_life_pressure": "Cold rain dampened his wool coat on the walk over from Hell's Kitchen.",
                    "sensory_perceptions": {
                        "sight": "Bright yellow revision pages inside Halvorsen's cobalt binder; Claire's left hand resting lightly on the edge of her master book.",
                        "hearing": "Halvorsen's smooth baritone flattering Rafael across the footlights.",
                        "touch_and_kinesthetics": "Dry grip of Halvorsen's handshake fading from his palm.",
                        "smell": "Expensive vetiver cologne and stage dust.",
                        "taste": "Plain black tea.",
                    },
                    "triggered_memories": ["Watching a smooth West End producer dismantle a playwright's ending with three 'gentle' acoustics notes."],
                    "emotions": {
                        "surface_emotion": "unruffled_courteous_attention",
                        "hidden_underlying_emotion": "cool_readiness_to_spring_the_guild_trap",
                    },
                    "needs": ["Trigger Daniel's Guild firewall cleanly on the record without raising his voice"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned institutional confidence honed over four Tony nominations; genuinely believes his adjustments save shows from self-indulgent directors.",
                    "whole_life_pressure": "His Chicago theater board expects a budget email before 6:00 PM Central.",
                    "sensory_perceptions": {
                        "sight": "Julian's steady, unblinking posture; Simone's steel glare on the porch.",
                        "hearing": "Quiet murmur of lighting crew waiting on the console.",
                        "touch_and_kinesthetics": "Heavy cashmere collar warm against his neck; smooth brass rings of his binder.",
                        "smell": "Fresh coffee service and old velvet seats.",
                        "taste": "Sparkling water from the town car.",
                    },
                    "triggered_memories": ["Rescuing a stalled Broadway play in 2021 by cutting ninety seconds of self-important silence before previews."],
                    "emotions": {
                        "surface_emotion": "gracious_collegial_authority",
                        "hidden_underlying_emotion": "clinical_assessment_of_julian_and_his_cast",
                    },
                    "needs": ["Secure one small visible concession on Cue Forty-Two to shift room gravity toward his chair"],
                    "intentions": "Watch whether Julian folds gracefully or loses poise under Martha's direct prompt.",
                    "internal_monologue": "Julian held his temper at the handshake. Good, this will be civilized. Simone still bristles at the word fragile, which tells me exactly where the heat sits. Now let us see if Julian yields two tiny seconds or picks a fight in front of Martha.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce playwright pride armed with ironclad legal paperwork.",
                    "whole_life_pressure": "Paid forty dollars in rush courier fees to get his Guild stamp by nine-fifteen.",
                    "sensory_perceptions": {
                        "sight": "His own yellow pages glinting inside Halvorsen's binder.",
                        "hearing": "Halvorsen smoothly proposing a two-beat cut to his porch silence.",
                        "touch_and_kinesthetics": "Crisp Guild envelope sitting squarely inside his jacket pocket.",
                        "smell": "Vetiver drifting forward from row ten.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Halvorsen's red marker slashing his third act at Playwrights Horizons five years ago."],
                    "emotions": {
                        "surface_emotion": "icy_still_restraint",
                        "hidden_underlying_emotion": "sharp_triumph_waiting_for_the_exact_cue",
                    },
                    "needs": ["Put his stamped Guild timing addendum squarely onto Claire's open record the moment Julian asks"],
                    "intentions": "Keep his seat until Halvorsen commits to altering the beat on the record.",
                    "internal_monologue": "Look at those yellow pages sitting in his blue binder. Martha really sent them last night. Go ahead, Peter. Ask for your two-second trim one more time on the open log.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Instant immune response against condescending praise from veteran male directors.",
                    "whole_life_pressure": "Wardrobe fitting for Act One boots runs ten minutes after tech wraps.",
                    "sensory_perceptions": {
                        "sight": "Halvorsen's neat spectacles catching monitor glow; Rafael motionless two feet to her right.",
                        "hearing": "Martha pushing Julian to run Peter's trim right now.",
                        "touch_and_kinesthetics": "Cool painted doorframe under her right shoulder blade.",
                        "smell": "Sawdust and warm stage gel.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Walking out of Halvorsen's 2023 callback knowing she would rather wait tables than cry symmetrically on cue."],
                    "emotions": {
                        "surface_emotion": "razor_dry_composure",
                        "hidden_underlying_emotion": "fierce_curiosity_about_rafael_and_julian",
                    },
                    "needs": ["Protect the three-count stillness and see Rafael reject Halvorsen's flattery cleanly"],
                    "intentions": "Hold her exact mark onstage and refuse to surrender a syllable of stillness.",
                    "internal_monologue": "Fragile vulnerability. He actually used the same pitch from three years ago. Keep still, Simone. Watch Rafael's eyes and wait for Julian to turn the board.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed recognition of flattery as a leash, sharpened by last night's honest breakthrough.",
                    "whole_life_pressure": "Left knee stiff from kneeling on concrete during Act One blocking earlier.",
                    "sensory_perceptions": {
                        "sight": "Halvorsen smiling warmly from row ten; Simone refusing to budge.",
                        "hearing": "The phrase 'real rhythmic engine' ringing hollow across the footlights.",
                        "touch_and_kinesthetics": "Weight planted squarely on both heels.",
                        "smell": "Stage paint and warm dust.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Last night's three silent counts when he felt ten feet tall without begging anyone for credit."],
                    "emotions": {
                        "surface_emotion": "watchful_unimpressed_calm",
                        "hidden_underlying_emotion": "dry_amusement_at_how_transparent_halvorsen_is",
                    },
                    "needs": ["Back Simone and Daniel cleanly so nobody mistakes him for Halvorsen's pet"],
                    "intentions": "Speak up the second Julian puts Halvorsen's note on the record.",
                    "internal_monologue": "Rhythmic engine. Nice try, Peter. Twenty-four hours ago I might have swallowed that whole. Tonight I know what three counts of real quiet feels like.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Confidence that Halvorsen's polished bedside manner gives her unstoppable institutional momentum.",
                    "whole_life_pressure": "Needs to confirm her 9:30 PM Sardi's table with outside counsel during dinner break.",
                    "sensory_perceptions": {
                        "sight": "Julian'standing calmly beside Claire; Halvorsen looking entirely at home behind the console.",
                        "hearing": "Simone pushing back with ice in her voice.",
                        "touch_and_kinesthetics": "Leather folio resting across her forearm.",
                        "smell": "Vetiver and fresh coffee.",
                        "taste": "Espresso.",
                    },
                    "triggered_memories": ["Every successful director swap she executed without ever raising her voice above conversational volume."],
                    "emotions": {
                        "surface_emotion": "brisk_commanding_patience",
                        "hidden_underlying_emotion": "keen_satisfaction_tightening_the_vice",
                    },
                    "needs": ["Force Julian to either run Halvorsen's trim or refuse unreasonably in front of the house"],
                    "intentions": "Press Julian for an immediate yes or no on Cue Forty-Two.",
                    "internal_monologue": "Peter took thirty seconds to find the exact nerve. Either Julian obeys his rival in front of his cast, or he refuses a harmless two-second test and looks paranoid. Your turn, Julian.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Impartial procedural calm backed by Daniel's timestamped Guild envelope sitting right under her left wrist.",
                    "whole_life_pressure": "Headset battery indicator blinking amber; needs a fresh AA pack at break.",
                    "sensory_perceptions": {
                        "sight": "Daniel's sealed Guild rider tucked beneath her Cue Forty-Two tab.",
                        "hearing": "Martha pressing Julian for an immediate go.",
                        "touch_and_kinesthetics": "Cool laminated tab under her fingers.",
                        "smell": "Coffee and warm electronics.",
                        "taste": "Nothing notable.",
                    },
                    "triggered_memories": ["The 2020 Dramatists Guild stop-work letter that froze a famous Broadway revival for forty-eight hours."],
                    "emotions": {
                        "surface_emotion": "imperturbable_neutrality",
                        "hidden_underlying_emotion": "quiet_anticipation_for_julian_to_ask_for_the_log",
                    },
                    "needs": ["Read whatever formal document is called onto the record cleanly without taking sides"],
                    "intentions": "Keep her hand off the go-button until Julian and Daniel speak.",
                    "internal_monologue": "Waiting on you, Julian. The stamped Guild envelope has been sitting under my tab since one o'clock.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script19},
        "player_handoff": {
            "active_dilemma": "Halvorsen has politely targeted your Three-Count Silence with a two-beat commercial trim while flattering Rafael, and Martha just demanded you tell Claire whether to run Peter's adjustment right now in front of twenty-two crew members.",
            "prompt": "How do you answer Martha and spring Daniel's Dramatists Guild firewall without tripping your probation leash?",
        },
    }

    # =========================================================================
    # BEAT 20: Tue Nov 10, 2026 - 15:44:00Z (+9 minutes)
    # RULE COLLISION: trg_guild_comma_firewall fires directly against Martha & Halvorsen!
    # =========================================================================
    p20 = (
        "I do not raise my voice or argue balcony acoustics with Peter. Keeping my tone completely collegial, "
        "I glance once at Claire's master book and say into the open room: "
        '"I would love to test any legal adjustment, Martha. Before we touch Cue Forty-Two, Claire, please read '
        'the stamped Dramatists Guild timing rider Daniel logged at one o\'clock onto the open record, and Peter, '
        'tell us cleanly whether trimming two beats alters the authored three-count silence on page sixty-four."'
    )
    script20 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - AFTERNOON",
        "",
        "Julian rests both palms easily on the console rim, voice calm and entirely collegial across the quiet house.",
        "",
        "JULIAN",
        "I would love to test any legal adjustment, Martha. Before we touch Cue Forty-Two, Claire, please read the stamped Dramatists Guild timing rider Daniel logged at one o'clock onto the open record, and Peter, tell us cleanly whether trimming two beats alters the authored three-count silence on page sixty-four.",
        "",
        "Dead quiet settles over row ten. Claire flips her laminated tab cleanly and lifts a crisp white sheet bearing a blue Dramatists Guild business-affairs stamp.",
        "",
        "CLAIRE",
        "Logged at thirteen-hundred hours per playwright submission. Standard Production Contract Article Eight addendum, stamped nine-fifteen AM today: the three-count unbroken silence on page sixty-four following the porch-light line is designated authored dramatic text. Zero reduction or alteration without written playwright counter-signature.",
        "",
        "In row seven, Daniel stands slowly, tucking one hand into his corduroy pocket as he meets Martha's gaze without blinking.",
        "",
        "DANIEL",
        f"""You wanted my yellow pages flown in from Chicago without telling me, Martha. Fine, consider that our mutual surprise. {sc("N", "rule_or_effect", "trg_guild_comma_firewall", 75, {"activation_status": "active -> firing", "intensity_level": "formal_guild_freeze_invoked_against_halvorsen"}, "Daniel invoked the stamped Dramatists Guild Comma Firewall on the open tech record to block Halvorsen's two-beat cut", trigger_id="trg_guild_comma_firewall", targets=["npc_daniel", "npc_halvorsen", "npc_martha"])}""",
        "Touch one beat of that porch silence without my pen on the sheet, Peter, and I file a formal Guild stop-work order before five o'clock. Lighting safety holds stay Claire's; the rhythm stays Julian's and mine.",
        "",
        "Onstage, Rafael steps half a pace closer to Simone's porch rail, hands loose at his sides, looking straight down at Halvorsen.",
        "",
        "RAFAEL",
        f"""Keep your backlight bump and your engine speech, Peter. I did not survive Monday night to get patted on the head into cutting my best scene. {sc("M", "person_or_agent", "npc_rafael", 50, {"social_relational": "publicly_rejected_halvorsen_flattery_and_stood_solid_with_ensemble", "emotional": "watchful_unimpressed_calm -> fierce_unshakeable_solidarity"}, "Rafael publicly rejected Halvorsen's divide-and-conquer bait on the mainstage")}""",
        "",
        "Halvorsen blinks once behind his rimless glasses, then lets out a soft, genuinely appreciative laugh as he neatly caps his silver pen.",
        "",
        "HALVORSEN",
        f'Article Eight timing stamp by nine-fifteen in the morning. Well played, Daniel. And remarkably disciplined, Julian. {sc("M", "person_or_agent", "npc_halvorsen", 50, {"cognitive_beliefs": "Realized Julian and Daniel built an airtight legal wall protecting Act Two pauses", "emotional": "velvet_tactical_composure -> sharpened_respectful_predator"}, "Halvorsen absorbed the Guild firewall ambush with icy composure")}',
        "Naturally I will not lay a finger on copyrighted silence, Martha. I am happy to limit my notes strictly to fly-rail cues and lobby sightlines.",
        "",
        "Martha Rosen stares down at Claire's stamped page for three motionless seconds. Her color does not rise; her voice drops half an octave into pure chilled glass.",
        "",
        "MARTHA",
        f'Very clever, boys. You bought yourselves twenty-four hours of untouched poetry. {sc("M", "person_or_agent", "npc_martha", 50, {"cognitive_beliefs": "False belief shattered: Daniel legally locked stage silence under Guild copyright", "emotional": "impressed_yet_unyielding_vigilance -> cold_recalculating_steel"}, "Martha pivoted instantly after the Guild rider blocked Halvorsen from altering Act Two")}',
        "Since Peter cannot touch your rhythm, he will spend his paid hours auditing rehearsal-room governance right beside Greg Okafor at six o'clock tomorrow evening. Reset Cue Forty-Two, Claire, and pray nobody slips off script between now and Wednesday night.",
    ])

    beat20 = {
        "turn_metadata": {
            "beat_id": 20,
            "scene_title": "Rule Collision in Row Seven",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-10T15:44:00Z",
            "in_world_day_label": "Tuesday, Nov 10, 2026 | 3:44 PM",
        },
        "author_simulation": {
            "time_step_duration": "9 minutes",
            "calendar_check": "Advances monotonically +9m from 15:35:00Z to 15:44:00Z on the St. Mark mainstage.",
            "why_cut_here": "Executes the multi-rule collision cleanly (`trg_guild_comma_firewall` slamming directly into Halvorsen's commercial cut and Martha's probation leverage), pays off Rafael's spine, and cuts on Martha's lethal counter-pivot: stationing Halvorsen directly beside Greg Okafor at Wednesday's 6:00 PM Equity inspection.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Daniel want Halvorsen legally locked out of Act Two's tempo; Martha wants a new leverage angle the instant her first blade breaks.",
                    "what_if_they_fail": "If Halvorsen gets a single cut onto the board, the ensemble fractures.",
                    "why_now": "Martha demanded an immediate yes-or-no call on Cue Forty-Two.",
                },
                "value_charge_flip": "tactical_leverage: halvorsen_ascending -> legally_blocked_then_retargeted_at_equity",
                "active_opposition_and_clock": "Martha pivots Halvorsen from artistic consultant to 'governance auditor' sitting directly beside Equity deputy Greg Okafor tomorrow at 6:00 PM.",
                "someone_behaves_badly": "Martha weaponizes 'rehearsal-room governance' immediately out of pure vindictive pragmatism the second she loses the artistic argument.",
            },
            "core_problem": "IS: The Guild firewall just protected the art completely, so Martha'shifts the battlefield from artistic craft to institutional governance right ahead of Equity. SHOULD: Julian thought winning the craft and legal walls would send Halvorsen packing.",
            "pressure_and_dilemma": "Yes, Julian won the room—but at the steep cost of turning a subtle commercial rival into an active governance hound with twenty-six hours to hunt for any crack in Julian's armor.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "active_latent",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Untouched; zero psychological props used.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Collided cleanly with trg_guild_comma_firewall: Martha could not punish Julian for politely invoking Claire's open log, so she tightened the probation lens onto Wednesday's Equity inspection.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Inactive on company property; Simone watched Julian fight cleanly without a single secret nudge.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "firing",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Fired decisively on the open record, blocking Halvorsen's two-beat trim under Article Eight copyright.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Protected legally by the Guild rider and defended publicly by Rafael onstage.",
                },
            ],
            "who_knows_what": {
                "npc_halvorsen": {
                    "knows": [
                        "Daniel holds a stamped 9:15 AM Dramatists Guild timing rider locking the three-count silence",
                        "Rafael refused his flattery publicly and the cast is unified right now",
                        "Martha just reassigned him to sit beside Greg Okafor at Wednesday's 6:00 PM governance inspection",
                    ],
                    "falsely_believes": [
                        "Julian is still secretly running conditioned psychological triggers on Simone underneath his clean Guild paperwork",
                    ],
                    "hides": [
                        "His plan to test Julian privately in the wings at dinner break using what he heard from Julian's old London actors",
                    ],
                    "must_not_know": [
                        "That Simone and Julian already dropped unilateral cues under the Offstage Parity Rule",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Julian thinks he won cleanly and will drop his guard once tech breaks at five",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Article Eight legally blocks Halvorsen from touching the Act Two pauses",
                        "Rafael and Simone stood shoulder to shoulder behind Julian",
                    ],
                    "falsely_believes": [
                        "If Halvorsen flags the Three-Count Pact as a disguised psychological game during Greg's inspection, Equity will revoke Julian's clearance",
                    ],
                    "hides": [
                        "Tonight's 9:30 PM Sardi's dinner with outside buyout counsel",
                    ],
                    "must_not_know": [
                        "That Rafael and Simone will both testify voluntarily on the record that they co-authored the pact",
                    ],
                    "nested_tom": [
                        "Martha believes Julian will panic over Halvorsen talking to Greg Okafor tomorrow",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "His Guild firewall worked cleanly and Halvorsen backed off without a scene",
                        "Martha just put Halvorsen onto Wednesday's Equity governance audit",
                    ],
                    "falsely_believes": [
                        "Martha is bluffing about governance because Claire's binder is spotless",
                    ],
                    "hides": [
                        "Deep exhilaration at finally winning a round against Peter Halvorsen",
                    ],
                    "must_not_know": [
                        "Halvorsen's knowledge of Julian's London brass-lighter past",
                    ],
                    "nested_tom": [
                        "Daniel believes Martha underestimated how tightly the cast is bonded around the work",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Julian and Daniel outmaneuvered Halvorsen cleanly on the record",
                        "Rafael openly threw Halvorsen's flattery back in his lap",
                    ],
                    "falsely_believes": [
                        "Halvorsen will mostly sulk quietly until Wednesday evening",
                    ],
                    "hides": [
                        "Warm fierce pride in Rafael and a quiet decision to invite Julian to her West Village apartment tonight after tech",
                    ],
                    "must_not_know": [
                        "That Halvorsen knows about the brass lighter from London",
                    ],
                    "nested_tom": [
                        "Simone believes Julian is carrying massive unseen tension under his calm posture",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "He stood completely clean onstage and watched Halvorsen fold his pen",
                    ],
                    "falsely_believes": [
                        "Halvorsen is effectively neutralized now that the Guild rider is logged",
                    ],
                    "hides": [
                        "Genuine thrill at standing on equal ground with Simone and Daniel",
                    ],
                    "must_not_know": [
                        "Martha's Sardi's meeting tonight",
                    ],
                    "nested_tom": [
                        "Rafael believes Martha is angrier at Daniel right now than at him",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Every word of the Guild rider and Martha's governance pivot is now in her log",
                    ],
                    "falsely_believes": [
                        "Halvorsen will keep his distance from the backstage wings during break",
                    ],
                    "hides": [
                        "Sharp watchfulness over Martha's sudden shift toward Equity governance",
                    ],
                    "must_not_know": [
                        "Halvorsen's London intel on Julian",
                    ],
                    "nested_tom": [
                        "Claire believes Greg Okafor will hate seeing a producer plant a visiting director inside an Equity audit",
                    ],
                },
            },
            "cause_and_effect": "Martha pressed Julian to run Halvorsen's two-beat trim in Beat 19 -> Because of that, Julian politely triggers Claire's log of Daniel's stamped Dramatists Guild rider while Rafael publicly rejects Halvorsen's bait -> Irreversible consequence: Halvorsen is legally locked out of Act Two's rhythm, prompting Martha to redeploy him directly onto Wednesday's Equity governance inspection.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Snaps angrily and storms up the aisle in humiliation.",
                    "original_chosen_reaction": "Laughs softly with genuine professional respect, caps his silver pen, and pivots seamlessly to fly-rail cues while filing away Julian's discipline for a sharper ambush later.",
                    "new_light_reframe": "Makes him far scarier—a rival who smiles when you block his first thrust.",
                    "voice_fingerprint_check": "Civilized, razor-dry poise ('Well played, Daniel', 'fly-rail cues and lobby sightlines').",
                },
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Stays silent onstage letting Daniel and Julian fight.",
                    "original_chosen_reaction": "Steps straight to the porch rail and rejects Halvorsen's 'engine speech' aloud so nobody in the house doubts his loyalty to the scene.",
                    "new_light_reframe": "Completes Rafael's pivot from insecure rival to proud ensemble pillar.",
                    "voice_fingerprint_check": "Blunt, athletic street-honesty ('patted on the head into cutting my best scene').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clean triumph tempered instantly by Halvorsen's unruffled laugh—a rival who smiles after losing a round always has a second blade.",
                    "whole_life_pressure": "Stomach empty since a half bagel at 8:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Silver pen clicking smoothly shut in Halvorsen's hand; Daniel standing solid in row seven.",
                        "hearing": "Martha's chilled tone pivoting straight to Wednesday at six.",
                        "touch_and_kinesthetics": "Wood-grain edge of Claire's console cool under his palms.",
                        "smell": "Coffee, vetiver, and dust.",
                        "taste": "Dry mouth from talking across the house.",
                    },
                    "triggered_memories": ["A chess opponent in grad school who complimented his fork three moves before trapping his queen."],
                    "emotions": {
                        "surface_emotion": "cool_courteous_steadiness",
                        "hidden_underlying_emotion": "wary_alertness_toward_halvorsen_next_move",
                    },
                    "needs": ["Keep afternoon tech spotless and watch where Halvorsen probes next"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Competitive delight mixed with keen clinical curiosity about what actually makes Julian tick.",
                    "whole_life_pressure": "Flight back to Chicago isn't booked until Thursday afternoon unless Martha cuts him loose early.",
                    "sensory_perceptions": {
                        "sight": "Claire's blue-stamped Guild page; Simone's quiet glance across the apron toward Julian.",
                        "hearing": "Rafael bluntly rejecting his compliment from twenty feet away.",
                        "touch_and_kinesthetics": "Cool silver barrel of his Montblanc pen slipping back into his breast pocket.",
                        "smell": "Stage paint and warm tungsten lamps.",
                        "taste": "Nothing notable.",
                    },
                    "triggered_memories": ["Listening to a London actress over gin last spring describe Julian Kaczmarek's brass lighter."],
                    "emotions": {
                        "surface_emotion": "admiring_urbane_grace",
                        "hidden_underlying_emotion": "sharp_hunting_focus_for_break_time",
                    },
                    "needs": ["Catch Julian alone for ninety seconds at five o'clock break to test whether the old control artist still lives under the choirboy paperwork"],
                    "intentions": "Sit quietly through the rest of afternoon tech, take harmless lighting notes, and wait for 5:10 PM.",
                    "internal_monologue": "Article Eight stamped before ten in the morning. I underestimated him. Fine—if his paperwork is airtight on the floor, let us see what happens when I mention London and brass lighters in the stage-left wings at five o'clock.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Deep vindication reinforced by Rafael's unexpected public solidarity.",
                    "whole_life_pressure": "Needs to pick up printer toner on 42nd Street before dinner.",
                    "sensory_perceptions": {
                        "sight": "Martha's brief stillness over Claire's sheet; Halvorsen capping his pen.",
                        "hearing": "Rafael telling Halvorsen to keep his backlight bump.",
                        "touch_and_kinesthetics": "Warmth returning to his fingertips as he drops back into his velvet seat.",
                        "smell": "Old plush and coffee.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Five years ago wishing he had known Article Eight cold before Playwrights Horizons."],
                    "emotions": {
                        "surface_emotion": "dry_formidable_calm",
                        "hidden_underlying_emotion": "fierce_satisfaction_paired_with_vigilance",
                    },
                    "needs": ["Stay in the house through 5:15 PM so Martha cannot manufacture a governance excuse"],
                    "intentions": "Keep his eyes on both Martha and Halvorsen until Claire calls break.",
                    "internal_monologue": "That landed right where it belonged. Look at Martha pivoting straight to Equity governance. Keep your nose spotless tonight, Julian; I did my part.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Steely refusal to show embarrassment in front of twenty-two crew members.",
                    "whole_life_pressure": "Outside entertainment counsel bills $1,100 an hour starting at 9:30 PM tonight.",
                    "sensory_perceptions": {
                        "sight": "Claire's neat blue stamp; Julian refusing to gloat.",
                        "hearing": "The slight, amused hush rippling through the lighting crew.",
                        "touch_and_kinesthetics": "Folio leather cool against her hip.",
                        "smell": "Dry coffee and velvet dust.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Losing a union arbitration once in 2016 because she let temper speak faster than strategy."],
                    "emotions": {
                        "surface_emotion": "chilled_command",
                        "hidden_underlying_emotion": "grudging_respect_mixed_with_cold_determination",
                    },
                    "needs": ["Audit Julian's governance thoroughly with Halvorsen before Greg arrives tomorrow"],
                    "intentions": "Let afternoon tech finish, then debrief Halvorsen privately and meet her lawyer at Sardi's.",
                    "internal_monologue": "Daniel actually stamped the silence. Impressive. Still, nobody beats the checkbook on a technicality forever. Let Peter inspect every corner of Claire's governance protocol before Greg Okafor walks in at six tomorrow.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Electric pride in Rafael and quiet, fierce longing to see Julian off 44th Street tonight where nobody is watching.",
                    "whole_life_pressure": "Needs to pick up groceries on Hudson Street after tech.",
                    "sensory_perceptions": {
                        "sight": "Rafael standing square beside her; Julian'steady behind the console.",
                        "hearing": "Halvorsen's too-smooth laugh from row ten.",
                        "touch_and_kinesthetics": "Cool wood of the porch rail under her palm.",
                        "smell": "Warm stage lamps.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Julian'sitting silently by her radiator in Hell's Kitchen without trying to win the room once."],
                    "emotions": {
                        "surface_emotion": "cool_commanding_poise",
                        "hidden_underlying_emotion": "warm_fierce_pull_toward_julian_off_the_clock",
                    },
                    "needs": ["Finish afternoon tech cleanly and pull Julian out of 44th Street warfare tonight"],
                    "intentions": "Nail the transition run and catch Julian near the stage door at 5:15 PM.",
                    "internal_monologue": "Well done, Rafael. And well done, Julian, not one raised syllable. Still, look at Halvorsen's smile—he is not finished. Tonight Julian is coming up my stairs with zero script pages in his coat.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline of standing up cleanly to a Tony-nominated powerhouse without losing his cool.",
                    "whole_life_pressure": "Needs to ice his knee during dinner break.",
                    "sensory_perceptions": {
                        "sight": "Simone's slight, genuine smile out of the corner of her eye.",
                        "hearing": "Claire calling Cue Forty-Two reset cleanly over the intercom.",
                        "touch_and_kinesthetics": "Steady balance across both boots.",
                        "smell": "Sawdust and warm gel.",
                        "taste": "Nothing notable.",
                    },
                    "triggered_memories": ["Feeling finally like a Broadway co-lead rather than an audition winner."],
                    "emotions": {
                        "surface_emotion": "proud_collected_heat",
                        "hidden_underlying_emotion": "deep_belonging_in_the_company",
                    },
                    "needs": ["Nail every remaining lighting transition through 5:15 PM"],
                    "intentions": "Take his mark cleanly and burn through Cue Forty-Two again.",
                    "internal_monologue": "Feels good not taking the bait. Let Halvorsen watch fly rails all afternoon.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Pure stage-manager satisfaction at clean procedure preventing chaos.",
                    "whole_life_pressure": "Crew dinner break hits strictly at 5:15 PM—zero overtime authorized.",
                    "sensory_perceptions": {
                        "sight": "Clean cue monitor; Halvorsen folding his binder shut neatly.",
                        "hearing": "Electrics confirming Amber Nine standing by.",
                        "touch_and_kinesthetics": "Smooth toggle switch beneath her thumb.",
                        "smell": "Warm electronics.",
                        "taste": "Cold tea.",
                    },
                    "triggered_memories": ["Closing a clean logbook right before a surprise union audit."],
                    "emotions": {
                        "surface_emotion": "crisp_impartial_control",
                        "hidden_underlying_emotion": "quiet_admiration_for_the_whole_floor",
                    },
                    "needs": ["Keep the next ninety minutes moving like clockwork and monitor Halvorsen's backstage wanderings"],
                    "intentions": "Call Cue Forty-Two reset and watch the stage-left wings carefully at break.",
                    "internal_monologue": "Logged, stamped, and witnessed. Now let us finish Cue Forty-Two through Sixty before five-fifteen sharp.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script20},
        "player_handoff": {
            "active_dilemma": "Daniel's Dramatists Guild firewall cleanly blocked Halvorsen from touching Act Two and Rafael refused his bait, so Martha just reassigned Halvorsen to audit rehearsal-room governance alongside Greg Okafor tomorrow at 6:00 PM.",
            "prompt": "How do you handle the end of Tuesday afternoon tech at 5:12 PM when Halvorsen lingers near the stage-left wings?",
        },
    }

    return [
        (p17, beat17),
        (p18, beat18),
        (p19, beat19),
        (p20, beat20),
    ]


def build_chunk_03_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 21-24: Halvorsen's backstage bait, West Village parity & sensual intimacy, fade-to-black aftermath, Wed 6 PM Equity inspection."""

    # =========================================================================
    # BEAT 21: Tue Nov 10, 2026 - 17:12:00Z (+1 hour 28 minutes)
    # Stage-left wings at wrap of afternoon tech. Halvorsen baits Julian using
    # London brass-lighter intel while Martha watches through crossover glass.
    # =========================================================================
    p21 = (
        "At 5:12 PM as crew packs out the stage-left wings for dinner break and Martha'stands visible through "
        "the glass crossover doors checking her phone, Peter Halvorsen'slows beside the lighting dimmer rack "
        "ten yards from Claire's live console. Keeping my coat buttoned and hands cleanly at my sides, I meet "
        "his gaze evenly and say: "
        '"If you are fishing for an unlogged argument in the wings before five-fifteen, Peter, save your breath '
        'for Greg Okafor tomorrow night. Say whatever you flew in from Chicago to say right here where Claire '
        'can hear every syllable."'
    )
    script21 = "\n".join([
        "INT. ST. MARK REPERTORY - STAGE LEFT WINGS - EVENING",
        "",
        "Blue work-lights wash brick walls and coiled cable beside the dimmer rack. Through the glass crossover doors, Martha Rosen glances up from her phone. Julian'stands cleanly with his hands outside his coat pockets as Peter Halvorsen pauses two paces away.",
        "",
        "JULIAN",
        "If you are fishing for an unlogged argument in the wings before five-fifteen, Peter, save your breath for Greg Okafor tomorrow night. Say whatever you flew in from Chicago to say right here where Claire can hear every syllable.",
        "",
        "Halvorsen lets the polished lobby smile fall away into something drier, sharper, and faintly amused.",
        "",
        "HALVORSEN",
        "Relax, Julian. I am not wiring you for Martha. Frankly, I admire your Guild timing play today.",
        f"""Though let us drop the choirboy posture for thirty seconds between two professionals. I had gin last spring with Hannah Doyle from your London fringe run. She still talks about a certain brass lighter you used to click behind her shoulder whenever her phrasing got polite. {sc("M", "person_or_agent", "pc_julian", 25, {"knowledge_gained": "Learned Peter Halvorsen knows about Julian's London brass-lighter conditioning reputation via Hannah Doyle"}, "Halvorsen revealed his London intelligence directly to unsettle Julian in the wings")}""",
        "Do not bother denying it. I am not judging your method, Julian. Half the great work in this city gets pulled out of people by clever pressure.",
        f"""Here is what I actually wonder, watching Simone on that porch today. Right now she burns bright for you because she believes you broke your own rules to meet her. Wait until opening night settles into month four of matinees and there are no more secret wires left to pull. Buy me a scotch at Sardi's tonight and tell me you honestly know how to hold a room without a trick in your pocket. {sc("M", "person_or_agent", "npc_halvorsen", 25, {"social_relational": "tested_julian_with_private_london_intel_and_ego_bait"}, "Halvorsen probed Julian's deepest fear of losing authentic connection once control games stop")}""",
        "",
        "Footsteps click sharply off the linoleum ten feet behind the dimmer rack. Claire'steps cleanly into the blue light, clipboard braced on her hip, headset hanging around her neck.",
        "",
        "CLAIRE",
        f'Five-fourteen, gentlemen. Crew dinner lockup starts in sixty seconds, and per Martha\'s own probation protocol I am logging every post-call conversation on company property. {sc("N", "rule_or_effect", "trg_martha_probation_leash", 25, {"activation_status": "active", "intensity_level": "claire_logged_halvorsen_wing_contact_neutralizing_trap"}, "Claire intervened cleanly on the clock and logged Halvorsen lingering in the wings", trigger_id="trg_martha_probation_leash", targets=["pc_julian", "npc_claire", "npc_martha"])}',
        "Peter, Martha asked me to let you know your car is idling by the stage door. Evening, Julian.",
        "",
        "Halvorsen inclines his head graciously to Claire, slips his hands into his cashmere pockets, and strolls unhurried toward the crossover glass.",
        "",
        "HALVORSEN",
        "Immaculate timing as always, Claire. Tomorrow at six, Julian. Do get some sleep.",
        "",
        "The steel stage door swings open six yards down the brick corridor. Simone pauses in her wool coat with her canvas tote slung over one shoulder, eyes tracking Halvorsen's retreating back before resting cool and clear on Julian.",
        "",
        "SIMONE",
        "He looks like a man who just tried to sell you poison dressed as single malt.",
        "Ten-thirty at my stairs on Grove Street, Julian. Off union hours, off Martha's map, and leave every syllable of 44th Street in the gutter before you ring my bell.",
    ])

    beat21 = {
        "turn_metadata": {
            "beat_id": 21,
            "scene_title": "The Unlogged Bait",
            "location_id": "backstage_wings",
            "in_world_timestamp": "2026-11-10T17:12:00Z",
            "in_world_day_label": "Tuesday, Nov 10, 2026 | 5:12 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 28 minutes",
            "calendar_check": "Advances monotonically +1h 28m from 15:44:00Z to 17:12:00Z at the wrap of Tuesday afternoon tech.",
            "why_cut_here": "Pays off Halvorsen's quiet menace by planting a sharp psychological barb directly into Julian's core identity wound (control vs. real human presence), lets Claire cleanly block any probation trap on company property, and sets up Simone's Grove Street invitation off the clock.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Halvorsen wants to rattle Julian's self-trust and see if the old control addict surfaces; Claire wants spotless lockup logs; Simone wants Julian off the battlefield tonight.",
                    "what_if_they_fail": "If Julian takes the ego bait or agrees to secret drinks with Halvorsen, he hands Martha ammunition and poisons his own clarity before Equity.",
                    "why_now": "Sixty seconds before 5:15 PM crew lockup is Halvorsen's only unguarded chance to probe Julian directly before Wednesday's inspection.",
                },
                "value_charge_flip": "psychological_composure: outward_steady -> privately_stung_by_london_mirror",
                "active_opposition_and_clock": "Halvorsen now explicitly knows Julian's brass-lighter past from London; Wednesday 6:00 PM Equity inspection is 24 hours 48 minutes away.",
                "someone_behaves_badly": "Halvorsen digs into Julian's private past and weaponizes cynical doubt about Simone's love for Julian purely to knock him off balance.",
            },
            "core_problem": "IS: Halvorsen just voiced the exact secret fear Julian refuses to say aloud: what happens when the game ends and ordinary human intimacy begins? SHOULD: Julian insists he has moved beyond pulling strings.",
            "pressure_and_dilemma": "Carry Halvorsen's cynical poison up Simone's Grove Street stairs tonight—and risk tripping the Offstage Parity Rule—or face that exact fear honestly without armor.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "active_latent",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Halvorsen just revealed he knows about Julian's brass-lighter history from London, raising the stakes of ever touching the lighter again.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Tested directly by Halvorsen's wing conversation; Claire logged the contact neutrally at 5:14 PM, preventing Martha from spinning it against Julian.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone explicitly reminded Julian to leave 44th Street in the gutter before ringing her bell at 10:30 PM, arming the Offstage Parity Rule for tonight.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Holds intact—Halvorsen acknowledged its strength and shifted to psychological probing instead.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Safe onstage while Halvorsen prepares his Equity governance angle for tomorrow.",
                },
            ],
            "who_knows_what": {
                "npc_halvorsen": {
                    "knows": [
                        "Julian did not flinch visibly when Hannah Doyle and the London brass lighter were named",
                        "Claire logged his presence in the wings cleanly at 5:14 PM",
                    ],
                    "falsely_believes": [
                        "Julian is still secretly leaning on psychological tricks behind closed doors with Simone",
                    ],
                    "hides": [
                        "His plan to raise the Three-Count Porch Pact in front of Greg Okafor tomorrow as a disguised psychological compulsion game",
                    ],
                    "must_not_know": [
                        "Simone invited Julian to her Grove Street apartment at 10:30 PM tonight",
                    ],
                    "nested_tom": [
                        "Halvorsen believes his remark about 'month four of matinees' hit Julian deeper than Julian let show",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Halvorsen cornered Julian in the wings right before lockup and invited him for scotch",
                        "Simone spoke briefly to Julian near the stage door after 5:15 lockup",
                    ],
                    "falsely_believes": [
                        "Halvorsen was mostly trying to provoke an argument Martha could see through the glass",
                    ],
                    "hides": [
                        "Quiet loyalty to fair play that made her step out of the booth ten seconds early to break up Halvorsen's trap",
                    ],
                    "must_not_know": [
                        "What Hannah Doyle told Halvorsen about London",
                    ],
                    "nested_tom": [
                        "Claire believes Martha assumes Claire only logs Julian's slips, never Halvorsen's",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Halvorsen spoke privately with Julian in the blue wings before Claire'stepped in",
                        "Julian is invited to her Grove Street apartment at 10:30 PM off union hours",
                    ],
                    "falsely_believes": [
                        "Halvorsen probably just offered Julian a patronizing peace treaty or subtle career threat",
                    ],
                    "hides": [
                        "Sharp protective alertness seeing how still Julian went while Halvorsen walked away",
                    ],
                    "must_not_know": [
                        "Halvorsen named Hannah Doyle and the brass lighter verbatim",
                    ],
                    "nested_tom": [
                        "Simone believes Julian will try to over-analyze Halvorsen at her door unless she draws the line early",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Halvorsen spoke calmly to Julian for ninety seconds before Claire cleared the wings",
                    ],
                    "falsely_believes": [
                        "Julian'showed no reaction only because he knows she was watching through the glass",
                    ],
                    "hides": [
                        "Her 9:30 PM Sardi's dinner with Halvorsen and outside entertainment counsel",
                    ],
                    "must_not_know": [
                        "That Rafael will happen to walk past Sardi's at 11:45 PM tonight after late supper with friends",
                    ],
                    "nested_tom": [
                        "Martha believes Julian will spend tonight pacing his loft preparing for Equity",
                    ],
                },
            },
            "cause_and_effect": "Halvorsen lost the Guild collision in Beat 20 -> Because of that, he corners Julian in the wings with London brass-lighter intel to shake Julian's confidence in unmasked intimacy -> Irreversible consequence: Claire logs Halvorsen's intrusion cleanly while Halvorsen's barb lodges inside Julian just hours before Simone's 10:30 PM Grove Street invitation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Threatens to destroy Julian's career with blackmail.",
                    "original_chosen_reaction": "Speaks like an older mirror, praising Julian's nerve while planting an existential doubt about whether Julian knows how to love someone once there are no wires left to pull.",
                    "new_light_reframe": "Elevates Halvorsen from rival director into Julian's dark possible future self.",
                    "voice_fingerprint_check": "Intimate, cultured cynicism ('month four of matinees', 'without a trick in your pocket').",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Yells at Halvorsen to leave Julian alone.",
                    "original_chosen_reaction": "Cites Martha's own probation protocol with deadpan procedural symmetry, logging Halvorsen's wing visit neutrally while escorting him toward his idling car.",
                    "new_light_reframe": "Shows how fair institutional procedure protects against predators too.",
                    "voice_fingerprint_check": "Clipped stage-manager precision ('Five-fourteen, gentlemen', 'Crew dinner lockup').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Halvorsen naming Hannah Doyle and 'month four of matinees' grazed a raw nerve beneath his tactical poise—the exact fear that his craft and charm were built on leverage rather than real presence.",
                    "whole_life_pressure": "Cold November drizzle starting outside the stage door; dinner still unbought.",
                    "sensory_perceptions": {
                        "sight": "Blue dimmer-rack LEDs; Martha's silhouette behind the crossover glass; Simone's steady eyes by the stage door.",
                        "hearing": "Halvorsen's quiet baritone fading down the hall; heavy steel stage door clicking behind him.",
                        "touch_and_kinesthetics": "Heavy weight of the untouched brass lighter sitting inside his wool coat pocket.",
                        "smell": "Ozone from the dimmer rack, damp brick, cold avenue air.",
                        "taste": "Bitter edge of dry mouth.",
                    },
                    "triggered_memories": ["Hannah Doyle handing back her script on closing night in London with an unreadable smile."],
                    "emotions": {
                        "surface_emotion": "razor_contained_calm",
                        "hidden_underlying_emotion": "stung_unease_over_halvorsen_diagnosis",
                    },
                    "needs": ["Decide whether to carry defensive strategy up Simone's Grove Street stairs tonight or meet her completely unguarded"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Intellectual relish at landing an invisible psychological hit while maintaining perfect manners.",
                    "whole_life_pressure": "Town car waiting on 44th Street to take him back to the St. Regis to shower before Martha's 9:30 PM Sardi's dinner.",
                    "sensory_perceptions": {
                        "sight": "Julian's stillness the instant Hannah Doyle's name landed; Claire's crisp arrival.",
                        "hearing": "Claire citing Martha's own protocol smoothly.",
                        "touch_and_kinesthetics": "Soft cashmere lining inside his coat pockets.",
                        "smell": "Stage dust and cold rain.",
                        "taste": "Clean mint.",
                    },
                    "triggered_memories": ["His own second marriage cooling once the opening-night glamour wore off."],
                    "emotions": {
                        "surface_emotion": "urbane_collegial_warmth",
                        "hidden_underlying_emotion": "quiet_triumph_that_his_barb_found_skin",
                    },
                    "needs": ["Prepare his governance critique for Martha and Greg Okafor before tomorrow at six"],
                    "intentions": "Step into the waiting car, debrief with Martha at Sardi's tonight, and press the Three-Count Pact as disguised compulsion tomorrow.",
                    "internal_monologue": "He did not blink when I said Hannah Doyle, yet his shoulders froze half a millimeter at month four of matinees. There is the fracture. Now let us see what Martha's counsel thinks at Sardi's tonight.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Instinctive distaste for ambush politics on her deck.",
                    "whole_life_pressure": "Needs to drop her cat's vet refill off at her apartment before evening paperwork.",
                    "sensory_perceptions": {
                        "sight": "Martha glancing sharply through the crossover glass as Halvorsen exits.",
                        "hearing": "Crew joking softly as they clear the loading dock.",
                        "touch_and_kinesthetics": "Cool aluminum clip of her board.",
                        "smell": "Ozone and damp concrete.",
                        "taste": "Nothing notable.",
                    },
                    "triggered_memories": ["Keeping two rival designers from starting a fistfight behind a flat in 2019."],
                    "emotions": {
                        "surface_emotion": "brisk_procedural_neutrality",
                        "hidden_underlying_emotion": "dry_amusement_at_blocking_halvorsen_cleanly",
                    },
                    "needs": ["Lock up the console and prep tomorrow's Equity binder spotless"],
                    "intentions": "Finish logging 5:15 lockup and go home.",
                    "internal_monologue": "Logging both names on the sheet keeps everybody honest. Good night, Peter.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp protective tenderness paired with uncompromising respect for her own boundaries.",
                    "whole_life_pressure": "Needs to pick up ginger root and lemons at the corner market on Bleecker before 10:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Julian'standing unusually motionless in the blue wing light.",
                        "hearing": "Cold rain beginning to hiss against the 44th Street alley.",
                        "touch_and_kinesthetics": "Canvas tote strap heavy on her shoulder.",
                        "smell": "Wet asphalt drifting through the open stage door.",
                        "taste": "Cool evening air.",
                    },
                    "triggered_memories": ["The relief of shutting her own apartment bolt at night where nobody asks her to perform."],
                    "emotions": {
                        "surface_emotion": "cool_direct_warmth",
                        "hidden_underlying_emotion": "fierce_desire_for_one_unmasked_night_before_equity",
                    },
                    "needs": ["See Julian'strip off 44th Street before stepping inside her front door"],
                    "intentions": "Head downtown, brew dark ginger tea, and see which man climbs her stairs at 10:30 PM.",
                    "internal_monologue": "Whatever Halvorsen just whispered in that wing hit closer than his Guild fight. Fine. He has five hours to shake it off before Grove Street—and if he brings that chessboard through my door, I will make him leave it in the hall.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Upbeat momentum from holding his own all afternoon.",
                    "whole_life_pressure": "Meeting two actor friends from his conservatory class for late supper near 44th Street tonight.",
                    "sensory_perceptions": {
                        "sight": "Subway stairs slick with rain.",
                        "hearing": "Wet traffic roaring down Eighth Avenue.",
                        "touch_and_kinesthetics": "Ice pack still taped lightly under his jeans around his stiff knee.",
                        "smell": "Roasted chestnuts and exhaust.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Celebrating a clean dress run with conservatory friends years ago."],
                    "emotions": {
                        "surface_emotion": "loose_grounded_energy",
                        "hidden_underlying_emotion": "protective_loyalty_to_the_play",
                    },
                    "needs": ["Rest his knee and stay sharp for Wednesday's Equity run"],
                    "intentions": "Grab late supper near Theater Row and head home before midnight.",
                    "internal_monologue": "Best afternoon of tech week so far. One more clean day tomorrow and Halvorsen flies right back to Chicago.",
                    "offscreen_activity": "Heads toward Hell's Kitchen for dinner with conservatory friends, putting him on West 44th Street near Sardi's late tonight.",
                },
            ],
        },
        "screenplay_beat": {"script": script21},
        "player_handoff": {
            "active_dilemma": "Claire neutralized Halvorsen's backstage trap cleanly, yet Halvorsen's parting barb about London and 'month four of matinees' is still echoing as Simone invites you to her Grove Street walk-up at 10:30 PM under the Offstage Parity Rule.",
            "prompt": "Fast-forward to 10:35 PM inside Simone's West Village apartment—how do you walk across her threshold tonight?",
        },
    }

    # =========================================================================
    # BEAT 22: [TIME-SKIP #2: +5h 23m] Tue Nov 10, 2026 - 22:35:00Z
    # Simone's West Village walk-up. RULE COLLISION: trg_offstage_parity_vow vs
    # trg_lighter_candor! INTIMACY PART 1: 50% non-graphic soft-erotic sensual prose.
    # =========================================================================
    p22 = (
        "I fast-forward five hours and twenty-three minutes to 10:35 PM inside Simone's warm brick-walled "
        "West Village walk-up, rain tapping the fire escape while low jazz turns on her turntable. Catching my "
        "own thumb brushing the seam of my wool coat pocket where the brass lighter still rests while I start "
        "mapping Halvorsen's Equity angle aloud, I stop dead, slip the wool coat completely off onto her hallway "
        "bench with the untouched lighter zipped inside, step into the lamplight empty-handed, and tell her straight: "
        '"Catch me before I turn your kitchen into row ten, Simone. Halvorsen dropped Hannah Doyle from my London '
        'run in my lap at five-fourteen and asked whether I even know how to stay in a room once the tricks are '
        'gone. That is what rattled me, not tomorrow night. I do not want to outmaneuver you or win this room; '
        'I just want to be here with you while nobody is watching."'
    )
    script22 = "\n".join([
        "INT. SIMONE'S WEST VILLAGE WALK-UP - NIGHT",
        "",
        "Low amber lamp glow pools over worn floorboards and stacked plays. Rain ticks against the fire escape. Julian halts mid-sentence, slides his wool coat off onto the hallway bench with the brass lighter zipped silently inside, and steps into the warm room empty-handed.",
        "",
        "JULIAN",
        f'Catch me before I turn your kitchen into row ten, Simone. Halvorsen dropped Hannah Doyle from my London run in my lap at five-fourteen and asked whether I even know how to stay in a room once the tricks are gone. That is what rattled me, not tomorrow night. I do not want to outmaneuver you or win this room; I just want to be here with you while nobody is watching. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 50, {"activation_status": "active -> firing", "intensity_level": "honored_under_halvorsen_identity_pressure"}, "Julian caught his own defensive strategist reflex and left the brass lighter zipped away in his coat to honor the Offstage Parity Rule", trigger_id="trg_offstage_parity_vow", targets=["npc_simone", "pc_julian"])}',
        "",
        "Simone stands beside the counter holding two steaming ceramic mugs. Her gaze drops once to his discarded coat on the bench, then lifts slowly to his face.",
        "",
        "SIMONE",
        "Good. Because two seconds earlier your thumb brushed that pocket seam, and I was already deciding whether to hand you your umbrella.",
        f'So Peter dug up London to poke at your ribs. Clever bastard. And thank you for saying it plain instead of feeding me a lecture on Equity governance over my ginger tea. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "cool_direct_warmth -> unguarded_warm_surrender", "social_relational": "deepened_mutual_trust_beyond_rehearsal_armor"}, "Julian answered with unmasked vulnerability rather than retreating into strategic control")}',
        "",
        "She sets both mugs softly on the butcher block and walks the five slow steps across the rug until she stops inside his breath.",
        "",
        "SIMONE",
        "You want my honest verdict on Peter Halvorsen's theory, Julian? Men who only feel alive pulling strings never drop their coat at the door and admit they are scared of ordinary quiet.",
        "Stop measuring the distance like a lighting plot. Come here.",
        "",
        "Her warm palms lift cleanly along his cheekbones, fingertips sliding beneath his open shirt collar to trace the heat along the side of his neck. She rises on her toes and brushes her lips once across his jaw, lingering against the pulse beneath his ear before finding his mouth slowly.",
        "",
        "SIMONE",
        "Slow down. Nobody is holding a stopwatch tonight, and Martha does not own this zip code.",
        "",
        "Her kiss deepens without hurry, breath tangling warm between their lips as her fingers curl lightly into the soft linen at his collarbone, drawing him closer against the warmth of her sweater. His shoulder brushes the doorway trim as she pulls back half an inch, dark eyes clear and close in the low amber light.",
        "",
        "SIMONE",
        "Stay right here with me, Julian. No brass, no brilliant notes, no rehearsal tomorrow until the sun comes up.",
        "",
        "Her mouth finds the warm hollow at the base of his throat, lips unhurried against his skin as she guides him backward across the quiet threshold toward the lamp-lit bedroom.",
        "",
        "FADE TO BLACK.",
    ])

    beat22 = {
        "turn_metadata": {
            "beat_id": 22,
            "scene_title": "No Brass in the Hallway",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2026-11-10T22:35:00Z",
            "in_world_day_label": "Tuesday, Nov 10, 2026 | 10:35 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 23 minutes",
            "calendar_check": "Strategic Time-Skip #2: advances monotonically +5h 23m from Tuesday 17:12:00Z to 22:35:00Z at Simone's Grove Street apartment in the West Village.",
            "why_cut_here": "Pays off Halvorsen's London barb directly through a sharp collision between `trg_offstage_parity_vow` and `trg_lighter_candor`, delivers rich non-graphic soft-erotic sensual prose (50% of the intimacy rule) grounded in genuine release of ego-control, and cuts cleanly on FADE TO BLACK.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone wants Julian fully present without director armor; Julian wants honest connection without reverting to psychological chess.",
                    "what_if_they_fail": "If Julian hides behind strategy or touches the lighter, Simone enforces the Offstage Parity Rule and locks them back to cold rehearsal-room formality.",
                    "why_now": "Halvorsen's wing barb just exposed Julian's deepest temptation hours before Wednesday's decisive Equity inspection.",
                },
                "value_charge_flip": "relational_authenticity: tested_by_armor -> unmasked_mutual_closeness",
                "active_opposition_and_clock": "Outside this door, Martha and Halvorsen are dining at Sardi's with entertainment counsel while Greg Okafor's inspection looms in nineteen hours.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Julian's reflex under threat is to analyze, strategize, and reach for the brass lighter. SHOULD: Real human intimacy requires laying the strategist down at the door.",
            "pressure_and_dilemma": "Cling to tactical armor and lose Simone to the Offstage Parity Rule, OR drop every defense on her floor and risk real vulnerability before Wednesday's storm.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Collided directly with trg_offstage_parity_vow: Julian noticed his thumb near his coat pocket and deliberately removed the coat with the lighter zipped away, choosing unconditioned candor over the prop.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "blocked_by_exception",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Explicit off-property, off-union-hours voluntary adult social contact exception protects tonight legally.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Fired cleanly on Simone spotting Julian's pocket reflex; Julian honored it voluntarily without deflection, deepening real parity.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Dormant off company property.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Dormant offstage; neither actor invokes stage cues tonight.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Peter Halvorsen knows about Julian's London brass-lighter past via Hannah Doyle",
                        "Julian voluntarily laid his coat and lighter aside and confessed his fear of reverting to manipulative habits",
                    ],
                    "falsely_believes": [
                        "Martha and Halvorsen have probably called it an early night back at the St. Regis",
                    ],
                    "hides": [
                        "Her own unguarded memory of walking out of her brother's Boston wedding hallway three years ago, which she has never told anyone in New York",
                    ],
                    "must_not_know": [
                        "Martha and Halvorsen are dining at Sardi's right now with Martha's entertainment buyout lawyer",
                    ],
                    "nested_tom": [
                        "Simone believes Julian is finally discovering that unmasked presence feels sharper and richer than control ever did",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Outside counsel just confirmed Julian's Director-of-Record buyout costs $185,000 unless Equity cites a fresh breach tomorrow at six",
                    ],
                    "falsely_believes": [
                        "Julian is alone in Hell's Kitchen right now preparing legal defenses",
                    ],
                    "hides": [
                        "Her red-bound buyout folder beside her wine glass at Sardi's",
                    ],
                    "must_not_know": [
                        "Julian is on Grove Street with Simone off company hours",
                    ],
                    "nested_tom": [
                        "Martha believes Halvorsen's governance challenge tomorrow will force Greg Okafor to pull Julian's probation",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "He is finishing late dinner with two conservatory friends two blocks west of Sardi's",
                    ],
                    "falsely_believes": [
                        "The company is all asleep ahead of Wednesday's inspection",
                    ],
                    "hides": [
                        "Quiet excitement about Thursday's first preview",
                    ],
                    "must_not_know": [
                        "The identity of the tall man in tweed sitting with Martha and Halvorsen at Sardi's",
                    ],
                    "nested_tom": [
                        "Rafael believes everyone has earned a quiet Tuesday night",
                    ],
                },
            },
            "cause_and_effect": "Halvorsen planted cynical doubt about Julian's ability to connect without control tricks in Beat 21 -> Because of that, Julian catches his own pocket reflex in Simone's apartment, leaves the brass lighter zipped away, and confesses honestly under the Offstage Parity Rule -> Irreversible consequence: Simone drops her last guard and draws Julian into unhurried, unmasked intimacy.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gives a melodramatic speech redeeming Julian instantly.",
                    "original_chosen_reaction": "Admits dryly she almost handed him his umbrella when his thumb brushed his pocket, dismantles Halvorsen's cynicism with grounded wit, and initiates slow, unhurried physical closeness on her own terms.",
                    "new_light_reframe": "Centers genuine adult parity and tactile sensual warmth without melodrama or pornography.",
                    "voice_fingerprint_check": "Dry humor dissolving smoothly into warm directness ('hand you your umbrella', 'Martha does not own this zip code').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Letting go of the coat and the strategic chessboard releases a knot of vigilance he has carried for years.",
                    "whole_life_pressure": "Phone silenced inside the discarded coat on the hallway bench.",
                    "sensory_perceptions": {
                        "sight": "Amber lamp light catching Simone's dark eyes and the soft knit of her sweater; rain streaking the brick courtyard outside.",
                        "hearing": "Low vinyl trumpet murmuring across the wooden floor; her unhurried breath beside his ear.",
                        "touch_and_kinesthetics": "Warmth of her palms framing his face; soft graze of her fingertips beneath his open collar along his neck; her lips warm against his jaw and mouth.",
                        "smell": "Fresh grated ginger, cedar soap, rain-cooled wool.",
                        "taste": "Warm skin and faint spice from her lips.",
                    },
                    "triggered_memories": ["First time in adult life stepping into a room where he does not have to direct a single beat."],
                    "emotions": {
                        "surface_emotion": "unguarded_present_stillness",
                        "hidden_underlying_emotion": "deep_quiet_relief_in_being_truly_seen",
                    },
                    "needs": ["Stay completely present with Simone without hiding behind craft or status"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Julian catch his own pocket reflex and set the coat down voluntarily dissolved her last defensive hesitation.",
                    "whole_life_pressure": "Set her alarm already for 9:30 AM vocal warmups before Wednesday call.",
                    "sensory_perceptions": {
                        "sight": "Julian's dark coat lying quiet on the bench; his unguarded eyes inches from hers.",
                        "hearing": "Rain steady on the iron fire escape; soft scrape of vinyl needle.",
                        "touch_and_kinesthetics": "Heat of his throat beneath her lips; steady rhythm under his collarbone beneath her fingertips.",
                        "smell": "Cold November rain, faint vetiver fading off his shirt, ginger tea.",
                        "taste": "Warmth of his mouth and clean salt on his neck.",
                    },
                    "triggered_memories": ["The long, lonely winter after Boston when she swore she would never let anyone watch her behind glass again."],
                    "emotions": {
                        "surface_emotion": "warm_unhurried_desire",
                        "hidden_underlying_emotion": "fierce_tenderness_for_the_real_man_under_the_director",
                    },
                    "needs": ["Hold onto this unmasked closeness all night before Wednesday's lights turn back on"],
                    "intentions": "Draw Julian away from 44th Street into the quiet bedroom without rushing a single breath.",
                    "internal_monologue": "He caught himself before I even had to call him on it. Left the coat on the bench, left the brass zipped shut, and gave me the truth straight. Tonight belongs to us, Peter Halvorsen can go to hell.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Cold financial discipline reviewing buyout clauses line by line.",
                    "whole_life_pressure": "Car service waiting outside Sardi's in the rain.",
                    "sensory_perceptions": {
                        "sight": "Red legal binder open beside Halvorsen's scotch glass at a corner table.",
                        "hearing": "Late-night clatter of Sardi's busboys clearing plates.",
                        "touch_and_kinesthetics": "Heavy linen napkin folded neatly across her knee.",
                        "smell": "Roast beef, old wood polish, single malt.",
                        "taste": "Sparkling water with lime.",
                    },
                    "triggered_memories": ["Signing a costly buyout check in 2017 and vowing never to pay for cause she could prove cleanly."],
                    "emotions": {
                        "surface_emotion": "crisp_calculating_focus",
                        "hidden_underlying_emotion": "impatience_for_wednesday_six_pm",
                    },
                    "needs": ["Confirm whether an Equity governance flag triggers for-cause termination without paying $185,000"],
                    "intentions": "Wrap dinner with entertainment counsel and Halvorsen by 11:45 PM.",
                    "internal_monologue": "One hundred eighty-five thousand if I fire him clean; zero if Greg Okafor logs a fresh compulsion violation tomorrow at six. Peter better sharpen his question.",
                    "offscreen_activity": "Meets Peter Halvorsen and outside entertainment counsel (a tall attorney in tweed carrying a red binder) in a rear booth at Sardi's to review Julian's buyout clause.",
                },
            ],
        },
        "screenplay_beat": {"script": script22},
        "player_handoff": {
            "active_dilemma": "You left the brass lighter zipped away in the hallway and met Simone completely off-script, opening a rare, unguarded night of real adult closeness.",
            "prompt": "Cut smoothly past midnight into the quiet 1:15 AM aftermath in Simone's apartment.",
        },
    }

    # =========================================================================
    # BEAT 23: [CRISP HBO FADE-TO-BLACK: +2h 40m] Wed Nov 11, 2026 - 01:15:00Z
    # INTIMACY PART 2: 50% crisp HBO fade-to-black -> raw psychological aftermath,
    # Simone's Boston hallway confession, and Rafael's Fog-of-War Sardi's text!
    # =========================================================================
    p23 = (
        "I cut cleanly past midnight to 1:15 AM in Simone's quiet lamp-lit bedroom after the rain eases, "
        "sitting propped by the tall window sill with two glasses of cold tap water while the city hums "
        "faintly down Grove Street. Not mentioning Martha, Halvorsen, or tomorrow's call sheet, I hand her "
        "a glass across the rumpled linen and ask softly: "
        '"You told me Friday I did not try to win the room once. Tell me something tonight that has nothing '
        'to do with Broadway, Simone, or tell me to shut up and listen to the rain."'
    )
    script23 = "\n".join([
        "INT. SIMONE'S WEST VILLAGE WALK-UP - BEDROOM - NIGHT",
        "",
        "FADE IN.",
        "",
        "1:15 AM. Rain thins to faint silver on the fire-escape bars. A small bedside lamp casts warm dusk across rumpled sheets. Simone sits tucked against the wooden headboard in an oversized cotton shirt, knees drawn up, accepting the cold glass of water from Julian beside the sill.",
        "",
        "JULIAN",
        "You told me Friday I did not try to win the room once. Tell me something tonight that has nothing to do with Broadway, Simone, or tell me to shut up and listen to the rain.",
        "",
        "Simone takes a slow sip, resting her cheek briefly against her raised knee, a quiet, unhurried smile touching her mouth.",
        "",
        "SIMONE",
        "Look at you, finally figuring out how to ask a question without setting a trap underneath it.",
        "Fine. One real thing, zero stage debt attached. Three years ago I walked out of my older brother's wedding reception in Boston during the toasts.",
        f'Not because I hated his wife. Because my father stood in the vestibule afterward lecturing me about how good daughters smooth over awkward silences, and I realized if I stepped back across that hallway door I would spend the next twenty years apologizing for taking up air. {sc("M", "person_or_agent", "npc_simone", 50, {"social_relational": "shared_deepest_personal_memory_voluntarily_with_zero_rehearsal_pressure", "emotional": "unguarded_warm_surrender -> luminous_quiet_trust"}, "Simone offered Julian the real biographical root of her fierceness purely out of unconditioned trust")}',
        "I have never told Daniel that. I sure as hell never told you while you were clicking brass across a loft floor. Tonight just felt quiet enough to leave it out in the open.",
        "",
        "She stretches one warm foot across the quilt until her toes rest lightly against his wrist on the mattress edge. On the nightstand beside the lamp, her phone buzzes twice, screen blooming pale blue in the dim room.",
        "",
        "Simone sighs dryly, leans over the pillow, and flips the screen upright. Her amused quiet sharpens into clear focus.",
        "",
        "SIMONE",
        "Well, so much for staying off 44th Street till sunrise. Rafael just sent a midnight alert.",
        f"""He walked out of dinner on Forty-Fourth twenty minutes ago and saw Martha Rosen and Peter Halvorsen'stepping out of Sardi's with a tall man in tweed carrying a thick red binder. Rafael swears it looked like Greg Okafor's union book. {sc("M", "person_or_agent", "npc_simone", 25, {"knowledge_gained": "Learned via Rafael text that Martha and Halvorsen left Sardi's near midnight with a tall man carrying a red binder, whom Rafael assumes is Greg Okafor", "emotional": "luminous_quiet_trust -> sharp_alert_solidarity"}, "Rafael's late-night sighting triggered urgent suspicion about Equity collusion")}""",
        "",
        "She sets the phone face-up beside the water glass and looks straight across the linen into Julian's eyes without a flicker of panic.",
        "",
        "SIMONE",
        "Wait a second, Julian. Greg Okafor carries a battered yellow clipboard, not a glossy red binder, and he hates producers buying him scotch. Still, whoever walked out of Sardi's with Martha at midnight was not discussing lighting gels.",
        "We deal with Martha at six tomorrow. Right now put your water down and come back away from the window; I am not letting Peter Halvorsen'steal the rest of my night.",
    ])

    beat23 = {
        "turn_metadata": {
            "beat_id": 23,
            "scene_title": "One-Fifteen After Rain",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2026-11-11T01:15:00Z",
            "in_world_day_label": "Wednesday, Nov 11, 2026 | 1:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 40 minutes",
            "calendar_check": "Advances monotonically +2h 40m from Tuesday 22:35:00Z across midnight into Wednesday 2026-11-11T01:15:00Z (crisp HBO fade-to-black).",
            "why_cut_here": "Delivers the 50% crisp HBO fade-to-black aftermath directly contrasting with Beat 22's sensual prose, rewards Julian's unmasked honesty with Simone's real Boston secret freely given, and drops Rafael's classic Fog-of-War sighting at Sardi's to prime Wednesday's 6:00 PM Equity collision.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants authentic unguarded intimacy; Simone wants to share her truth without turning it into rehearsal fuel while spotting Martha's midnight move cleanly.",
                    "what_if_they_fail": "If they panic over Rafael's rumor and accuse Greg Okafor wrongly tomorrow, they poison an impartial Equity deputy.",
                    "why_now": "1:15 AM—sixteen hours and forty-five minutes before Wednesday's 6:00 PM First-Preview Eve Readiness Inspection.",
                },
                "value_charge_flip": "private_sanctuary: unbroken_stillness -> intruded_upon_by_sardis_sighting_yet_bond_intact",
                "active_opposition_and_clock": "Martha & Halvorsen met an unidentified tweed-clad legal figure with a red binder at Sardi's; Equity inspection hits at 6:00 PM today.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Real human trust just unlocked something far deeper than Julian's brass lighter ever could—just as Martha's late-night legal ambush casts a shadow toward 6:00 PM. SHOULD: Simone refuses to let fear ruin the sanctuary or jump blindly at Rafael's false guess.",
            "pressure_and_dilemma": "Walk into Wednesday 6:00 PM assuming Greg Okafor is compromised (a fatal misread!) or verify calmly under fire without sacrificing the honest peace they just built.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Completely obsolete tonight—Simone volunteered a far deeper biographical truth freely than the brass lighter ever pried out of her.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "blocked_by_exception",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Strictly off theater property and outside union hours; zero violation.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Held cleanly even when Rafael's midnight crisis text hits; neither partner retreats into director/actor chess.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Dormant overnight; awaits Wednesday evening's inspection.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Dormant overnight; set to be tested live before Greg Okafor at 6:00 PM.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "She voluntarily told Julian about walking out of her brother's Boston wedding vestibule",
                        "Rafael saw Martha and Halvorsen exiting Sardi's near midnight with a tall tweed-clad man carrying a red binder",
                    ],
                    "falsely_believes": [
                        "The man in tweed might be an outside Equity consultant or theater board member rather than a buyout lawyer",
                    ],
                    "hides": [
                        "Deep quiet certainty that she does not want to let Julian go back to being alone after Thursday preview",
                    ],
                    "must_not_know": [
                        "That Greg Okafor was actually at his daughter's high-school orchestra concert in Brooklyn all evening, and the man at Sardi's was Martha's $1,100/hr buyout counsel",
                    ],
                    "nested_tom": [
                        "Simone believes Rafael panicked slightly in the rain and misidentified a red binder as Greg's union book",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "He spotted Martha Rosen and Peter Halvorsen leaving Sardi's at 11:50 PM with a tall man in tweed holding a red binder",
                    ],
                    "falsely_believes": [
                        "Martha was secretly wining and dining Equity deputy Greg Okafor ahead of tomorrow's inspection",
                    ],
                    "hides": [
                        "Nervous anger on behalf of the cast over what looked like a rigged inspection",
                    ],
                    "must_not_know": [
                        "That Julian is currently with Simone at her Grove Street apartment, or that the man was Martha's entertainment lawyer",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone will warn Julian before morning call so nobody walks in blind",
                    ],
                },
                "npc_greg": {
                    "knows": [
                        "He spent Tuesday night applauding his daughter's cello solo in Park Slope, Brooklyn, and his St. Mark readiness audit is at 6:00 PM Wednesday",
                    ],
                    "falsely_believes": [
                        "St. Mark tech week has been calm since Friday's clean run",
                    ],
                    "hides": [
                        "Mild exhaustion from clapping through a two-hour high-school concert",
                    ],
                    "must_not_know": [
                        "Martha flew Peter Halvorsen in from Chicago or met buyout counsel at Sardi's tonight",
                    ],
                    "nested_tom": [
                        "Greg believes Claire's logbook will tell him everything straight at six sharp",
                    ],
                },
            },
            "cause_and_effect": "Julian honored the Offstage Parity Rule completely in Beat 22 -> Because of that, Simone freely trusts him with the unguarded Boston wedding wound after midnight just as Rafael texts a Fog-of-War sighting of Martha and Halvorsen leaving Sardi's with a red-binder lawyer -> Irreversible consequence: Julian and Simone enter Wednesday's 6:00 PM Equity inspection unified, clear-eyed, and forewarned of an imminent ambush without jumping to Rafael's false guess.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Panics immediately and tells Julian to call Daniel at 1:15 AM.",
                    "original_chosen_reaction": "Notices instantly the concrete physical flaw in Rafael's rumor (Greg carries a battered yellow clipboard, not a glossy red binder), refuses to let Martha'steal the rest of their night, and draws Julian back from the window.",
                    "new_light_reframe": "Honors her razor intelligence and genuine emotional warmth simultaneously.",
                    "voice_fingerprint_check": "Grounded observation + dry humor ('battered yellow clipboard', 'steal the rest of my night').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Simone give him the Boston story voluntarily—something his old lighter cue never touched—quietly breaks the last spell of his control philosophy.",
                    "whole_life_pressure": "Morning tech call at St. Mark is ten hours away.",
                    "sensory_perceptions": {
                        "sight": "Soft lamp dusk across rumpled cotton; pale blue phone screen dimming beside the water glass.",
                        "hearing": "Distant cab tires hissing down Seventh Avenue; gentle tap of rain thinning on iron.",
                        "touch_and_kinesthetics": "Warm touch of Simone's foot resting easy against his wrist; cool glass condensation on his palm.",
                        "smell": "Clean linen, warm skin, faint ginger.",
                        "taste": "Cold tap water.",
                    },
                    "triggered_memories": ["Realizing how thin every past 'victory' felt compared to thirty honest seconds in a quiet room."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_presence",
                        "hidden_underlying_emotion": "fierce_clarity_and_protective_peace",
                    },
                    "needs": ["Honor tonight's peace and walk into Wednesday 6:00 PM Equity inspection without letting Martha or Halvorsen rattle the room"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical and emotional relaxation paired with sharp analytical clarity.",
                    "whole_life_pressure": "Needs at least six hours of real sleep to protect her vocal cords for Wednesday dress and Thursday preview.",
                    "sensory_perceptions": {
                        "sight": "Julian listening quietly without once reaching for a notebook or clever line.",
                        "hearing": "Quiet buzz of her phone followed by deep apartment stillness.",
                        "touch_and_kinesthetics": "Soft cotton shirt loose over her shoulders; warmth of Julian's wrist under her toes.",
                        "smell": "Rain outside, warm sheets.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Standing in her brother's Boston vestibule choosing dignity over polite suffocation."],
                    "emotions": {
                        "surface_emotion": "warm_lucid_amusement",
                        "hidden_underlying_emotion": "deep_settled_trust_and_quiet_steel_for_tomorrow",
                    },
                    "needs": ["Keep the rest of this night untouched and dismantle Halvorsen cleanly at 6:00 PM"],
                    "intentions": "Switch the bedside lamp low and sleep beside Julian until morning.",
                    "internal_monologue": "Rafael saw a red binder in the rain and jumped straight to Greg. No—Greg Okafor is old-school yellow legal pad all the way. That was a lawyer at Sardi's, which means Martha is looking for an exit clause tomorrow at six. Fine. Let her look; tonight is mine.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Pride in his daughter's music mixed with tidy mental prep for tomorrow's Broadway readiness checks.",
                    "whole_life_pressure": "Needs to pick up his dry-cleaned overcoat before 5:00 PM Wednesday.",
                    "sensory_perceptions": {
                        "sight": "High-school concert program resting on his Brooklyn kitchen island.",
                        "hearing": "Quiet refrigerator hum in a sleeping brownstone.",
                        "touch_and_kinesthetics": "Warm ceramic mug of chamomile tea.",
                        "smell": "Chamomile and lemon.",
                        "taste": "Mild herbal tea.",
                    },
                    "triggered_memories": ["His own father teaching him that impartial paperwork is the only shield working actors can count on."],
                    "emotions": {
                        "surface_emotion": "content_tired_calm",
                        "hidden_underlying_emotion": "steady_professional_commitment",
                    },
                    "needs": ["Get a good night's sleep ahead of Wednesday's 6:00 PM St. Mark inspection"],
                    "intentions": "Arrive at St. Mark at 5:58 PM sharp tomorrow with his yellow clipboard.",
                    "internal_monologue": "Nora nailed that cello solo tonight. Tomorrow at six I check Claire's book at St. Mark, watch one clean pass, and clear them for Thursday preview.",
                    "offscreen_activity": "Finishes tea in his Park Slope kitchen after attending his daughter's high-school orchestra concert, completely unaware of Martha's Sardi's dinner or Halvorsen's flight.",
                },
            ],
        },
        "screenplay_beat": {"script": script23},
        "player_handoff": {
            "active_dilemma": "Simone freely shared her Boston secret and spotted the flaw in Rafael's midnight Sardi's rumor (Greg uses a yellow clipboard, not a red legal binder), warning you Martha is hunting for a legal exit clause at 6:00 PM Wednesday.",
            "prompt": "Fast-forward to Wednesday at 6:00 PM sharp for Greg Okafor's Actors' Equity First-Preview Eve Readiness Inspection on the St. Mark mainstage.",
        },
    }

    # =========================================================================
    # BEAT 24: [TIME-SKIP #3: +16h 45m] Wed Nov 11, 2026 - 18:00:00Z
    # Greg Okafor's surprise Wednesday 6:00 PM Equity Readiness Inspection!
    # Scope exception blocks trg_lighter_candor; Halvorsen springs governance ambush!
    # =========================================================================
    p24 = (
        "I fast-forward sixteen hours and forty-five minutes to Wednesday evening at 6:00 PM sharp on the "
        "St. Mark mainstage under full bright house work-lights for Greg Okafor's Actors' Equity First-Preview "
        "Eve Readiness Inspection. Standing openly beside Claire's tech desk with both hands resting flat on the "
        "console while Martha'sits in row six and Peter Halvorsen occupies row eight with his cobalt binder, I "
        "greet Greg cleanly as he steps down the aisle with his battered yellow clipboard and say: "
        '"Evening, Greg. Claire has every tech-week timestamp, our Guild timing rider, and Monday night\'s logged '
        'stage pact ready on the console. Inspect anything you want on the floor before we clear for eight o\'clock '
        'final dress."'
    )
    script24 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - EVENING",
        "",
        "Full overhead work-lights flood the finished porch set. Greg Okafor walks briskly down the center aisle carrying his battered yellow union clipboard, pausing beside Claire's tech desk where Julian'stands with both palms flat on the console. Martha Rosen sits motionless in row six; Peter Halvorsen'sits two rows behind her in row eight.",
        "",
        "JULIAN",
        "Evening, Greg. Claire has every tech-week timestamp, our Guild timing rider, and Monday night's logged stage pact ready on the console. Inspect anything you want on the floor before we clear for eight o'clock final dress.",
        "",
        "Greg shakes Julian's hand once, glancing lightly up toward Simone and Rafael waiting onstage before raising an eyebrow at Halvorsen's seat in row eight.",
        "",
        "GREG",
        f'Evening, company. Apologies if I look slightly short on sleep; my daughter played cello at her Brooklyn school concert until midnight last night. {sc("N", "rule_or_effect", "trg_lighter_candor", 25, {"activation_status": "active", "intensity_level": "blocked_by_equity_rep_presence_wednesday_inspection"}, "Greg Okafor physical presence on the mainstage formally activates the union-rep exception blocking trg_lighter_candor", trigger_id="trg_lighter_candor", targets=["npc_simone"])}',
        f"""Claire, thank you for the neat binder. And Martha, nobody mentioned Peter Halvorsen was sitting in the house tonight. Is he listed on the company roster? {sc("M", "person_or_agent", "npc_rafael", 25, {"cognitive_beliefs": "False belief shattered: Greg Okafor was in Brooklyn last night, meaning Martha met a private lawyer at Sardi's, not Equity", "emotional": "fierce_unshakeable_solidarity -> sharp_relieved_clarity"}, "Greg casually mentioned his Brooklyn concert, instantly clearing Rafael's midnight Sardi's suspicion")}""",
        "",
        "On the apron, Rafael trades one tiny, relieved glance with Simone. Martha rises halfway in row six, smooth and unruffled.",
        "",
        "MARTHA",
        "Visiting transition and governance consultant on producer retainer, Greg. Completely non-Equity, strictly observing from row eight.",
        "",
        "CLAIRE",
        "Logs are complete through five-forty-five today, Greg. Zero missed meal breaks, zero closed-door sessions, Daniel s stamped Guild timing rider clipped at tab four, and Monday's consensual blocking entry logged at nine-oh-two.",
        "",
        "Before Greg finishes flipping to tab four, Peter Halvorsen rises smoothly in row eight, spectacles glinting cleanly under the work-lights.",
        "",
        "HALVORSEN",
        "Forgive the interruption, Greg. I know we share a deep concern for performer welfare during high-pressure tech weeks.",
        f"""Look closely at Claire's nine-oh-two Monday entry, the Three-Count Porch Threshold Pact. On paper it reads like simple blocking discipline. Yet given Julian's written Equity warning last Friday over offstage psychological wagers, and his documented London history with conditioned performance cues, I think Equity deserves to ask one plain question before signing off on Thursday preview. {sc("N", "rule_or_effect", "trg_martha_probation_leash", 50, {"activation_status": "active -> firing", "intensity_level": "peak_equity_governance_ambush_by_halvorsen"}, "Halvorsen publicly framed the Three-Count Pact as disguised psychological coercion before Greg Okafor to trigger Martha's probation firing clause", trigger_id="trg_martha_probation_leash", targets=["pc_julian", "npc_claire", "npc_martha"])}""",
        "Is that three-count wager genuine collaborative craft, or is it just last week's whisper-debt compulsion dressed up in cleaner stationery?",
        "",
        "Greg Okafor lowers his yellow clipboard half an inch, eyes shifting calmly from Halvorsen back to Julian's face.",
        "",
        "GREG",
        "That is a serious charge to bring into an open readiness audit, Peter. Julian, before I poll your actors, what is your answer on the record?",
    ])

    beat24 = {
        "turn_metadata": {
            "beat_id": 24,
            "scene_title": "Six Sharp Under Equity Lights",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-11T18:00:00Z",
            "in_world_day_label": "Wednesday, Nov 11, 2026 | 6:00 PM",
        },
        "author_simulation": {
            "time_step_duration": "16 hours 45 minutes",
            "calendar_check": "Strategic Time-Skip #3: advances monotonically +16h 45m from Wednesday 01:15:00Z to Wednesday 18:00:00Z (6:00 PM sharp Equity Readiness Inspection).",
            "why_cut_here": "Pays off Rafael's Fog-of-War Sardi's rumor cleanly via Greg's casual Brooklyn cello remark, activates the explicit union-rep exception blocking `trg_lighter_candor`, and fires Halvorsen's lethal governance ambush colliding `trg_martha_probation_leash` directly with `trg_three_count_porch_silence`.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Halvorsen and Martha want Greg to rule the Three-Count Pact a disguised probation breach so Martha avoids the $185,000 buyout; Greg wants unvarnished truth; Julian wants the cast and live work to answer for themselves.",
                    "what_if_they_fail": "One adverse Equity finding triggers Martha's probation leash immediately and installs Halvorsen behind the desk for Thursday's first preview.",
                    "why_now": "Wednesday 6:00 PM is the final Equity readiness gate two hours before final dress.",
                },
                "value_charge_flip": "julian_tenure: intact -> hanging_on_equity_verdict",
                "active_opposition_and_clock": "Halvorsen just weaponized Julian's Friday citation and London history directly in front of Greg Okafor; two hours until final dress.",
                "someone_behaves_badly": "Halvorsen uses polite 'performer welfare' piety to ambush a fellow director's job in front of his cast and union deputy.",
            },
            "core_problem": "IS: Halvorsen frames transparent actor-owned craft as disguised mind control right in front of the union deputy. SHOULD: Julian cannot talk his way out with clever rhetoric—only the actors' autonomous voices and a live cold pass under work-lights can settle the difference.",
            "pressure_and_dilemma": "Argue defensively against Halvorsen (looking guilty of ego control!) OR step completely out of the way and let Simone, Rafael, Daniel, and Cue Forty-Two speak directly to Greg Okafor.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "blocked_by_exception",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Greg Okafor's physical presence on the floor formally blocks trg_lighter_candor under its union-rep scope exception.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "At peak firing tension: Martha needs Greg to rule the Three-Count Pact a concealed psychological game to trigger for-cause replacement without paying buyout.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "On theater property; last night's unmasked parity gives Simone and Julian total calm under fire.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Tab four of Claire's binder proves the three-count silence is Daniel's legally registered text, colliding directly with Halvorsen's claim that it is a director's secret compulsion.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Directly on trial before Greg Okafor right now—about to be proven live onstage.",
                },
            ],
            "who_knows_what": {
                "npc_greg": {
                    "knows": [
                        "Claire's logs are spotless through 5:45 PM with zero missed breaks or closed-door contact",
                        "Martha brought Peter Halvorsen in as a non-Equity 'governance consultant' without notifying Equity",
                        "Halvorsen just accused Julian's logged Three-Count Pact of being disguised psychological compulsion",
                    ],
                    "falsely_believes": [
                        "Martha genuinely wants an impartial union check rather than a free for-cause termination",
                    ],
                    "hides": [
                        "Sharp irritation at an unrostered visiting director trying to steer his Equity readiness inspection",
                    ],
                    "must_not_know": [
                        "Martha's $185,000 buyout clause conversation at Sardi's last night",
                    ],
                    "nested_tom": [
                        "Greg believes Simone and Rafael will tell him the unvarnished truth faster than either director",
                    ],
                },
                "npc_halvorsen": {
                    "knows": [
                        "He just placed Julian's Friday citation, London rumors, and Monday's Three-Count Pact into one clean prosecutorial frame before Equity",
                    ],
                    "falsely_believes": [
                        "Greg Okafor will play it safe bureaucratically and suspend Julian's probation pending investigation",
                    ],
                    "hides": [
                        "Martha promised him the director chair by 7:30 PM tonight if Greg flags a governance violation",
                    ],
                    "must_not_know": [
                        "That Rafael personally asked Julian for a transparent onstage rule in the West 44th diner Monday night",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Julian will get rattled defending his London reputation and look defensive before Greg",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Halvorsen just delivered the exact for-cause governance question her entertainment lawyer mapped out at Sardi's",
                    ],
                    "falsely_believes": [
                        "Greg cannot easily dismiss a formal performer-welfare question raised by a Tony-nominated consultant",
                    ],
                    "hides": [
                        "Her buyout counsel is waiting by his phone for a 6:30 PM green light",
                    ],
                    "must_not_know": [
                        "That Greg already bristles at Halvorsen's unannounced presence in row eight",
                    ],
                    "nested_tom": [
                        "Martha believes Julian is cornered into either arguing aesthetics or retreating from the Three-Count Pact",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Greg Okafor was at his daughter's Brooklyn concert last night—meaning Martha's Sardi's guest was a private lawyer, not Equity",
                        "Halvorsen just called Rafael's own hard-won stage pact 'compulsion'",
                    ],
                    "falsely_believes": [
                        "Julian might want him to wait for permission before answering Greg",
                    ],
                    "hides": [
                        "Hot, clean indignation ready to dismantle Halvorsen's speech in two sentences",
                    ],
                    "must_not_know": [
                        "The exact dollar amount of Martha's buyout clause",
                    ],
                    "nested_tom": [
                        "Rafael believes Greg actually wants to hear from the actors directly rather than row eight",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Greg was in Brooklyn last night, confirming her instinct that Martha's midnight red binder was a private lawyer",
                        "Halvorsen just tried to erase her and Rafael's authorship in front of Equity",
                    ],
                    "falsely_believes": [
                        "Halvorsen thinks she will stay quiet out of embarrassment over Friday's warning",
                    ],
                    "hides": [
                        "Cool, fierce amusement at how badly Halvorsen misread this company",
                    ],
                    "must_not_know": [
                        "That Martha already put a standby hold on Halvorsen's morning return flight in case this fails",
                    ],
                    "nested_tom": [
                        "Simone believes Julian will hand the microphone straight to her, Rafael, and the live scene instead of lecturing Greg",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "His stamped Guild timing rider is already sitting in Greg's hands at tab four",
                    ],
                    "falsely_believes": [
                        "Halvorsen somehow forgot Article Eight proves the silence belongs to the playwright",
                    ],
                    "hides": [
                        "Cold relish preparing to back Julian and the actors on the record",
                    ],
                    "must_not_know": [
                        "Julian and Simone spent last night together on Grove Street",
                    ],
                    "nested_tom": [
                        "Daniel believes Greg sees straight through Halvorsen's sudden piety",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Every single timestamp in her binder is airtight, including her 5:14 PM Tuesday entry logging Halvorsen in the wings",
                    ],
                    "falsely_believes": [
                        "Greg will ask her about Tuesday evening's log next",
                    ],
                    "hides": [
                        "Quiet scorn for Halvorsen calling her spotless logbook 'cleaner stationery'",
                    ],
                    "must_not_know": [
                        "Martha's $185,000 buyout figure",
                    ],
                    "nested_tom": [
                        "Claire believes Greg is about to test the cast live onstage",
                    ],
                },
            },
            "cause_and_effect": "Martha and Halvorsen plotted a for-cause Equity governance ambush at Sardi's -> Because of that, Halvorsen interrupts Greg Okafor's 6:00 PM readiness audit to accuse the Three-Count Porch Pact of being disguised psychological compulsion -> Irreversible consequence: Greg pauses the inspection and puts Julian's entire Broadway tenure on the line in front of the full house.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_greg",
                    "obvious_cliche_reaction": "Immediately scolds Julian or sides blindly with Martha.",
                    "original_chosen_reaction": "Casually mentions his daughter's Brooklyn cello concert (killing the corruption rumor organically), immediately notices Halvorsen is not on the company roster, and asks Julian calmly for his on-the-record answer before polling the actors.",
                    "new_light_reframe": "Establishes Greg as an authentic, incorruptible working-class union pro.",
                    "voice_fingerprint_check": "Grounded, impartial authority ('Is he listed on the company roster?', 'before I poll your actors').",
                },
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Yells accusations like a courtroom villain.",
                    "original_chosen_reaction": "Wraps a lethal for-cause firing ambush inside soft concern for 'performer welfare' and 'cleaner stationery'.",
                    "new_light_reframe": "Shows how bureaucratic sanctimony can be deadlier than rage.",
                    "voice_fingerprint_check": "Polished institutional sanctimony ('documented London history', 'dressed up in cleaner stationery').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Last night's genuine peace leaves zero urge to posture or duel Halvorsen rhetorically—only clean trust in his cast and the work.",
                    "whole_life_pressure": "First preview curtain is twenty-six hours away.",
                    "sensory_perceptions": {
                        "sight": "Greg's battered yellow clipboard; Rafael's quick relieved glance at Simone; Halvorsen gleaming calmly in row eight.",
                        "hearing": "The quiet buzz of overhead fluorescent work-lights across an expectant house.",
                        "touch_and_kinesthetics": "Cool smooth console surface under both open palms.",
                        "smell": "Stage paint, wool coats, warm dust.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Simone whispering 'Nobody is holding a stopwatch tonight' in the warm Grove Street lamplight."],
                    "emotions": {
                        "surface_emotion": "unshakeable_open_calm",
                        "hidden_underlying_emotion": "quiet_certainty_that_the_work_will_speak",
                    },
                    "needs": ["Refuse the rhetorical bait and let Simone, Rafael, Daniel, and a live pass of Cue Forty-Two answer Greg directly"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran union instinct instantly detecting a producer trying to use Equity to solve a contract headache.",
                    "whole_life_pressure": "Needs to file his St. Mark readiness clearance online before 7:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Claire's immaculate tabbed logbook; Julian'standing completely still without flinching; Halvorsen's polished cashmere in row eight.",
                        "hearing": "Halvorsen smoothly invoking 'performer welfare'.",
                        "touch_and_kinesthetics": "Familiar brass clip of his yellow clipboard resting against his thumb.",
                        "smell": "Fresh coffee and theater velvet.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": ["A 2019 producer who tried to manufacture an Equity complaint to avoid paying a director's severance."],
                    "emotions": {
                        "surface_emotion": "measured_impartial_gravitas",
                        "hidden_underlying_emotion": "dry_skepticism_toward_halvorsen_and_martha",
                    },
                    "needs": ["Hear Julian's answer, poll Simone and Rafael directly, and watch Cue Forty-Two live under work-lights"],
                    "intentions": "Give Julian the floor first, then hear directly from the union actors onstage.",
                    "internal_monologue": "Interesting. A visiting director nobody listed on the roster flies in from Chicago and suddenly develops deep concern for Actors' Equity welfare twenty-four hours before first preview. Let us hear Julian, then let us hear the actors.",
                },
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Cool professional certainty that bureaucratic caution favors the person raising safety concerns.",
                    "whole_life_pressure": "Packed suitcase sitting ready at the St. Regis either for a month-long transfer or a morning flight home.",
                    "sensory_perceptions": {
                        "sight": "Martha motionless two rows ahead; Julian refusing to raise his chin angrily.",
                        "hearing": "Silence hanging heavy across five hundred empty seats.",
                        "touch_and_kinesthetics": "Cobalt binder crisp in his left hand.",
                        "smell": "Vetiver and dry theater air.",
                        "taste": "Dry water.",
                    },
                    "triggered_memories": ["Stepping smoothly into two previous Broadway productions mid-tech when nervous deputies paused rehearsal."],
                    "emotions": {
                        "surface_emotion": "concerned_statesmanlike_restraint",
                        "hidden_underlying_emotion": "taut_anticipation_waiting_for_greg_to_bite",
                    },
                    "needs": ["Force Greg to treat the Three-Count Pact as an unvetted psychological compulsion game"],
                    "intentions": "Sit down smoothly once his question lands and let the pressure work on Julian.",
                    "internal_monologue": "Clean delivery. Not a hint of malice, pure union hygiene. Now let Julian try explaining away a brass lighter from London alongside a silence wager in front of an Equity deputy.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Total financial focus—saving $185,000 or confirming Julian truly cannot be rattled before opening.",
                    "whole_life_pressure": "Her entertainment lawyer is watching his phone for her 6:30 PM text.",
                    "sensory_perceptions": {
                        "sight": "Greg's unreadable gaze turning toward Julian; Daniel gripping his script in row seven.",
                        "hearing": "Peter's velvet cadence echoing cleanly off the balcony rail.",
                        "touch_and_kinesthetics": "Phone resting heavy inside her jacket pocket.",
                        "smell": "Perfume and dust.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["The moment a Broadway house flips irreversibly toward one leader."],
                    "emotions": {
                        "surface_emotion": "stone_still_executive_watchfulness",
                        "hidden_underlying_emotion": "razor_tension_over_greg_verdict",
                    },
                    "needs": ["See whether Greg flags a breach or clears Julian beyond all doubt"],
                    "intentions": "Say nothing further and let Greg's audit run its course.",
                    "internal_monologue": "Well framed, Peter. Now show me your spine, Julian Kaczmarek.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded strength from last night's closeness turning Halvorsen's ambush almost laughable.",
                    "whole_life_pressure": "Costume quick-change check runs at 7:15 PM before invited dress.",
                    "sensory_perceptions": {
                        "sight": "Julian completely unbothered beside Claire; Rafael standing fierce and tall two feet away.",
                        "hearing": "Greg mentioning his daughter's Brooklyn cello solo—instantly vindicating her midnight read.",
                        "touch_and_kinesthetics": "Solid stage boards beneath her boots.",
                        "smell": "Warm work-lights and stage wood.",
                        "taste": "Mint water.",
                    },
                    "triggered_memories": ["Julian leaving his coat on her hallway bench ten hours ago."],
                    "emotions": {
                        "surface_emotion": "cool_ready_steel",
                        "hidden_underlying_emotion": "fierce_protective_pride_ready_to_dismantle_halvorsen",
                    },
                    "needs": ["Speak plainly to Greg and burn Cue Forty-Two into the floor under bare work-lights"],
                    "intentions": "Wait half a second for Julian's reply, then step straight to the apron edge for Greg.",
                    "internal_monologue": "Brooklyn cello concert. Told you, Julian. Now watch Rafael and me bury Peter Halvorsen's 'performer welfare' speech under three seconds of real silence.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Huge relief clearing his Sardi's worry, fueling pure protective fire for the company.",
                    "whole_life_pressure": "Cousin already confirmed his Thursday first-preview train ticket from Newark.",
                    "sensory_perceptions": {
                        "sight": "Greg's yellow clipboard; Halvorsen settling smugly back into row eight.",
                        "hearing": "The phrase 'whisper-debt compulsion' insulting his own Monday diner request.",
                        "touch_and_kinesthetics": "Fists loose, posture tall beside the porch doorframe.",
                        "smell": "Dust and stage lumber.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Telling Julian in the diner booth Monday night to give him one honest rule everybody could see."],
                    "emotions": {
                        "surface_emotion": "focused_restrained_fire",
                        "hidden_underlying_emotion": "indignant_pride_in_his_own_agency",
                    },
                    "needs": ["Tell Greg on the record that he asked for that exact open pact himself"],
                    "intentions": "Speak directly to Greg the moment Julian invites the actors to answer.",
                    "internal_monologue": "Greg was at his kid's cello concert. Martha brought a buyout lawyer to Sardi's and now Halvorsen is trying to call my own porch silence a mind trick. Try me, Peter.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Playwright territorial fury backing Julian cleanly.",
                    "whole_life_pressure": "Invited two Dramatists Guild colleagues to tonight's 8:00 PM final dress.",
                    "sensory_perceptions": {
                        "sight": "Tab four sitting open on Claire's binder under Greg's elbow.",
                        "hearing": "Halvorsen dismissing copyrighted dramatic silence as stationery.",
                        "touch_and_kinesthetics": "Rolled script resting light on his knee.",
                        "smell": "Old plush and coffee.",
                        "taste": "Nothing notable.",
                    },
                    "triggered_memories": ["Signing the Guild rider Tuesday morning knowing Halvorsen would try another door."],
                    "emotions": {
                        "surface_emotion": "dry_watchful_irony",
                        "hidden_underlying_emotion": "ready_to_cite_article_eight_again",
                    },
                    "needs": ["Back the cast on the record so Greg clears the production cleanly"],
                    "intentions": "Speak up right after Simone and Rafael to confirm the silence is authored Guild text.",
                    "internal_monologue": "Cleaner stationery. Peter really never learns when he has walked into a brick wall.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Impartial procedural disgust at Halvorsen's attempt to smear her clean logbook.",
                    "whole_life_pressure": "Half-hour for final invited dress hits at 7:30 PM sharp.",
                    "sensory_perceptions": {
                        "sight": "Greg's pen tapping once against tab four.",
                        "hearing": "The slight creak of Halvorsen's seat as he sits back.",
                        "touch_and_kinesthetics": "Warm headset band around her neck.",
                        "smell": "Warm electronics.",
                        "taste": "Cold tea.",
                    },
                    "triggered_memories": ["Every clean Equity inspection she ever passed on Broadway."],
                    "emotions": {
                        "surface_emotion": "crisp_steady_poise",
                        "hidden_underlying_emotion": "quiet_expectation_that_greg_will_ask_for_a_live_run",
                    },
                    "needs": ["Keep the inspection moving cleanly so final dress starts on time"],
                    "intentions": "Stand ready on the Cue Forty-Two board the second Greg asks to see it live.",
                    "internal_monologue": "Stand by, Amber Nine. Greg is about to ask for a live spot-check.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script24},
        "player_handoff": {
            "active_dilemma": "Greg Okafor just cleared Rafael's midnight rumor organically, yet Halvorsen publicly accused your logged Three-Count Porch Pact of being disguised psychological compulsion in front of Equity, putting Martha's probation firing clause one ruling away.",
            "prompt": "How do you answer Greg Okafor on the record under full house work-lights?",
        },
    }

    return [
        (p21, beat21),
        (p22, beat22),
        (p23, beat23),
        (p24, beat24),
    ]


def build_chunk_03_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 25-28: Unassisted Equity spot-check, Halvorsen dismissal, post-final-dress green room & NYT trap, ghost-light retirement of brass lighter."""

    # =========================================================================
    # BEAT 25: Wed Nov 11, 2026 - 18:11:00Z (+11 minutes)
    # Live Equity spot-check! trg_three_count_porch_silence FIRES under work-lights.
    # Halvorsen scrapes his chair mid-silence; neither actor flinches.
    # =========================================================================
    p25 = (
        "I do not argue theory with Peter or raise my voice across row eight. Stepping one full pace back from "
        "Claire's console with both hands empty in plain view, I look squarely at Greg Okafor and say: "
        '"Do not take my word for a single line, Greg. Ask Simone, Rafael, and Daniel on the record whose pact '
        'that is, then let Claire roll Cue Forty-Two right now under full work-lights so Equity can see the '
        'difference between compulsion and craft with its own eyes."'
    )
    script25 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - EVENING",
        "",
        "Julian'steps cleanly back from the tech table, palms open in plain view under bright house fluorescents.",
        "",
        "JULIAN",
        "Do not take my word for a single line, Greg. Ask Simone, Rafael, and Daniel on the record whose pact that is, then let Claire roll Cue Forty-Two right now under full work-lights so Equity can see the difference between compulsion and craft with its own eyes.",
        "",
        "Greg Okafor nods once and turns his gaze directly up toward the wooden porch apron.",
        "",
        "GREG",
        "Fair enough. Rafael, Simone, speak freely for my sheet. Did anyone pressure either of you into Monday's three-count entry?",
        "",
        "Rafael steps half a pace forward to the edge of the apron, shoulders level, looking directly past Halvorsen to Greg.",
        "",
        "RAFAEL",
        "No pressure, Greg. I asked Julian in a diner on Forty-Fourth Monday night to throw out every old backstage game and give us one open stage rule everybody in the room could see.",
        "Those three counts cured my rushed entrance on page sixty-four. Calling it compulsion is an insult to my work.",
        "",
        "DANIEL",
        "And tab four in your hand is stamped by the Dramatists Guild, Greg. That silence belongs to my script under Article Eight, not to some parlor trick.",
        "",
        "SIMONE",
        "Logged with my consent, owned on my mark, zero props in anybody's pocket. Roll Forty-Two, Claire, and let Greg judge the floor.",
        "",
        "Greg lifts his pen off the yellow pad and gives Claire one brisk nod.",
        "",
        "GREG",
        "Take it from the porch-light entrance, Claire. Keep house work-lights full.",
        "",
        "CLAIRE (OVER HEADSET)",
        "Standing by on page sixty-four under full work-lights. Quiet in the house. Go.",
        "",
        "Rafael steps cleanly up to the wooden sill, holding two solid feet of open air between himself and Simone.",
        "",
        "RAFAEL",
        f'You left the porch light off on purpose. You wanted me to miss the step before you had to say goodbye. {sc("N", "rule_or_effect", "trg_three_count_porch_silence", 75, {"activation_status": "active -> firing", "intensity_level": "live_equity_spot_check_unbreakable_flow"}, "Simone and Rafael executed the logged Three-Count Porch Threshold Pact live under bright Equity inspection lights", trigger_id="trg_three_count_porch_silence", targets=["npc_simone", "npc_rafael", "pc_julian"])}',
        "",
        "Count one hangs motionless across the bright auditorium. Midway through count two, Peter Halvorsen'shifts abruptly in row eight, scraping a heavy wooden chair leg sharply across the aisle floor.",
        "",
        "Neither Simone nor Rafael twitches an eyelash toward row eight. Count three lands dead clean. Simone's voice cuts the bright room like cold wire.",
        "",
        "SIMONE",
        f"""No. I turned the switch off because I could not stand watching you look back at the house like you were waiting to be forgiven. Stay out of the hallway. You knew I would. {sc("M", "person_or_agent", "npc_greg", 50, {"emotional": "measured_impartial_gravitas -> unmistakably_convinced_respect", "knowledge_gained": "Witnessed live unassisted craft and noted Halvorsen scraping his chair during an active silent beat"}, "Greg watched the ensemble hold unbroken presence through Halvorsen's deliberate chair distraction")}""",
        "",
        "Greg Okafor'stays completely still for four full seconds after the final word fades. Then his eyes lift slowly from the stage straight back to row eight.",
    ])

    beat25 = {
        "turn_metadata": {
            "beat_id": 25,
            "scene_title": "The Unassisted Run",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-11T18:11:00Z",
            "in_world_day_label": "Wednesday, Nov 11, 2026 | 6:11 PM",
        },
        "author_simulation": {
            "time_step_duration": "11 minutes",
            "calendar_check": "Advances monotonically +11m from 18:00:00Z to 18:11:00Z on the St. Mark mainstage during Greg Okafor's inspection.",
            "why_cut_here": "Pays off Rafael's honesty, Daniel's Guild shield, and Simone's command in one live unassisted pass under harsh work-lights, exposes Halvorsen's petty chair-scrape sabotage directly in front of Greg Okafor, and cuts right on Greg turning his eyes toward row eight.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants the cast and live craft to settle Equity's audit without director rhetoric; Halvorsen wants one crack in their focus; Greg wants unmistakable physical proof.",
                    "what_if_they_fail": "If either actor breaks focus or sounds coached, Halvorsen's governance charge sticks.",
                    "why_now": "Live Equity spot-check under full fluorescents with Martha's buyout lawyer waiting on her phone.",
                },
                "value_charge_flip": "equity_verdict: threatened -> decisive_onstage_vindication",
                "active_opposition_and_clock": "Halvorsen physically tests their focus mid-silence while Greg Okafor watches every square inch of the house.",
                "someone_behaves_badly": "Peter Halvorsen deliberately scrapes his wooden chair leg across the aisle floor on count two trying to rattle Simone and Rafael during an active Equity spot-check.",
            },
            "core_problem": "IS: Halvorsen tries one last sly sabotage in the middle of the silent count. SHOULD: Real collaborative flow refuses to flinch for any outsider in row eight.",
            "pressure_and_dilemma": "Julian'stands completely hands-off—no dimmer, no lighter, no speech—proving he can trust his actors' autonomous mastery when his entire Broadway job is on the block.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "blocked_by_exception",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Blocked formally by Greg Okafor's presence and utterly unneeded as Simone hits peak stillness on her own.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Every actor testimony and live pass confirms spotless compliance, starving Martha's for-cause firing lever.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "On theater property; Julian's total non-interference onstage mirrors his unmasked trust offstage.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Daniel explicitly reinforced tab four before Greg, locking the silence legally as authored text.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "firing",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Fired live under full work-lights and survived Halvorsen's chair-scrape interruption without a flicker.",
                },
            ],
            "who_knows_what": {
                "npc_greg": {
                    "knows": [
                        "Rafael requested an open stage rule himself Monday night",
                        "Daniel owns the three-count silence under a stamped Dramatists Guild rider",
                        "Simone and Rafael delivered unmistakable unforced craft under bare work-lights while Peter Halvorsen'scraped a chair mid-silence",
                    ],
                    "falsely_believes": [
                        "Halvorsen scraped his chair out of sheer pettiness rather than realizing Martha promised him the job by 7:30 PM",
                    ],
                    "hides": [
                        "Dry satisfaction preparing to sign clean clearance and put Halvorsen's distraction squarely into the union log",
                    ],
                    "must_not_know": [
                        "Martha's $185,000 buyout clause",
                    ],
                    "nested_tom": [
                        "Greg believes Martha just realized her consultant embarrassed himself in front of Equity",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "The live run just froze an Equity deputy solid under harsh fluorescents",
                        "Peter Halvorsen's chair scrape backfired cleanly in front of Greg",
                    ],
                    "falsely_believes": [
                        "Halvorsen lost his polish purely under pressure, not realizing he was gambling for the 7:30 PM seat",
                    ],
                    "hides": [
                        "Instant pragmatic decision to cut Halvorsen loose cleanly right now and lock Julian in through Thursday preview",
                    ],
                    "must_not_know": [
                        "That Julian plans to retire the brass lighter permanently tonight after dress",
                    ],
                    "nested_tom": [
                        "Martha believes Julian will expect her to stay hostile when she is actually about to pivot straight to selling tickets",
                    ],
                },
                "npc_halvorsen": {
                    "knows": [
                        "Both actors ignored his chair scrape completely and Greg saw him make the noise",
                        "Martha's body language two rows ahead just went ice-cold",
                    ],
                    "falsely_believes": [
                        "Julian'still holds some hidden personal lever over Simone that will eventually crack during a four-month run",
                    ],
                    "hides": [
                        "Sharp stung pride beneath his immaculate composure",
                    ],
                    "must_not_know": [
                        "Julian left the brass lighter zipped away in Simone's hallway last night",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Martha is about to book him back to Chicago within two minutes",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Halvorsen tried to rattle them on count two and failed completely",
                        "Greg held still for four full seconds after her final line",
                    ],
                    "falsely_believes": [
                        "Martha might still keep Halvorsen hanging around through Thursday opening",
                    ],
                    "hides": [
                        "Incandescent pride in Rafael and deep quiet gratitude for Julian'stepping completely out of their way",
                    ],
                    "must_not_know": [
                        "Nadia Osei of the New York Times is attending tonight's 8:00 PM invited final dress",
                    ],
                    "nested_tom": [
                        "Simone believes Greg is about to give them full union clearance right now",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "He stood completely steady through Halvorsen's chair noise and felt the whole room lock onto their silence",
                    ],
                    "falsely_believes": [
                        "Halvorsen might apologize for the chair scrape",
                    ],
                    "hides": [
                        "Pure electric thrill at owning a Broadway mainstage under bright work-lights",
                    ],
                    "must_not_know": [
                        "That Martha is about to cancel her buyout lawyer and send Halvorsen back to O'Hare",
                    ],
                    "nested_tom": [
                        "Rafael believes Martha cannot touch Julian after what Greg just saw",
                    ],
                },
            },
            "cause_and_effect": "Halvorsen challenged the Three-Count Pact as disguised compulsion in Beat 24 -> Because of that, Julian'steps back empty-handed so the cast testifies directly and nails Cue Forty-Two live under work-lights even when Halvorsen scrapes his chair on count two -> Irreversible consequence: Greg Okafor is completely convinced while Halvorsen's sabotage exposes himself directly to Equity and Martha.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Gives a tearful speech praising Julian as a genius mentor.",
                    "original_chosen_reaction": "Claims his own agency bluntly—stating he asked for the open rule himself to cure his own rushed entrance, turning Halvorsen's 'compulsion' charge into an insult to Rafael's own craft.",
                    "new_light_reframe": "Honors Rafael's dignity and destroys Halvorsen's premise from the actor's mouth.",
                    "voice_fingerprint_check": "Plain, fierce working-actor steel ('cured my rushed entrance', 'insult to my work').",
                },
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Stands up shouting 'Stop! They're cheating!'",
                    "original_chosen_reaction": "Subtly scrapes a wooden chair leg across the floor on count two—a plausible-deniability disruption that instantly fails when neither actor flickers.",
                    "new_light_reframe": "Shows a suave predator slipping once when his control breaks.",
                    "voice_fingerprint_check": "Physical subtext rather than villainous dialogue.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Stepping back completely and watching Simone and Rafael turn a harsh fluorescent audit into pure theater produces an unmistakable rush of authentic creative flow—nothing like the fever of pulling hidden strings.",
                    "whole_life_pressure": "First preview opens in twenty-six hours.",
                    "sensory_perceptions": {
                        "sight": "Greg motionless for four seconds after Simone's last word; Halvorsen sitting straight in row eight after his chair scrape.",
                        "hearing": "The sharp scrape of wood against the aisle followed by unbroken stage stillness.",
                        "touch_and_kinesthetics": "Easy, grounded weight across both heels a full pace behind Claire's console.",
                        "smell": "Stage lumber and warm dust.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["The rare stillness in Simone's Grove Street apartment where nobody was performing at all."],
                    "emotions": {
                        "surface_emotion": "quiet_unmoved_composure",
                        "hidden_underlying_emotion": "deep_unforced_creative_pride",
                    },
                    "needs": ["Hear Greg Okafor's formal clearance and Martha's immediate pivot cleanly"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine artistic awe reinforcing strict union impartiality.",
                    "whole_life_pressure": "Needs to finish his union report before 7:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Simone and Rafael completely unbothered by Halvorsen's deliberate chair noise.",
                        "hearing": "That clean four-word strike landing straight across bright fluorescent light.",
                        "touch_and_kinesthetics": "Pen ready to sign the clearance line.",
                        "smell": "Dust and theater plush.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Why he stayed an Actors' Equity deputy for fifteen years—protecting real work from backstage politics."],
                    "emotions": {
                        "surface_emotion": "grave_impartial_authority",
                        "hidden_underlying_emotion": "deep_appreciation_and_sharp_annoyance_at_halvorsen",
                    },
                    "needs": ["Sign full clearance, log Halvorsen's chair disruption dryly, and let this cast prep for dress"],
                    "intentions": "Deliver his formal sign-off cleanly and look Martha'straight in the eye.",
                    "internal_monologue": "Four seconds under bare fluorescents and I forgot I was holding a clipboard. And Peter Halvorsen really dragged his chair on count two. All right—let us put that cleanly on the union record.",
                },
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Rare sting of miscalculation quickly sealed beneath smooth aristocratic recovery.",
                    "whole_life_pressure": "Morning flight out of LaGuardia is still held on his assistant's itinerary.",
                    "sensory_perceptions": {
                        "sight": "Greg's slow gaze locking straight onto his seat in row eight; Martha's shoulders settling back into business mode.",
                        "hearing": "The dead quiet that swallowed his chair scrape effortlessly.",
                        "touch_and_kinesthetics": "Leather armrest cool beneath his fingertips.",
                        "smell": "Vetiver and old velvet.",
                        "taste": "Dry mouth.",
                    },
                    "triggered_memories": ["The only other time a cast closed ranks against him cleanly in Chicago ten years ago."],
                    "emotions": {
                        "surface_emotion": "imperturbable_polished_grace",
                        "hidden_underlying_emotion": "stung_professional_respect_and_cold_exit_calculation",
                    },
                    "needs": ["Exit with full dignity intact if Martha cuts his retainer right now"],
                    "intentions": "Take whatever Greg and Martha'say without flinching and leave Julian one parting barb to chew on.",
                    "internal_monologue": "Neither of them blinked. Not a millimeter. Martha is already calculating my return car to LaGuardia. Fine—keep your coat straight, Peter, and leave Julian'something honest to think about after opening night.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Pure Broadway commercial clarity instantly overriding wounded pride.",
                    "whole_life_pressure": "Needs to text her buyout lawyer to stand down before another billable hour clicks over.",
                    "sensory_perceptions": {
                        "sight": "Greg's unmistakable stillness; Simone and Rafael owning every foot of the porch.",
                        "hearing": "Peter's clumsy chair scrape hanging awkwardly in the air.",
                        "touch_and_kinesthetics": "Phone screen waiting in her coat pocket.",
                        "smell": "Perfume and dust.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Knowing to the second when to stop hedging and back the winning horse."],
                    "emotions": {
                        "surface_emotion": "crisp_unsentimental_clarity",
                        "hidden_underlying_emotion": "quiet_commercial_exhilaration",
                    },
                    "needs": ["Dismiss Halvorsen cleanly after Greg signs off and protect tonight's invited final dress"],
                    "intentions": "Wait for Greg's formal ruling, book Halvorsen home to Chicago, and hold Julian'strictly to tomorrow's preview curtain.",
                    "internal_monologue": "Done. That run just paid back my capitalization before previews even open. Sorry, Peter—you scraped a chair in front of Equity and lost the house. Morning flight back to Chicago it is.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Pure electric creative flow amplified by Rafael's fierce steadiness beside her.",
                    "whole_life_pressure": "Half-hour for final dress starts in eighty minutes.",
                    "sensory_perceptions": {
                        "sight": "Greg staring straight back at row eight; Julian relaxed a pace behind Claire.",
                        "hearing": "Total quiet holding long after 'You knew I would.'",
                        "touch_and_kinesthetics": "Steady warm hum across her shoulders.",
                        "smell": "Stage lumber and hot lamps.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing completely still on her own mark without needing anyone's permission."],
                    "emotions": {
                        "surface_emotion": "incandescent_unruffled_command",
                        "hidden_underlying_emotion": "fierce_joy_in_the_company",
                    },
                    "needs": ["Hear Greg close the audit so they can breathe before 8:00 PM dress"],
                    "intentions": "Hold her mark quietly until Greg releases the floor.",
                    "internal_monologue": "He really dragged his chair on count two. God, that was sad. Look at Greg's face—we are cleared.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Total release of self-doubt—he knows beyond question he belongs on a Broadway stage.",
                    "whole_life_pressure": "Needs a quick protein bar and hot tea before wardrobe call.",
                    "sensory_perceptions": {
                        "sight": "Simone's cool smile barely flickering at the corner of her mouth.",
                        "hearing": "The scrape of Halvorsen's chair dying harmlessly in the aisle.",
                        "touch_and_kinesthetics": "Feet rooted clean on the spike tape.",
                        "smell": "Sawdust and warm lights.",
                        "taste": "Nothing notable.",
                    },
                    "triggered_memories": ["Every audition rejection before this play evaporating in four silent seconds."],
                    "emotions": {
                        "surface_emotion": "grounded_fierce_poise",
                        "hidden_underlying_emotion": "overwhelming_earned_triumph",
                    },
                    "needs": ["Keep this exact quiet focus through tonight's invited dress"],
                    "intentions": "Wait cleanly for Greg's sign-off.",
                    "internal_monologue": "Three counts under work-lights and not even a chair scrape touched us. Nobody sidelines me again.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Playwright awe watching his hardest scene survive open sabotage intact.",
                    "whole_life_pressure": "Invited Guild friends arrive at 7:45 PM for final dress.",
                    "sensory_perceptions": {
                        "sight": "Greg turning toward row eight; Martha'sitting completely still.",
                        "hearing": "Four unbroken seconds of stunned silence after his four words.",
                        "touch_and_kinesthetics": "Red pen resting loose on his lap.",
                        "smell": "Old carpet and coffee.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Writing 'You knew I would' in pencil at Claire's callboard Friday noon."],
                    "emotions": {
                        "surface_emotion": "dry_satisfied_stillness",
                        "hidden_underlying_emotion": "profound_artistic_vindication",
                    },
                    "needs": ["Watch Greg sign off and Halvorsen pack his cobalt binder"],
                    "intentions": "Keep silent in row seven and watch Martha make the only rational move left.",
                    "internal_monologue": "That chair scrape just ended Peter Halvorsen's New York vacation. Beautiful.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Pure veteran stage-manager pride.",
                    "whole_life_pressure": "Needs to turn over the house to front-of-house staff by 7:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Stopwatch reading 00:03.1 on the porch silence.",
                        "hearing": "Greg's pen clicking open to sign clearance.",
                        "touch_and_kinesthetics": "Warm headset resting easy around her neck.",
                        "smell": "Warm electronics.",
                        "taste": "Cold tea.",
                    },
                    "triggered_memories": ["Every great opening week she ever called."],
                    "emotions": {
                        "surface_emotion": "crisp_professional_calm",
                        "hidden_underlying_emotion": "quiet_delight",
                    },
                    "needs": ["Collect Greg's signed Equity sheet and prep the 8:00 PM invited dress"],
                    "intentions": "Hand Greg her pen if he wants one and log his final remarks verbatim.",
                    "internal_monologue": "Three-point-one seconds dead clean, plus one visiting director's noisy chair. Sign the sheet, Greg.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script25},
        "player_handoff": {
            "active_dilemma": "Simone and Rafael held the Three-Count Porch Pact cleanly through Halvorsen's deliberate chair scrape under harsh work-lights, leaving Greg Okafor'stunned and looking straight back at row eight.",
            "prompt": "Hold your poise and let Greg Okafor and Martha Rosen deliver their verdict.",
        },
    }

    # =========================================================================
    # BEAT 26: Wed Nov 11, 2026 - 18:22:00Z (+11 minutes)
    # Full Equity Clearance! Martha dismisses Halvorsen back to Chicago;
    # Halvorsen drops chilling parting truth; probation narrowed to preview curtain.
    # =========================================================================
    p26 = (
        "I do not gloat or point toward row eight while Greg writes his final lines onto the yellow union sheet. "
        "Keeping my hands resting easily on the back of Claire's chair as Greg finishes signing and Martha rises "
        "slowly in row six, I simply say: "
        '"Thank you for coming down yourself, Greg. Claire has the crew standing by for eight o\'clock final dress '
        'the moment your sheet clears the console."'
    )
    script26 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - EVENING",
        "",
        "Julian keeps both hands resting lightly on the back of Claire's chair, face completely level under the bright overhead tubes.",
        "",
        "JULIAN",
        "Thank you for coming down yourself, Greg. Claire has the crew standing by for eight o'clock final dress the moment your sheet clears the console.",
        "",
        "Greg Okafor'signs the bottom line with one crisp stroke, tears off the pink carbon copy for Claire's binder, and snaps his brass clip shut.",
        "",
        "GREG",
        f'First-Preview Eve Readiness Inspection passed clean, zero infractions, full Actors Equity clearance granted for Thursday curtain. {sc("W", "group_or_faction", "grp_production_equity", 75, {"alert_level": "wednesday_surprise_inspection_live -> cleared_for_first_preview", "external_stance": "full_equity_clearance_signed_wednesday_1822"}, "Greg Okafor signed full Equity First-Preview Clearance with zero infractions")}',
        "Claire, add one closing note to your ledger: the sole workplace distraction observed during tonight's spot-check was an unrostered visiting consultant shifting his chair during an active silent beat. Good luck tomorrow night, Simone, Rafael.",
        "",
        "Greg nods once to Daniel and walks cleanly up the center aisle toward the lobby doors. Before the heavy oak swings shut, Martha Rosen pivots smoothly in row six toward Peter Halvorsen.",
        "",
        "MARTHA",
        "You heard Equity, Peter. Thank you for flying in on short notice and sharpening our focus on transitions.",
        f"""My office already confirmed your eight-fifteen morning flight back to O'Hare with the St. Regis desk, and your car will be waiting on Fifty-Fifth at six-thirty. {sc("W", "person_or_agent", "npc_halvorsen", 75, {"location": "exiting_to_st_regis_and_chicago", "emotional": "stung_professional_respect_and_cold_exit_calculation -> icy_aristocratic_exit", "social_relational": "dismissed_cleanly_by_martha_after_equity_clearance"}, "Martha dismissed Peter Halvorsen back to Chicago immediately following Greg Okafor's clean clearance")}""",
        "",
        "Halvorsen rises unhurried, slips his cobalt binder neatly beneath his arm, and pauses beside Julian's console on his way up the aisle. His voice drops low enough for only Julian and Claire to hear.",
        "",
        "HALVORSEN",
        "Never leave a chair leg squeaking in front of a union deputy. Amateur mistake on my part.",
        "You won tech week cleanly, Julian, and I mean that without irony. Now comes the harder trick: see whether you can survive four months of loving the people you used to dissect once the spotlight stops feeling dangerous. Break a leg tomorrow.",
        "",
        "Halvorsen buttons his camel overcoat and strolls cleanly out through the velvet lobby doors. Martha'steps down to the tech table, slipping her phone back into her pocket without wasting a breath.",
        "",
        "MARTHA",
        f'Do not mistake sending Peter home for amnesty, Julian. My Open-Door Probation lifts at eight o\'clock curtain tomorrow night, not one minute earlier. {sc("N", "rule_or_effect", "trg_martha_probation_leash", 50, {"activation_status": "active", "intensity_level": "final_24h_countdown_to_first_preview_curtain"}, "Martha narrowed Open-Door Probation strictly to the final 24-hour countdown to Thursday first preview curtain", trigger_id="trg_martha_probation_leash", targets=["pc_julian", "npc_claire", "npc_martha"])}',
        "Tonight's eight o'clock invited dress has thirty designers, two board chairs, and one very sharp New York Times scout sitting in row nine. Give them what you just gave Greg Okafor, and we talk about a three-month extension Friday morning.",
    ])

    beat26 = {
        "turn_metadata": {
            "beat_id": 26,
            "scene_title": "Sign-Off and Severance",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-11T18:22:00Z",
            "in_world_day_label": "Wednesday, Nov 11, 2026 | 6:22 PM",
        },
        "author_simulation": {
            "time_step_duration": "11 minutes",
            "calendar_check": "Advances monotonically +11m from 18:11:00Z to 18:22:00Z on the St. Mark mainstage.",
            "why_cut_here": "Pays off Greg Okafor's impartial clearance and Halvorsen's chilling, aristocratic exit, narrows Martha's probation leash to the final preview curtain, and drops the brand-new escalating threat right at the exit: a New York Times scout sitting in row nine for tonight's 8:00 PM final invited dress.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Greg wants clean impartial union closure; Martha wants box-office gold and an unsentimental reset; Halvorsen wants his dignity intact plus one lasting truth planted in Julian's mind.",
                    "what_if_they_fail": "If Julian relaxes prematurely, tonight's invited dress and tomorrow's Times coverage can still twist his victory into a tabloid trap.",
                    "why_now": "Ninety-eight minutes before the 8:00 PM final invited dress begins.",
                },
                "value_charge_flip": "external_threat: halvorsen_neutralized -> broadway_press_and_commercial_scale_rising",
                "active_opposition_and_clock": "8:00 PM final invited dress with a New York Times scout in row nine; probation lifts strictly at Thursday 8:00 PM first preview curtain.",
                "someone_behaves_badly": "Martha dismisses a Tony-nominated director to his face in fifteen cold seconds the instant his commercial utility drops to zero.",
            },
            "core_problem": "IS: Julian just defeated both institutional threats cleanly without pulling a single hidden string—yet Halvorsen's parting warning and Martha's Times scout signal an even bigger test ahead. SHOULD: Surviving tech week ought to mean peace; on Broadway it only raises the spotlight.",
            "pressure_and_dilemma": "Celebrate winning the room cleanly, knowing that commercial success and press mythology are already lining up to test whether Julian and Simone can keep what they built real.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "blocked_by_exception",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Blocked through Greg's exit; now functionally obsolete as Julian prepares to retire it completely tonight.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Narrowed cleanly to the final 24-hour stretch ending at Thursday 8:00 PM first preview curtain.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Intact—and about to face a sharp public press collision via Martha's New York Times scout.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Neutralized Halvorsen completely; remains pinned to Daniel's script through opening night.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Officially cleared by Actors' Equity and ready for tonight's invited final dress.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "Equity clearance is signed clean and Halvorsen leaves for O'Hare at 8:15 AM tomorrow",
                        "New York Times theater features writer Nadia Osei has a seat in row nine for tonight's 8:00 PM dress",
                    ],
                    "falsely_believes": [
                        "Julian will jump enthusiastically at an exclusive Times backstage profile pitching him and Simone as a thrilling artistic duo",
                    ],
                    "hides": [
                        "She already whispered to Nadia Osei's editor that St. Mark has 'the most electric director-and-muse chemistry on Broadway this season'",
                    ],
                    "must_not_know": [
                        "That Simone loathes the 'muse' label and will treat any 'Svengali & muse' pitch as a direct assault on her autonomy",
                    ],
                    "nested_tom": [
                        "Martha believes Julian's ego will still love front-page New York Times buzz even after his clean tech week",
                    ],
                },
                "npc_halvorsen": {
                    "knows": [
                        "He is flying back to Chicago tomorrow morning with his retainer paid in full",
                        "Julian beat him without losing his temper or breaking a single rule",
                    ],
                    "falsely_believes": [
                        "Julian's calm this week was mostly tactical discipline that will eventually erode during a long run",
                    ],
                    "hides": [
                        "Genuine reluctant admiration for how cleanly Julian'stepped back and trusted his actors",
                    ],
                    "must_not_know": [
                        "Julian and Simone's unscripted parity off 44th Street",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Julian will remember his 'four months' warning long after tonight",
                    ],
                },
                "npc_greg": {
                    "knows": [
                        "St. Mark Repertory is fully cleared for Thursday's first preview with spotless documentation",
                    ],
                    "falsely_believes": [
                        "Halvorsen will never bother this company again",
                    ],
                    "hides": [
                        "Quiet intention to buy two personal tickets to see the full play next week with his wife",
                    ],
                    "must_not_know": [
                        "Martha's New York Times press spin waiting in row nine tonight",
                    ],
                    "nested_tom": [
                        "Greg believes Claire will keep this house running like Swiss clockwork",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Equity cleared them cleanly, Halvorsen is gone to Chicago, and a New York Times scout is sitting in row nine tonight",
                    ],
                    "falsely_believes": [
                        "The Times scout is purely reviewing the play's staging rather than hunting a backstage relationship profile",
                    ],
                    "hides": [
                        "Huge, buoyant relief mixed with readiness to burn through tonight's final dress",
                    ],
                    "must_not_know": [
                        "Martha already pitched the 'director and muse' angle to Nadia Osei's editor",
                    ],
                    "nested_tom": [
                        "Simone believes Martha is finally backing Julian wholeheartedly without strings",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Pink Equity carbon copy is clipped safely inside tab one of her master binder",
                        "Thirty invited guests take seats at 7:45 PM sharp",
                    ],
                    "falsely_believes": [
                        "After tonight's dress the hardest politics of the week are finished",
                    ],
                    "hides": [
                        "Deep satisfaction taping Greg's signed clearance into the binder",
                    ],
                    "must_not_know": [
                        "The specific Svengali-and-muse angle inside Nadia Osei's envelope",
                    ],
                    "nested_tom": [
                        "Claire believes Daniel will finally sleep eight hours after tonight's final dress",
                    ],
                },
            },
            "cause_and_effect": "Simone and Rafael nailed the unassisted spot-check through Halvorsen's chair scrape in Beat 25 -> Because of that, Greg signs full Equity clearance, logs Halvorsen's distraction, and Martha immediately dismisses Halvorsen back to Chicago while setting up tonight's 8:00 PM invited dress -> Irreversible consequence: Julian keeps his Broadway production intact, yet Martha'simultaneously invites a New York Times features scout into row nine.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Vows petty revenge as he storms out the door.",
                    "original_chosen_reaction": "Admits his chair scrape was an amateur slip, congratulates Julian without irony, and delivers a sharp, almost wistful challenge about surviving four months of real love without old mind games.",
                    "new_light_reframe": "Gives Halvorsen haunting dignity and keeps the story's core psychological theme alive past his exit.",
                    "voice_fingerprint_check": "Dry, aristocratic precision ('Never leave a chair leg squeaking', 'loving the people you used to dissect').",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Apologizes warmly for doubting Julian.",
                    "original_chosen_reaction": "Cuts Halvorsen loose in two cool sentences, keeps Julian's probation ticking until Thursday curtain, and pivots straight to selling a three-month extension via a Times scout.",
                    "new_light_reframe": "Pure Broadway mogul realism—zero sentiment, pure momentum.",
                    "voice_fingerprint_check": "Crisp bottom-line command ('eight-fifteen morning flight', 'three-month extension Friday morning').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Halvorsen's parting line lands with quiet resonance rather than sting—because after last night on Grove Street, Julian actually wants to live inside that exact challenge.",
                    "whole_life_pressure": "Ninety-eight minutes to reset the deck and run full invited final dress.",
                    "sensory_perceptions": {
                        "sight": "Pink Equity carbon copy sliding into Claire's binder; Halvorsen's camel coat vanishing through the lobby doors.",
                        "hearing": "The quiet click of Greg's clipboard clip; Martha's crisp heels pacing up the aisle.",
                        "touch_and_kinesthetics": "Warm wooden chair back under his palms.",
                        "smell": "Fading vetiver, coffee, stage dust.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Simone resting her forehead near his collar last night with zero clocks ticking."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_clarity",
                        "hidden_underlying_emotion": "quiet_resolve_for_dress_and_beyond",
                    },
                    "needs": ["Lead a clean, fearless 8:00 PM final invited dress without letting press chatter distract the cast"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Clean pride in doing an honest day's union work.",
                    "whole_life_pressure": "Subway express back to Brooklyn before 7:15 PM dinner with his daughter.",
                    "sensory_perceptions": {
                        "sight": "Claire filing the pink carbon smoothly; Rafael grinning briefly onstage.",
                        "hearing": "Martha dismissing Halvorsen before the lobby door even shuts.",
                        "touch_and_kinesthetics": "Warm brass clip on his clipboard.",
                        "smell": "Cold November air rushing in from 44th Street.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Buying balcony tickets for the best plays he audited over fifteen years."],
                    "emotions": {
                        "surface_emotion": "impartial_professional_closure",
                        "hidden_underlying_emotion": "genuine_warmth_for_the_cast",
                    },
                    "needs": ["Submit his electronic clearance form on the subway home"],
                    "intentions": "Head straight to the A train and buy two tickets for next week.",
                    "internal_monologue": "Clean room, real actors, zero bullshit. Hope the city gives them the run they deserve.",
                },
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Bittersweet clarity recognizing Julian just outgrew the very trap Halvorsen lived in for twenty years.",
                    "whole_life_pressure": "Needs to confirm his 6:30 AM car at the St. Regis front desk.",
                    "sensory_perceptions": {
                        "sight": "Julian meeting his parting warning without flinching or smirking.",
                        "hearing": "Heavy oak auditorium doors swinging shut behind him.",
                        "touch_and_kinesthetics": "Cold wind hitting his face on West 44th Street.",
                        "smell": "Rain-washed Manhattan concrete and roasted nuts.",
                        "taste": "Cold evening air.",
                    },
                    "triggered_memories": ["His own sharpest Broadway triumph twenty years ago when he still cared more about the silence than the balcony."],
                    "emotions": {
                        "surface_emotion": "urbane_sportsmanlike_cool",
                        "hidden_underlying_emotion": "quiet_respect_tinged_with_envy",
                    },
                    "needs": ["Grab a quiet steak alone near Fifth Avenue and fly home to Chicago in the morning"],
                    "intentions": "Step out of St. Mark cleanly and leave the play to Julian.",
                    "internal_monologue": "Fair fight, cleanly lost. Maybe he really does pull off month four without reaching into his pocket. Good luck to him.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "High-voltage producer momentum shifting instantly from risk containment to commercial launch.",
                    "whole_life_pressure": "Needs to greet Nadia Osei and two board chairs in the VIP lounge at 7:40 PM.",
                    "sensory_perceptions": {
                        "sight": "Text confirmation from her lawyer acknowledging stand-down.",
                        "hearing": "Stagehands already rolling the porch lamps into full dress preset.",
                        "touch_and_kinesthetics": "Crisp cream envelope tucked inside her coat pocket for Nadia to sign later if dress lands.",
                        "smell": "Lobby brass polish and coffee.",
                        "taste": "Espresso.",
                    },
                    "triggered_memories": ["Launching a sleeper play into an eight-month sold-out hit via one Friday Times arts piece."],
                    "emotions": {
                        "surface_emotion": "brisk_commanding_focus",
                        "hidden_underlying_emotion": "genuine_commercial_excitement",
                    },
                    "needs": ["Deliver a stunning 8:00 PM invited dress and hook the Times feature by 10:45 PM"],
                    "intentions": "Grab a quick bite, host Nadia Osei in row nine, and hand Julian Nadia's note afterward.",
                    "internal_monologue": "Cleared by Equity, lawyer stood down, Halvorsen on the morning plane. Now let Nadia Osei'see that Act Two porch silence tonight and watch box-office advance explode by Friday.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Relieved focus diving cleanly into final-dress operations.",
                    "whole_life_pressure": "Ninety-eight minutes to reset presets, check mic batteries, and open house doors.",
                    "sensory_perceptions": {
                        "sight": "Pink signed clearance sheet locked behind tab one.",
                        "hearing": "Electrics calling preset check cleanly over headset.",
                        "touch_and_kinesthetics": "Smooth binder rings clicking shut.",
                        "smell": "Warm electronics.",
                        "taste": "Mint tea.",
                    },
                    "triggered_memories": ["That unmistakable pre-dress hum when a company knows it has a real show."],
                    "emotions": {
                        "surface_emotion": "crisp_energetic_order",
                        "hidden_underlying_emotion": "warm_relief",
                    },
                    "needs": ["Call half-hour at 7:30 PM sharp and deliver a flawless final dress"],
                    "intentions": "Release the actors for an hour rest and lock the deck for 8:00 PM.",
                    "internal_monologue": "Equity signed, Halvorsen gone. One hour to breathe, folks, then we show thirty people what we built.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script26},
        "player_handoff": {
            "active_dilemma": "Greg Okafor'signed full Equity clearance and Martha'sent Peter Halvorsen back to Chicago, narrowing your probation to tomorrow's 8:00 PM preview curtain while placing a New York Times scout in row nine for tonight's final invited dress.",
            "prompt": "Fast-forward four hours and twenty minutes to 10:42 PM in the backstage green room right after the final invited dress ends.",
        },
    }

    # =========================================================================
    # BEAT 27: [TIME-SKIP #4: +4h 20m] Wed Nov 11, 2026 - 22:42:00Z
    # Backstage green room after a stunning final invited dress!
    # Ensemble warmth + Martha hands Julian the NYT "Svengali & muse" trap!
    # =========================================================================
    p27 = (
        "I fast-forward four hours and twenty minutes to 10:42 PM in the backstage green room minutes after our "
        "final invited dress ended to five unbroken seconds of stunned quiet before applause broke across thirty "
        "guests. Leaning easily against the doorway with a paper cup of cold water while Claire pins Thursday's "
        "First Preview call sheet to the corkboard and Daniel and Rafael clink paper cups by the kettle, I offer "
        "no victory speech and simply say: "
        '"Nobody change a single breath between tonight and eight o\'clock tomorrow. Daniel, keep your pen capped; '
        'Rafael, save that exact stillness for your cousin in row six; Claire, lock the cue numbers right where '
        'they sit."'
    )
    script27 = "\n".join([
        "INT. ST. MARK REPERTORY - GREEN ROOM - NIGHT",
        "",
        "Warm yellow bulbs glow over battered couches and steaming paper cups. Claire pins Thursday's crisp white First Preview call sheet onto the corkboard as Julian leans easily against the doorframe.",
        "",
        "JULIAN",
        "Nobody change a single breath between tonight and eight o'clock tomorrow. Daniel, keep your pen capped; Rafael, save that exact stillness for your cousin in row six; Claire, lock the cue numbers right where they sit.",
        "",
        "Rafael grins loosely, tapping his paper cup of ginger ale against Daniel's chipped mug by the electric kettle.",
        "",
        "RAFAEL",
        "Five full seconds after blackout before anybody even remembered how to clap. My cousin from Newark is going to lose his mind tomorrow night.",
        f'And thanks for not flinching at six o\'clock, Julian. Best room I have ever worked in. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "grounded_fierce_poise -> buoyant_earned_belonging", "social_relational": "deep_unforced_respect_for_julian_and_company"}, "Rafael celebrated the stunned final-dress ovation with genuine camaraderie")}',
        "",
        "Daniel rubs the bridge of his nose beneath his glasses, a dry, reluctant smirk touching the corner of his mouth.",
        "",
        "DANIEL",
        f'Do not let it go to your head, Kaczmarek. Though I will admit one thing on the record: those three silent counts made my four words on page sixty-five sound ten years smarter than the guy who typed them. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "dry_satisfied_stillness -> warm_grudging_comradeship", "social_relational": "genuine_artistic_respect_while_keeping_guild_guardrails"}, "Daniel acknowledged the creative triumph openly after final invited dress")}',
        "Still keeping my Guild Comma Firewall clipped to tab four through opening night, naturally. Old habits.",
        "",
        "CLAIRE",
        "Call sheet is live. Thursday November twelfth, First Preview: half-hour seven-thirty, curtain eight sharp, zero crew overtime tonight. Go home and sleep, everybody; I am locking the booth in twenty minutes.",
        "",
        "Quiet footsteps pause behind Julian in the brick corridor. Martha Rosen stands in the doorway, dark coat unbuttoned, alligator folio nowhere in sight. For once, a real flicker of unsentimental warmth crosses her eyes.",
        "",
        "MARTHA",
        "Box office just updated on my walk backstage. Sold out through Sunday matinee off word of mouth alone. Do not get cute tomorrow night, Julian.",
        f'And before you scatter, Nadia Osei from the New York Times sat in row nine tonight and handed me this on her way out the lobby doors. {sc("M", "person_or_agent", "npc_martha", 25, {"emotional": "crisp_commanding_focus -> energized_commercial_partnership", "social_relational": "pivoted_to_high_stakes_press_campaign"}, "Martha delivered the New York Times features scout note after the sold-out dress response")}',
        "",
        "Martha presses a heavy cream envelope cleanly into Julian's free hand, her voice dropping into crisp producer pitch.",
        "",
        "MARTHA",
        "She wants an exclusive Friday morning Arts profile sitting down with you and Simone together backstage, pitching the whole thrilling alchemy between a razor-sharp avant-garde director and his fearless muse. Read it tonight, Julian. That headline buys us six months on Broadway before opening reviews even hit print.",
        "",
        "Across the green room beside the costume rack, Simone pauses half a second with her wool scarf looped over one wrist, gaze cooling cleanly as she catches the exact word Martha just dropped.",
        "",
        "SIMONE",
        f"""Did I just hear the word muse, Martha? Good night, everybody. Julian, meet me onstage before Claire kills the work-lights. {sc("M", "person_or_agent", "npc_simone", 50, {"knowledge_gained": "Learned New York Times writer Nadia Osei wants a Friday profile framing Julian and Simone as 'avant-garde director and his muse'", "emotional": "incandescent_unruffled_command -> sharp_guarded_alertness"}, "Simone overheard Martha's 'director and muse' press pitch immediately after final dress")}""",
    ])

    beat27 = {
        "turn_metadata": {
            "beat_id": 27,
            "scene_title": "After Final Dress",
            "location_id": "backstage_green_room",
            "in_world_timestamp": "2026-11-11T22:42:00Z",
            "in_world_day_label": "Wednesday, Nov 11, 2026 | 10:42 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 20 minutes",
            "calendar_check": "Strategic Time-Skip #4: advances monotonically +4h 20m from Wednesday 18:22:00Z through the full 8:00 PM invited final dress to 22:42:00Z.",
            "why_cut_here": "Pays off the full ensemble's authentic creative communion (Daniel, Rafael, Claire, Martha) after a triumphant dress run, then detonates the brand-new Broadway fame/press dilemma ('director and his muse' NYT exclusive) directly across Simone's earshot.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants a blockbuster NYT 'director & muse' profile to secure a six-month run; Simone wants total refusal of any Svengali/muse narrative; Daniel and Rafael want to savor earned craft.",
                    "what_if_they_fail": "If Julian indulges Martha's glossy press myth for status or box-office security, he betrays the exact adult parity he fought all week to build with Simone.",
                    "why_now": "Nadia Osei wants an answer by Thursday afternoon for a Friday morning Arts sit-down.",
                },
                "value_charge_flip": "post_dress_communion: pure_shared_craft -> instantly_threatened_by_press_mythmaking",
                "active_opposition_and_clock": "First Preview curtain in 21 hours; Nadia Osei's New York Times 'director and muse' feature pitch due Friday morning.",
                "someone_behaves_badly": "Martha casually reduces Simone's autonomous triumph to 'his fearless muse' right in front of the green room to pitch a six-month press hook.",
            },
            "core_problem": "IS: Broadway success immediately tries to repackage authentic partnership back into the exact Svengali-and-instrument myth Julian just outgrew. SHOULD: Commercial momentum wants a sexy narrative; Simone demands unvarnished artistic equality.",
            "pressure_and_dilemma": "Six months of sold-out Broadway security via a seductive press myth versus protecting genuine human parity and artistic integrity right as previews open.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "active_latent",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Untouched in Julian's coat; ready to be formally retired under the ghost light in Beat 28.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Final 21 hours before lifting at Thursday 8:00 PM curtain; Martha's tone shifted from threat to commercial alliance.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Directly stressed by Martha's 'director and muse' Times pitch—about to be tested onstage under the ghost light.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Daniel humorously reaffirmed keeping it clipped to tab four through opening night.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Delivered five seconds of stunned silence from tonight's invited audience; locked clean for First Preview.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Invited final dress stunned the house and sold out through Sunday matinee",
                        "Martha handed Julian a New York Times profile pitch from Nadia Osei framing Simone as Julian's 'muse'",
                    ],
                    "falsely_believes": [
                        "Julian might feel pressured by Martha's six-month extension promise to entertain the Times angle",
                    ],
                    "hides": [
                        "Sharp cold refusal to ever be printed in the New York Times as any man's instrument or muse",
                    ],
                    "must_not_know": [
                        "That Julian is about to pull the brass lighter out and retire it permanently onstage in thirty minutes",
                    ],
                    "nested_tom": [
                        "Simone believes Martha genuinely does not understand why the word 'muse' feels like a brass leash to her",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Tickets are sold out through Sunday and Nadia Osei wants a Friday Arts feature",
                    ],
                    "falsely_believes": [
                        "Simone's sharp reaction to the word 'muse' is minor actor sensitivity that Julian can smooth over easily before Friday",
                    ],
                    "hides": [
                        "She also knows Nadia Osei heard backstage whispers about Friday's Equity audit and will ask pointed questions about Julian's rehearsal methods",
                    ],
                    "must_not_know": [
                        "The exact terms of the Offstage Parity Rule between Julian and Simone",
                    ],
                    "nested_tom": [
                        "Martha believes Julian will persuade Simone to take the Friday Times sit-down for the good of the run",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "The invited dress was the strongest run of any play he has ever written",
                        "Nadia Osei wants a Times feature focused on Julian and Simone",
                    ],
                    "falsely_believes": [
                        "The Times profile will probably center mostly on the play's stark minimalism",
                    ],
                    "hides": [
                        "Genuine deep gratitude for Julian refusing to blink all week",
                    ],
                    "must_not_know": [
                        "Nadia Osei heard rumors of Julian's Friday Equity warning",
                    ],
                    "nested_tom": [
                        "Daniel believes Simone is about to shred the 'muse' headline in private in about five minutes",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "The dress run killed, Sunday is sold out, and Thursday's call sheet is posted",
                    ],
                    "falsely_believes": [
                        "The Times feature will naturally interview the whole lead cast including him",
                    ],
                    "hides": [
                        "Pure, exhausted happiness heading home to Washington Heights",
                    ],
                    "must_not_know": [
                        "Martha pitched Nadia Osei'strictly as a two-person director-and-muse story omitting him",
                    ],
                    "nested_tom": [
                        "Rafael believes tonight is the cleanest win any of them have had in years",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Thursday First Preview call sheet is live and zero overtime was incurred tonight",
                    ],
                    "falsely_believes": [
                        "Everyone will clear the building cleanly within twenty minutes",
                    ],
                    "hides": [
                        "Quiet amused sympathy watching Simone react to Martha's 'muse' line",
                    ],
                    "must_not_know": [
                        "What Julian plans to do with his brass lighter under the ghost light",
                    ],
                    "nested_tom": [
                        "Claire believes Simone and Julian need ten quiet minutes onstage before she locks the lobby doors",
                    ],
                },
            },
            "cause_and_effect": "The cleared company delivered a stunning 8:00 PM final invited dress -> Because of that, tickets sell out through Sunday and Martha delivers Nadia Osei's New York Times 'director and muse' feature pitch right in front of Simone -> Irreversible consequence: Simone's autonomy alarm fires instantly and she summons Julian onstage before Claire kills the lights.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Hugs Julian emotionally and calls him a brother.",
                    "original_chosen_reaction": "Admits dryly the three silent counts made his four words sound ten years smarter, then immediately reminds Julian his Guild firewall stays clipped to tab four.",
                    "new_light_reframe": "Keeps Daniel's crusty integrity completely recognizable while showing real earned warmth.",
                    "voice_fingerprint_check": "Self-deprecating playwright dryness ('ten years smarter than the guy who typed them', 'Old habits').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Explodes loudly at Martha in the green room.",
                    "original_chosen_reaction": "Pauses half a beat over her scarf, drops one crisp, ice-clear question ('Did I just hear the word muse, Martha?'), wishes the room good night, and calls Julian onto the empty stage.",
                    "new_light_reframe": "Maintains total regal dignity while signaling an immediate high-stakes reckoning.",
                    "voice_fingerprint_check": "Razor-clean economy ('Did I just hear the word muse, Martha?').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine warmth from Daniel and Rafael's camaraderie sits sharply alongside instant recognition of the trap wrapped inside Martha's cream envelope.",
                    "whole_life_pressure": "First Preview opens in twenty-one hours; heavy cream envelope sits in his left hand.",
                    "sensory_perceptions": {
                        "sight": "Claire pinning Thursday's crisp white call sheet; Simone freezing beside the costume rack at the word 'muse'.",
                        "hearing": "Paper cups clinking by the kettle; Simone's boots fading quietly down the hall toward the stage.",
                        "touch_and_kinesthetics": "Thick heavy linen stationery of Nadia Osei's envelope between his fingers.",
                        "smell": "Electric kettle steam, ginger ale, warm costume wool.",
                        "taste": "Cold tap water.",
                    },
                    "triggered_memories": ["Seeing a glossy magazine profile turn his mentor's best actress into a footnote beneath the director's photograph."],
                    "emotions": {
                        "surface_emotion": "steady_attentive_calm",
                        "hidden_underlying_emotion": "quiet_certainty_that_the_old_myth_ends_tonight",
                    },
                    "needs": ["Meet Simone onstage under the ghost light and retire the brass lighter permanently"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Instant fierce refusal to let Broadway publicity shrink her hard-won authorship back into 'the director's muse'.",
                    "whole_life_pressure": "Needs real sleep before Thursday 8:00 PM First Preview.",
                    "sensory_perceptions": {
                        "sight": "Heavy cream envelope resting in Julian's hand; Martha's satisfied producer gleam.",
                        "hearing": "The exact phrase 'his fearless muse' ringing flat across a room that just earned an ensemble triumph.",
                        "touch_and_kinesthetics": "Soft wool scarf twisted once around her wrist.",
                        "smell": "Stage greasepaint, tea, cool backstage air.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Every arts headline she ever read crediting a male director for an actress's raw honesty."],
                    "emotions": {
                        "surface_emotion": "cool_razor_alertness",
                        "hidden_underlying_emotion": "testing_whether_julian_refuses_the_svengali_crown_as_cleanly_as_she_hopes",
                    },
                    "needs": ["Meet Julian alone under the ghost light and hear straight from him how he plans to handle the Times pitch"],
                    "intentions": "Walk straight onto the quiet mainstage porch and wait for Julian before Claire locks up.",
                    "internal_monologue": "His fearless muse. God, Martha cannot help herself. Six months on Broadway is a shiny bribe—let us see what Julian'says under the ghost light when nobody else is listening.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Warm exhausted pride mixed with sharp amusement watching Simone's reaction.",
                    "whole_life_pressure": "Subway ride back to Carroll Gardens with two Guild friends waiting downstairs.",
                    "sensory_perceptions": {
                        "sight": "Rafael grinning over ginger ale; Simone exiting briskly toward stage left.",
                        "hearing": "Martha dropping the Times bomb right on cue.",
                        "touch_and_kinesthetics": "Warm ceramic mug in his hand.",
                        "smell": "Coffee and warm wool.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["His very first play selling out a weekend off word of mouth."],
                    "emotions": {
                        "surface_emotion": "dry_warm_camaraderie",
                        "hidden_underlying_emotion": "deep_gratitude_for_this_company",
                    },
                    "needs": ["Get home, sleep eight hours, and watch opening preview from row seven"],
                    "intentions": "Finish his mug, wish Claire good night, and let Julian and Simone sort out Martha's press pitch.",
                    "internal_monologue": "Well, Martha managed to light a brand-new fuse in thirty seconds flat. Good luck with that envelope, Julian; you earned tonight.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Pure earned joy and deep loyalty to the company.",
                    "whole_life_pressure": "Promised to call his mother in Jersey the second dress wrapped.",
                    "sensory_perceptions": {
                        "sight": "Thursday First Preview call sheet pinned crisp on corkboard.",
                        "hearing": "Five seconds of dress-rehearsal silence still echoing in his ears.",
                        "touch_and_kinesthetics": "Paper cup crumpling lightly in his palm.",
                        "smell": "Ginger ale and backstage dust.",
                        "taste": "Sweet ginger.",
                    },
                    "triggered_memories": ["Standing on that porch sill tonight knowing he belonged to every inch of the house."],
                    "emotions": {
                        "surface_emotion": "loose_radiant_relief",
                        "hidden_underlying_emotion": "fierce_hunger_for_first_preview",
                    },
                    "needs": ["Call his mother and sleep nine solid hours"],
                    "intentions": "Grab his duffel bag and head out the stage door.",
                    "internal_monologue": "Sold out through Sunday. Best room I have ever worked in, bar none.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "High-octane Broadway launch instinct focusing squarely on Friday's Times spread.",
                    "whole_life_pressure": "Needs to email her press agent before midnight confirming Nadia Osei's interest.",
                    "sensory_perceptions": {
                        "sight": "Cream envelope settled neatly in Julian's hand.",
                        "hearing": "Simone's crisp barb about 'muse' before leaving the room.",
                        "touch_and_kinesthetics": "Cold night air waiting outside the stage door.",
                        "smell": "Tea and warm backstage corridor.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Every stubborn artist who hated a press angle on Wednesday and thanked her when the Tony nominations dropped in May."],
                    "emotions": {
                        "surface_emotion": "brisk_energized_command",
                        "hidden_underlying_emotion": "impatient_conviction_she_knows_how_to_sell_a_hit",
                    },
                    "needs": ["Get Julian and Simone to say yes to Nadia Osei by Thursday afternoon"],
                    "intentions": "Head home to her car and let Julian handle Simone tonight.",
                    "internal_monologue": "Sensitive about the word muse, fine—call it creative lightning instead. Just sit down with Nadia Friday morning and sell out March.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Warm exhausted satisfaction wrapping the hardest tech week of her year.",
                    "whole_life_pressure": "Needs to set the ghost light onstage and lock up by 11:20 PM.",
                    "sensory_perceptions": {
                        "sight": "Empty cups gathering neatly by the sink; Thursday call sheet straight on the corkboard.",
                        "hearing": "Daniel and Rafael heading down the back stairs laughing softly.",
                        "touch_and_kinesthetics": "Heavy ring of St. Mark master keys in her jeans pocket.",
                        "smell": "Warm bulbs and tea.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Setting the ghost light the night before her first Broadway preview."],
                    "emotions": {
                        "surface_emotion": "warm_practical_steadiness",
                        "hidden_underlying_emotion": "quiet_pride_in_everybody_here",
                    },
                    "needs": ["Roll the ghost light center stage and give Julian and Simone fifteen quiet minutes before locking the lobby"],
                    "intentions": "Clear the booth, kill the work-lights cleanly, and lock up at 11:20 PM.",
                    "internal_monologue": "Give them fifteen minutes under the ghost light before I turn the key. They earned it.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script27},
        "player_handoff": {
            "active_dilemma": "After a stunning final dress sold out the house through Sunday, Martha handed you a New York Times Arts feature pitch from Nadia Osei framing you and Simone as 'avant-garde director and his muse'—and Simone heard the exact word before calling you onto the empty mainstage.",
            "prompt": "Step out under the single ghost light with Simone thirty-six minutes later—what do you do with the brass lighter and Nadia Osei's envelope?",
        },
    }

    # =========================================================================
    # BEAT 28: Wed Nov 11, 2026 - 23:18:00Z (+36 minutes)
    # Ghost light on the empty porch set. Explicit retirement/expiration of
    # trg_lighter_candor! Restrained sensual warmth + crisp Chunk 4 cliffhanger!
    # =========================================================================
    p28 = (
        "Thirty-six minutes later at 11:18 PM, after Claire rolls the single naked ghost light center stage, "
        "kills the work-lights, and calls goodnight from the lobby door, I walk out onto the quiet clapboard "
        "porch beside Simone. Before opening Nadia Osei's envelope, I pull the old brass lighter out of my wool "
        "coat pocket, set it closed and silent onto the painted wooden railing between us without clicking it, "
        "and tell her plainly: "
        '"I am done carrying brass in my pocket, Simone. Leave it in Claire\'s prop drawer tomorrow. As for '
        'Nadia Osei and Martha\'s muse headline, I am not walking into First Preview tomorrow night letting the '
        'New York Times turn what we actually built into a parlor myth. Tell me straight: do we kill the '
        'interview cold, or walk into Friday morning together on your terms and burn the Svengali story on the record?"'
    )
    script28 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - NIGHT",
        "",
        "A single naked ghost light casts long warm shadows across the empty porch set and five hundred dark velvet seats. From the lobby doors, Claire calls a quiet goodnight before the brass latch clicks shut. Julian'steps onto the porch sill beside Simone and sets the closed brass lighter silently onto the wooden railing between them.",
        "",
        "JULIAN",
        f'I am done carrying brass in my pocket, Simone. Leave it in Claire\'s prop drawer tomorrow. As for Nadia Osei and Martha\'s muse headline, I am not walking into First Preview tomorrow night letting the New York Times turn what we actually built into a parlor myth. Tell me straight: do we kill the interview cold, or walk into Friday morning together on your terms and burn the Svengali story on the record? {sc("N", "rule_or_effect", "trg_lighter_candor", 100, {"activation_status": "active -> expired", "intensity_level": "retired_permanently_by_unconditioned_mutual_choice"}, "Julian placed the closed brass lighter on the porch rail and voluntarily retired the conditioned cue forever", trigger_id="trg_lighter_candor", targets=["npc_simone"])}',
        "",
        "Simone looks down at the dull brass resting silently on the painted wood. A slow, real laugh breaks softly through the quiet auditorium.",
        "",
        "SIMONE",
        f"""Look at that. Three weeks ago I thought you would have to be pried apart from that piece of metal with a crowbar. {sc("W", "object", "obj_brass_lighter", 75, {"spatial_location": "stage_left_prop_drawer", "physical_condition": "closed_retired", "ownership_possession": "retired_to_stage_management_props"}, "Simone swept the closed brass lighter off the railing and dropped it into Claire's backstage prop drawer")}""",
        "Keep your props with stage management, Julian. Turns out you direct twice as well with empty hands.",
        "",
        "She scoops the closed lighter off the rail, leans two steps toward the stage-left prop table to drop it with a soft metallic clink into Claire's catchall drawer, and walks back into the warm circle of the ghost light.",
        "",
        "SIMONE",
        f"""And do not drop your guard yet just because Peter Halvorsen packed his cashmere. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "sharp_guarded_alertness -> grounded_incandescent_partnership", "social_relational": "confirmed_unconditioned_adult_parity_entering_broadway_previews"}, "Julian's voluntary retirement of the lighter and refusal of the muse narrative cemented genuine partnership")}""",
        "Come here first, before we argue over the New York Times.",
        "",
        "Her warm hand settles along the side of his neck beneath his coat collar, fingertips grazing his jaw as she leans in to kiss him slowly under the naked bulb, unhurried breath warming his mouth with zero performance and zero hurry. When she draws back half an inch, her dark eyes shine clear and sharp.",
        "",
        "SIMONE",
        "Now listen to me, because I read Nadia Osei's last three Arts pieces. If we kill the interview cold, Martha feeds her background quotes anyway and Nadia prints the Svengali myth without either of us in the room, plus whatever whisper she already dug up about Friday's Equity citation.",
        "If we sit down Friday morning, Rafael and Daniel sit at that table with us, or nobody talks at all. Twenty hours until First Preview curtain, Julian. Once those doors open tomorrow night, the whole city tries to write our story for us. Are you ready to walk into that light without a single trick left up your sleeve?",
    ])

    beat28 = {
        "turn_metadata": {
            "beat_id": 28,
            "scene_title": "Ghost Light on the Porch",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-11T23:18:00Z",
            "in_world_day_label": "Wednesday, Nov 11, 2026 | 11:18 PM",
        },
        "author_simulation": {
            "time_step_duration": "36 minutes",
            "calendar_check": "Advances monotonically +36m from 22:42:00Z to 23:18:00Z on the empty St. Mark mainstage under the ghost light.",
            "why_cut_here": "Delivers a deeply earned character-arc milestone—permanently retiring `trg_lighter_candor` into Claire's prop drawer by unconditioned adult choice—honors sensual closeness cleanly under the ghost light, and launches the Chunk 4 First Preview Night & New York Times press-myth cliffhanger.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to retire the old control myth cleanly; Simone wants Julian fully aligned before Broadway press and First Preview curtain test their partnership in public.",
                    "what_if_they_fail": "If they dodge Nadia Osei blindly, Martha'spins the Svengali myth anyway and Friday's Equity citation leaks into print; if they walk in solo, Rafael and Daniel get erased.",
                    "why_now": "Twenty hours before First Preview curtain; Claire just locked the booth for the night.",
                },
                "value_charge_flip": "old_control_myth: permanently_retired -> public_fame_and_press_pressure_igniting",
                "active_opposition_and_clock": "20 hours 42 minutes until Thursday 8:00 PM First Preview curtain (lifting Martha's probation); Nadia Osei's Friday morning NYT Arts profile looming with potential Friday Equity-citation leaks.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Julian has genuinely outgrown unilateral psychological control and retired the brass lighter for good, yet Broadway press culture is already trying to resurrect the Svengali legend around him for profit. SHOULD: Authentic collaborative art and real human connection must hold steady even when fame rewards the old myth.",
            "pressure_and_dilemma": "Silence lets Martha and Nadia Osei print the Svengali story unchallenged; insisting Rafael and Daniel share the Friday Times table forces a head-on clash with Martha's marketing machine on First Preview Night.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "expired_explicitly",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Explicitly and permanently retired on the porch rail and dropped into Claire's prop drawer—replaced by unconditioned adult honesty.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Final 20 hours 42 minutes until lifting at First Preview curtain; clashing with Martha over Friday's Times table right before curtain will test her patience anew.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Deepened from defensive boundary into lived mutual partnership as both confront the external press threat together.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Protects the script through opening night, yet cannot shield them from front-page press framing.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Locked and ready for Thursday's 8:00 PM First Preview live audience.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian voluntarily retired the brass lighter into stage management props permanently",
                        "Nadia Osei writes sharp investigative Broadway arts profiles and will print background gossip if ignored",
                        "First Preview opens in 20 hours 42 minutes",
                    ],
                    "falsely_believes": [
                        "Martha has not yet spoken directly to Nadia Osei's editor about the 'director and muse' angle",
                    ],
                    "hides": [
                        "Deep, luminous certainty that she wants to walk out of St. Mark beside Julian tomorrow night as full equals",
                    ],
                    "must_not_know": [
                        "That Martha already whispered the 'director and muse' hook to Nadia's editor before dress even started",
                    ],
                    "nested_tom": [
                        "Simone believes Martha will fight hard against putting Daniel and Rafael at the Friday Times table unless Julian holds the line",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Sunday is sold out and Nadia Osei is eager to run a Friday morning feature",
                    ],
                    "falsely_believes": [
                        "Julian is convincing Simone right now to accept the two-person Times interview",
                    ],
                    "hides": [
                        "Her quiet worry that Nadia Osei might ask about Friday's Equity citation if the interview isn't tightly steered",
                    ],
                    "must_not_know": [
                        "Julian just permanently retired the brass lighter into Claire's prop drawer and Simone is demanding a full-ensemble press table",
                    ],
                    "nested_tom": [
                        "Martha believes First Preview tomorrow will seal her biggest Broadway hit in five years",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Building is locked clean for the night and First Preview call sheet is posted for 7:30 PM half-hour",
                    ],
                    "falsely_believes": [
                        "Julian'still carries his brass lighter in his coat pocket",
                    ],
                    "hides": [
                        "Quiet smile hearing Simone laugh softly onstage as she latched the lobby door",
                    ],
                    "must_not_know": [
                        "She is going to discover a tarnished brass lighter resting inside her prop catchall drawer tomorrow afternoon",
                    ],
                    "nested_tom": [
                        "Claire believes this company is genuinely ready for Thursday's paying crowd",
                    ],
                },
            },
            "cause_and_effect": "Martha dropped the New York Times 'director and muse' pitch right after final dress in Beat 27 -> Because of that, Julian voluntarily retires the brass lighter forever under the ghost light and refuses the Svengali narrative alongside Simone -> Irreversible consequence: `trg_lighter_candor` expires permanently while Simone proposes forcing Martha to seat Rafael and Daniel at Friday's Times table—setting up First Preview Night and the Broadway press battle for Chunk 4.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Melts into purely romantic reassurance and forgets the Times threat.",
                    "original_chosen_reaction": "Laughs warmly while dropping the brass lighter into Claire's prop drawer, shares a quiet unhurried kiss under the ghost light, and immediately delivers a razor-sharp strategic read of Nadia Osei's reporting habits insisting Rafael and Daniel share the table.",
                    "new_light_reframe": "Fuses authentic human warmth with fierce professional intelligence—the true synthesis of the entire arc.",
                    "voice_fingerprint_check": "Crisp humor + strategic acuity ('pried apart from that piece of metal with a crowbar', 'Rafael and Daniel sit at that table with us').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing the metallic clink of the brass lighter dropping into Claire's drawer feels like setting down a heavy coat he outgrew miles ago.",
                    "whole_life_pressure": "First Preview curtain rises in 20 hours 42 minutes; Martha's probation lifts only when the curtain goes up clean.",
                    "sensory_perceptions": {
                        "sight": "Single warm ghost light burning dead center on the porch; five hundred dark empty seats waiting for tomorrow night; Simone's bright clear eyes inches away.",
                        "hearing": "Soft metallic clink of brass hitting the wooden prop drawer; distant hum of Manhattan traffic beyond heavy lobby doors.",
                        "touch_and_kinesthetics": "Warmth of Simone's hand resting beneath his collar along his neck; soft unhurried pressure of her lips.",
                        "smell": "Stage lumber, wool coat, faint cedar soap.",
                        "taste": "Warmth of her kiss and crisp night air.",
                    },
                    "triggered_memories": ["Beat 1 under harsh fluorescents when he clicked brass across twenty feet of floor—feeling worlds away from the quiet honesty standing right in front of him now."],
                    "emotions": {
                        "surface_emotion": "grounded_unmasked_clarity",
                        "hidden_underlying_emotion": "deep_quiet_readiness_for_first_preview",
                    },
                    "needs": ["Decide how to confront Martha's press machine and lead the company cleanly into Thursday's First Preview curtain"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Julian retire the brass lighter without being asked seals genuine partnership—freeing her to face Broadway's bright lights beside him without armor.",
                    "whole_life_pressure": "Her mother flies in from Boston tomorrow afternoon for First Preview night.",
                    "sensory_perceptions": {
                        "sight": "Ghost light illuminating Julian's face cleanly with zero stage shadows; cream envelope tucked against his coat.",
                        "hearing": "Quiet stillness of an empty Broadway house waiting for an audience.",
                        "touch_and_kinesthetics": "Heat of Julian's neck beneath her palm; smooth line of his jaw under her thumb.",
                        "smell": "Old velvet, painted pine, cool evening wool.",
                        "taste": "Clean warmth of his mouth.",
                    },
                    "triggered_memories": ["Stepping out of the Boston vestibule three years ago, realizing tonight'she finally found a room she never wants to walk out of."],
                    "emotions": {
                        "surface_emotion": "warm_razor_clear_resolve",
                        "hidden_underlying_emotion": "deep_unguarded_love_and_fierce_artistic_ambition",
                    },
                    "needs": ["Hear Julian commit to standing with Rafael and Daniel against Martha's Svengali press spin before First Preview curtain"],
                    "intentions": "Walk out into the cold 44th Street night beside Julian and wake up ready to burn down First Preview.",
                    "internal_monologue": "Brass lighter in Claire's prop drawer, zero tricks left in the coat, and twenty hours till First Preview. Let Martha and Nadia Osei try selling a Svengali story to a room that refuses to play along.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script28},
        "player_handoff": {
            "active_dilemma": "You permanently retired the brass lighter into Claire's prop drawer under the ghost light, extinguishing `trg_lighter_candor`, and Simone laid down the gauntlet for Thursday's First Preview Night: refuse Martha's 'Svengali & muse' New York Times narrative unless Daniel and Rafael share Friday's table—knowing Nadia Osei may already know about Friday's Equity citation.",
            "prompt": "How do you answer Simone under the ghost light and prepare to confront Martha's press machine ahead of Thursday 8:00 PM First Preview curtain?",
        },
    }

    return [
        (p25, beat25),
        (p26, beat26),
        (p27, beat27),
        (p28, beat28),
    ]


def build_chunk_03_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return all 12 sequential (player_input, beat_json) pairs for Chunk 3 (Beats 17-28)."""
    return build_chunk_03_part_a() + build_chunk_03_part_b() + build_chunk_03_part_c()


def main() -> None:
    engine = ensure_chunk_02_checkpoint()
    beats = build_chunk_03_beats()
    assert len(beats) == 12, f"Expected 12 beats for Chunk 3, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(f"Building Chunk 3 (Beats 17-28) for {engine.title} from checkpoint beat_count={engine.beat_count}...")
    for offset, (player_input, beat_json) in enumerate(beats, start=17):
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
        assert d_ratio >= 0.70, f"Beat {offset} dialogue ratio {d_ratio:.3f} below 0.70 target!"

        engine.apply_beat(player_input, beat_json)
        beat_metrics.append({
            "beat_id": offset,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "clean_words": clean_words,
            "dialogue_ratio": d_ratio,
            "inline_state_changes": v.metrics.get("inline_state_changes"),
        })

    assert engine.beat_count == 28, f"Expected 28 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "At Monday meal break, Julian helps Daniel arm a stamped Dramatists Guild timing rider "
        "(trg_guild_comma_firewall) locking Act Two's porch silence and wins Rafael's blunt craft "
        "commitment; at 9:00 PM Julian logs the transparent Three-Count Porch Threshold Pact "
        "(trg_three_count_porch_silence) aloud, sparking electric ensemble flow. Tuesday afternoon Peter "
        "Halvorsen arrives from Chicago with Martha's leaked yellow pages and tries a two-beat trim, "
        "blocked by Daniel's Guild wall and Rafael's solidarity before probing Julian with London "
        "brass-lighter intel. At Simone's Grove Street walk-up, Julian honors trg_offstage_parity_vow, "
        "deepening unmasked closeness as Simone shares her Boston wedding truth. Wednesday at 6:00 PM, "
        "Greg Okafor grants full Equity clearance after Simone and Rafael hold silence through Halvorsen's "
        "chair scrape, dismissing Halvorsen home. Following a sold-out final dress, Martha delivers a "
        "New York Times 'director and muse' pitch, and Julian permanently retires trg_lighter_candor "
        "under the ghost light."
    )
    engine.arc_summaries.append({
        "chunk_index": 3,
        "beat_range": "17-28",
        "time_span": "2026-11-09T20:08:00Z -> 2026-11-11T23:18:00Z (51h 10m across 4 strategic time-skips)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=4,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_04_handoff.md",
    )

    chunk3_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_03_beats": len(beats),
        "chunk_03_errors": total_errors,
        "chunk_03_warnings": total_warnings,
        "chunk_03_visible_words": chunk3_words,
        "chunk_03_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in beat_metrics) / len(beat_metrics), 3
        ),
        "cumulative_visible_words": cum_visible_words,
        "cumulative_total_words_with_notes": cum_total_words_with_notes,
        "final_clock_iso": engine.clock_iso,
        "active_triggers_count": len(active_triggers),
        "active_triggers": active_triggers,
        "all_triggers_tracked_count": len(all_triggers),
        "trigger_statuses": all_triggers,
        "arc_summaries_count": len(engine.arc_summaries),
        "chronicle_word_count": len(chronicle_summary.split()),
        "chunk_03_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 03 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
